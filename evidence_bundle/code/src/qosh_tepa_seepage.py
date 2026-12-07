"""Seepage / lining-relevant imagery evidence along the Qosh Tepa canal (SCREENING).
A. Per-scene open-water area north/south of the canal body (km 55-95, 0.3-8 km offset) for Sentinel-2 scenes 2023-09..2024-02
   (dated scene IDs) - brackets the reported Nov 2023 spill (Uzbekcosmos: breach 4 Nov 2023 at km 75.6; flooded 19.5 km2 on 5 Nov).
B. Off-canal ponded water and vegetation by 10 km segment, Jul-Sep 2021 vs 2025: water-like fraction (MNDWI>0.1 & B11<0.10 in
   >=50% scenes) and mean/summer max NDVI in two lateral strips (0.15-0.6 km) and (0.6-3 km) each side; excludes the canal body.
   Wet halos/ponds next to the canal are a proxy for seepage/leakage OR drainage/outflow - imagery cannot separate them.
C. Dated scene lists for the panel composites.
Lining: not determinable at 10 m (concrete vs compacted earth); noted in the report.
"""
import sys, os, json, time, numpy as np, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(__file__))
from qosh_tepa_common import *
import pandas as pd
init()
KX, KY = 89.35, 111.0
route = np.array(json.load(open(os.path.join(OUT, 'qosh_tepa_route_snapped_screening.geojson')))['features'][0]['geometry']['coordinates'])
xy = np.c_[route[:,0]*KX, route[:,1]*KY]; seg = np.hypot(*np.diff(xy, axis=0).T); cum = np.r_[0, np.cumsum(seg)]
tan = np.gradient(xy, axis=0); k = 9
tan = np.c_[np.convolve(np.pad(tan[:,0],k//2,mode='edge'),np.ones(k)/k,mode='valid'), np.convolve(np.pad(tan[:,1],k//2,mode='edge'),np.ones(k)/k,mode='valid')]
tan /= np.hypot(*tan.T)[:,None]; nor = np.c_[-tan[:,1], tan[:,0]]
def poly(k0, k1, a, b):
    idx = np.where((cum >= k0) & (cum <= k1))[0][::2]
    L = xy[idx] + nor[idx]*a; R = xy[idx] + nor[idx]*b; ring = np.vstack([L, R[::-1], L[:1]])
    return ee.Geometry.Polygon([[[p[0]/KX, p[1]/KY] for p in ring]], proj=None, geodesic=False)
region = ee.Geometry.Rectangle([65.3, 36.8, 67.9, 37.2])
def water_img(im):
    scl = im.select('SCL'); ok = scl.neq(1).And(scl.neq(3)).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10))
    r = im.select(['B3','B11']).divide(10000)
    return r.normalizedDifference(['B3','B11']).gt(0.1).And(r.select('B11').lt(0.10)).rename('w').updateMask(ok)
def retry(fn):
    for t in range(5):
        try: return fn()
        except Exception as e: err = str(e)[:100]; time.sleep(5*(t+1))
    raise RuntimeError(err)
def part_A():
    north = poly(55, 95, -8, -0.3); south = poly(55, 95, 0.3, 8)
    box = ee.Geometry.Rectangle([66.85, 37.0, 67.25, 37.25])
    col = ee.ImageCollection(S2).filterBounds(box).filterDate('2023-09-01', '2024-02-29').sort('system:time_start')
    lst = retry(lambda: col.aggregate_array('system:index').getInfo())
    rows = []
    def one(sid):
        im = ee.Image(f'{S2}/{sid}')
        cov = ee.Image.constant(1).updateMask(im.select('SCL').neq(0)).rename('c')
        def f():
            w = water_img(im).unmask(0).multiply(ee.Image.pixelArea().divide(1e6)).rename('w')
            valid = im.select('SCL').remap([0,1,3,8,9,10],[0,0,0,0,0,0], 1).rename('v').multiply(ee.Image.pixelArea().divide(1e6))
            st = ee.Image.cat([w, valid])
            a = st.reduceRegion(ee.Reducer.sum(), north, 10, maxPixels=1e10, tileScale=4).getInfo()
            b = st.reduceRegion(ee.Reducer.sum(), south, 10, maxPixels=1e10, tileScale=4).getInfo()
            d = im.date().format('YYYY-MM-dd').getInfo()
            return dict(scene_id=sid, date=d, water_km2_north=a['w'], valid_km2_north=a['v'], water_km2_south=b['w'], valid_km2_south=b['v'])
        return retry(f)
    with cf.ThreadPoolExecutor(5) as ex: rows = list(ex.map(one, lst))
    df = pd.DataFrame(rows); df['north_valid_frac'] = df.valid_km2_north / (df.valid_km2_north.max()); df.to_csv(os.path.join(OUT, 'spill_site_scene_water_screening.csv'), index=False)
    print('A', len(df))
def part_B():
    segs = []
    for s in range(23):
        for side, (a, b) in (('N', (-0.6, -0.15)), ('S', (0.15, 0.6)), ('Nfar', (-3, -0.6)), ('Sfar', (0.6, 3))):
            segs.append(ee.Feature(poly(s*10, (s+1)*10, a, b), dict(seg=s, side=side)))
    fc = ee.FeatureCollection(segs)
    def comp(y):
        col = ee.ImageCollection(S2).filterBounds(region).filterDate(f'{y}-07-01', f'{y}-09-15')
        def f(im):
            scl = im.select('SCL'); ok = scl.neq(1).And(scl.neq(3)).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10))
            nd = im.normalizedDifference(['B8','B4']).rename('N').updateMask(ok)
            return nd.addBands(water_img(im))
        c = col.map(f)
        wf = c.select('w').mean().gte(0.5).unmask(0).rename(f'water_{y}')
        nmax = c.select('N').max().rename(f'ndvimax_{y}'); ng = nmax.gt(0.3).unmask(0).rename(f'green_{y}')
        return wf.addBands([nmax, ng])
    img = comp(2021).addBands(comp(2023)).addBands(comp(2025))
    res = retry(lambda: img.reduceRegions(fc, ee.Reducer.mean(), 10, tileScale=4).getInfo())
    rows = [f['properties'] for f in res['features']]
    pd.DataFrame(rows).sort_values(['seg', 'side']).to_csv(os.path.join(OUT, 'canal_flank_water_vegetation_screening.csv'), index=False); print('B', len(rows))
def part_C():
    rows = []
    for name, km, (b) in (('intake km3', 3, None), ('spill km75.6', 75.6, None), ('km150', 150, None), ('km220', 220, None)):
        c = np.array([np.interp(km, cum, route[:,0]*KX), np.interp(km, cum, route[:,1]*KY)]); lon, lat = c[0]/KX, c[1]/KY
        reg = ee.Geometry.Rectangle([lon-6/KX, lat-3.9/KY, lon+6/KX, lat+3.9/KY])
        for lab, s, e in (('2021', '2021-07-01', '2021-09-30'), ('2023', '2023-07-01', '2023-09-30'), ('2025', '2025-07-01', '2025-09-30')):
            col = ee.ImageCollection(S2).filterBounds(reg).filterDate(s, e).sort('system:time_start')
            ids = retry(lambda: col.aggregate_array('system:index').getInfo())
            rows.append(dict(site=name, centre_lon=round(lon, 4), centre_lat=round(lat, 4), composite=f'Jul-Sep {lab}', n_scenes=len(ids), scene_ids=';'.join(ids)))
    pd.DataFrame(rows).to_csv(os.path.join(OUT, 'panel_scene_ids_screening.csv'), index=False); print('C', len(rows))
if __name__ == '__main__':
    for p in sys.argv[1:] or ['A', 'B', 'C']: {'A': part_A, 'B': part_B, 'C': part_C}[p]()
