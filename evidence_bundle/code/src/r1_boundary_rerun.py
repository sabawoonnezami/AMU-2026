"""R1 items 2 and 3: rerun Afghan runoff on alternative boundaries and periods, and decompose the
volume/depth difference with Karim et al. (2024).

Boundaries (polygons from src/r1_boundaries.py):
  S_contrib   this study: Kerki catchment x Afghanistan (LSIB 2017) minus Balkh/Khulm, 121,023 km2 (study value)
  C_active    'actively drained': (Nizhniy Pyandzh catchment x AFG) + Kunduz at Kulukh Tepa, 88,108 km2 (study value)
  FAO_PA      FAO/AIMS Panj-Amu river basin polygon for Afghanistan (notes/r1/fao_afg_basins.geojson)
Karim et al. (2024) do not publish their basin polygon; FAO_PA is the closest public boundary found, not their polygon.

Products: the study's eight products from the saved Earth Engine checkpoints (annual_region_values_screening.csv).
For boundaries that are unions/differences of saved regions, volumes are exact subtractions.
For FAO_PA, which is not a union of saved regions, the within-component distribution is taken from TerraClimate v1.1
(public NKN THREDDS copy; a different TerraClimate version from the study's GEE asset, see tc_v11_vs_gee_tc_summary.csv)
and applied to each product: V = sum_c V_c * f_c, f_c = TC v1.1 volume in (c and FAO_PA) / TC v1.1 volume in c.
This is an approximation and is labelled as such.

Run from repo root: /workspace/r1_nc_venv/bin/python src/r1_boundary_rerun.py"""
import json, sys
import numpy as np, pandas as pd, geopandas as gpd, xarray as xr
from rasterio import features
from rasterio.transform import from_origin
sys.path.insert(0, 'src')
from r1_boundaries import load, boundaries, area

OUT = 'data/processed/r1'
CACHE = '/workspace/r1_rasters'
FACTOR = 20
X = 'data/processed/crosscheck'

# ---------------- study products from saved checkpoints ----------------
A = pd.read_csv(f'{X}/annual_region_values_screening.csv')
A = A[A.complete]
V = A.pivot_table(index=['dataset', 'year'], columns='rid', values='volume_km3')
SN = None
def pe(et):
    p, e = V.loc['CHIRPS_P'], V.loc[et]
    yrs = p.index.intersection(e.index)
    return p.loc[yrs] - e.loc[yrs]
RUNOFF = {'ERA5-Land': V.loc['ERA5L_RO'], 'TerraClimate': V.loc['TC_RO'], 'FLDAS': V.loc['FLDAS'], 'GLDAS-2.0': V.loc['GLDAS20'],
          'GLDAS-2.1': V.loc['GLDAS21'], 'GLDAS-2.2 CLSM-DA': V.loc['GLDAS22'], 'CHIRPS-MOD16': pe('MOD16_ET'), 'CHIRPS-PML22': pe('PML22_ET')}
NP, KOK, KUN = '17047', '15-0.000-1M', '14-0.000-1M'
def derived(t):
    t = t.copy()
    t['AFG_exclBK'] = t['K_Afghanistan'] - t['BK_ALL']
    t['TOT_exclBK'] = t[[c for c in t.columns if c.startswith('K_') and c != 'K_ALL']].sum(axis=1) - t['BK_ALL']
    t['AFG_Panj_NP'] = t[f'B_{NP}_AFG']
    t['AFG_Kokcha'] = t[f'S_{KOK}']
    t['AFG_Panj_nonKokcha'] = t[f'B_{NP}_AFG'] - t[f'S_{KOK}']
    t['AFG_Kunduz'] = t[f'S_{KUN}']
    t['AFG_rest'] = t['AFG_exclBK'] - t['AFG_Panj_NP'] - t['AFG_Kunduz']
    t['C_active'] = t['AFG_Panj_NP'] + t['AFG_Kunduz']
    t['TJK_Panj_NP'] = t[f'B_{NP}_TJK']
    t['NP_other'] = t[f'S_{NP}'] - t[f'B_{NP}_AFG'] - t[f'B_{NP}_TJK']
    return t
R = {k: derived(v) for k, v in RUNOFF.items()}

areas = json.load(open(f'{X}/region_areas.json'))['areas_km2']
AREA = dict(S_contrib=areas['K_Afghanistan'] - areas['BK_ALL'],
            C_active=areas[f'B_{NP}_AFG'] + areas[f'S_{KUN}'],
            AFG_rest=None, TOT_exclBK=None)
AREA['AFG_rest'] = AREA['S_contrib'] - AREA['C_active']

# ---------------- TC v1.1 fractions for FAO_PA ----------------
g = load(); b = boundaries(g)
afg = g['K_AFG']
comps = {
    'AFG_Panj_NP': afg.intersection(g['NP']),
    'AFG_Kunduz': g['KUN'].intersection(afg),
    'AFG_rest': b['AFG_rest'],
    'BK': g['BK'],
    'TJK_Panj_NP': g['NP'].intersection(g['K_TJK']),
    'NP_all': g['NP'],
    'K_TJK': g['K_TJK'],
    'NONAFG_kerki': g['kerki'].difference(afg),
    'K_ALL': g['kerki'],
}
fao = g['FAO_PA']
ds0 = xr.open_dataset(f'{CACHE}/tc_q_1991_amu.nc')
lat, lon = ds0.lat.values, ds0.lon.values
dlat = lat[0] - lat[1]; dlon = lon[1] - lon[0]
ny, nx = len(lat), len(lon)
from pyproj import Geod
GEOD = Geod(ellps='WGS84')
ca = np.array([abs(GEOD.polygon_area_perimeter([0, dlon, dlon, 0], [la + dlat / 2, la + dlat / 2, la - dlat / 2, la - dlat / 2])[0]) / 1e6 for la in lat])[:, None] * np.ones((1, nx))
tr = from_origin(lon[0] - dlon / 2, lat[0] + dlat / 2, dlon / FACTOR, dlat / FACTOR)
def wts(p):
    hi = features.rasterize([(p, 1)], out_shape=(ny * FACTOR, nx * FACTOR), transform=tr, fill=0, dtype='uint8')
    return hi.reshape(ny, FACTOR, nx, FACTOR).mean(axis=(1, 3))
ann = {y: xr.open_dataset(f'{CACHE}/tc_q_{y}_amu.nc')['q'].sum(dim='time', skipna=False).values for y in range(1991, 2021)}
def vol(w, y):
    a = ann[y]
    return float(np.nansum(np.where(np.isnan(a), 0, a) * w * ca) / 1e6)
frac_rows = []
FR = {}
for c, p in comps.items():
    wc, wi = wts(p), wts(p.intersection(fao))
    for y in range(1991, 2021):
        frac_rows.append(dict(component=c, year=y, tc_v11_component_km3=vol(wc, y), tc_v11_component_in_FAO_PA_km3=vol(wi, y),
                              area_component_km2=float((wc * ca).sum()), area_component_in_FAO_PA_km2=float((wi * ca).sum())))
FRT = pd.DataFrame(frac_rows)
FRT['volume_fraction_in_FAO_PA'] = FRT.tc_v11_component_in_FAO_PA_km3 / FRT.tc_v11_component_km3
FRT.to_csv(f'{OUT}/tc_v11_fao_fraction_by_component.csv', index=False, float_format='%.6f')
# FAO_PA parts outside the Kerki Afghan part (small)
wf = wts(fao); wfo = wts(fao.difference(afg))
outside = {y: vol(wfo, y) for y in range(1991, 2021)}

PERIODS = {'1991-2020': (1991, 2020), '2008-2020': (2008, 2020), '1991-2014': (1991, 2014), '2008-2014': (2008, 2014)}
rows = []
for ds, t in R.items():
    for pn, (y0, y1) in PERIODS.items():
        tt = t.loc[y0:y1]
        if len(tt) == 0:
            continue
        yrs = list(tt.index)
        m = tt.mean()
        # FAO approximation
        fv = 0.0; fa = 0.0
        for c in ['AFG_Panj_NP', 'AFG_Kunduz', 'AFG_rest']:
            s = FRT[(FRT.component == c) & (FRT.year.isin(yrs))]
            f = s.tc_v11_component_in_FAO_PA_km3.sum() / s.tc_v11_component_km3.sum()
            fv += m[c] * f
        fv += np.mean([outside[y] for y in yrs]) * 0  # outside part belongs to FAO_PA but is negligible; reported separately
        rows.append(dict(dataset=ds, period=pn, n_years=len(yrs), first_year=min(yrs), last_year=max(yrs),
                         S_contrib_km3=m['AFG_exclBK'], C_active_km3=m['C_active'], AFG_rest_km3=m['AFG_rest'],
                         FAO_PA_approx_km3=fv, TOT_exclBK_km3=m['TOT_exclBK'],
                         S_contrib_depth_mm=m['AFG_exclBK'] / AREA['S_contrib'] * 1e6,
                         C_active_depth_mm=m['C_active'] / AREA['C_active'] * 1e6,
                         AFG_rest_depth_mm=m['AFG_rest'] / AREA['AFG_rest'] * 1e6))
Z = pd.DataFrame(rows)
fa_area = area(fao)
Z['FAO_PA_approx_depth_mm'] = Z.FAO_PA_approx_km3 / fa_area * 1e6
Z.insert(0, 'label', 'SCREENING raw modelled runoff generation (uncalibrated)')
Z.to_csv(f'{OUT}/raw_volumes_by_boundary_period.csv', index=False, float_format='%.4f')
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
print(Z.drop(columns='label').round(3).to_string(index=False))
S = FRT.groupby('component').agg(area=('area_component_km2', 'first'), area_in_fao=('area_component_in_FAO_PA_km2', 'first'),
                                 v=('tc_v11_component_km3', 'mean'), v_in_fao=('tc_v11_component_in_FAO_PA_km3', 'mean'))
S['area_frac'] = S.area_in_fao / S.area; S['vol_frac'] = S.v_in_fao / S.v
print(S.round(4).to_string())
print('FAO_PA outside Kerki AFG, TC v1.1 mean km3:', round(float(np.mean(list(outside.values()))), 4), 'area', round(area(fao.difference(afg)), 2))
print({k: (round(v, 2) if v else v) for k, v in AREA.items()}, 'FAO_PA area', round(fa_area, 2))
json.dump(dict(outside_fao_tc_v11_mean_km3=float(np.mean(list(outside.values()))), fao_area_km2=fa_area, **{k: v for k, v in AREA.items() if v}),
          open(f'{OUT}/boundary_rerun_meta.json', 'w'), indent=1)
