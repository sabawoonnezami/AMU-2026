"""R3 item 10 (step 1, Earth Engine): monthly 2 m air-temperature climatology (ERA5-Land MONTHLY_AGGR, 2000-2019)
and ERA5-Land grid-cell mean elevation (GMTED2010 mean, aggregated to the ERA5-Land grid) at the centroid of every
RGI 6.0 glacier in the Kerki catchment. Used by src/r3_glacier_snow_components.py for a simple degree-day estimate of
total melt from the glacierised area (snow on glaciers + ice), which is distinct from net glacier mass loss.
Output: data/processed/r3/glacier_centroid_t2m_clim_2000_2019.csv
"""
import csv, os, time, datetime as dt
import ee
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GL = os.path.join(ROOT, 'data', 'processed', 'glacier', 'glacier_kerki_rgi6_hugonnet_per_glacier.csv')
OUT = os.path.join(ROOT, 'data', 'processed', 'r3', 'glacier_centroid_t2m_clim_2000_2019.csv')

def main():
    ee.Initialize(project='amu-2026')
    ic = ee.ImageCollection('ECMWF/ERA5_LAND/MONTHLY_AGGR').filterDate('2000-01-01', '2020-01-01').select('temperature_2m')
    n = ic.size().getInfo(); assert n == 240, n
    proj = ee.Image(ic.first()).projection()
    bands = [ic.filter(ee.Filter.calendarRange(m, m, 'month')).mean().subtract(273.15).rename(f't2m_m{m:02d}') for m in range(1, 13)]
    dem = ee.Image('USGS/GMTED2010_FULL').select('mea').reduceResolution(ee.Reducer.mean(), maxPixels=4096).reproject(proj).rename('cell_elev_m')
    img = ee.Image.cat(bands + [dem])
    rows = list(csv.DictReader(open(GL)))
    out = []
    for i in range(0, len(rows), 2500):
        chunk = rows[i:i + 2500]
        fc = ee.FeatureCollection([ee.Feature(ee.Geometry.Point([float(r['CenLon']), float(r['CenLat'])]), {'RGIId': r['RGIId']}) for r in chunk])
        t = time.time()
        res = img.sampleRegions(collection=fc, scale=proj.nominalScale(), projection=proj, geometries=False).getInfo()
        out += [f['properties'] for f in res['features']]
        print(i, len(res['features']), round(time.time() - t, 1), 's', flush=True)
    keys = ['RGIId'] + [f't2m_m{m:02d}' for m in range(1, 13)] + ['cell_elev_m']
    with open(OUT, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=keys + ['retrieved_utc']); w.writeheader()
        now = dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds')
        for r in out:
            w.writerow({**{k: r.get(k) for k in keys}, 'retrieved_utc': now})
    print('rows', len(out), 'of', len(rows))

if __name__ == '__main__':
    main()
