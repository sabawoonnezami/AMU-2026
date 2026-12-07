"""Shared helpers for the Qosh Tepa satellite watch (SCREENING). Uses Earth Engine project amu-2026."""
import ee, os, json, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'processed', 'qosh_tepa')
MAPS = os.path.join(ROOT, 'maps', 'qosh_tepa')
os.makedirs(OUT, exist_ok=True); os.makedirs(MAPS, exist_ok=True)

def init():
    ee.Initialize(project='amu-2026')

S2 = 'COPERNICUS/S2_SR_HARMONIZED'
CLOUD = 'COPERNICUS/S2_CLOUD_PROBABILITY'

def s2_masked(region, start, end, cloud_max=60, prob=40):
    """Sentinel-2 SR with s2cloudprobability + SCL masking. Bands scaled to reflectance 0-1."""
    col = (ee.ImageCollection(S2).filterBounds(region).filterDate(start, end)
           .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', cloud_max)))
    cp = ee.ImageCollection(CLOUD).filterBounds(region).filterDate(start, end)
    j = ee.Join.saveFirst('cp').apply(col, cp, ee.Filter.equals(leftField='system:index', rightField='system:index'))
    def mk(im):
        im = ee.Image(im)
        c = ee.Image(im.get('cp'))
        m = ee.Image(ee.Algorithms.If(c, c.select('probability').lt(prob), ee.Image(1)))
        scl = im.select('SCL')
        m = m.And(scl.neq(3)).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10)).And(scl.neq(1))
        r = im.select(['B2','B3','B4','B8','B11','B12']).divide(10000).updateMask(m)
        ndvi = r.normalizedDifference(['B8','B4']).rename('NDVI')
        mndwi = r.normalizedDifference(['B3','B11']).rename('MNDWI')
        ndwi = r.normalizedDifference(['B3','B8']).rename('NDWI')
        return r.addBands([ndvi, mndwi, ndwi]).copyProperties(im, ['system:time_start'])
    return ee.ImageCollection(j).map(mk)

def thumb(img, region, vis, path, dims=1400):
    p = dict(vis); p.update(region=region, dimensions=dims, format='png')
    url = img.getThumbURL(p)
    urllib.request.urlretrieve(url, path)
    return path

def s2_simple(region, start, end):
    """Median Sentinel-2 SR composite (reflectance 0-1) using SCL masking only (desert, few clouds)."""
    def f(im):
        scl = im.select('SCL'); ok = scl.neq(1).And(scl.neq(3)).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10))
        return im.select(['B2','B3','B4','B8','B11']).divide(10000).updateMask(ok)
    return ee.ImageCollection(S2).filterBounds(region).filterDate(start, end).map(f).median()
