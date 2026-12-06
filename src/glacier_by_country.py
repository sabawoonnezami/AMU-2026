"""SCREENING: glacier area and Hugonnet-2021 geodetic mass change by country inside the Kerki catchment.

PRIMARY (RGI 6.0 route, the outlines Hugonnet et al. 2021 used; keyed by RGI60 ids):
  - RGI 6.2 attribute table incl. centroids:  https://cluster.klima.uni-bremen.de/~oggm/rgi/rgi62_stats.csv
  - Hugonnet 2021 per-glacier rates (OGGM mirror of Theia doi:10.6096/13):
      https://cluster.klima.uni-bremen.de/~oggm/geodetic_ref_mb/hugonnet_2021_ds_rgi60_pergla_rates_10_20_worldwide.csv
CROSS-CHECK (area only): RGI 7.0 outlines from Earth Engine community asset
  projects/sat-io/open-datasets/RGI/RGI_VECTOR_MERGED_V7 (centroids cenlon/cenlat).
Catchment / country parts: data/processed/catchment_kerki_hybas8.geojson, country_parts_kerki_LSIB2017.geojson
Method: glacier assigned to the catchment and to a country by its centroid; outlines are NOT clipped.
Units: dmdt in Gt/yr == km3 water-equivalent/yr (1 Gt = 1 km3 w.e. at 1000 kg/m3).
Run: PYTHONPATH=<dir with pyarrow,shapely> /workspace/gee-venv/bin/python src/glacier_by_country.py <dir with rgi62_stats.csv and hugonnet csv>
"""
import sys, os, json, pandas as pd, numpy as np
from shapely.geometry import shape, Point
from shapely import prepared

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'processed', 'glacier')
os.makedirs(OUT, exist_ok=True)
WORK = sys.argv[1] if len(sys.argv) > 1 else '.'
DO_RGI7 = os.environ.get('SKIP_RGI7') is None

cat = shape(json.load(open(f'{ROOT}/data/processed/catchment_kerki_hybas8.geojson'))['features'][0]['geometry'])
parts = [(f['properties']['country'], shape(f['geometry'])) for f in json.load(open(f'{ROOT}/data/processed/country_parts_kerki_LSIB2017.geojson'))['features']]
pc = prepared.prep(cat)
minx, miny, maxx, maxy = cat.bounds

def assign(df, lon, lat):
    ok = [pc.contains(Point(x, y)) for x, y in zip(df[lon], df[lat])]
    df = df[ok].copy()
    def c(x, y):
        p = Point(x, y)
        for n, g in parts:
            if g.contains(p): return n
        return None
    df['country'] = [c(x, y) for x, y in zip(df[lon], df[lat])]
    return df

# ---------------- RGI 6 + Hugonnet ----------------
s = pd.read_csv(f'{WORK}/rgi62_stats.csv', usecols=['RGIId', 'GLIMSId', 'CenLon', 'CenLat', 'O1Region', 'O2Region', 'Area', 'Connect', 'TermType', 'Surging'])
s = s[s.O1Region.isin([13, 14]) & s.CenLon.between(minx, maxx) & s.CenLat.between(miny, maxy)]
g6 = assign(s, 'CenLon', 'CenLat')
print('RGI6 glaciers in catchment', len(g6), 'area km2', g6.Area.sum(), 'unassigned', g6.country.isna().sum())
h = pd.read_csv(f'{WORK}/hugonnet_2021_ds_rgi60_pergla_rates_10_20_worldwide.csv')
h = h[h.rgiid.isin(g6.RGIId)]
PER = {'0019': '2000-01-01_2020-01-01', '0009': '2000-01-01_2010-01-01', '1019': '2010-01-01_2020-01-01'}
out = g6.set_index('RGIId')
for tag, per in PER.items():
    x = h[h.period == per].set_index('rgiid')[['dmdt', 'err_dmdt', 'dmdtda', 'err_dmdtda', 'perc_area_meas']]
    out = out.join(x.add_suffix('_' + tag))
out['o2'] = out.O1Region.astype(str).str.zfill(2) + '-' + out.O2Region.astype(str).str.zfill(2)
# regional (O2) area-weighted mean specific balance of MEASURED glaciers, used only to fill NaN glaciers
for tag in PER:
    ok = out[f'dmdtda_{tag}'].notna()
    reg = out[ok].groupby('o2').apply(lambda d: (d[f'dmdt_{tag}'].sum() / d.Area.sum()) * 1000, include_groups=False)  # m w.e./yr
    out[f'filled_{tag}'] = ~ok
    out[f'dM_{tag}'] = np.where(ok, out[f'dmdt_{tag}'], out.o2.map(reg) * out.Area / 1000)
    out[f'err_{tag}'] = np.where(ok, out[f'err_dmdt_{tag}'], np.nan)
out = out.reset_index()
out.to_csv(f'{OUT}/glacier_kerki_rgi6_hugonnet_per_glacier.csv', index=False, float_format='%.6g')

recs = []
for c, d in list(out.groupby('country')) + [('ALL (Kerki catchment)', out)]:
    rec = {'country': c, 'n_glaciers': len(d), 'area_km2_rgi6': d.Area.sum()}
    for tag, lab in [('0019', '2000_2019'), ('0009', '2000_2009'), ('1019', '2010_2019')]:
        rec[f'dM_{lab}_km3we_yr'] = d[f'dM_{tag}'].sum()
        rec[f'dM_{lab}_measured_only_km3we_yr'] = d[f'dmdt_{tag}'].sum(skipna=True)
        rec[f'err_indep_{lab}_km3we_yr'] = float(np.sqrt((d[f'err_{tag}'] ** 2).sum()))
        rec[f'err_fullycorr_{lab}_km3we_yr'] = d[f'err_{tag}'].sum()
        rec[f'area_frac_filled_{lab}'] = d.loc[d[f'filled_{tag}'], 'Area'].sum() / d.Area.sum()
        rec[f'mean_specific_{lab}_mwe_yr'] = d[f'dM_{tag}'].sum() / d.Area.sum() * 1000
    recs.append(rec)
summ = pd.DataFrame(recs)
tot = summ.iloc[-1]
summ['share_of_total_loss_2000_2019'] = summ.dM_2000_2019_km3we_yr / tot.dM_2000_2019_km3we_yr
summ['share_of_glacier_area'] = summ.area_km2_rgi6 / tot.area_km2_rgi6
o2 = out.groupby(['o2', 'country']).agg(n=('RGIId', 'size'), area_km2=('Area', 'sum'), dM_2000_2019_km3we_yr=('dM_0019', 'sum')).reset_index()

# ---------------- RGI 7 area cross-check ----------------
if DO_RGI7:
    import ee
    ee.Initialize(project='amu-2026')
    fc = ee.FeatureCollection('projects/sat-io/open-datasets/RGI/RGI_VECTOR_MERGED_V7')
    P = ['rgi_id', 'area_km2', 'cenlon', 'cenlat', 'o2region']
    rows = []; STEP = 0.2; lat = miny
    while lat < maxy:
        sub = fc.filter(ee.Filter.And(ee.Filter.gte('cenlat', lat), ee.Filter.lt('cenlat', lat + STEP),
                                      ee.Filter.gte('cenlon', minx), ee.Filter.lte('cenlon', maxx)))
        assert sub.size().getInfo() < 5000
        rows += [f['properties'] for f in sub.select(P, retainGeometry=False).getInfo()['features']]
        lat += STEP
    g7 = assign(pd.DataFrame(rows).drop_duplicates('rgi_id'), 'cenlon', 'cenlat')
    a7 = g7.groupby('country').agg(n_glaciers_rgi7=('rgi_id', 'size'), area_km2_rgi7=('area_km2', 'sum')).reset_index()
    a7.loc[len(a7)] = ['ALL (Kerki catchment)', len(g7), g7.area_km2.sum()]
    summ = summ.merge(a7, on='country', how='left')
    g7.to_csv(f'{OUT}/glacier_kerki_rgi7_area_per_glacier.csv', index=False, float_format='%.6g')
summ.to_csv(f'{OUT}/glacier_kerki_country_summary.csv', index=False, float_format='%.5g')
o2.to_csv(f'{OUT}/glacier_kerki_o2region_country.csv', index=False, float_format='%.5g')
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 60)
print(summ.T); print(o2)
