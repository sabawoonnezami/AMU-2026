"""Water area north of the canal near the reported km 75.6 spill (Nov 2023) - Sentinel-2 monthly (SCREENING).
Reports (Uzbekcosmos, gov.uz 2023-12-14) a ~30 m breach on the right bank (north bank) at km 75.6 and flooded area
19.5 km2 (5 Nov), 23.8 (25 Nov), 30.3 km2 (13 Dec 2023). This script only measures surface water visible in Sentinel-2,
north of the canal body, in a 40 km stretch of the traced route (km 55-95, 0.3-8 km north of the centreline).
Water = MNDWI>0.1 & B11<0.10 in >=50% of valid scenes in the month (monthly frequency), 10 m, area at 10 m.
Km are measured along OUR traced line from the intake, which may differ from the official chainage.
"""
import sys, os, json, time, numpy as np, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(__file__))
from qosh_tepa_common import *
init()
KX, KY = 89.35, 111.0
route = np.array(json.load(open(os.path.join(OUT, 'qosh_tepa_route_snapped_screening.geojson')))['features'][0]['geometry']['coordinates'])
xy = np.c_[route[:,0]*KX, route[:,1]*KY]; seg = np.hypot(*np.diff(xy, axis=0).T); cum = np.r_[0, np.cumsum(seg)]
tan = np.gradient(xy, axis=0); k = 9
tan = np.c_[np.convolve(np.pad(tan[:,0],k//2,mode='edge'),np.ones(k)/k,mode='valid'), np.convolve(np.pad(tan[:,1],k//2,mode='edge'),np.ones(k)/k,mode='valid')]
tan /= np.hypot(*tan.T)[:,None]; nor = np.c_[-tan[:,1], tan[:,0]]  # south positive
def poly(k0, k1, a, b):
    idx = np.where((cum >= k0) & (cum <= k1))[0][::2]
    L = xy[idx] + nor[idx]*a; R = xy[idx] + nor[idx]*b
    ring = np.vstack([L, R[::-1], L[:1]])
    return ee.Geometry.Polygon([[[p[0]/KX, p[1]/KY] for p in ring]], proj=None, geodesic=False)
north = poly(55, 95, -8, -0.3)      # north of canal
south = poly(55, 95, 0.3, 8)        # south control
region = ee.Geometry.Rectangle([66.8, 36.9, 67.4, 37.3])
def month_job(ym):
    y, m = ym
    s = ee.Date.fromYMD(y, m, 1); e = s.advance(1, 'month')
    def f(im):
        scl = im.select('SCL'); ok = scl.neq(1).And(scl.neq(3)).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10))
        r = im.select(['B3','B11']).divide(10000)
        w = r.normalizedDifference(['B3','B11']).gt(0.1).And(r.select('B11').lt(0.10)).rename('w').updateMask(ok)
        return w
    c = ee.ImageCollection(S2).filterBounds(region).filterDate(s, e).map(f)
    freq = c.mean().gte(0.5).unmask(0); n = c.count()
    img = freq.multiply(ee.Image.pixelArea().divide(1e6)).rename('water_km2').addBands(n.rename('nobs'))
    for t in range(5):
        try:
            a = img.select('water_km2').reduceRegion(ee.Reducer.sum(), north, 10, maxPixels=1e10, tileScale=4).getInfo()['water_km2']
            b = img.select('water_km2').reduceRegion(ee.Reducer.sum(), south, 10, maxPixels=1e10, tileScale=4).getInfo()['water_km2']
            nn = n.reduceRegion(ee.Reducer.mean(), north, 30, maxPixels=1e10, tileScale=4).getInfo()['w']
            return y, m, a, b, nn
        except Exception as ex:
            err = str(ex)[:80]; time.sleep(5*(t+1))
    return y, m, None, None, err
if __name__ == '__main__':
    import pandas as pd
    months = [(y, m) for y in range(2021, 2027) for m in range(1, 13) if (y, m) <= (2026, 11)]
    rows = []
    with cf.ThreadPoolExecutor(5) as ex:
        for r in ex.map(month_job, months): rows.append(r); print(r, flush=True)
    pd.DataFrame(rows, columns=['year','month','water_km2_north_of_canal','water_km2_south_control','mean_scenes_per_pixel']).to_csv(os.path.join(OUT, 'spill_site_monthly_water_screening.csv'), index=False)
