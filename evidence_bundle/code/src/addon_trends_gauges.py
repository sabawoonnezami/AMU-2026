"""REM-9 analysis 5a: long-term trends in observed annual discharge (NEESPI monthly; CA-discharge v1.0 monthly).
Inputs (gitignored raw): data/raw/neespi/*.csv, data/raw/derived_CA-discharge_monthly_amu.csv, data/raw/CA-discharge.gpkg
Outputs: data/processed/addon/gauge_trends.csv, gauge_annual_series.csv (derived annual means, m3/s and km3/yr),
         gauge_lowflow_years.csv. Only calendar years with 12 valid months are used.
Observed flows are NOT naturalised: abstractions and Nurek (1972-) regulation affect lower Vakhsh, Kerki and downstream gauges."""
import csv, json, os, sqlite3, glob
import numpy as np
from addon_stats import trend

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'data', 'raw')
OUT = os.path.join(ROOT, 'data', 'processed', 'addon')
SEC_YR = 365.25 * 86400 / 1e9
REGULATED = {'17011': 'Kerki: upstream abstractions (Vakhsh/Panj/Surkhandarya irrigation) and Nurek (1972-)',
             '17026': 'Chatly (lower Amu): heavy abstraction', '17014': 'Chardzhou: abstraction',
             '17089': 'Vakhsh Tutkaul: below Nurek (1972-)', '17187': 'Surkhandarya: irrigation', '17193': 'Surkhandarya: irrigation; reservoir',
             '17403': 'below South Surkhan reservoir'}

def annual_from_monthly(rows):
    by = {}
    for y, m, q in rows:
        if q is None or q < 0 or np.isnan(q):
            continue
        by.setdefault(y, {})[m] = q
    return {y: float(np.mean(list(v.values()))) for y, v in by.items() if len(v) == 12}

def load_neespi():
    meta = {m['id']: m for m in json.load(open(os.path.join(ROOT, 'data', 'processed', 'validation', 'neespi_station_meta.json')))}
    out = {}
    for f in sorted(glob.glob(os.path.join(RAW, 'neespi', 'neespi_*_monthly.csv'))):
        sid = os.path.basename(f).split('_')[1]
        rows = []
        for r in csv.DictReader(open(f), delimiter='\t'):
            try:
                rows.append((int(r['Date'][:4]), int(r['Date'][5:7]), float(r['Data'])))
            except Exception:
                pass
        out['NEESPI_' + sid] = dict(name=meta.get(sid, {}).get('name', sid), source='NEESPI/UNH (Bodo 2000 R-ArcticNET-derived)', annual=annual_from_monthly(rows), code=sid)
    return out

def load_ca():
    con = sqlite3.connect(os.path.join(RAW, 'CA-discharge.gpkg'))
    names = {r[0]: (r[1], r[2], r[3]) for r in con.execute('select CODE, NAME_ENG, COUNTRY, BASIN from gauges')}
    rows = {}
    for r in csv.DictReader(open(os.path.join(RAW, 'derived_CA-discharge_monthly_amu.csv'))):
        if r['complete'] != 'True':
            continue
        rows.setdefault(r['CODE'], []).append((int(r['month'][:4]), int(r['month'][5:7]), float(r['q_m3s'])))
    out = {}
    for code, rr in rows.items():
        ann = annual_from_monthly(rr)
        if len(ann) >= 30:
            n = names.get(code, (code, '', ''))
            out['CA_' + code] = dict(name=f'{n[0]} ({n[1]}, {n[2]})', source='CA-discharge v1.0 (Zenodo 10.5281/zenodo.8147591)', annual=ann, code=code)
    return out

def main():
    os.makedirs(OUT, exist_ok=True)
    series = {**load_neespi(), **load_ca()}
    trows, arows, lrows = [], [], []
    for key, s in series.items():
        ann = s['annual']
        if len(ann) < 15:
            continue
        yrs = np.array(sorted(ann)); q = np.array([ann[y] for y in yrs])
        for y, v in zip(yrs, q):
            arows.append(dict(series=key, year=int(y), q_m3s=round(v, 3), km3_per_yr=round(v * SEC_YR, 4)))
        periods = [('full', yrs.min(), yrs.max())]
        if s['code'] == '17011':
            periods += [('1936-1960 (pre-major-expansion)', 1936, 1960), ('1961-1985', 1961, 1985)]
        for lab, a, b in periods:
            sel = (yrs >= a) & (yrs <= b)
            if sel.sum() < 10:
                continue
            t = trend(q[sel], yrs[sel])
            mean = q[sel].mean()
            trows.append(dict(series=key, name=s['name'], source=s['source'], period=lab, first=int(yrs[sel].min()), last=int(yrs[sel].max()),
                              n_years=int(sel.sum()), mean_m3s=round(mean, 2), mean_km3=round(mean * SEC_YR, 3),
                              sen_m3s_per_decade=round(10 * t['sen_slope'], 3), sen_pct_per_decade=round(1000 * t['sen_slope'] / mean, 2),
                              sen_lo95_pct_dec=round(1000 * t['sen_lo95'] / mean, 2), sen_hi95_pct_dec=round(1000 * t['sen_hi95'] / mean, 2),
                              mk_Z=round(t['Z'], 3), mk_p=round(t['p'], 4), lag1_r=round(t['r1'], 3), autocorr_corrected=t['corrected'],
                              regulated_or_abstracted=REGULATED.get(s['code'], 'not classified (no known major regulation at the gauge; not verified)')))
        # low-flow years: annual mean below the 20th percentile of the record; count per decade
        p20 = np.percentile(q, 20)
        for dec in range(int(yrs.min()) // 10 * 10, int(yrs.max()) + 1, 10):
            sel = (yrs >= dec) & (yrs < dec + 10)
            if sel.sum() == 0:
                continue
            lrows.append(dict(series=key, decade=f'{dec}s', n_years=int(sel.sum()), n_low_years=int((q[sel] < p20).sum()), p20_threshold_m3s=round(p20, 2)))
    for name, rows in (('gauge_trends.csv', trows), ('gauge_annual_series.csv', arows), ('gauge_lowflow_years.csv', lrows)):
        with open(os.path.join(OUT, name), 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader(); w.writerows(rows)
    for r in trows:
        print(r['series'], r['name'][:40], r['period'], r['first'], r['last'], r['n_years'], r['mean_km3'], r['sen_pct_per_decade'], r['mk_p'], r['regulated_or_abstracted'][:30])

if __name__ == '__main__':
    main()
