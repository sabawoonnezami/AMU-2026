"""Trace the Qosh Tepa canal centreline from Sentinel-2 (SCREENING).
Method: rough waypoints (read by eye from 2025 Sentinel-2 / 2020-2025 difference thumbnails; stored in
WAYPOINTS) are joined by a least-cost path over a line-feature response (|difference of Gaussians| of a
Jun-Sep 2025 median Sentinel-2 brightness mosaic). Output is an imagery-derived centreline, NOT an
official alignment. Run: python src/qosh_tepa_route.py <dir with br25_{i}_0.npy tiles>
"""
import sys, json, os, numpy as np
from scipy.ndimage import gaussian_filter
from skimage.graph import route_through_array
sys.path.insert(0, os.path.dirname(__file__))
OUTD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data', 'processed', 'qosh_tepa')
DX = 0.00027; B = 0.5; X0 = 64.95; Y0 = 37.3
# (lon, lat) rough waypoints, east (intake) -> west
WAYPOINTS = [(67.787,37.084),(67.744,37.087),(67.673,37.082),(67.556,37.057),(67.40,37.045),(67.306,37.049),
 (67.2125,37.034),(67.134,37.053),(67.017,37.065),(66.90,37.080),(66.775,37.100),(66.673,37.088),(66.61,37.067),
 (66.509,37.037),(66.431,36.998),(66.40,36.975),(66.306,36.932),(66.228,36.920),(66.08,36.905),(65.90,36.924),
 (65.84,36.934),(65.68,36.956),(65.606,36.944),(65.525,36.925),(65.4375,36.922)]
def ll2px(lon, lat): return int(round((lat - Y0) / -DX)), int(round((lon - X0) / DX))
def px2ll(r, c): return X0 + c * DX, Y0 - r * DX
def load(tiledir):
    tiles = [np.load(os.path.join(tiledir, f'br25_{i}_0.npy')).astype('float32') for i in range(12)]
    return np.concatenate(tiles, axis=1)
def response(a):
    a = np.where(np.isfinite(a), a, np.nanmedian(a))
    dog = gaussian_filter(a, 0.8) - gaussian_filter(a, 5)
    return np.abs(dog)
if __name__ == '__main__':
    a = load(sys.argv[1]); print('mosaic', a.shape, 'nan frac', float(np.mean(~np.isfinite(a))))
    r = response(a); p99 = np.percentile(r, 99.5); rn = np.clip(r / p99, 0, 1)
    cost = 1.0 / (0.03 + rn)
    path = []
    for (lo0, la0), (lo1, la1) in zip(WAYPOINTS[:-1], WAYPOINTS[1:]):
        p0 = ll2px(lo0, la0); p1 = ll2px(lo1, la1)
        r0 = max(min(p0[0], p1[0]) - 60, 0); r1 = min(max(p0[0], p1[0]) + 60, a.shape[0])
        c0 = max(min(p0[1], p1[1]) - 60, 0); c1 = min(max(p0[1], p1[1]) + 60, a.shape[1])
        sub = cost[r0:r1, c0:c1]
        seg, _ = route_through_array(sub, (p0[0]-r0, p0[1]-c0), (p1[0]-r0, p1[1]-c0), fully_connected=True, geometric=True)
        path += [(s[0]+r0, s[1]+c0) for s in seg]
    coords = [px2ll(r, c) for r, c in path]
    # simplify: smooth by moving average (window ~ 15 px = 400 m) then thin
    arr = np.array(coords); k = 15
    sm = np.vstack([np.convolve(np.pad(arr[:, d], (k//2, k//2), mode='edge'), np.ones(k)/k, mode='valid') for d in (0, 1)]).T
    sm = sm[::6]
    json.dump(dict(type='FeatureCollection', features=[dict(type='Feature', properties=dict(
        name='Qosh Tepa canal - imagery-derived centreline (SCREENING)', source='Sentinel-2 Jun-Sep 2025 median, least-cost trace',
        note='not an official alignment'), geometry=dict(type='LineString', coordinates=sm.tolist()))]),
        open(os.path.join(OUTD, 'qosh_tepa_route_traced_screening.geojson'), 'w'))
    np.save(os.path.join(sys.argv[1], 'route_px.npy'), np.array(path))
    print('pts', len(sm))
