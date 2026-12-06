import sys; sys.path.insert(0,'src')
from qosh_tepa_common import *
import concurrent.futures as cf
init()
big = ee.Geometry.Rectangle([64.9, 36.7, 67.95, 37.5])
c25 = s2_masked(big, '2025-03-01','2025-06-30').median()
c20 = s2_masked(big, '2020-03-01','2020-06-30').median()
def br(c): return c.select(['B4','B8','B11']).reduce(ee.Reducer.mean())
diff = br(c25).subtract(br(c20)).rename('d')
def job(i):
    x0 = 64.9 + 0.5*i
    reg = ee.Geometry.Rectangle([x0, 36.85, x0+0.5, 37.35])
    thumb(c25.select(['B4','B3','B2']), reg, dict(min=0.03,max=0.4), f'/workspace/qt_tmp/t25_{i}.png', 1000)
    thumb(diff, reg, dict(min=-0.1,max=0.1,palette=['red','white','blue']), f'/workspace/qt_tmp/d_{i}.png', 1000)
    return i
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(job, range(7)): print(r, flush=True)
