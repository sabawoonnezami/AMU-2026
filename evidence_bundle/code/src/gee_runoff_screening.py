"""AMU-2026 SCREENING (uncalibrated) runoff-generation accounting with Earth Engine.

Python port of gee/amu_runoff_screening_v2.js. Run with the Earth Engine venv:
    /workspace/gee-venv/bin/python src/gee_runoff_screening.py delineate
    /workspace/gee-venv/bin/python src/gee_runoff_screening.py countries
    /workspace/gee-venv/bin/python src/gee_runoff_screening.py runoff [--workers 4]
Uses only the standard library + earthengine-api. Outputs go to data/processed/.
Every number produced is SCREENING: modelled runoff generation, not calibrated natural discharge.
"""
import argparse, concurrent.futures as cf, datetime as dt, json, os, sys, time
import ee

PROJECT = 'amu-2026'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'processed')
CKPT = os.path.join(OUT, 'checkpoints')
HYBAS = 'WWF/HydroSHEDS/v1/Basins/hybas_8'
LSIB = 'USDOS/LSIB_SIMPLE/2017'
GAUL = 'FAO/GAUL/2015/level0'
MAXERR = 100  # metres, geometry tolerance
MIN_PART_KM2 = 1.0
KERKI = (65.22, 37.84)   # v1/v2 default outlet (approximate Kerki); see audit D8
# Reference points used only to describe what domain A contains (approximate river locations).
REF_POINTS = {
    'Naryn (Syr Darya headwater)': (74.0, 41.45),
    'Syr Darya near Kyzylorda': (65.5, 44.85),
    'Zarafshan near Samarkand': (66.95, 39.67),
    'Kashkadarya near Karshi': (65.80, 38.86),
    'Murghab near Mary': (61.83, 37.60),
    'Hari Rud/Tejen near Tejen': (60.50, 37.38),
    'Balkhab near Mazar-i-Sharif': (67.10, 36.70),
    'Amu Darya near Nukus': (59.62, 42.45),
}
TRIB_ROOTS = {  # root polygon of each DEM tributary subtree where it meets the Amu main stem (HydroBASINS lev08)
    'balkh_khulm': 4080538240,          # inside the Kerki catchment
    'sarepul_shirintagab': 4080496820,  # joins below Kerki
    'kashkadarya': 4080512220,          # joins below Kerki
    'zarafshan': 4080484700,            # joins below Kerki
}
SOURCES = {
    'ERA5-Land': dict(asset='ECMWF/ERA5_LAND/MONTHLY_AGGR', band='runoff_sum', to_m=1.0, start='1991-01-01'),
    'TerraClimate': dict(asset='IDAHO_EPSCOR/TERRACLIMATE', band='ro', to_m=0.001, start='1991-01-01'),
}

def init():
    ee.Initialize(project=PROJECT)
    ee.data.setDeadline(300000)  # 5-minute per-request deadline so a hung request fails and is retried

def log(*a):
    print(dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), *a, flush=True)

def wjson(path, obj):
    tmp = path + '.tmp'
    with open(tmp, 'w') as f:
        json.dump(obj, f, indent=1)
    os.replace(tmp, path)

def upstream(start, children):
    seen, todo = set(), [start]
    while todo:
        x = todo.pop()
        if x in seen:
            continue
        seen.add(x)
        todo.extend(children.get(x, []))
    return seen

def outlet_polygon(lon, lat):
    basins = ee.FeatureCollection(HYBAS)
    props = ['HYBAS_ID', 'NEXT_DOWN', 'NEXT_SINK', 'MAIN_BAS', 'UP_AREA', 'SUB_AREA', 'ORDER', 'ENDO']
    fc = basins.filterBounds(ee.Geometry.Point([lon, lat])).select(props, None, False).getInfo()
    if len(fc['features']) != 1:
        raise SystemExit(f'need exactly one outlet polygon at {lon},{lat}; got {len(fc["features"])}')
    return fc['features'][0]['properties']

def geometry_of(ids):
    sel = ee.FeatureCollection(HYBAS).filter(ee.Filter.inList('HYBAS_ID', sorted(ids)))
    return sel, sel.geometry(MAXERR)

def cmd_delineate(args):
    init()
    basins = ee.FeatureCollection(HYBAS)
    o = outlet_polygon(*KERKI)
    log('Kerki outlet polygon', o)
    # whole endorheic main basin (Aral) topology, properties only
    topo = basins.filter(ee.Filter.eq('MAIN_BAS', o['MAIN_BAS'])) \
        .select(['HYBAS_ID', 'NEXT_DOWN', 'NEXT_SINK', 'SUB_AREA', 'UP_AREA', 'ENDO', 'ORDER'], None, False).getInfo()
    rows = {f['properties']['HYBAS_ID']: f['properties'] for f in topo['features']}
    log('polygons with MAIN_BAS', o['MAIN_BAS'], ':', len(rows))
    def children_for(sink):
        ch = {}
        for p in rows.values():
            if sink is None or p['NEXT_SINK'] == sink:
                ch.setdefault(p['NEXT_DOWN'], []).append(p['HYBAS_ID'])
        return ch
    # Domain G: upstream of Kerki, excluding endorheic sub-sinks (NEXT_SINK filter)
    ch_all, ch_sink = children_for(None), children_for(o['NEXT_SINK'])
    full = upstream(o['HYBAS_ID'], ch_all)
    kerki = upstream(o['HYBAS_ID'], ch_sink)
    excl = full - kerki
    a_full = sum(rows[i]['SUB_AREA'] for i in full)
    a_k = sum(rows[i]['SUB_AREA'] for i in kerki)
    res = {'run_utc': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), 'hybas_asset': HYBAS,
           'outlet_point': KERKI, 'outlet_polygon': o,
           'kerki': {'n_polygons': len(kerki), 'subarea_sum_km2': round(a_k, 1), 'outlet_UP_AREA_km2': o['UP_AREA'],
                     'closure_ratio_subarea_vs_UP_AREA': round(a_k / o['UP_AREA'], 6),
                     'naive_next_down_traversal_n': len(full), 'naive_subarea_km2': round(a_full, 1),
                     'excluded_endorheic_polygons': sorted(excl),
                     'excluded_area_km2': round(sum(rows[i]['SUB_AREA'] for i in excl), 1)}}
    log('KERKI: polygons', len(kerki), 'SUB_AREA sum', round(a_k, 1), 'UP_AREA', o['UP_AREA'],
        'naive traversal', len(full), round(a_full, 1), 'excluded', len(excl))
    # Domain A: walk downstream from Kerki to the Aral sink
    path, x = [], o['HYBAS_ID']
    while x and x in rows:
        path.append(x)
        x = rows[x]['NEXT_DOWN']
    log('downstream path from Kerki to sink:', len(path), 'polygons; last', path[-1], rows[path[-1]])
    # locate reference polygons
    refs = {}
    for name, (lon, lat) in REF_POINTS.items():
        fc = basins.filterBounds(ee.Geometry.Point([lon, lat])).select(['HYBAS_ID', 'MAIN_BAS', 'NEXT_SINK', 'UP_AREA', 'ORDER', 'ENDO'], None, False).getInfo()
        refs[name] = fc['features'][0]['properties'] if fc['features'] else None
    log('reference polygons', json.dumps(refs))
    syr = refs['Naryn (Syr Darya headwater)']['HYBAS_ID']
    # last polygon on the path whose upstream (same-sink rule) does not contain the Syr Darya headwater
    ch_main = children_for(rows[path[-1]]['NEXT_SINK'])
    a_out, a_set = None, None
    for pid in path:
        s = upstream(pid, ch_main) if rows[pid]['NEXT_SINK'] == rows[path[-1]]['NEXT_SINK'] else upstream(pid, ch_sink)
        if syr in s:
            break
        a_out, a_set = pid, s
    # Domain A uses the main-sink rule (drops endorheic sub-sinks such as Karakul)
    a_area = sum(rows[i]['SUB_AREA'] for i in a_set)
    contains = {k: (v is not None and v['HYBAS_ID'] in a_set) for k, v in refs.items()}
    res['domain_A'] = {'outlet_polygon': rows[a_out], 'n_polygons': len(a_set), 'subarea_sum_km2': round(a_area, 1),
                       'outlet_UP_AREA_km2': rows[a_out]['UP_AREA'],
                       'closure_ratio_subarea_vs_UP_AREA': round(a_area / rows[a_out]['UP_AREA'], 6),
                       'downstream_path_len': len(path), 'path_position_of_outlet': path.index(a_out),
                       'next_down_of_outlet': rows[a_out]['NEXT_DOWN'],
                       'reference_points_inside': contains}
    log('DOMAIN A outlet', a_out, rows[a_out], 'n', len(a_set), 'area', round(a_area, 1), 'contains', contains)
    # sink-level summary of the whole Aral MAIN_BAS
    sinks = {}
    for p in rows.values():
        sinks.setdefault(p['NEXT_SINK'], 0)
        sinks[p['NEXT_SINK']] += p['SUB_AREA']
    res['main_bas_sinks_km2'] = {str(k): round(v, 1) for k, v in sorted(sinks.items(), key=lambda kv: -kv[1])}
    res['main_bas_total_km2'] = round(sum(sinks.values()), 1)
    wjson(os.path.join(OUT, 'delineation_summary.json'), res)
    # DEM-connected tributary subtrees that are terminal/irrigation-consumed in reality (to verify): roots found with
    # src/check_domainA_tributaries.py and src/check_kerki_terminal_tribs.py (offline), recomputed here on the GEE asset.
    subtrees = {}
    for name, root in TRIB_ROOTS.items():
        s_ids = upstream(root, ch_main)
        subtrees[name] = sorted(s_ids)
        res.setdefault('tributary_subtrees', {})[name] = {'root': root, 'n_polygons': len(s_ids),
            'subarea_sum_km2': round(sum(rows[i]['SUB_AREA'] for i in s_ids), 1),
            'inside_kerki': s_ids <= kerki, 'inside_domain_A': s_ids <= a_set}
    log('tributary subtrees', json.dumps(res['tributary_subtrees']))
    wjson(os.path.join(OUT, 'domain_ids.json'), {'kerki': sorted(kerki), 'domain_A': sorted(a_set), **subtrees})
    # geometries (dissolved) + geodesic areas
    for key, ids in [('kerki', kerki), ('domain_A', a_set)] + [(k, set(v)) for k, v in subtrees.items()]:
        sel, g = geometry_of(ids)
        area = g.area(MAXERR).divide(1e6).getInfo()
        gj = g.getInfo()
        feat = {'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'geometry': gj, 'properties': {
            'domain': key, 'label': 'SCREENING delineation, HydroBASINS lev08 via NEXT_DOWN, endorheic sub-sinks excluded',
            'n_polygons': len(ids), 'geodesic_area_km2': area, 'subarea_sum_km2': round(sum(rows[i]['SUB_AREA'] for i in ids), 1)}}]}
        wjson(os.path.join(OUT, f'catchment_{key}_hybas8.geojson'), feat)
        (res[key] if key in res else res['tributary_subtrees'][key])['geodesic_area_km2'] = area
        log(key, 'dissolved geodesic area km2', round(area, 1))
    wjson(os.path.join(OUT, 'delineation_summary.json'), res)

BOUNDARIES = {'LSIB2017': (LSIB, 'country_na'), 'GAUL2015': (GAUL, 'ADM0_NAME')}

def domain_geometry(key):
    ids = json.load(open(os.path.join(OUT, 'domain_ids.json')))[key]
    return ee.FeatureCollection(HYBAS).filter(ee.Filter.inList('HYBAS_ID', ids)).geometry(MAXERR)

def country_names(geom, boundary):
    asset, field = BOUNDARIES[boundary]
    return sorted(ee.FeatureCollection(asset).filterBounds(geom).aggregate_array(field).distinct().getInfo())

def build_regions(domain, boundary, names=None):
    """Country parts of a domain, one feature per country (features dissolved by name)."""
    asset, field = BOUNDARIES[boundary]
    geom = domain_geometry(domain)
    names = names or country_names(geom, boundary)
    fc = ee.FeatureCollection(asset)
    feats = []
    for n in names:
        part = fc.filter(ee.Filter.eq(field, n)).geometry(MAXERR).intersection(geom, MAXERR)
        feats.append(ee.Feature(part, {'country': n, 'domain': domain, 'boundary': boundary,
                                       'area_km2': part.area(MAXERR).divide(1e6)}))
    return ee.FeatureCollection(feats), geom, names

def cmd_countries(args):
    init()
    out = {'run_utc': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), 'maxError_m': MAXERR, 'domains': {}}
    domains = list(json.load(open(os.path.join(OUT, 'domain_ids.json'))).keys())
    for d in domains:
        out['domains'][d] = {}
        for b in BOUNDARIES:
            regions, geom, names = build_regions(d, b)
            info = regions.select(['country', 'area_km2'], None, False).getInfo()
            dom_area = geom.area(MAXERR).divide(1e6).getInfo()
            parts = {f['properties']['country']: round(f['properties']['area_km2'], 2) for f in info['features']}
            kept = {k: v for k, v in parts.items() if v >= MIN_PART_KM2}
            tot = sum(kept.values())
            out['domains'][d][b] = {'domain_area_km2': round(dom_area, 2), 'parts_km2': parts,
                                    'parts_kept_ge_1km2': kept, 'sum_kept_km2': round(tot, 2),
                                    'closure_error_km2': round(tot - dom_area, 2),
                                    'closure_error_pct': round(100 * (tot - dom_area) / dom_area, 4)}
            log(d, b, 'domain', round(dom_area, 1), 'sum', round(tot, 1), 'closure %', out['domains'][d][b]['closure_error_pct'], parts)
            if d in ('kerki', 'domain_A') and b == 'LSIB2017':
                gj = regions.filter(ee.Filter.gte('area_km2', MIN_PART_KM2)).getInfo()
                for f in gj['features']:
                    f['properties']['label'] = 'SCREENING country part (LSIB 2017 simplified x HydroBASINS lev08)'
                wjson(os.path.join(OUT, f'country_parts_{d}_LSIB2017.geojson'), gj)
        wjson(os.path.join(OUT, 'country_areas.json'), out)

def all_regions():
    """Server-side FeatureCollection: LSIB country parts (>=1 km2) for every domain + one whole-domain feature each."""
    ca = json.load(open(os.path.join(OUT, 'country_areas.json')))
    feats = []
    for d, bd in ca['domains'].items():
        names = sorted(bd['LSIB2017']['parts_kept_ge_1km2'].keys())
        regions, geom, _ = build_regions(d, 'LSIB2017', names)
        feats.append(regions)
        feats.append(ee.FeatureCollection([ee.Feature(geom, {'country': 'ALL (whole domain)', 'domain': d,
                                                            'boundary': 'none', 'area_km2': geom.area(MAXERR).divide(1e6)})]))
    return ee.FeatureCollection(feats).flatten()

def native_projection(asset, band):
    proj = ee.Image(ee.ImageCollection(asset).select(band).first()).projection()
    return proj, proj.getInfo()  # pass the Projection object itself: it carries the native CRS and transform

def year_rows(name, cfg, year, regions, proj, proj_info, last_ms):
    ic = ee.ImageCollection(cfg['asset']).select(cfg['band'])
    start = max(dt.date(year, 1, 1), dt.date.fromisoformat(cfg['start']))
    ic = ic.filterDate(start.isoformat(), f'{year + 1}-01-01')
    n = ic.size().getInfo()
    area = ee.Image.pixelArea()
    def per_image(img):
        depth = img.multiply(cfg['to_m'])
        stack = ee.Image.cat([depth.multiply(area).divide(1e9).rename('runoff_km3'),
                              depth.min(0).multiply(area).divide(1e9).rename('negative_km3'),
                              depth.max(0).multiply(area).divide(1e9).rename('positive_km3'),
                              area.updateMask(depth.mask()).divide(1e6).rename('valid_area_km2')])
        red = stack.reduceRegions(collection=regions, reducer=ee.Reducer.sum(), crs=proj, tileScale=4)
        d = ee.Date(img.get('system:time_start'))
        return red.map(lambda f: ee.Feature(None, {
            'domain': f.get('domain'), 'country': f.get('country'), 'region_area_km2': f.get('area_km2'),
            'date': d.format('YYYY-MM'), 'runoff_km3': f.get('runoff_km3'), 'negative_km3': f.get('negative_km3'),
            'positive_km3': f.get('positive_km3'), 'valid_area_km2': f.get('valid_area_km2')}))
    fc = ee.FeatureCollection(ic.map(per_image)).flatten()
    t = time.time()
    info = fc.getInfo()
    rows = [f['properties'] for f in info['features']]
    return {'dataset': name, 'year': year, 'n_images': n, 'n_rows': len(rows), 'seconds': round(time.time() - t, 1),
            'native_projection': proj_info, 'to_metres': cfg['to_m'], 'band': cfg['band'], 'asset': cfg['asset'],
            'retrieved_utc': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), 'rows': rows}

def cmd_runoff(args):
    init()
    os.makedirs(CKPT, exist_ok=True)
    regions = all_regions()
    jobs = []
    for name, cfg in SOURCES.items():
        last_ms = ee.ImageCollection(cfg['asset']).aggregate_max('system:time_start').getInfo()
        last = dt.datetime.fromtimestamp(last_ms / 1000, dt.timezone.utc).date()
        crs, transform = native_projection(cfg['asset'], cfg['band'])
        log(name, 'last image', last, 'native', crs, transform)
        for y in range(int(cfg['start'][:4]), last.year + 1):
            expected = 12 if y < last.year else last.month
            path = os.path.join(CKPT, f'{name}_{y}.json')
            if os.path.exists(path):
                c = json.load(open(path))
                if c.get('n_images') == expected and c.get('n_rows', 0) > 0:
                    continue
            jobs.append((name, cfg, y, crs, transform, last_ms, expected, path))
    log('jobs to run:', len(jobs))
    def run(job):
        name, cfg, y, crs, transform, last_ms, expected, path = job
        for attempt in range(4):
            try:
                r = year_rows(name, cfg, y, regions, crs, transform, last_ms)
                r['expected_images'] = expected
                wjson(path, r)
                return f'{name} {y}: {r["n_images"]} images, {r["n_rows"]} rows, {r["seconds"]} s'
            except Exception as e:  # retry transient EE errors
                err = f'{name} {y} attempt {attempt + 1} failed: {type(e).__name__}: {e}'
                log(err)
                time.sleep(10 * (attempt + 1))
        return f'{name} {y}: FAILED after retries'
    with cf.ThreadPoolExecutor(max_workers=args.workers) as ex:
        for msg in ex.map(run, jobs):
            log(msg)

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['delineate', 'countries', 'runoff'])
    ap.add_argument('--workers', type=int, default=4)
    a = ap.parse_args()
    globals()['cmd_' + a.cmd](a)
