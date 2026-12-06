import sys; sys.path.insert(0,'src')
from qosh_tepa_common import *
init()
reg = ee.Geometry.Rectangle([64.9, 36.7, 67.9, 37.7])
for y in (2020, 2025):
    c = s2_masked(reg, f'{y}-03-01', f'{y}-06-30').median()
    thumb(c.select(['B4','B3','B2']), reg, dict(min=0.03, max=0.35), f'/workspace/qt_tmp/ov_{y}.png', 1600)
print('ok')
