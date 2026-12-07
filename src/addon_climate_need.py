"""REM-9 analyses 4 and 5b: drought frequency (SPI) and reanalysis/satellite precipitation and runoff trends, plus
need/vulnerability tables (population, renewable water per capita, IPC). SCREENING.
Inputs: data/processed/addon/checkpoints/climate_*.json, pop_*.json (from src/addon_gee.py).
Outputs (data/processed/addon/): climate_annual_regions.csv, climate_trends.csv, spi_drought_frequency.csv,
 population_basin.csv, population_provinces.csv, need_vulnerability.csv, ipc_north_afghanistan.csv
SPI: McKee et al. (1993), gamma fit per calendar month on baseline 1991-2020; SPI-12 (December value = calendar-year)
and SPI-12 ending September (hydrological year Oct-Sep). Drought month: SPI-12 <= -1.0; severe <= -1.5.
"""
import csv, glob, json, os
import numpy as np
from addon_stats import spi, trend

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'processed', 'addon')
CK = os.path.join(OUT, 'checkpoints')
REG_MAIN = ['kerki_Afghanistan', 'kerki_Tajikistan', 'kerki_Kyrgyzstan', 'kerki_Uzbekistan', 'kerki_Turkmenistan', 'kerki_ALL',
            'AF_kokcha', 'AF_kunduz', 'AF_rest', 'AF_balkh_khulm', 'AF_sarepul', 'domainA_Uzbekistan', 'domainA_Turkmenistan', 'domainA_ALL']

def wcsv(name, rows):
    with open(os.path.join(OUT, name), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

def load_climate(src):
    data = {}
    area = {}
    for p in sorted(glob.glob(os.path.join(CK, f'climate_{src}_*.json'))):
        for r in json.load(open(p))['rows']:
            if r['value'] is None or r['value'] < -1000:
                continue
            data.setdefault((r['region'], r['var']), {})[(r['year'], r['month'])] = r['value']
            area[r['region']] = r['area_km2']
    return data, area

def climate():
    trows, arows, srows = [], [], []
    for src, y0, y1 in (('ERA5L', 1950, 2025), ('CHIRPS', 1981, 2025)):
        data, area = load_climate(src)
        for reg in REG_MAIN:
            for var in ('precip_mm', 'runoff_mm'):
                d = data.get((reg, var))
                if not d:
                    continue
                years = [y for y in range(y0, y1 + 1) if all((y, m) in d for m in range(1, 13))]
                ann = np.array([sum(d[(y, m)] for m in range(1, 13)) for y in years])
                for y, v in zip(years, ann):
                    arows.append(dict(source=src, region=reg, var=var, year=y, annual_mm=round(v, 2), annual_km3=round(v * area[reg] / 1e6, 4)))
                for a, b in ((y0, y1), (1991, 2025), (1950, 1990)):
                    sel = np.array([(a <= y <= b) for y in years])
                    if sel.sum() < 15:
                        continue
                    yy = np.array(years)[sel]; vv = ann[sel]
                    t = trend(vv, yy)
                    trows.append(dict(source=src, region=reg, var=var, period=f'{yy.min()}-{yy.max()}', n_years=int(sel.sum()),
                                      mean_mm=round(vv.mean(), 1), mean_km3=round(vv.mean() * area[reg] / 1e6, 3),
                                      sen_mm_per_decade=round(10 * t['sen_slope'], 2), sen_pct_per_decade=round(1000 * t['sen_slope'] / vv.mean(), 2),
                                      sen_lo95_pct=round(1000 * t['sen_lo95'] / vv.mean(), 2), sen_hi95_pct=round(1000 * t['sen_hi95'] / vv.mean(), 2),
                                      mk_Z=round(t['Z'], 3), mk_p=round(t['p'], 4), lag1_r=round(t['r1'], 3), autocorr_corrected=t['corrected']))
            # SPI-12 on precipitation
            d = data.get((reg, 'precip_mm'))
            if not d:
                continue
            months = [(y, m) for y in range(y0, y1 + 1) for m in range(1, 13) if (y, m) in d]
            # keep a contiguous series from Jan y0
            ser = []
            for y in range(y0, y1 + 1):
                for m in range(1, 13):
                    ser.append(d.get((y, m), np.nan))
            ser = np.array(ser)
            last = np.where(~np.isnan(ser))[0].max()
            ser = ser[:last + 1]
            b0 = (1991 - y0) * 12; b1 = (2021 - y0) * 12
            s12 = spi(np.nan_to_num(ser, nan=np.nanmean(ser)), 12, (b0, b1))
            for (a, b) in ((y0, 1970), (1971, 1990), (1991, 2005), (2006, 2025), (1981, 2000), (2001, 2025), (y0, 2025)):
                if a < y0 or b < a:
                    continue
                i0 = (a - y0) * 12; i1 = min((b - y0 + 1) * 12, len(s12))
                seg = s12[i0:i1]
                seg = seg[~np.isnan(seg)]
                if len(seg) < 60:
                    continue
                # hydrological years Oct-Sep: SPI-12 at September
                sep = [s12[(y - y0) * 12 + 8] for y in range(max(a, y0 + 1), b + 1) if (y - y0) * 12 + 8 < len(s12)]
                sep = np.array([x for x in sep if not np.isnan(x)])
                srows.append(dict(source=src, region=reg, period=f'{a}-{b}', n_months=len(seg), pct_months_spi12_le_m1=round(100 * np.mean(seg <= -1), 1),
                                  pct_months_spi12_le_m1p5=round(100 * np.mean(seg <= -1.5), 1), n_hydro_years=len(sep),
                                  drought_hydro_years_spi12sep_le_m1=int(np.sum(sep <= -1)),
                                  drought_years_per_decade=round(10 * np.sum(sep <= -1) / max(len(sep), 1), 2)))
            # list drought hydrological years (whole record)
            for y in range(y0 + 1, y1 + 1):
                i = (y - y0) * 12 + 8
                if i < len(s12) and not np.isnan(s12[i]) and s12[i] <= -1:
                    srows.append(dict(source=src, region=reg, period=f'drought year {y - 1}/{str(y)[2:]}', n_months='', pct_months_spi12_le_m1='',
                                      pct_months_spi12_le_m1p5='', n_hydro_years='', drought_hydro_years_spi12sep_le_m1=round(float(s12[i]), 2), drought_years_per_decade=''))
    wcsv('climate_annual_regions.csv', arows); wcsv('climate_trends.csv', trows); wcsv('spi_drought_frequency.csv', srows)
    return trows, srows

def population():
    rows = []
    for ep in (2000, 2020, 2025):
        for r in [r for p in sorted(glob.glob(os.path.join(CK, f'pop_region_{ep}_*.json'))) for r in json.load(open(p))['rows']]:
            rows.append(dict(epoch=ep, region=r['region'], area_km2=round(r['area_km2'], 1), population=round(r.get('sum') or 0)))
    if rows:
        wcsv('population_basin.csv', rows)
    prow = []
    for p in sorted(glob.glob(os.path.join(CK, 'pop_gaul1_*.json'))):
        j = json.load(open(p))
        for r in j['rows']:
            prow.append(dict(epoch=j['epoch'], country=r.get('ADM0_NAME'), province=r.get('ADM1_NAME'), population=round(r.get('sum') or 0)))
    if prow:
        wcsv('population_provinces.csv', prow)
    return rows, prow

IPC = [  # IPC Afghanistan AFI analysis Sept 2025-Sept 2026 (published 16 Dec 2025), current period Sep-Oct 2025 and first projection Nov 2025-Mar 2026
 ('Badakhshan', 1679524, 671809, 40, 755786, 45), ('Takhar', 1567762, 548717, 35, 627105, 40), ('Takhar Urban', 291826, 87548, 30, 116730, 40),
 ('Kunduz', 1228119, 307030, 25, 368436, 30), ('Kunduz Urban', 208061, 52015, 25, 62418, 30), ('Baghlan', 1718799, 601580, 35, 773460, 45),
 ('Baghlan Urban', 244282, 73285, 30, 97713, 40), ('Balkh', 1427410, 570964, 40, 713705, 50), ('Balkh Urban', 1009927, 302978, 30, 403971, 40),
 ('Samangan', 662519, 231882, 35, 331260, 50), ('Jawzjan', 573879, 286940, 50, 315634, 55), ('Jawzjan Urban', 164589, 49376, 30, 65836, 40),
 ('Faryab', 1641583, 820791, 50, 984950, 60), ('Faryab Urban', 184217, 82898, 45, 101320, 55), ('Sar-e-Pul', 868072, 347229, 40, 434036, 50),
 ('Bamyan', 515909, 180568, 35, 232159, 45)]

def ipc():
    rows = [dict(domain=a, population_analysed=b, phase3plus_SepOct2025=c, pct_SepOct2025=d, phase3plus_NovMar2026=e, pct_NovMar2026=f,
                 source='IPC Afghanistan Acute Food Insecurity Analysis Sept 2025-Sept 2026, published 16 Dec 2025 (fscluster.org PDF)') for a, b, c, d, e, f in IPC]
    tot = [sum(r[k] for r in rows) for k in ('population_analysed', 'phase3plus_SepOct2025', 'phase3plus_NovMar2026')]
    rows.append(dict(domain='TOTAL 9 northern provinces + Bamyan (incl. urban domains)', population_analysed=tot[0], phase3plus_SepOct2025=tot[1],
                     pct_SepOct2025=round(100 * tot[1] / tot[0], 1), phase3plus_NovMar2026=tot[2], pct_NovMar2026=round(100 * tot[2] / tot[0], 1), source='derived sum'))
    rows.append(dict(domain='National (all 47 domains)', population_analysed=48595631, phase3plus_SepOct2025=13775635, pct_SepOct2025=28,
                     phase3plus_NovMar2026=17413000, pct_NovMar2026=36, source='same report (national totals; projection rounded as published 17.4M)'))
    wcsv('ipc_north_afghanistan.csv', rows)
    return rows

def need(srows):
    inp = {}
    for r in csv.DictReader(open(os.path.join(OUT, 'fairshare_inputs.csv'))):
        inp.setdefault(r['criterion'], {})[r['country']] = float(r['value'])
    wdi = {'Afghanistan': dict(irwr_pc=1161.9, stress=54.76, undern=27.8), 'Kyrgyzstan': dict(irwr_pc=7014.8, stress=50.04, undern=4.8),
           'Tajikistan': dict(irwr_pc=6232.4, stress=69.94, undern=8.0), 'Turkmenistan': dict(irwr_pc=194.3, stress=135.21, undern=4.1),
           'Uzbekistan': dict(irwr_pc=467.7, stress=123.03, undern=2.5)}
    rows = []
    for c in ('Afghanistan', 'Kyrgyzstan', 'Tajikistan', 'Turkmenistan', 'Uzbekistan'):
        spi = [r for r in srows if r['source'] == 'ERA5L' and r['region'] == f'kerki_{c}' and r['period'] in ('2001-2025', '1950-2025')]
        sp = {r['period']: r for r in spi}
        pt, pp = inp['basin_population_GHSL2020'][c], inp['basin_population_provinces2020'][c]
        rows.append(dict(country=c, basin_pop_topographic_2020=round(pt), basin_pop_amu_provinces_2020=round(pp),
                         national_pop_ghsl_2020=round(inp['ghsl_national_population_2020'][c]),
                         amu_generation_FAO_km3=inp['contribution_FAO2012'][c], amu_generation_ERA5L_kerki_km3=round(inp['contribution_ERA5L_kerki'][c], 2),
                         amu_generation_FAO_m3_per_basin_person_prov=round(inp['contribution_FAO2012'][c] * 1e9 / pp) if pp > 1e5 else '',
                         existing_use_protocol566_km3=inp['existing_use_Protocol566'][c],
                         existing_use_m3_per_basin_person_prov=round(inp['existing_use_Protocol566'][c] * 1e9 / pp) if pp > 1e5 else '',
                         national_irwr_m3_per_person_WDI2022=wdi[c]['irwr_pc'], water_stress_pct_WDI2022=wdi[c]['stress'], undernourishment_pct_WDI2024=wdi[c]['undern'],
                         spi12_drought_month_pct_2001_2025_kerki_part=sp.get('2001-2025', {}).get('pct_months_spi12_le_m1', ''),
                         spi12_drought_month_pct_1950_2025_kerki_part=sp.get('1950-2025', {}).get('pct_months_spi12_le_m1', '')))
    wcsv('need_vulnerability.csv', rows)
    return rows

if __name__ == '__main__':
    t, s = climate()
    for r in t:
        if r['region'] in ('kerki_ALL', 'kerki_Afghanistan', 'kerki_Tajikistan', 'AF_kunduz', 'AF_kokcha'):
            print('TREND', r['source'], r['region'], r['var'], r['period'], r['mean_km3'], r['sen_pct_per_decade'], r['mk_p'])
    for r in s:
        if r['region'] in ('kerki_ALL', 'kerki_Afghanistan', 'AF_rest', 'kerki_Tajikistan') and not r['period'].startswith('drought'):
            print('SPI', r)
    population(); ipc()
    if os.path.exists(os.path.join(OUT, 'fairshare_inputs.csv')):
        for r in need(s):
            print('NEED', r)
