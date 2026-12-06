"""AMU-2026 REM-8 independent cross-check (SCREENING, uncalibrated): annual reductions of additional runoff /
water-balance products and snow cover over the Kerki country parts, gauge catchments and Panj bank splits.
    /workspace/gee-venv/bin/python src/crosscheck_gee.py areas
    /workspace/gee-venv/bin/python src/crosscheck_gee.py run --datasets FLDAS GLDAS20 ... [--workers 4]
Regions (all built server-side from repo inputs; nothing uploaded):
  K_<country>   LSIB-2017 country parts of the HydroBASINS-08 Kerki catchment (same as gate 4-6), K_ALL whole catchment
  BK_ALL        DEM-connected Balkhab+Khulm subtree (HydroBASINS-08, inside Kerki, Afghanistan)
  S_<code>      HydroBASINS-12 gauge catchments (same as gates 7-9, both station sets)
  B_<code>_AFG / B_<code>_TJK   gauge catchment x LSIB-2017 Afghanistan / Tajikistan (Panj bank split)
Each job = one dataset x one calendar year: an annual image (sum of all images in the year, in metres of water, or
snow-cover fraction for MOD10A1) multiplied by pixelArea and summed per region on the product's native grid
(fractional pixel weights). Products with masked pixels also report the valid (unmasked) area.
Every number is SCREENING (modelled / remotely sensed, not calibrated discharge)."""
import argparse, concurrent.futures as cf, datetime as dt, json, os, time
import ee
from gee_runoff_screening import init, log, wjson, domain_geometry, LSIB, MAXERR, OUT
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XOUT = os.path.join(OUT, 'crosscheck')
CKPT = os.path.join(XOUT, 'checkpoints')
H12 = 'WWF/HydroSHEDS/v1/Basins/hybas_12'
VDIR = os.path.join(OUT, 'validation')
BANK_STATIONS = ['17047', '17045', 'NEESPI_17043', 'NEESPI_17391', 'NEESPI_17001', '15-0.000-1M']

def regions():
    ca = json.load(open(os.path.join(OUT, 'country_areas.json')))['domains']['kerki']['LSIB2017']['parts_kept_ge_1km2']
    kgeom = domain_geometry('kerki')
    lsib = ee.FeatureCollection(LSIB)
    cg = {n: lsib.filter(ee.Filter.eq('country_na', n)).geometry(MAXERR) for n in ca}
    feats = [ee.Feature(cg[n].intersection(kgeom, MAXERR), {'rid': 'K_' + n}) for n in sorted(ca)]
    feats.append(ee.Feature(kgeom, {'rid': 'K_ALL'}))
    feats.append(ee.Feature(domain_geometry('balkh_khulm'), {'rid': 'BK_ALL'}))
    h = ee.FeatureCollection(H12)
    for f in ['station_delineation_hybas12.json', 'station_delineation_hybas12_neespi.json']:
        for s in json.load(open(os.path.join(VDIR, f)))['stations']:
            if s['UP_AREA_km2'] <= 0 or not s['in_main_bas']:
                continue
            g = h.filter(ee.Filter.inList('HYBAS_ID', s['ids'])).geometry(MAXERR)
            feats.append(ee.Feature(g, {'rid': 'S_' + s['CODE']}))
            if s['CODE'] in BANK_STATIONS:
                for c3, n in [('AFG', 'Afghanistan'), ('TJK', 'Tajikistan')]:
                    feats.append(ee.Feature(g.intersection(cg[n], MAXERR), {'rid': f'B_{s["CODE"]}_{c3}'}))
    return ee.FeatureCollection(feats)

def secs_in_month(img):
    d = ee.Date(img.get('system:time_start'))
    return d.advance(1, 'month').difference(d, 'second')

def flux_month(bands):  # kg m-2 s-1 monthly mean -> m per month
    return lambda img: img.select(bands).reduce(ee.Reducer.sum()).multiply(secs_in_month(img)).divide(1000)

DS = {
  # name: asset, image->depth(m) function, annual reducer, n expected images per year (None = not checked), years
  'FLDAS': dict(asset='NASA/FLDAS/NOAH01/C/GL/M/V001', f=flux_month(['Qs_tavg', 'Qsb_tavg']), y0=1982, y1=2025, kind='runoff'),
  'GLDAS20': dict(asset='NASA/GLDAS/V20/NOAH/G025/T3H', f=lambda i: i.select(['Qs_acc', 'Qsb_acc']).reduce(ee.Reducer.sum()).divide(1000), y0=1950, y1=2014, kind='runoff'),
  'GLDAS21': dict(asset='NASA/GLDAS/V021/NOAH/G025/T3H', f=lambda i: i.select(['Qs_acc', 'Qsb_acc']).reduce(ee.Reducer.sum()).divide(1000), y0=2000, y1=2025, kind='runoff'),
  'GLDAS22': dict(asset='NASA/GLDAS/V022/CLSM/G025/DA1D', f=lambda i: i.select(['Qs_tavg', 'Qsb_tavg']).reduce(ee.Reducer.sum()).multiply(86400 / 1000), y0=2004, y1=2025, kind='runoff'),
  'CHIRPS_P': dict(asset='UCSB-CHG/CHIRPS/PENTAD', f=lambda i: i.select('precipitation').divide(1000), y0=1981, y1=2025, kind='precip'),
  'MOD16_ET': dict(asset='MODIS/061/MOD16A2GF', f=lambda i: i.select('ET').updateMask(i.select('ET').lt(32700)).multiply(0.1 / 1000), y0=2001, y1=2025, kind='et', scale=1000),
  'PML22_ET': dict(asset='projects/pml_evapotranspiration/PML/OUTPUT/PML_V22a', f=None, y0=2001, y1=2024, kind='et', scale=1000),
  'ERA5L_P': dict(asset='ECMWF/ERA5_LAND/MONTHLY_AGGR', f=lambda i: i.select('total_precipitation_sum'), y0=1951, y1=2025, kind='precip'),
  'ERA5L_RO': dict(asset='ECMWF/ERA5_LAND/MONTHLY_AGGR', f=lambda i: i.select('runoff_sum'), y0=1951, y1=2025, kind='runoff'),
  'ERA5L_SM': dict(asset='ECMWF/ERA5_LAND/MONTHLY_AGGR', f=lambda i: i.select('snowmelt_sum'), y0=1991, y1=2020, kind='snowmelt'),
  'TC_RO': dict(asset='IDAHO_EPSCOR/TERRACLIMATE', f=lambda i: i.select('ro').divide(1000), y0=1958, y1=2024, kind='runoff'),
  'MOD10A1_SCF': dict(asset='MODIS/061/MOD10A1', f=None, y0=2001, y1=2020, kind='snow', scale=1000),
}

def pml_depth(img):  # PML-V2.2a 8-day images, ET stored as int mm/day x100: multiply by the days the composite covers (8, less at year end)
    d = ee.Date(img.get('system:time_start'))
    yend = ee.Date.fromYMD(d.get('year').add(1), 1, 1)
    days = ee.Number(yend.difference(d, 'day')).min(8)
    return img.select('ET').multiply(0.01).multiply(days).divide(1000)  # scale 0.01 per EE catalog

def annual_image(name, cfg, year):
    ic = ee.ImageCollection(cfg['asset']).filterDate(f'{year}-01-01', f'{year + 1}-01-01')
    if name == 'MOD10A1_SCF':  # annual mean daily snow-cover fraction over valid (cloud-free, daytime) observations
        sc = ic.select('NDSI_Snow_Cover').map(lambda i: i.updateMask(i.lte(100)).divide(100))
        img = sc.mean().rename('value')
        nval = sc.count().rename('n_valid_days')
        return ic, ee.Image.cat([img, nval]), ee.Image(ic.first()).select('NDSI_Snow_Cover').projection()
    f = pml_depth if name == 'PML22_ET' else cfg['f']
    first = ee.Image(ic.first())
    proj = first.select('ET' if name == 'PML22_ET' else 0).projection()
    return ic, ic.map(f).sum().rename('value'), proj

def year_job(name, cfg, year, regs):
    ic, img, proj = annual_image(name, cfg, year)
    n = ic.size().getInfo()
    area = ee.Image.pixelArea()
    v = img.select('value')
    if name == 'MOD10A1_SCF':
        stack = ee.Image.cat([v.multiply(area).divide(1e6).rename('snow_area_km2'), area.updateMask(v.mask()).divide(1e6).rename('valid_area_km2'),
                              img.select('n_valid_days').multiply(area).divide(1e6).rename('valid_days_x_km2')])
    else:
        stack = ee.Image.cat([v.multiply(area).divide(1e9).rename('volume_km3'), area.updateMask(v.mask()).divide(1e6).rename('valid_area_km2'),
                              area.divide(1e6).rename('total_area_km2')])
    kw = dict(collection=regs, reducer=ee.Reducer.sum(), tileScale=4)
    if 'scale' in cfg:
        kw.update(crs=proj.crs(), scale=cfg['scale'])
    else:
        kw.update(crs=proj)
    red = stack.reduceRegions(**kw).map(lambda f: ee.Feature(None, f.toDictionary()))
    t = time.time()
    rows = [f['properties'] for f in red.getInfo()['features']]
    return dict(dataset=name, asset=cfg['asset'], year=year, n_images=n, n_rows=len(rows), seconds=round(time.time() - t, 1),
                kind=cfg['kind'], scale=cfg.get('scale', 'native'), retrieved_utc=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), rows=rows)

def cmd_areas(a):
    init()
    fc = regions().map(lambda f: ee.Feature(None, {'rid': f.get('rid'), 'area_km2': f.geometry().area(MAXERR).divide(1e6)}))
    t = time.time(); info = fc.getInfo()
    out = {f['properties']['rid']: round(f['properties']['area_km2'], 2) for f in info['features']}
    wjson(os.path.join(XOUT, 'region_areas.json'), dict(run_utc=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), seconds=round(time.time() - t, 1), areas_km2=out))
    log('regions', len(out), 'seconds', round(time.time() - t, 1))

def cmd_run(a):
    init()
    os.makedirs(CKPT, exist_ok=True)
    regs = regions()
    jobs = []
    for name in a.datasets:
        cfg = DS[name]
        for y in range(cfg['y0'], cfg['y1'] + 1):
            p = os.path.join(CKPT, f'{name}_{y}.json')
            if os.path.exists(p) and json.load(open(p)).get('n_rows', 0) > 0:
                continue
            jobs.append((name, cfg, y, p))
    log('jobs', len(jobs))
    def run(j):
        name, cfg, y, p = j
        for att in range(5):
            try:
                r = year_job(name, cfg, y, regs); wjson(p, r)
                return f'{name} {y}: {r["n_images"]} images {r["n_rows"]} rows {r["seconds"]} s'
            except Exception as e:
                log(f'{name} {y} attempt {att + 1} failed: {type(e).__name__}: {str(e)[:200]}'); time.sleep(15 * (att + 1))
        return f'{name} {y}: FAILED'
    with cf.ThreadPoolExecutor(max_workers=a.workers) as ex:
        for m in ex.map(run, jobs):
            log(m)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['areas', 'run'])
    ap.add_argument('--datasets', nargs='+', default=list(DS)); ap.add_argument('--workers', type=int, default=4)
    a = ap.parse_args(); globals()['cmd_' + a.cmd](a)
