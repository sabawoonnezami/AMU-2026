import sys, io, time; sys.path.insert(0,'src')
from qosh_tepa_common import *
import numpy as np, concurrent.futures as cf
init()
big = ee.Geometry.Rectangle([64.9, 36.7, 67.95, 37.5])
c25 = (ee.ImageCollection(S2).filterBounds(big).filterDate('2025-06-01','2025-09-30').filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE',10)).select(['B4','B8','B11']).median().divide(10000))
br = c25.select(['B4','B8','B11']).reduce(ee.Reducer.mean()).rename('br').float()
dx = 0.00027; B=0.25; n=int(B/dx)
def job(ij):
    i,j = ij
    x0 = 64.95 + n*dx*i; y0 = 37.3
    for t in range(4):
        try:
            req = dict(expression=br, fileFormat='NPY', grid=dict(dimensions=dict(width=n,height=2*n),
               affineTransform=dict(scaleX=dx,shearX=0,translateX=x0,shearY=0,scaleY=-dx,translateY=y0), crsCode='EPSG:4326'))
            a = np.load(io.BytesIO(ee.data.computePixels(req)))
            a = a['br'] if a.dtype.names else a
            np.save(f'/workspace/qt_tmp/br25_{i}_{j}.npy', np.asarray(a, dtype=np.float32)); return ij, a.shape
        except Exception as e:
            err = str(e)[:100]; time.sleep(5)
    return ij, 'FAIL '+err
jobs = [(i,j) for i in range(12) for j in range(1)]
with cf.ThreadPoolExecutor(3) as ex:
    for r in ex.map(job, jobs): print(r, flush=True)
