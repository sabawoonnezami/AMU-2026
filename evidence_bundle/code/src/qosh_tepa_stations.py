"""Build 500 m stations along the traced Qosh Tepa centreline and the rectangles used for the yearly
excavation / water-presence indices (SCREENING).
1. Snap: for each station, search +-300 m perpendicular on the Jun-Sep 2025 brightness line-response (30 m) for the
   strongest linear feature, then median-filter offsets along the route (window 5 km).
2. Rectangles (flat-earth local metres): CENTRE 150 m wide x 500 m long; FLANKS 250-450 m either side; PLACEBO lines
   offset +-3 km (same geometry, same snapping offset) give the null distribution.
Output: data/processed/qosh_tepa/stations_rects_screening.geojson + stations_screening.csv
"""
import sys, os, json, numpy as np
from scipy.ndimage import median_filter, map_coordinates
sys.path.insert(0, os.path.dirname(__file__))
from qosh_tepa_route import load, response, X0, Y0, DX
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTD = os.path.join(ROOT, 'data', 'processed', 'qosh_tepa')
KX, KY = 89.35, 111.0   # km per degree at ~37 N
STEP = 0.5               # km
NARROW = os.environ.get('NARROW') == '1'
ROLES = ((('centre', (-0.03, 0.03)), ('flankL', (0.10, 0.22)), ('flankR', (-0.22, -0.10))) if NARROW else (('centre', (-0.075, 0.075)), ('flankL', (0.25, 0.45)), ('flankR', (-0.45, -0.25))))
SUF = '_narrow' if NARROW else ''
def densify(c):
    xy = np.c_[c[:, 0] * KX, c[:, 1] * KY]
    seg = np.hypot(*np.diff(xy, axis=0).T); s = np.r_[0, np.cumsum(seg)]
    t = np.arange(0, s[-1], STEP)
    return np.c_[np.interp(t, s, xy[:, 0]), np.interp(t, s, xy[:, 1])], t, s[-1]
def main(tiledir):
    T = np.array(json.load(open(os.path.join(OUTD, 'qosh_tepa_route_traced_screening.geojson')))['features'][0]['geometry']['coordinates'])
    P, t, L = densify(T)
    # tangent & normal (km)
    tan = np.gradient(P, axis=0); tan /= np.hypot(*tan.T)[:, None]
    # smooth tangent over ~3 km
    k = 7; tan = np.c_[np.convolve(np.pad(tan[:, 0], k//2, mode='edge'), np.ones(k)/k, mode='valid'), np.convolve(np.pad(tan[:, 1], k//2, mode='edge'), np.ones(k)/k, mode='valid')]
    tan /= np.hypot(*tan.T)[:, None]
    nor = np.c_[-tan[:, 1], tan[:, 0]]   # left of direction of travel (east->west => left is south)
    r = response(load(tiledir)); rn = r / np.percentile(r, 99.5)
    offs = np.arange(-0.3, 0.3001, 0.03)
    best = []
    for p, n in zip(P, nor):
        vals = []
        for o in offs:
            q = p + n * o
            col = (q[0] / KX - X0) / DX; row = (Y0 - q[1] / KY) / DX
            vals.append(map_coordinates(rn, [[row], [col]], order=1, mode='nearest')[0])
        best.append(offs[int(np.argmax(vals))])
    best = np.array(best)
    sm = median_filter(best, size=11, mode='nearest')     # 5.5 km window
    P2 = P + nor * sm[:, None]
    feats = []; rows = []
    def rect(c, tg, nr, s0, s1, along=STEP/2):
        # rectangle from lateral s0 to s1 (km, along normal) and +-along (km) along track
        pts = [c + tg*(-along) + nr*s0, c + tg*along + nr*s0, c + tg*along + nr*s1, c + tg*(-along) + nr*s1, c + tg*(-along) + nr*s0]
        return [[float(q[0] / KX), float(q[1] / KY)] for q in pts]
    for i, (c, tg, nr) in enumerate(zip(P2, tan, nor)):
        c0 = c
        for line, shift in (('route', 0.0), ('placebo_N', 3.0), ('placebo_S', -3.0)):
            cc = c0 + nr * shift
            for role, (a, b) in ROLES:
                feats.append(dict(type='Feature', properties=dict(st=i, line=line, role=role),
                                  geometry=dict(type='Polygon', coordinates=[rect(cc, tg, nr, a, b)])))
        rows.append((i, round(i*STEP, 1), c[0] / KX, c[1] / KY, float(sm[i])))
    json.dump(dict(type='FeatureCollection', features=feats), open(os.path.join(OUTD, f'stations_rects{SUF}_screening.geojson'), 'w'))
    import csv
    with open(os.path.join(OUTD, f'stations{SUF}_screening.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['station', 'km_from_intake', 'lon', 'lat', 'snap_offset_km']); w.writerows(rows)
    # also write snapped centreline
    json.dump(dict(type='FeatureCollection', features=[dict(type='Feature', properties=dict(name='Qosh Tepa canal snapped centreline (SCREENING)', length_km=float(L)),
        geometry=dict(type='LineString', coordinates=[[float(c[0]/KX), float(c[1]/KY)] for c in P2]))]), open(os.path.join(OUTD, 'qosh_tepa_route_snapped_screening.geojson'), 'w'))
    print('stations', len(P2), 'route km', L, 'snap offsets (km) median abs', np.median(np.abs(sm)))
if __name__ == '__main__':
    main(sys.argv[1])
