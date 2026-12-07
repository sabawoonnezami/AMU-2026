"""AMU-2026 REM-9 add-on analyses: Earth Engine extraction (SCREENING).

Subcommands (run with /workspace/gee-venv/bin/python):
  regions     -> data/processed/addon/addon_regions.json (areas of every analysis region)
  climate     -> ERA5-Land monthly precip+runoff 1950-2025 and CHIRPS monthly precip 1981-2025, region means (checkpoints)
  cropland    -> MODIS MCD12Q1 cropland 2001-2023, ESA WorldCover 2020/2021 cropland, GFSAD1000 classes,
                 MOD13Q1 summer-NDVI 'actively irrigated' proxy 2001-2025, by Afghan sub-region (checkpoints)
  population  -> GHSL GHS_POP (P2023A) by region and by GAUL level-1 province, epochs 2000/2020/2025

Every getInfo has a 5-minute deadline and up to 4 retries. Outputs are SCREENING values.
Region definitions:
  kerki_<country>    LSIB-2017 country parts of the HydroBASINS lev08 Kerki catchment (as in gee_runoff_screening.py)
  domainA_<country>  same for topographic domain A (South Aral)
  AF_kokcha          HydroBASINS lev12 catchment of Kokcha River at Khojaghar (gauge 15-0.000-1M, near the mouth)
  AF_kunduz          HydroBASINS lev12 catchment of Kunduz River at Kulukh Tepa (gauge 14-0.000-1M, near the mouth)
  AF_balkh_khulm     Balkhab+Khulm DEM subtree (endorheic in practice; reported separately)
  AF_rest            Afghan part of the Kerki catchment minus the three above (Afghan Panj tributaries + Amu riparian strip)
  AF_kerki           whole Afghan part of the Kerki catchment;  AF_sarepul = Sar-e-Pul/Shirin Tagab subtree (terminal, below Kerki)
"""
import argparse, concurrent.futures as cf, datetime as dt, json, os, sys, time
import ee
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gee_runoff_screening as G

ROOT = G.ROOT
OUT = os.path.join(ROOT, 'data', 'processed', 'addon')
CK = os.path.join(OUT, 'checkpoints')
VAL = os.path.join(ROOT, 'data', 'processed', 'validation', 'station_catchments_hybas12.geojson')
MAXERR = 200
DEM = 'USGS/SRTMGL1_003'

def init():
    ee.Initialize(project=G.PROJECT)
    ee.data.setDeadline(300000)

log = G.log

def retry(fn, what, tries=4):
    for a in range(tries):
        try:
            return fn()
        except Exception as e:
            log(f'{what} attempt {a + 1} failed: {type(e).__name__}: {str(e)[:300]}')
            time.sleep(15 * (a + 1))
    raise RuntimeError(f'{what}: failed after {tries} attempts')

def station_geom(code):
    for f in json.load(open(VAL))['features']:
        if f['properties'].get('domain') == code:
            return ee.Geometry(f['geometry'], None, False)
    raise SystemExit(f'station {code} not found')

def region_fc(which):
    """which: 'af' (Afghan sub-regions), 'countries' (Kerki + domain A country parts)."""
    if which == 'af':
        kerki_af, _, _ = G.build_regions('kerki', 'LSIB2017', ['Afghanistan'])
        af = kerki_af.geometry(MAXERR)
        kok = station_geom('15-0.000-1M').intersection(af, MAXERR)
        kun = station_geom('14-0.000-1M').intersection(af, MAXERR)
        bk = G.domain_geometry('balkh_khulm').intersection(af, MAXERR)
        rest = af.difference(kok, MAXERR).difference(kun, MAXERR).difference(bk, MAXERR)
        sp, _, _ = G.build_regions('sarepul_shirintagab', 'LSIB2017', ['Afghanistan'])
        feats = {'AF_kerki': af, 'AF_kokcha': kok, 'AF_kunduz': kun, 'AF_balkh_khulm': bk, 'AF_rest': rest,
                 'AF_sarepul': sp.geometry(MAXERR)}
    else:
        feats = {}
        for dom, tag in (('kerki', 'kerki'), ('domain_A', 'domainA')):
            names = ['Afghanistan', 'Kyrgyzstan', 'Tajikistan', 'Turkmenistan', 'Uzbekistan'] + (['Kazakhstan'] if dom == 'domain_A' else [])
            fc, geom, _ = G.build_regions(dom, 'LSIB2017', names)
            for n in names:
                feats[f'{tag}_{n}'] = fc.filter(ee.Filter.eq('country', n)).geometry(MAXERR)
            feats[f'{tag}_ALL'] = geom
    return ee.FeatureCollection([ee.Feature(g, {'region': k, 'area_km2': g.area(MAXERR).divide(1e6)}) for k, g in feats.items()])

def wjson(p, o):
    G.wjson(p, o)

def cmd_regions(a):
    init()
    out = {}
    for w in ('af', 'countries'):
        info = retry(lambda: region_fc(w).select(['region', 'area_km2'], None, False).getInfo(), f'regions {w}')
        out.update({f['properties']['region']: round(f['properties']['area_km2'], 1) for f in info['features']})
    out['_note'] = 'km2, geodesic, maxError 200 m; SCREENING region definitions documented in src/addon_gee.py'
    out['_run_utc'] = dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
    wjson(os.path.join(OUT, 'addon_regions.json'), out)
    log(out)

# ---------------- climate ----------------
def climate_year(src, year, regions):
    if src == 'ERA5L':
        ic = ee.ImageCollection('ECMWF/ERA5_LAND/MONTHLY_AGGR').filterDate(f'{year}-01-01', f'{year + 1}-01-01')
        n = ic.size().getInfo()
        imgs = ic.toList(12)
        bands = []
        for m in range(n):
            im = ee.Image(imgs.get(m))
            bands += [im.select('total_precipitation_sum').multiply(1000).rename(f'P_{m + 1:02d}'),
                      im.select('runoff_sum').multiply(1000).rename(f'R_{m + 1:02d}')]
        scale = 11132
    else:
        ic = ee.ImageCollection('UCSB-CHG/CHIRPS/PENTAD').filterDate(f'{year}-01-01', f'{year + 1}-01-01')
        n = ic.size().getInfo()
        bands = []
        for m in range(1, 13):
            mc = ic.filter(ee.Filter.calendarRange(m, m, 'month'))
            bands.append(ee.Image(ee.Algorithms.If(mc.size().gt(0), mc.sum(), ee.Image(-9999))).select([0]).rename(f'P_{m:02d}'))
        scale = 5566
    img = ee.Image.cat(bands)
    red = img.reduceRegions(collection=regions, reducer=ee.Reducer.mean(), scale=scale, tileScale=4)
    info = red.getInfo()
    rows = []
    for f in info['features']:
        p = f['properties']
        for k, v in p.items():
            if k[:2] in ('P_', 'R_'):
                rows.append({'region': p['region'], 'area_km2': p['area_km2'], 'year': year, 'month': int(k[2:]),
                             'var': 'precip_mm' if k[0] == 'P' else 'runoff_mm', 'value': v})
    return {'source': src, 'year': year, 'n_images': n, 'rows': rows,
            'retrieved_utc': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')}

def cmd_climate(a):
    init()
    regions = ee.FeatureCollection([region_fc('af'), region_fc('countries')]).flatten()
    jobs = [('ERA5L', y) for y in range(1950, 2026)] + [('CHIRPS', y) for y in range(1981, 2026)]
    def run(j):
        src, y = j
        p = os.path.join(CK, f'climate_{src}_{y}.json')
        if os.path.exists(p):
            return f'{src} {y} cached'
        r = retry(lambda: climate_year(src, y, regions), f'climate {src} {y}')
        wjson(p, r)
        return f'{src} {y}: {r["n_images"]} images, {len(r["rows"])} rows'
    with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        for m in ex.map(run, jobs):
            log(m)

# ---------------- cropland ----------------
def envelope():
    dem = ee.Image(DEM).select('elevation')
    occ = ee.Image('JRC/GSW1_4/GlobalSurfaceWater').select('occurrence').unmask(0)
    return dem.lt(2500).And(occ.lt(50))

def cmd_cropland(a):
    init()
    regions = region_fc('af')
    area = ee.Image.pixelArea().divide(1e6)
    dem = ee.Image(DEM).select('elevation')
    low = dem.lt(1000)
    # static products
    p = os.path.join(CK, 'cropland_static.json')
    if not os.path.exists(p):
        wc20 = ee.ImageCollection('ESA/WorldCover/v100').first().select('Map').eq(40)
        wc21 = ee.ImageCollection('ESA/WorldCover/v200').first().select('Map').eq(40)
        gf = ee.Image('USGS/GFSAD1000_V1').select('landcover')
        st = ee.Image.cat([area.updateMask(wc20).rename('wc2020_crop_km2'), area.updateMask(wc21).rename('wc2021_crop_km2'),
                           area.updateMask(wc21.And(low)).rename('wc2021_crop_below1000m_km2')])
        r1 = retry(lambda: st.reduceRegions(collection=regions, reducer=ee.Reducer.sum(), scale=100, tileScale=16).getInfo(), 'worldcover')
        gb = ee.Image.cat([area.updateMask(gf.eq(c)).rename(f'gfsad_c{c}_km2') for c in range(1, 6)])
        r2 = retry(lambda: gb.reduceRegions(collection=regions, reducer=ee.Reducer.sum(), scale=1000, tileScale=4).getInfo(), 'gfsad')
        wjson(p, {'worldcover_scale_m': 100, 'note': 'WorldCover 10 m maps reduced at 100 m (30 m run hung >15 min, run1) (nearest sampling) - area estimate, SCREENING',
                  'worldcover': [f['properties'] for f in r1['features']], 'gfsad1000': [f['properties'] for f in r2['features']],
                  'retrieved_utc': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')})
        log('static cropland done')
    # MODIS land cover series
    p = os.path.join(CK, 'cropland_mcd12q1.json')
    if not os.path.exists(p):
        ic = ee.ImageCollection('MODIS/061/MCD12Q1').select('LC_Type1')
        years = ic.aggregate_array('system:index').getInfo()
        bands = []
        for idx in years:
            y = idx[:4]
            im = ic.filter(ee.Filter.eq('system:index', idx)).first()
            bands += [area.updateMask(im.eq(12)).rename(f'crop12_{y}'), area.updateMask(im.eq(14)).rename(f'mosaic14_{y}'),
                      area.updateMask(im.eq(12).And(low)).rename(f'crop12low_{y}')]
        r = retry(lambda: ee.Image.cat(bands).reduceRegions(collection=regions, reducer=ee.Reducer.sum(), scale=463.3127, tileScale=4).getInfo(), 'mcd12q1')
        wjson(p, {'years': years, 'rows': [f['properties'] for f in r['features']],
                  'retrieved_utc': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')})
        log('MCD12Q1 done', years[0], years[-1])
    # summer NDVI proxy (Jun-Sep max NDVI) per year
    env = envelope()
    mod = ee.ImageCollection('MODIS/061/MCD12Q1').select('LC_Type1')
    cropever = mod.map(lambda i: i.eq(12).Or(i.eq(14))).max().unmask(0)
    gfc = ee.Image('USGS/GFSAD1000_V1').select('landcover')
    agmask = cropever.Or(gfc.gte(1).And(gfc.lte(5)).unmask(0))
    def run(y):
        pth = os.path.join(CK, f'ndvi_summer_{y}.json')
        if os.path.exists(pth):
            return f'ndvi {y} cached'
        ic = ee.ImageCollection('MODIS/061/MOD13Q1').filterDate(f'{y}-06-01', f'{y}-10-01').select('NDVI')
        n = ic.size().getInfo()
        mx = ic.max().multiply(0.0001)
        bands = []
        for t in (0.3, 0.4, 0.5):
            g = mx.gte(t).And(env)
            tag = str(t).replace('.', '')
            bands += [area.updateMask(g).rename(f'green{tag}_env_km2'), area.updateMask(g.And(agmask)).rename(f'green{tag}_ag_km2'),
                      area.updateMask(g.And(low)).rename(f'green{tag}_low_km2')]
        r = retry(lambda: ee.Image.cat(bands).reduceRegions(collection=regions, reducer=ee.Reducer.sum(), scale=231.656, tileScale=8).getInfo(), f'ndvi {y}')
        wjson(pth, {'year': y, 'n_images': n, 'rows': [f['properties'] for f in r['features']],
                    'retrieved_utc': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')})
        return f'ndvi {y}: {n} images'
    with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        for m in ex.map(run, range(2001, 2026)):
            log(m)

# ---------------- population ----------------
def cmd_export_regions(a):
    """Save every region geometry once (simplified, 500 m tolerance) so later jobs do not redo the polygon overlays."""
    init()
    feats = []
    for w in ('af', 'countries'):
        fc = region_fc(w).map(lambda f: f.setGeometry(f.geometry().simplify(500)))
        feats += retry(lambda: fc.getInfo(), f'export {w}')['features']
    gj = {'type': 'FeatureCollection', 'features': feats,
          'note': 'SCREENING analysis regions (src/addon_gee.py region_fc), simplified at 500 m for population sums'}
    for f in gj['features']:  # drop line/point slivers that overlays leave in GeometryCollections
        g = f['geometry']
        if g['type'] == 'GeometryCollection':
            polys = []
            for x in g['geometries']:
                polys += [x['coordinates']] if x['type'] == 'Polygon' else (x['coordinates'] if x['type'] == 'MultiPolygon' else [])
            f['geometry'] = {'type': 'MultiPolygon', 'coordinates': polys}
    wjson(os.path.join(OUT, 'addon_regions.geojson'), gj)
    log('exported', len(feats))

def cmd_population(a):
    """One getInfo per (epoch, region) using the exported simplified geometries (run1: one call for all regions timed out;
    run2: rebuilding overlays per call took ~2 min each)."""
    init()
    pop = ee.ImageCollection('JRC/GHSL/P2023A/GHS_POP')
    gj = json.load(open(os.path.join(OUT, 'addon_regions.geojson')))
    regions = {f['properties']['region']: ee.FeatureCollection([ee.Feature(ee.Geometry(f['geometry'], None, False),
               {'region': f['properties']['region'], 'area_km2': f['properties']['area_km2']})]) for f in gj['features']}
    names = [n for n in json.load(open(os.path.join(OUT, 'addon_regions.json'))) if not n.startswith('_') and not n.endswith('_ALL')]
    gaul = ee.FeatureCollection('FAO/GAUL/2015/level1')
    jobs = []
    for ep in (2000, 2020):
        jobs += [('region', ep, n) for n in names]
    for ep in (2000, 2020):
        jobs += [('gaul1', ep, c) for c in ('Afghanistan', 'Tajikistan', 'Uzbekistan', 'Turkmenistan', 'Kyrgyzstan')]
    def run(j):
        kind, ep, c = j
        pth = os.path.join(CK, f'pop_{kind}_{ep}_{c}.json')
        if os.path.exists(pth):
            return f'{pth} cached'
        img = pop.filter(ee.Filter.calendarRange(ep, ep, 'year')).first().select('population_count')
        img = img.updateMask(img.gte(0))  # GHSL nodata is negative over water (run3 gave a negative Turkmen province sum)
        fc = regions[c] if kind == 'region' else \
            gaul.filter(ee.Filter.eq('ADM0_NAME', c)).select(['ADM0_NAME', 'ADM1_NAME', 'ADM1_CODE'])
        r = retry(lambda: img.reduceRegions(collection=fc, reducer=ee.Reducer.sum(), scale=100, tileScale=16).getInfo(), f'pop {kind} {ep} {c}')
        rows = [{k: v for k, v in f['properties'].items()} for f in r['features']]
        wjson(pth, {'epoch': ep, 'kind': kind, 'country': c, 'rows': rows, 'asset': 'JRC/GHSL/P2023A/GHS_POP', 'scale_m': 100,
                    'retrieved_utc': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')})
        return f'pop {kind} {ep} {c}: {len(rows)} rows'
    with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        for m in ex.map(run, jobs):
            log(m)

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['regions', 'export_regions', 'climate', 'cropland', 'population'])
    ap.add_argument('--workers', type=int, default=3)
    a = ap.parse_args()
    {'regions': cmd_regions, 'export_regions': cmd_export_regions, 'climate': cmd_climate, 'cropland': cmd_cropland, 'population': cmd_population}[a.cmd](a)
