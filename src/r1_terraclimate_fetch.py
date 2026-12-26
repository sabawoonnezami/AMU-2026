"""R1: fetch TerraClimate monthly runoff (variable q, mm) for the Amu Darya region, 1991-2020,
by OPeNDAP subset from the Northwest Knowledge Network THREDDS server (public, no login).
NOTE: the files served there are TerraClimate v1.1 (CHELSA/CRU TS4.09/ERA5); the study's GEE asset
IDAHO_EPSCOR/TERRACLIMATE is the earlier WorldClim/CRU TS4.0/JRA-55 version. Agreement is checked in r1_zonal.py.
Raw subsets are cached outside the repository (/workspace/r1_rasters) and are not committed.
Run: /workspace/r1_nc_venv/bin/python src/r1_terraclimate_fetch.py"""
import os, time
import numpy as np, xarray as xr
CACHE = '/workspace/r1_rasters'
os.makedirs(CACHE, exist_ok=True)
BASE = 'https://thredds.northwestknowledge.net/thredds/dodsC/TERRACLIMATE_ALL/data/TerraClimate_q_{y}.nc'
for y in range(1991, 2021):
    out = f'{CACHE}/tc_q_{y}_amu.nc'
    if os.path.exists(out):
        continue
    for att in range(4):
        try:
            d = xr.open_dataset(BASE.format(y=y))
            lat, lon = d.lat.values, d.lon.values
            ila = np.where((lat > 30) & (lat < 45))[0]; ilo = np.where((lon > 55) & (lon < 80))[0]
            s = d['q'].isel(lat=slice(ila.min(), ila.max() + 1), lon=slice(ilo.min(), ilo.max() + 1)).load()
            s.attrs['source_url'] = BASE.format(y=y)
            s.attrs['version'] = d.attrs.get('version', '')
            s.to_netcdf(out)
            print(y, s.shape, d.attrs.get('version', ''), flush=True)
            break
        except Exception as e:
            print(y, 'attempt', att + 1, type(e).__name__, str(e)[:200], flush=True); time.sleep(10 * (att + 1))
