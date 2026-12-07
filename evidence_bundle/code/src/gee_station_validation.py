"""AMU-2026 Gate 7-9 groundwork (SCREENING): delineate gauge catchments with HydroBASINS level 12 in Earth Engine
and reduce ERA5-Land / TerraClimate monthly runoff over them for comparison with observed discharge.
    /workspace/gee-venv/bin/python src/gee_station_validation.py delineate
    /workspace/gee-venv/bin/python src/gee_station_validation.py runoff [--workers 4]
Method = same as src/gee_runoff_screening.py (NEXT_DOWN traversal restricted to the outlet's NEXT_SINK; native-grid
fractional-pixel sums), but level 12 because many gauge catchments are smaller than level-8 units.
Gauge snapping: among level-12 polygons intersecting a SNAP_M buffer around the gauge, take the one whose UP_AREA is
closest (log ratio) to the CA-discharge reference catchment area; the reference area therefore guides the snap and the
area agreement is partly by construction (reported with the snap distance)."""
import argparse, concurrent.futures as cf, datetime as dt, json, math, os, time
import ee
from gee_runoff_screening import init, log, wjson, upstream, native_projection, PROJECT
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOUT = os.path.join(ROOT, 'data', 'processed', 'validation')
CKPT = os.path.join(VOUT, 'checkpoints')
H12 = 'WWF/HydroSHEDS/v1/Basins/hybas_12'
MAXERR = 100
SNAP_M = 5000
EXTRA = {  # main-stem points without CA-discharge series, delineated for comparison with published means (approximate gauge coordinates)
    'KERKI_17011': dict(NAME_ENG='Amu Darya - Kerki (NEESPI/GRDC coords)', LON=65.2167, LAT=37.8333, gpkg_area_km2=None),
}
SOURCES = {
    'ERA5-Land': dict(asset='ECMWF/ERA5_LAND/MONTHLY_AGGR', band='runoff_sum', to_m=1.0, start='1950-01-01', end_year=2021),
    'TerraClimate': dict(asset='IDAHO_EPSCOR/TERRACLIMATE', band='ro', to_m=0.001, start='1958-01-01', end_year=2021),
}
PROPS = ['HYBAS_ID', 'NEXT_DOWN', 'NEXT_SINK', 'MAIN_BAS', 'UP_AREA', 'SUB_AREA']

SET = 'gpkg'
NEESPI_IDS = ['17001', '17043', '17082', '17084', '17085', '17187', '17189', '17391']  # main-stem / large stations not in the gpkg series

def sfx():
    return '' if SET == 'gpkg' else '_' + SET

def stations():
    if SET == 'neespi':
        meta = {m['id']: m for m in json.load(open(os.path.join(VOUT, 'neespi_station_meta.json')))}
        return [dict(CODE='NEESPI_' + i, NAME_ENG=meta[i]['name'], LON=float(meta[i]['lon']), LAT=float(meta[i]['lat']),
                     gpkg_area_km2=float(meta[i]['drainage_area'].split()[0]) or None) for i in NEESPI_IDS]
    st = json.load(open(os.path.join(VOUT, 'station_candidates.json')))
    for k, v in EXTRA.items():
        st.append(dict(CODE=k, **v))
    return st

def cmd_delineate(a):
    init()
    h = ee.FeatureCollection(H12)
    k = h.filterBounds(ee.Geometry.Point([65.22, 37.84])).first().getInfo()['properties']
    main_bas = k['MAIN_BAS']
    tab = h.filter(ee.Filter.eq('MAIN_BAS', main_bas)).map(lambda f: ee.Feature(None, f.select(PROPS).toDictionary())).getInfo()
    recs = {int(f['properties']['HYBAS_ID']): f['properties'] for f in tab['features']}
    log('lev12 MAIN_BAS', main_bas, 'polygons', len(recs))
    out = []
    for s in stations():
        pt = ee.Geometry.Point([s['LON'], s['LAT']])
        cand = h.filterBounds(pt.buffer(SNAP_M if SET == 'gpkg' else 10000)).map(lambda f: f.select(PROPS).set('dist_m', f.geometry().distance(pt, 10)))
        cand = [c['properties'] for c in cand.map(lambda f: ee.Feature(None, f.toDictionary())).getInfo()['features']]
        ref = s.get('gpkg_area_km2')
        if ref:
            best = min(cand, key=lambda c: abs(math.log(max(c['UP_AREA'], 1e-3) / ref)) + c['dist_m'] / 1e6)
        else:
            best = min(cand, key=lambda c: (c['dist_m'] > 0, -c['UP_AREA']))  # containing polygon, largest
        sink = best['NEXT_SINK']
        children = {}
        for r in recs.values():
            if r['NEXT_SINK'] == sink:
                children.setdefault(int(r['NEXT_DOWN']), []).append(int(r['HYBAS_ID']))
        ids = sorted(upstream(int(best['HYBAS_ID']), children)) if int(best['HYBAS_ID']) in recs else [int(best['HYBAS_ID'])]
        sub = sum(recs[i]['SUB_AREA'] for i in ids if i in recs)
        row = dict(CODE=s['CODE'], NAME_ENG=s.get('NAME_ENG'), LON=s['LON'], LAT=s['LAT'], outlet_hybas12=int(best['HYBAS_ID']),
                   snap_dist_m=round(best['dist_m'], 1), UP_AREA_km2=best['UP_AREA'], n_polygons=len(ids), sub_area_sum_km2=round(sub, 1),
                   gpkg_area_km2=ref, area_ratio_hybas_to_gpkg=round(sub / ref, 4) if ref else None, in_main_bas=int(best['HYBAS_ID']) in recs,
                   n_candidates=len(cand), ids=ids)
        log(row['CODE'], row['NAME_ENG'], 'snap', row['snap_dist_m'], 'm area', row['sub_area_sum_km2'], 'ref', ref, 'ratio', row['area_ratio_hybas_to_gpkg'])
        out.append(row)
    wjson(os.path.join(VOUT, f'station_delineation_hybas12{sfx()}.json'), dict(run_utc=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'),
          asset=H12, main_bas=main_bas, snap_m=SNAP_M if SET == 'gpkg' else 10000, station_set=SET, stations=out))

def regions():
    d = json.load(open(os.path.join(VOUT, f'station_delineation_hybas12{sfx()}.json')))
    h = ee.FeatureCollection(H12)
    feats = [ee.Feature(h.filter(ee.Filter.inList('HYBAS_ID', s['ids'])).geometry(MAXERR), {'domain': s['CODE'], 'country': 'station'})
             for s in d['stations']]
    return ee.FeatureCollection(feats)

def cmd_export(a):
    init()
    fc = regions().map(lambda f: f.set('area_km2', f.geometry().area(MAXERR).divide(1e6)).simplify(MAXERR))
    info = fc.getInfo()
    wjson(os.path.join(VOUT, f'station_catchments_hybas12{sfx()}.geojson'), info)
    log('exported', len(info['features']))

def year_rows(name, cfg, year, regs, proj, proj_info):
    ic = ee.ImageCollection(cfg['asset']).select(cfg['band']).filterDate(f'{year}-01-01', f'{year + 1}-01-01')
    n = ic.size().getInfo()
    area = ee.Image.pixelArea()
    def per_image(img):
        depth = img.multiply(cfg['to_m'])
        stack = ee.Image.cat([depth.multiply(area).divide(1e9).rename('runoff_km3'), depth.min(0).multiply(area).divide(1e9).rename('negative_km3'),
                              area.updateMask(depth.mask()).divide(1e6).rename('valid_area_km2')])
        red = stack.reduceRegions(collection=regs, reducer=ee.Reducer.sum(), crs=proj, tileScale=4)
        d = ee.Date(img.get('system:time_start'))
        return red.map(lambda f: ee.Feature(None, {'station': f.get('domain'), 'date': d.format('YYYY-MM'), 'runoff_km3': f.get('runoff_km3'),
                                                    'negative_km3': f.get('negative_km3'), 'valid_area_km2': f.get('valid_area_km2')}))
    t = time.time()
    rows = [f['properties'] for f in ee.FeatureCollection(ic.map(per_image)).flatten().getInfo()['features']]
    return dict(dataset=name, year=year, n_images=n, n_rows=len(rows), seconds=round(time.time() - t, 1), native_projection=proj_info,
                to_metres=cfg['to_m'], band=cfg['band'], asset=cfg['asset'], retrieved_utc=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), rows=rows)

def cmd_runoff(a):
    init()
    os.makedirs(CKPT, exist_ok=True)
    regs = regions()
    jobs = []
    for name, cfg in SOURCES.items():
        proj, info = native_projection(cfg['asset'], cfg['band'])
        for y in range(int(cfg['start'][:4]), cfg['end_year'] + 1):
            path = os.path.join(CKPT, f'{name}_{y}{sfx()}.json')
            exp = 11 if (name == 'ERA5-Land' and y == 1950) else 12
            if os.path.exists(path) and json.load(open(path)).get('n_images') == exp:
                continue
            jobs.append((name, cfg, y, proj, info, path))
    log('jobs', len(jobs))
    def run(j):
        name, cfg, y, proj, info, path = j
        for att in range(4):
            try:
                r = year_rows(name, cfg, y, regs, proj, info); wjson(path, r)
                return f'{name} {y}: {r["n_images"]} images {r["n_rows"]} rows {r["seconds"]} s'
            except Exception as e:
                log(f'{name} {y} attempt {att + 1} failed: {type(e).__name__}: {str(e)[:200]}'); time.sleep(15 * (att + 1))
        return f'{name} {y}: FAILED'
    with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        for m in ex.map(run, jobs):
            log(m)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['delineate', 'export', 'runoff']); ap.add_argument('--workers', type=int, default=4); ap.add_argument('--set', default='gpkg', choices=['gpkg', 'neespi'])
    a = ap.parse_args(); SET = a.set; globals()['cmd_' + a.cmd](a)
