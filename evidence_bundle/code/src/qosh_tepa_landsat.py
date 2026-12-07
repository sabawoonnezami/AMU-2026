"""Landsat 8/9 (30 m) cross-check of summer-green area in the command-area proxy vs north control, 2013-2026 (SCREENING).
Summer-green = per-pixel max NDVI 1 Jul-15 Sep > 0.35 (QA_PIXEL cloud/shadow/snow masked). Same strips as qosh_tepa_cropland.py
(proxy 0.3-25 km south of the traced canal; control 3-12 km north). Gives the pre-2017 context Sentinel-2 cannot.
"""
import sys, os, json, time, numpy as np, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(__file__))
import importlib.util
from qosh_tepa_common import *
init()
KX, KY = 89.35, 111.0
route = np.array(json.load(open(os.path.join(OUT, 'qosh_tepa_route_snapped_screening.geojson')))['features'][0]['geometry']['coordinates'])
xy = np.c_[route[:,0]*KX, route[:,1]*KY]; tan = np.gradient(xy, axis=0); k = 9
tan = np.c_[np.convolve(np.pad(tan[:,0],k//2,mode='edge'),np.ones(k)/k,mode='valid'), np.convolve(np.pad(tan[:,1],k//2,mode='edge'),np.ones(k)/k,mode='valid')]
tan /= np.hypot(*tan.T)[:,None]; nor = np.c_[-tan[:,1], tan[:,0]]
def band(a, b):
    idx = np.arange(0, len(xy), 2); L = xy[idx] + nor[idx]*a; R = xy[idx] + nor[idx]*b
    ring = np.vstack([L, R[::-1], L[:1]]); return ee.Geometry.Polygon([[[p[0]/KX, p[1]/KY] for p in ring]], proj=None, geodesic=False)
GEOMS = {'proxy_S0.3-25': band(0.3, 25), 'control_N3-12': band(-12, -3)}
region = ee.Geometry.Rectangle([65.0, 36.5, 67.95, 37.5])
def ndvi_max(y):
    col = ee.ImageCollection('LANDSAT/LC08/C02/T1_L2').merge(ee.ImageCollection('LANDSAT/LC09/C02/T1_L2')).filterBounds(region).filterDate(f'{y}-07-01', f'{y}-09-15')
    def f(im):
        qa = im.select('QA_PIXEL'); ok = qa.bitwiseAnd(0b00011010).eq(0)   # dilated cloud(1), cirrus(2), cloud(3), shadow(4)... bits 1,3,4
        ok = ok.And(qa.bitwiseAnd(1 << 5).eq(0))                             # snow
        nir = im.select('SR_B5').multiply(0.0000275).add(-0.2); red = im.select('SR_B4').multiply(0.0000275).add(-0.2)
        return nir.subtract(red).divide(nir.add(red)).rename('N').updateMask(ok)
    return col.map(f).max(), col.size()
def job(args):
    name, y = args
    for t in range(4):
        try:
            im, n = ndvi_max(y)
            g = im.gt(0.35).unmask(0).multiply(ee.Image.pixelArea().divide(1e6))
            r = g.reduceRegion(ee.Reducer.sum(), GEOMS[name], 30, maxPixels=1e10, tileScale=8).getInfo()['N']
            a = ee.Image.pixelArea().divide(1e6).reduceRegion(ee.Reducer.sum(), GEOMS[name], 30, maxPixels=1e10, tileScale=8).getInfo()['area']
            return name, y, a, r, n.getInfo()
        except Exception as e:
            err = str(e)[:80]; time.sleep(5*(t+1))
    return name, y, None, None, err
if __name__ == '__main__':
    import pandas as pd
    jobs = [(n, y) for n in GEOMS for y in range(2013, 2027)]
    rows = []
    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(job, jobs): rows.append(r); print(r, flush=True)
    pd.DataFrame(rows, columns=['region','year','area_km2','summer_green_km2_ndvi0p35','n_landsat_scenes']).to_csv(os.path.join(OUT, 'landsat_summer_green_screening.csv'), index=False)
