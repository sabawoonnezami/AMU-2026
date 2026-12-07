"""Command-area greenness change vs pre-2022 baseline, Qosh Tepa (SCREENING).
Command-area PROXY: strip south of the imagery-derived canal centreline (no official command-area polygon was obtained).
Metrics (Sentinel-2 SR Harmonized, SCL-masked, 10 m, areas at 20 m sampling):
  summer-green  = per-pixel max NDVI 1 Jul-15 Sep   (irrigated crops/orchards stay green; steppe/rainfed senesces)
  spring-green  = per-pixel max NDVI 15 Mar-31 May  (winter wheat, but also rainfed/steppe greening after wet winters)
Baseline = union of summer-green pixels in 2019-2021 (S2 coverage is sparse in 2017-2018, used only for the series).
NEW(year) = green in `year` and not in the baseline union. Thresholds 0.30/0.35/0.45 are a sensitivity.
Control = north of the canal (3-12 km), where no irrigation is planned: shows how much 'greening' occurs without canal command.
Run: python src/qosh_tepa_cropland.py
"""
import sys, os, json, csv, time, numpy as np, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(__file__))
from qosh_tepa_common import *
init()
KX, KY = 89.35, 111.0
route = np.array(json.load(open(os.path.join(OUT, 'qosh_tepa_route_snapped_screening.geojson')))['features'][0]['geometry']['coordinates'])
xy = np.c_[route[:, 0]*KX, route[:, 1]*KY]
tan = np.gradient(xy, axis=0); k = 9
tan = np.c_[np.convolve(np.pad(tan[:,0],k//2,mode='edge'),np.ones(k)/k,mode='valid'), np.convolve(np.pad(tan[:,1],k//2,mode='edge'),np.ones(k)/k,mode='valid')]
tan /= np.hypot(*tan.T)[:, None]; nor = np.c_[-tan[:,1], tan[:,0]]   # left of travel (westwards) = south
def band(a, b):
    """polygon between lateral offsets a..b km (positive = south) along whole route (subsampled every ~1 km)."""
    idx = np.arange(0, len(xy), 2)
    L = xy[idx] + nor[idx]*a; R = xy[idx] + nor[idx]*b
    ring = np.vstack([L, R[::-1], L[:1]])
    return ee.Geometry.Polygon([[[p[0]/KX, p[1]/KY] for p in ring]], proj=None, geodesic=False)
BANDS = {'S0-2':(0.3,2), 'S2-5':(2,5), 'S5-10':(5,10), 'S10-20':(10,20), 'S20-25':(20,25), 'N3-12_control':(-12,-3)}
YEARS = list(range(2017, 2027))
region = ee.Geometry.Rectangle([65.0, 36.5, 67.95, 37.5])
def maxndvi(y, d0, d1):
    s = ee.Date(f'{y}-{d0}'); e = ee.Date(f'{y}-{d1}')
    def f(im):
        scl = im.select('SCL'); ok = scl.neq(1).And(scl.neq(3)).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10))
        return im.normalizedDifference(['B8','B4']).rename('N').updateMask(ok)
    return ee.ImageCollection(S2).filterBounds(region).filterDate(s, e).map(f).max()
summer = {y: maxndvi(y, '07-01', '09-15') for y in YEARS}
spring = {y: maxndvi(y, '03-15', '05-31') for y in YEARS}
TH = [0.30, 0.35, 0.45]
def base_union(th):
    m = summer[2019].gt(th)
    for y in (2020, 2021): m = m.Or(summer[y].gt(th))
    return m.unmask(0)
area = ee.Image.pixelArea().divide(1e6)
wc20 = ee.Image('ESA/WorldCover/v100/2020').select('Map').eq(40)
wc21 = ee.Image('ESA/WorldCover/v200/2021').select('Map').eq(40)
canal_excl = None
def one(args):
    name, (a, b), y = args
    geom = band(a, b)
    out = {}
    imgs = {}
    for th in TH:
        bu = base_union(th)
        g = summer[y].gt(th).unmask(0)
        imgs[f'summer_green_{str(th).replace(".","p")}'] = g
        imgs[f'summer_new_{str(th).replace(".","p")}'] = g.And(bu.Not())
        imgs[f'baseline2019_21_{str(th).replace(".","p")}'] = bu
    imgs['spring_green_0p4'] = spring[y].gt(0.4).unmask(0)
    imgs['spring_new_0p4'] = spring[y].gt(0.4).unmask(0).And(base_union(0.35).Not())
    imgs['worldcover2020_crop'] = wc20; imgs['worldcover2021_crop'] = wc21
    stack = ee.Image.cat([v.rename(k) for k, v in imgs.items()]).multiply(area)
    for t in range(5):
        try:
            r = stack.reduceRegion(ee.Reducer.sum(), geom, 20, maxPixels=1e10, tileScale=8).getInfo()
            tot = area.reduceRegion(ee.Reducer.sum(), geom, 20, maxPixels=1e10, tileScale=8).getInfo()['area']
            return name, y, tot, r
        except Exception as e:
            err = str(e)[:100]; time.sleep(5*(t+1))
    print('FAIL', name, y, err, flush=True); return name, y, None, None
if __name__ == '__main__':
    jobs = [(n, ab, y) for n, ab in BANDS.items() for y in YEARS]
    outp = os.path.join(OUT, 'command_area_greenness_screening.csv')
    rows = []
    with cf.ThreadPoolExecutor(5) as ex:
        for name, y, tot, r in ex.map(one, jobs):
            if r is None: continue
            rows.append(dict(band=name, year=y, band_area_km2=tot, **r)); print('done', name, y, flush=True)
    import pandas as pd
    pd.DataFrame(rows).sort_values(['band','year']).to_csv(outp, index=False)
    print('saved', outp)
