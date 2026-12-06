"""Maps for the Qosh Tepa satellite watch (SCREENING). Sentinel-2 thumbnails (EE getThumbURL) + matplotlib.
Writes PNGs to maps/qosh_tepa/. Usage: python src/qosh_tepa_maps.py [overview|panels|crop]
"""
import sys, os, json, numpy as np, io, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
from qosh_tepa_common import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
init()
KX, KY = 89.35, 111.0
snap = np.array(json.load(open(os.path.join(OUT, 'qosh_tepa_route_snapped_screening.geojson')))['features'][0]['geometry']['coordinates'])
seg = np.hypot(np.diff(snap[:,0])*KX, np.diff(snap[:,1])*KY); cum = np.r_[0, np.cumsum(seg)]
def at_km(k): return np.array([np.interp(k, cum, snap[:,0]), np.interp(k, cum, snap[:,1])])
osm = json.load(open(os.path.join(OUT, 'osm_qosh_tepa_canal_ODbL.geojson')))
def fetch(img, reg, vis, w):
    p = dict(vis); p.update(region=reg, dimensions=w, format='png')
    data = urllib.request.urlopen(img.getThumbURL(p), timeout=300).read()
    return np.array(Image.open(io.BytesIO(data)).convert('RGB'))
def window(km, half_km=6.0):
    c = at_km(km); dx = half_km / KX; dy = half_km / KY * 0.65
    return [c[0]-dx, c[1]-dy, c[0]+dx, c[1]+dy]
RGB = dict(bands=['B4','B3','B2'], min=0.04, max=0.32)
def panels(sites):
    fig, axes = plt.subplots(len(sites), 3, figsize=(15, 3.2*len(sites)))
    for r, (title, km) in enumerate(sites):
        b = window(km); reg = ee.Geometry.Rectangle(b)
        for c, (lab, s, e) in enumerate([('Jul-Sep 2021 (pre-canal-works baseline)', '2021-07-01', '2021-09-30'),
                                         ('Jul-Sep 2023', '2023-07-01', '2023-09-30'), ('Jul-Sep 2025', '2025-07-01', '2025-09-30')]):
            im = fetch(s2_simple(reg, s, e), reg, RGB, 700)
            ax = axes[r, c]; ax.imshow(im, extent=[b[0], b[2], b[1], b[3]], aspect=KX/KY)
            ax.set_xticks([]); ax.set_yticks([])
            ax.set_title(f'{title}\n{lab}' if c == 0 else lab, fontsize=8)
            ax.plot(snap[:,0], snap[:,1], 'y-', lw=0.4, alpha=0.5); ax.set_xlim(b[0], b[2]); ax.set_ylim(b[1], b[3])
    fig.suptitle('Qosh Tepa canal - Sentinel-2 true colour, same sites in 3 years (SCREENING; yellow = traced centreline)', fontsize=10)
    fig.tight_layout(); fig.savefig(os.path.join(MAPS, 'qt_before_after_panels.png'), dpi=90); plt.close(fig)
def overview():
    b = [65.35, 36.82, 67.92, 37.18]; reg = ee.Geometry.Rectangle(b)
    im = fetch(s2_simple(reg, '2025-06-01', '2025-09-30'), reg, RGB, 2600)
    fig, ax = plt.subplots(figsize=(16, 16*(b[3]-b[1])*KY/((b[2]-b[0])*KX)+0.6))
    ax.imshow(im, extent=[b[0], b[2], b[1], b[3]], aspect=KX/KY)
    ax.plot(snap[:,0], snap[:,1], 'r-', lw=0.8, label='imagery-traced centreline (this study)')
    for f in osm['features']:
        g = np.array(f['geometry']['coordinates']); ax.plot(g[:,0], g[:,1], 'c--', lw=0.6, label='OSM "Qosh Tepa Canal" (ODbL, (c) OpenStreetMap contributors)' if f is osm['features'][0] else None)
    for k in range(0, 230, 25):
        c = at_km(k); ax.plot(*c, 'wo', ms=3); ax.text(c[0], c[1]+0.012, f'km {k}', color='w', fontsize=7, ha='center')
    ax.legend(loc='lower left', fontsize=8); ax.set_xlim(b[0], b[2]); ax.set_ylim(b[1], b[3])
    ax.set_title('Qosh Tepa canal route - Sentinel-2 Jun-Sep 2025 median (SCREENING). Intake at right (east), km measured westwards along traced line', fontsize=9)
    ax.set_xlabel('longitude'); ax.set_ylabel('latitude'); fig.tight_layout(); fig.savefig(os.path.join(MAPS, 'qt_route_overview_2025.png'), dpi=80); plt.close(fig)
def crop_map():
    """Baseline summer-green (2019-21 union, NDVI>0.35) in green, NEW summer-green 2025 in magenta, over a grey Jul-Sep 2025 background."""
    def summer(y):
        def f(im):
            scl = im.select('SCL'); ok = scl.neq(1).And(scl.neq(3)).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10))
            return im.normalizedDifference(['B8','B4']).rename('N').updateMask(ok)
        return ee.ImageCollection(S2).filterBounds(ee.Geometry.Rectangle([65.0,36.5,67.95,37.5])).filterDate(f'{y}-07-01', f'{y}-09-15').map(f).max()
    base = summer(2019).gt(0.35).Or(summer(2020).gt(0.35)).Or(summer(2021).gt(0.35)).unmask(0)
    new = summer(2025).gt(0.35).unmask(0).And(base.Not())
    halves = [(65.3, 66.6), (66.6, 67.9)]
    fig, axes = plt.subplots(2, 1, figsize=(15, 12))
    for ax, (x0, x1) in zip(axes, halves):
        b = [x0, 36.68, x1, 37.14]; reg = ee.Geometry.Rectangle(b)
        bg = s2_simple(reg, '2025-07-01', '2025-09-30').select(['B11','B8','B4']).visualize(min=0.05, max=0.45, gamma=1.0)
        gray = s2_simple(reg, '2025-07-01', '2025-09-30').select(['B4']).visualize(min=0.05, max=0.45, palette=['111111','eeeeee'])
        ov = ee.ImageCollection([gray, base.selfMask().visualize(palette=['1a9641'], opacity=0.8), new.selfMask().visualize(palette=['e6007e'], opacity=0.9)]).mosaic()
        im = fetch(ov, reg, dict(), 1800)
        ax.imshow(im, extent=[b[0], b[2], b[1], b[3]], aspect=KX/KY)
        ax.plot(snap[:,0], snap[:,1], 'y-', lw=1.0)
        ax.set_xlim(b[0], b[2]); ax.set_ylim(b[1], b[3]); ax.set_ylabel('latitude')
    axes[0].set_title('Command-area proxy (0.3-25 km south of canal): green = summer-green (NDVI>0.35) in any of 2019-21; magenta = summer-green in 2025 but not 2019-21; yellow = canal centreline (SCREENING)', fontsize=8)
    axes[1].set_xlabel('longitude')
    fig.tight_layout(); fig.savefig(os.path.join(MAPS, 'qt_new_summer_green_2025.png'), dpi=80); plt.close(fig)
if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'overview'
    if what == 'overview': overview()
    if what == 'crop': crop_map()
    if what == 'panels': panels([('Intake area, km 3', 3), ('Spill site reported at km 75.6', 75.6), ('km 150', 150), ('Western end of traced canal, km 220', 220)])
