"""R1 items 2-4: zonal annual TerraClimate runoff volumes for the R1 boundaries and Panj-bank components.
Inputs: cached TerraClimate v1.1 subsets (/workspace/r1_rasters, src/r1_terraclimate_fetch.py) and polygons from
src/r1_boundaries.py (data/processed/r1/r1_boundaries.geojson).
Method: annual sum of monthly runoff (mm); cell area on WGS84 from cell edges; polygon coverage of each cell from
rasterising the polygon on a grid refined by FACTOR in each direction (fractional weights), as in the GEE reductions.
Output: data/processed/r1/tc_v11_annual_by_boundary.csv, plus a comparison with the study's GEE TerraClimate
checkpoints (data/processed/crosscheck/checkpoints/TC_RO_*.json) for regions both cover.
Run from repo root: /workspace/r1_nc_venv/bin/python src/r1_zonal.py"""
import json, glob
import numpy as np, pandas as pd, geopandas as gpd, xarray as xr
from rasterio import features
from rasterio.transform import from_origin
from pyproj import Geod

FACTOR = 20
GEOD = Geod(ellps='WGS84')
CACHE = '/workspace/r1_rasters'
OUT = 'data/processed/r1'

b = gpd.read_file(f'{OUT}/r1_boundaries.geojson').set_index('boundary').geometry
import sys
sys.path.insert(0, 'src')
from r1_boundaries import load, area
g = load()
afg = g['K_AFG']
polys = {k: b[k] for k in b.index}
polys['K_AFG'] = afg
polys['K_TJK'] = g['K_TJK']
polys['K_ALL'] = g['kerki']
polys['BK_ALL'] = g['BK']
polys['S_KOK'] = g['KOK']
polys['S_KUN'] = g['KUN']
polys['TJK_Panj_NP'] = g['NP'].intersection(g['K_TJK'])
# non-Afghan part of Kerki excluding BK
polys['NONAFG'] = g['kerki'].difference(afg)

ds0 = xr.open_dataset(f'{CACHE}/tc_q_1991_amu.nc')
lat = ds0.lat.values; lon = ds0.lon.values
dlat = lat[0] - lat[1]; dlon = lon[1] - lon[0]
ny, nx = len(lat), len(lon)
# cell area (km2) by row
def cell_area(la):
    top, bot = la + dlat / 2, la - dlat / 2
    l0, l1 = 0.0, dlon
    a, _ = GEOD.polygon_area_perimeter([l0, l1, l1, l0], [top, top, bot, bot])
    return abs(a) / 1e6
ca = np.array([cell_area(la) for la in lat])[:, None] * np.ones((1, nx))

tr = from_origin(lon[0] - dlon / 2, lat[0] + dlat / 2, dlon / FACTOR, dlat / FACTOR)
W = {}
for k, p in polys.items():
    hi = features.rasterize([(p, 1)], out_shape=(ny * FACTOR, nx * FACTOR), transform=tr, fill=0, dtype='uint8', all_touched=False)
    W[k] = hi.reshape(ny, FACTOR, nx, FACTOR).mean(axis=(1, 3))
    print(k, 'coverage area', round(float((W[k] * ca).sum()), 1), 'geodesic', round(area(p), 1), flush=True)

rows = []
ann = {}
for y in range(1991, 2021):
    d = xr.open_dataset(f'{CACHE}/tc_q_{y}_amu.nc')['q']
    a = d.sum(dim='time', skipna=False).values  # mm/yr
    ann[y] = a
    for k in polys:
        v = np.nansum(np.where(np.isnan(a), 0, a) * W[k] * ca) / 1e6  # mm * km2 = 1e3 m3 -> /1e6 = km3
        cov = float((W[k] * ca)[~np.isnan(a)].sum())
        rows.append(dict(year=y, region=k, volume_km3=v, covered_area_km2=cov, coverage_area_km2=float((W[k] * ca).sum())))
Z = pd.DataFrame(rows)
Z.insert(0, 'product', 'TerraClimate v1.1 runoff (NKN THREDDS), uncalibrated')
Z.to_csv(f'{OUT}/tc_v11_annual_by_boundary.csv', index=False, float_format='%.6f')

# comparison with GEE TerraClimate checkpoints
cmp = []
for y in range(1991, 2021):
    c = json.load(open(f'data/processed/crosscheck/checkpoints/TC_RO_{y}.json'))
    rr = {r['rid']: r for r in c['rows']}
    for rid, k in [('K_Afghanistan', 'K_AFG'), ('K_Tajikistan', 'K_TJK'), ('BK_ALL', 'BK_ALL'), ('S_15-0.000-1M', 'S_KOK'),
                   ('S_14-0.000-1M', 'S_KUN'), ('B_17047_TJK', 'TJK_Panj_NP'), ('K_ALL', 'K_ALL')]:
        if rid in rr:
            v = Z[(Z.year == y) & (Z.region == k)].volume_km3.iloc[0]
            cmp.append(dict(year=y, gee_rid=rid, gee_km3=rr[rid]['volume_km3'], v11_km3=v))
C = pd.DataFrame(cmp)
C.to_csv(f'{OUT}/tc_v11_vs_gee_tc_annual.csv', index=False, float_format='%.6f')
S = C.groupby('gee_rid').agg(gee_mean=('gee_km3', 'mean'), v11_mean=('v11_km3', 'mean'))
S['ratio_v11_gee'] = S.v11_mean / S.gee_mean
corr = C.groupby('gee_rid').apply(lambda t: t.gee_km3.corr(t.v11_km3))
S['corr_annual'] = corr
print(S.round(4).to_string())
S.to_csv(f'{OUT}/tc_v11_vs_gee_tc_summary.csv', float_format='%.6f')
