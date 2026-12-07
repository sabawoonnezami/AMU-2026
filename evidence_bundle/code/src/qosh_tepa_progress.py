"""Quarterly Sentinel-2 indices on station rectangles along the Qosh Tepa canal (SCREENING).
For every quarter 2017Q1..2026Q4(partial): median B11 (SWIR) and water-frequency (share of valid scenes with
MNDWI>0.1 & B11<0.10) averaged over each station rectangle (centre / flanks, route / placebo lines).
Run: python src/qosh_tepa_progress.py   (writes data/processed/qosh_tepa/station_quarter_indices_screening.csv)
"""
import sys, os, json, time, csv, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(__file__))
from qosh_tepa_common import *
init()
NARROW = os.environ.get('NARROW') == '1'
SUF = '_narrow' if NARROW else ''
feats = json.load(open(os.path.join(OUT, f'stations_rects{SUF}_screening.geojson')))['features']
CH = 900
chunks = [feats[i:i+CH] for i in range(0, len(feats), CH)]
fcs = [ee.FeatureCollection([ee.Feature(ee.Geometry.Polygon(f['geometry']['coordinates']), f['properties']) for f in ch]) for ch in chunks]
region = ee.Geometry.Rectangle([65.3, 36.8, 67.9, 37.2])
QS = [(1,3),(4,6),(7,9),(10,12)]
def quarter_img(y, q):
    m0, m1 = QS[q-1]
    start = ee.Date.fromYMD(y, m0, 1); end = start.advance(3, 'month')
    col = ee.ImageCollection(S2).filterBounds(region).filterDate(start, end)
    def prep(im):
        scl = im.select('SCL'); ok = scl.neq(1).And(scl.neq(3)).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10))
        r = im.select(['B3','B8','B11']).divide(10000).updateMask(ok)
        mndwi = r.normalizedDifference(['B3','B11'])
        w = mndwi.gt(0.1).And(r.select('B11').lt(0.10)).rename('w').updateMask(ok)
        return r.select('B11').addBands(w)
    c = col.map(prep)
    b11 = c.select('B11').median().rename(f'b11_q{q}')
    wf = c.select('w').mean().rename(f'wf_q{q}')
    n = c.select('B11').count().rename(f'n_q{q}')
    return b11.addBands([wf, n])
def year_job(args):
    y, ci = args
    img = quarter_img(y, 1).addBands(quarter_img(y, 2)).addBands(quarter_img(y, 3)).addBands(quarter_img(y, 4))
    for t in range(5):
        try:
            res = img.reduceRegions(collection=fcs[ci], reducer=ee.Reducer.mean(), scale=10, tileScale=4).getInfo()
            rows = []
            for f in res['features']:
                p = f['properties']
                for q in (1,2,3,4):
                    rows.append([y, q, p['st'], p['line'], p['role'], p.get(f'b11_q{q}'), p.get(f'wf_q{q}'), p.get(f'n_q{q}')])
            return y, ci, rows
        except Exception as e:
            err = str(e)[:120]; time.sleep(6 * (t + 1))
    print('FAIL', y, ci, err, flush=True); return y, ci, None
if __name__ == '__main__':
    years = [int(a) for a in sys.argv[1:]] or list(range(2017, 2027))
    jobs = [(y, ci) for y in years for ci in range(len(chunks))]
    outp = os.path.join(OUT, f'station_quarter_indices{SUF}_screening.csv')
    new = not os.path.exists(outp)
    with open(outp, 'a', newline='') as f:
        w = csv.writer(f)
        if new: w.writerow(['year','quarter','station','line','role','b11','water_freq','n_valid'])
        with cf.ThreadPoolExecutor(3) as ex:
            for y, ci, rows in ex.map(year_job, jobs):
                if rows: w.writerows(rows); f.flush(); print('done', y, ci, len(rows), flush=True)
