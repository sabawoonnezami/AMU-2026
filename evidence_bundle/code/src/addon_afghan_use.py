"""REM-9 analysis 1: Afghanistan's current use vs contribution (SCREENING).
Inputs: data/processed/addon/checkpoints/cropland_*.json, ndvi_summer_*.json (src/addon_gee.py); afghan_use_sources.csv;
        data/processed/national_runoff_summary_screening.csv.
Outputs: afghan_cropland_series.csv, afghan_cropland_static.csv, afghan_irrigated_proxy_trend.csv, afghan_use_vs_contribution.csv
'Irrigated proxy' = area (km2) where the June-September maximum MODIS NDVI (MOD13Q1, 250 m) >= threshold, inside an agricultural
mask (MODIS MCD12Q1 cropland/mosaic in any year 2001-2025 OR GFSAD1000 crop classes) and below 2,500 m, excluding water (JRC GSW
occurrence >= 50%). In the arid lowlands rainfed wheat has senesced by June, so summer greenness mostly indicates irrigation;
in wet years some highland rainfed crops/pasture stay green, so dry-year values are the cleaner irrigated estimate. Not validated
against field data.
"""
import csv, glob, json, os
import numpy as np
from addon_stats import trend

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'processed', 'addon')
CK = os.path.join(OUT, 'checkpoints')
REG = ['AF_kerki', 'AF_kokcha', 'AF_kunduz', 'AF_rest', 'AF_balkh_khulm', 'AF_sarepul']

def wcsv(name, rows):
    with open(os.path.join(OUT, name), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

def main():
    st = json.load(open(os.path.join(CK, 'cropland_static.json')))
    srows = []
    gf = {r['region']: r for r in st['gfsad1000']}
    for r in st['worldcover']:
        g = gf[r['region']]
        srows.append(dict(region=r['region'], area_km2=round(r['area_km2'], 1), worldcover2020_cropland_km2=round(r['wc2020_crop_km2'], 1),
                          worldcover2021_cropland_km2=round(r['wc2021_crop_km2'], 1), worldcover2021_cropland_below1000m_km2=round(r['wc2021_crop_below1000m_km2'], 1),
                          gfsad_irrigated_major_minor_km2=round(g['gfsad_c1_km2'] + g['gfsad_c2_km2'], 1), gfsad_rainfed_km2=round(g['gfsad_c3_km2'] + g['gfsad_c4_km2'] + g['gfsad_c5_km2'], 1)))
    wcsv('afghan_cropland_static.csv', srows)
    m = json.load(open(os.path.join(CK, 'cropland_mcd12q1.json')))
    years = [y[:4] for y in m['years']]
    ser = []
    nd = {}
    for p in sorted(glob.glob(os.path.join(CK, 'ndvi_summer_*.json'))):
        j = json.load(open(p))
        for r in j['rows']:
            nd[(r['region'], j['year'])] = r
    mrow = {r['region']: r for r in m['rows']}
    for reg in REG:
        for y in range(2001, 2026):
            r = mrow[reg]; n = nd.get((reg, y), {})
            ser.append(dict(region=reg, year=y, modis_cropland_km2=round(r.get(f'crop12_{y}', np.nan), 1) if f'crop12_{y}' in r else '',
                            modis_cropland_below1000m_km2=round(r.get(f'crop12low_{y}'), 1) if f'crop12low_{y}' in r else '',
                            **{k: round(n[k], 1) for k in sorted(n) if k.startswith('green')}))
    wcsv('afghan_cropland_series.csv', ser)
    trows = []
    for reg in REG:
        for var in ('green04_ag_km2', 'green03_ag_km2', 'green05_ag_km2', 'green04_env_km2', 'green04_low_km2', 'modis_cropland_km2'):
            pts = [(r['year'], r[var]) for r in ser if r['region'] == reg and r.get(var) not in ('', None)]
            yy = np.array([p[0] for p in pts], float); vv = np.array([p[1] for p in pts], float)
            t = trend(vv, yy)
            dry = [r[var] for r in ser if r['region'] == reg and r['year'] in (2021, 2022, 2023, 2025) and r.get(var) not in ('', None)]
            trows.append(dict(region=reg, variable=var, first=int(yy.min()), last=int(yy.max()), n=len(vv), mean_km2=round(vv.mean(), 1), min_km2=round(vv.min(), 1),
                              max_km2=round(vv.max(), 1), mean_2001_2005=round(vv[(yy >= 2001) & (yy <= 2005)].mean(), 1), mean_2021_2025=round(vv[(yy >= 2021)].mean(), 1),
                              mean_dry_years_2021_23_25=round(np.mean(dry), 1) if dry else '', sen_km2_per_yr=round(t['sen_slope'], 2), sen_pct_per_decade=round(1000 * t['sen_slope'] / vv.mean(), 2),
                              mk_p=round(t['p'], 4)))
    wcsv('afghan_irrigated_proxy_trend.csv', trows)
    # use vs contribution
    get = lambda r, v: [t for t in trows if t['region'] == r and t['variable'] == v][0]
    irr_kerki_ex_bk = get('AF_kerki', 'green04_ag_km2')['mean_dry_years_2021_23_25'] - get('AF_balkh_khulm', 'green04_ag_km2')['mean_dry_years_2021_23_25']
    ha = irr_kerki_ex_bk * 100
    contrib = {'FAO 2012 (Afghanistan IRSWR to Amu)': 11.70, 'Project ERA5-Land Kerki 1991-2020 excl. Balkh/Khulm (screening)': 26.4992 - 0.9878,
               'Project TerraClimate Kerki 1991-2020 excl. Balkh/Khulm (screening)': 30.2445 - 1.5326}
    uses = {'Protocol 566 assumed (1987)': 2.1, 'CFTNI 2024 current': 2.5, 'Ahmad & Wasiq 1980s diversion': 5.0,
            f'Satellite proxy {ha / 1000:.0f} kha x 13,000 m3/ha gross (WB duty)': ha * 13000 / 1e9,
            f'Satellite proxy {ha / 1000:.0f} kha x 10,000 m3/ha gross (assumption)': ha * 10000 / 1e9,
            f'Satellite proxy {ha / 1000:.0f} kha x 5,200 m3/ha field application (WB)': ha * 5200 / 1e9}
    urows = []
    for un, u in uses.items():
        for cn, c in contrib.items():
            urows.append(dict(use_estimate=un, use_km3=round(u, 2), contribution_estimate=cn, contribution_km3=round(c, 2), use_pct_of_contribution=round(100 * u / c, 1),
                              unused_km3=round(c - u, 2)))
    wcsv('afghan_use_vs_contribution.csv', urows)
    print('irrigated proxy Kerki excl B/K dry years km2', irr_kerki_ex_bk)
    for t in trows:
        if t['variable'] in ('green04_ag_km2', 'modis_cropland_km2'):
            print(t)
    for u in urows:
        print(u['use_estimate'][:55], u['use_km3'], '|', u['contribution_estimate'][:28], u['contribution_km3'], u['use_pct_of_contribution'])

if __name__ == '__main__':
    main()
