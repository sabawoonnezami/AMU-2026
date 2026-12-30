"""AMU-2026: validation against GRDC daily discharge (GRDC request 92084, files generated 7 December 2026).

Run:  /workspace/gee-venv/bin/python src/grdc_validation.py
Input (raw, gitignored, never committed or redistributed): data/raw/grdc/grdc_92084/*_Q_Day.Cmd.txt, stationbasins.geojson
Other inputs: data/raw/neespi/neespi_17011_monthly.csv (Kerki, for the cross-check), data/raw/derived_CA-discharge_monthly_amu.csv
(CA-discharge v1.0, CC-BY-4.0), data/processed/validation/station_delineation_hybas12*.json and checkpoints/*.json
(ERA5-Land and TerraClimate monthly runoff over HydroBASINS level-12 gauge catchments, from src/gee_station_validation.py).
Outputs (derived statistics only; GRDC credited per its Terms of Use):
  data/derived/grdc_station_inventory.csv      one row per station: metadata from the file header, record period, completeness
  data/derived/grdc_annual_means.csv           calendar-year means (years with all days valid) and water-year means
  data/derived/grdc_kerki_check.csv            Kerki long-term means and trends; GRDC vs NEESPI agreement
  data/derived/grdc_model_validation.csv       ERA5-Land / TerraClimate vs GRDC: bias, NSE, KGE (monthly), annual ratio
  data/derived/grdc_afghan_contribution.csv    observed share of Afghan tributaries in Kerki flow and in gauged inflow
  data/derived/grdc_afghan_contribution_by_year.csv
  data/derived/grdc_vs_cadischarge.csv         GRDC vs CA-discharge monthly means at the shared Afghan gauges
  figures/grdc_*.png
Monthly series derived from the daily data are written to the gitignored data/raw/grdc/derived/ only.
Rules: a month is valid if at least 90% of its days are valid (not -999); its mean is the mean of the valid days. A calendar or
water year is valid only if all 12 months are valid. The inventory also reports months with every day valid (strict rule).
Observed flows are not naturalised. Nothing here is tuned to any target figure."""
import csv, glob, json, math, os, re, sys
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src'))
from addon_stats import trend

RAW = os.path.join(ROOT, 'data', 'raw', 'grdc', 'grdc_92084')
RAWDER = os.path.join(ROOT, 'data', 'raw', 'grdc', 'derived')
OUT = os.path.join(ROOT, 'data', 'derived')
FIG = os.path.join(ROOT, 'figures')
V = os.path.join(ROOT, 'data', 'processed', 'validation')
SEC_YR = 365.25 * 86400 / 1e9
REQUEST = 92084
# Proxy range for the Afghan share of (Nizhniy Pyandzh - Kokcha) flow, from the paper (Section 4.2; crosscheck/panj_bank_split_screening.csv)
PANJ_AFG_FRAC = dict(low=0.30, median=0.36, high=0.51)
PANJ_AFG_FRAC_UNROUNDED = dict(low=0.2948, median=0.3610, high=0.5141)
# Paper headline (Table 4, S1): corrected Afghan share of 1991-2020 generation above Kerki
PAPER_SHARE = (26.77, 32.34)


def parse(path):
    meta, data, in_data = {}, [], False
    with open(path, encoding='latin-1') as f:
        for line in f:
            if in_data:
                p = line.strip().split(';')
                if len(p) == 3 and p[0][:4].isdigit():
                    data.append((p[0], float(p[2])))
                continue
            if line.startswith('YYYY-MM-DD'):
                in_data = True
                continue
            m = re.match(r'#\s*([^:]+):\s*(.*)$', line.rstrip())
            if m:
                meta[m.group(1).strip()] = m.group(2).strip()
    s = pd.Series({pd.Timestamp(d): v for d, v in data}, dtype=float).sort_index() if data else pd.Series(dtype=float)
    return meta, s


def num(x):
    try:
        return float(x)
    except Exception:
        return None


def load_all():
    basins = {}
    gj = json.load(open(os.path.join(RAW, 'stationbasins.geojson')))
    for f in gj['features']:
        a = f.get('attributes') or f.get('properties')
        basins[int(a['grdc_no'])] = a
    st = {}
    for p in sorted(glob.glob(os.path.join(RAW, '*_Q_Day.Cmd.txt'))):
        meta, s = parse(p)
        no = int(meta['GRDC-No.'])
        area_key = [k for k in meta if k.startswith('Catchment area')][0]
        st[no] = dict(meta=meta, s=s, area=num(meta[area_key]), basin=basins.get(no, {}))
    return st


MIN_MONTH_FRAC = 0.9


def monthly(s, min_frac=MIN_MONTH_FRAC):
    """Monthly mean discharge (m3/s) for months with at least min_frac of days present and valid."""
    if s.empty:
        return pd.Series(dtype=float)
    valid = s.where(s > -998)
    g = valid.groupby(valid.index.to_period('M'))
    cnt, mean = g.count(), g.mean()
    ndays = pd.Series([p.days_in_month for p in mean.index], index=mean.index)
    return mean[cnt >= np.ceil(min_frac * ndays - 1e-9)]


def annual(mon, water_year=False):
    if mon.empty:
        return pd.Series(dtype=float)
    idx = mon.index
    yr = pd.Series([p.year + (1 if water_year and p.month >= 10 else 0) for p in idx], index=idx)
    days = pd.Series([p.days_in_month for p in idx], index=idx)
    g = pd.DataFrame(dict(q=mon * days, d=days, yr=yr)).groupby('yr')
    n = g.size()
    a = g.q.sum() / g.d.sum()
    return a[n == 12]


def match_existing(lon, lat, area):
    """Nearest HydroBASINS-12 delineated station from earlier runs (<= 6 km, area ratio 0.8-1.25)."""
    best = None
    for f in glob.glob(os.path.join(V, 'station_delineation_hybas12*.json')):
        for s in json.load(open(f))['stations']:
            d = 6371 * math.hypot(math.radians(s['LON'] - lon) * math.cos(math.radians(lat)), math.radians(s['LAT'] - lat))
            ar = s['sub_area_sum_km2'] / area if area and s['sub_area_sum_km2'] else None
            if d <= 6 and ar and 0.8 <= ar <= 1.25 and (best is None or d < best[1]):
                best = (s['CODE'], d, ar, s['sub_area_sum_km2'])
    return best


def kge(s, o):
    r = np.corrcoef(s, o)[0, 1]; a = s.std() / o.std(); b = s.mean() / o.mean()
    return 1 - math.sqrt((r - 1) ** 2 + (a - 1) ** 2 + (b - 1) ** 2), r, a, b


def nse(s, o):
    return 1 - ((s - o) ** 2).sum() / ((o - o.mean()) ** 2).sum()


def model_monthly():
    rows = []
    for f in sorted(glob.glob(os.path.join(V, 'checkpoints', '*.json'))):
        c = json.load(open(f))
        for r in c['rows']:
            rows.append((c['dataset'], r['station'], r['date'], r['runoff_km3']))
    return pd.DataFrame(rows, columns=['dataset', 'station', 'month', 'model_km3'])


def wcsv(name, rows):
    path = os.path.join(OUT, name)
    pd.DataFrame(rows).to_csv(path, index=False, float_format='%.4f')
    print('wrote', os.path.relpath(path, ROOT), len(rows))


def main():
    os.makedirs(OUT, exist_ok=True); os.makedirs(RAWDER, exist_ok=True); os.makedirs(FIG, exist_ok=True)
    st = load_all()
    inv, ann_rows, mon_all, ann_cal, ann_wy = [], [], {}, {}, {}
    for no, d in st.items():
        m, s = d['meta'], d['s']
        lat, lon = num(m.get('Latitude (DD)')), num(m.get('Longitude (DD)'))
        valid = s[s > -998] if not s.empty else s
        mon = monthly(s); mon_all[no] = mon
        ac, aw = annual(mon), annual(mon, water_year=True); ann_cal[no], ann_wy[no] = ac, aw
        span = (valid.index.max() - valid.index.min()).days + 1 if len(valid) else 0
        mt = match_existing(lon, lat, d['area'])
        b = d['basin']
        inv.append(dict(grdc_no=no, station=m.get('Station'), river=m.get('River'), country=m.get('Country'), lat=lat, lon=lon,
                        catchment_area_km2=d['area'], basin_area_calc_km2=b.get('area_calc'), basin_quality=b.get('quality'),
                        altitude_m=num(m.get('Altitude (m ASL)')), next_downstream=m.get('Next downstream station') or None,
                        header_period=m.get('Time series', '').strip(' -') or None, n_data_lines=len(s),
                        first_valid=valid.index.min().date() if len(valid) else None, last_valid=valid.index.max().date() if len(valid) else None,
                        n_valid_days=len(valid), n_missing_flag_999=int((s <= -998).sum()) if len(s) else 0,
                        completeness_pct=round(100 * len(valid) / span, 2) if span else None,
                        n_complete_months=len(mon), n_months_all_days_valid=len(monthly(s, 1.0)), n_complete_calendar_years=len(ac), n_complete_water_years=len(aw),
                        mean_q_m3s_complete_cal_years=round(ac.mean(), 3) if len(ac) else None,
                        mean_km3_complete_cal_years=round(ac.mean() * SEC_YR, 4) if len(ac) else None,
                        matched_hybas12_station=mt[0] if mt else None, match_dist_km=round(mt[1], 2) if mt else None,
                        hybas12_area_km2=mt[3] if mt else None, owner=m.get('Owner of original data'), last_update=m.get('Last update')))
        for y, v in ac.items():
            ann_rows.append(dict(grdc_no=no, station=m.get('Station'), year_type='calendar', year=int(y), q_m3s=v, km3=v * SEC_YR))
        for y, v in aw.items():
            ann_rows.append(dict(grdc_no=no, station=m.get('Station'), year_type='water_year_oct_sep', year=int(y), q_m3s=v, km3=v * SEC_YR))
        if len(mon):  # gitignored, never committed
            mon.rename('q_m3s').to_csv(os.path.join(RAWDER, f'{no}_monthly.csv'), header=True)
    wcsv('grdc_station_inventory.csv', inv)
    wcsv('grdc_annual_means.csv', ann_rows)
    name = {no: d['meta'].get('Station') for no, d in st.items()}

    # ---------- Kerki ----------
    K = 2617110
    kc = ann_cal[K]
    nee = pd.read_csv(os.path.join(ROOT, 'data', 'raw', 'neespi', 'neespi_17011_monthly.csv'), sep='\t')
    nee = nee[nee.Data > -9000]
    nm = pd.Series(nee.Data.values, index=pd.PeriodIndex(nee.Date.str[:7], freq='M'))
    na = annual(nm)
    common = sorted(set(kc.index) & set(na.index))
    diff = (kc[common] - na[common]) / na[common] * 100
    nmc = nm.index.intersection(mon_all[K].index)
    mdiff = (mon_all[K][nmc] - nm[nmc]).abs() / nm[nmc] * 100
    krows = [dict(item='GRDC vs NEESPI annual mean, common complete years', n=len(common), years=f'{common[0]}-{common[-1]}',
                  value=round(diff.mean(), 3), unit='% mean difference (GRDC minus NEESPI)', note=f'max abs {diff.abs().max():.3f} %'),
             dict(item='GRDC vs NEESPI monthly mean, common months', n=len(nmc), years='', value=round(mdiff.median(), 3),
                  unit='% median absolute difference', note=f'95th pct {np.percentile(mdiff, 95):.3f} %')]
    for lab, a, b, sel in [('paper period, NEESPI years (1936-1985)', 1936, 1985, common),
                           ('GRDC 1936-1985', 1936, 1985, None), ('GRDC full record', 1936, 1989, None),
                           ('GRDC 1936-1960', 1936, 1960, None), ('GRDC 1961-1989', 1961, 1989, None),
                           ('GRDC 1965-1978 (Afghan gauge era)', 1965, 1978, None), ('GRDC 1986-1989 (new years)', 1986, 1989, None)]:
        q = kc[[y for y in (sel or kc.index) if a <= y <= b]]
        r = dict(item='Kerki mean annual flow, ' + lab, n=len(q), years=f'{q.index.min()}-{q.index.max()}', value=round(q.mean() * SEC_YR, 3),
                 unit='km3/yr', note=f'{q.mean():.1f} m3/s; years: {",".join(map(str, q.index))}' if len(q) < 40 else f'{q.mean():.1f} m3/s')
        krows.append(r)
        if len(q) >= 10:
            t = trend(q.values, np.array(q.index, dtype=float))
            krows.append(dict(item='Kerki trend (Sen, % of mean per decade), ' + lab, n=len(q), years=r['years'],
                              value=round(1000 * t['sen_slope'] / q.mean(), 2), unit='% per decade',
                              note=f"95% CI {1000 * t['sen_lo95'] / q.mean():.2f} to {1000 * t['sen_hi95'] / q.mean():.2f}; MK p={t['p']:.4f}"))
    for lab, yrs in (('NEESPI, all its complete years 1936-1985 (paper set)', [y for y in na.index if y <= 1985]),
                     ('NEESPI, same years as GRDC 1936-1985', [y for y in common if y <= 1985])):
        q = na[yrs]; t = trend(q.values, np.array(q.index, dtype=float))
        krows.append(dict(item='Kerki trend (Sen, % per decade), ' + lab, n=len(q), years=f'{min(yrs)}-{max(yrs)}',
                          value=round(1000 * t['sen_slope'] / q.mean(), 2), unit='% per decade',
                          note=f"mean {q.mean() * SEC_YR:.3f} km3/yr; MK p={t['p']:.4f}"))
    krows.append(dict(item='NEESPI complete years absent from GRDC complete years', n=len(set(na.index) - set(kc.index)), years='',
                      value=None, unit='', note=','.join(map(str, sorted(set(na.index) - set(kc.index))))))
    wcsv('grdc_kerki_check.csv', krows)

    # ---------- CA-discharge cross-check at shared Afghan gauges ----------
    ca = pd.read_csv(os.path.join(ROOT, 'data', 'raw', 'derived_CA-discharge_monthly_amu.csv'))
    ca = ca[ca.complete == True]
    cross = []
    for row in inv:
        code = row['matched_hybas12_station']
        if not code or not len(mon_all[row['grdc_no']]):
            continue
        c = ca[ca.CODE == code]
        if c.empty:
            continue
        cs = pd.Series(c.q_m3s.values, index=pd.PeriodIndex(c.month, freq='M'))
        g = mon_all[row['grdc_no']]
        ix = g.index.intersection(cs.index)
        if len(ix) == 0:
            continue
        rel = (g[ix] - cs[ix]) / cs[ix].replace(0, np.nan) * 100
        cross.append(dict(grdc_no=row['grdc_no'], station=row['station'], ca_code=code, n_common_months=len(ix),
                          grdc_mean_m3s=g[ix].mean(), ca_mean_m3s=cs[ix].mean(), mean_diff_pct=(g[ix].mean() / cs[ix].mean() - 1) * 100,
                          median_abs_monthly_diff_pct=rel.abs().median(), share_months_within_1pct=(rel.abs() <= 1).mean()))
    wcsv('grdc_vs_cadischarge.csv', cross)

    # ---------- model validation ----------
    mm = model_monthly()
    vrows = []
    for row in inv:
        code, no = row['matched_hybas12_station'], row['grdc_no']
        g = mon_all[no]
        if not code or not len(g):
            continue
        obs = g * pd.Series([p.days_in_month for p in g.index], index=g.index) * 86400 / 1e9
        for ds in ('ERA5-Land', 'TerraClimate'):
            md = mm[(mm.station == code) & (mm.dataset == ds)]
            if md.empty:
                continue
            ms = pd.Series(md.model_km3.values, index=pd.PeriodIndex(md.month, freq='M')).groupby(level=0).first()
            ix = obs.index.intersection(ms.index)
            if len(ix) < 24:
                continue
            o, s = obs[ix].values, ms[ix].values
            k, r, a, b = kge(s, o)
            yrs = pd.Series([p.year for p in ix], index=ix)
            yo, ys, yn = obs[ix].groupby(yrs).sum(), ms[ix].groupby(yrs).sum(), obs[ix].groupby(yrs).size()
            full = yn[yn == 12].index
            lag = ms.shift(1, freq='M'); lix = obs.index.intersection(lag.index)
            vrows.append(dict(grdc_no=no, station=row['station'], river=row['river'], country=row['country'], hybas12_station=code,
                              dataset=ds, n_months=len(ix), first=str(ix.min()), last=str(ix.max()), n_full_years=len(full),
                              obs_mean_km3=yo[full].mean() if len(full) else np.nan, model_mean_km3=ys[full].mean() if len(full) else np.nan,
                              annual_ratio_model_to_obs=ys[full].mean() / yo[full].mean() if len(full) else np.nan,
                              pbias_monthly_pct=100 * (s.sum() - o.sum()) / o.sum(), NSE_monthly=nse(s, o), KGE_monthly=k, r_monthly=r,
                              alpha=a, beta=b, KGE_monthly_lag1=kge(lag[lix].values, obs[lix].values)[0] if len(lix) >= 24 else np.nan,
                              NSE_annual=nse(ys[full].values, yo[full].values) if len(full) >= 5 else np.nan,
                              r_annual=np.corrcoef(ys[full], yo[full])[0, 1] if len(full) >= 5 else np.nan,
                              note='SCREENING: unrouted runoff generation vs observed, not naturalised, discharge'))
    wcsv('grdc_model_validation.csv', vrows)

    # ---------- Afghan contribution ----------
    def cs_annual(code):
        c = ca[ca.CODE == code]
        return annual(pd.Series(c.q_m3s.values, index=pd.PeriodIndex(c.month, freq='M')))
    KOK, KUN, CHAR, TAL = 2217200, 2217100, 2217101, 2217130
    nzp, vak, kaf = cs_annual('17047'), cs_annual('17089'), cs_annual('17137')
    sur = annual(pd.Series(*(lambda d: (d.Data.values, pd.PeriodIndex(d.Date.str[:7], freq='M')))(
        (lambda d: d[d.Data > -9000])(pd.read_csv(os.path.join(ROOT, 'data', 'raw', 'neespi', 'neespi_17189_monthly.csv'), sep='\t')))))
    A = pd.DataFrame(dict(kerki=kc, kokcha=ann_cal[KOK], kunduz_mouth=ann_cal[KUN], kunduz_chardara=ann_cal[CHAR], taluqan=ann_cal[TAL],
                          panj_nizhniy=nzp, vakhsh_tutkaul=vak, kafirnigan_tartki=kaf, surkhandarya_shurchi=sur)) * SEC_YR
    A.index.name = 'year'
    A['afg_gauged_mouth'] = A.kokcha + A.kunduz_mouth
    A['afg_gauged_upper'] = A.kokcha + A.kunduz_chardara + A.taluqan
    A['share_gauged_mouth_of_kerki_pct'] = 100 * A.afg_gauged_mouth / A.kerki
    A['share_gauged_upper_of_kerki_pct'] = 100 * A.afg_gauged_upper / A.kerki
    A['gauged_inflow_total'] = A.panj_nizhniy + A.vakhsh_tutkaul + A.kafirnigan_tartki + A.kunduz_mouth + A.surkhandarya_shurchi
    A['panj_minus_kokcha'] = A.panj_nizhniy - A.kokcha
    for k, f in PANJ_AFG_FRAC.items():
        A[f'afg_total_{k}'] = A.afg_gauged_mouth + f * A.panj_minus_kokcha
        A[f'share_total_{k}_of_inflow_pct'] = 100 * A[f'afg_total_{k}'] / A.gauged_inflow_total
        A[f'share_total_{k}_of_kerki_pct'] = 100 * A[f'afg_total_{k}'] / A.kerki
    A = A.loc[1936:1992]
    A.round(4).to_csv(os.path.join(OUT, 'grdc_afghan_contribution_by_year.csv'))
    crow = []
    def add(label, num_col, den_col, extra=''):
        sub = A[[num_col, den_col]].dropna()
        if sub.empty:
            return
        crow.append(dict(measure=label, n_years=len(sub), years=','.join(map(str, sub.index)), numerator_mean_km3=sub[num_col].mean(),
                         denominator_mean_km3=sub[den_col].mean(), share_of_means_pct=100 * sub[num_col].mean() / sub[den_col].mean(),
                         annual_share_min_pct=100 * (sub[num_col] / sub[den_col]).min(), annual_share_max_pct=100 * (sub[num_col] / sub[den_col]).max(),
                         paper_S1_range_pct=f'{PAPER_SHARE[0]}-{PAPER_SHARE[1]}', note=extra))
    add('Kokcha (Khojagar) + Kunduz (Kulukh Tepa) / Kerki', 'afg_gauged_mouth', 'kerki', 'gauged Afghan tributaries only; both depleted; Kerki depleted by upstream intakes')
    add('Kokcha + Kunduz above main use (Char Dara + Pul-i-Chugha) / Kerki', 'afg_gauged_upper', 'kerki', 'upper Kunduz gauges; still excludes Afghan Panj bank')
    add('Kokcha + Kunduz (mouth) / gauged inflow (Nizhniy Pyandzh + Tutkaul + Tartki + Kulukh Tepa + Shurchi)', 'afg_gauged_mouth', 'gauged_inflow_total', 'lower bound: no Afghan Panj bank')
    for k, f in PANJ_AFG_FRAC.items():
        add(f'Afghan total with Panj-bank fraction {f} / gauged inflow', f'afg_total_{k}', 'gauged_inflow_total', f'Panj bank = {f} x (Nizhniy Pyandzh - Kokcha), proxy from the paper')
        add(f'Afghan total with Panj-bank fraction {f} / Kerki', f'afg_total_{k}', 'kerki', 'Kerki is depleted, so this share is biased high')
    # Period-mean (non-concurrent) budget for the Afghan gauge era: each component averaged over its own complete years in
    # 1965-1977; the Panj difference uses only years in which Nizhniy Pyandzh and Kokcha are both complete. Flagged as non-concurrent.
    W = A.loc[1965:1977]
    comp = {c: (W[c].mean(), int(W[c].notna().sum())) for c in ['kokcha', 'kunduz_mouth', 'panj_nizhniy', 'vakhsh_tutkaul', 'kafirnigan_tartki', 'surkhandarya_shurchi', 'kerki']}
    pd_ = W[['panj_nizhniy', 'kokcha']].dropna()
    pmk = (pd_.panj_nizhniy - pd_.kokcha).mean()
    inflow = sum(comp[c][0] for c in ['panj_nizhniy', 'vakhsh_tutkaul', 'kafirnigan_tartki', 'kunduz_mouth', 'surkhandarya_shurchi'])
    desc = '; '.join(f'{c} {v:.2f} (n={n})' for c, (v, n) in comp.items()) + f'; Panj minus Kokcha {pmk:.2f} (n={len(pd_)}: {",".join(map(str, pd_.index))})'
    crow.append(dict(measure='PERIOD-MEAN 1965-1977, Kokcha + Kunduz (mouth) / gauged inflow', n_years=None, years='1965-1977 (non-concurrent)',
                     numerator_mean_km3=comp['kokcha'][0] + comp['kunduz_mouth'][0], denominator_mean_km3=inflow,
                     share_of_means_pct=100 * (comp['kokcha'][0] + comp['kunduz_mouth'][0]) / inflow, paper_S1_range_pct=f'{PAPER_SHARE[0]}-{PAPER_SHARE[1]}',
                     note='lower bound (no Afghan Panj bank); ' + desc))
    # Period-mean rows use the unrounded proxy fractions (0.2948 / 0.3610 / 0.5141), as Table A5(d) of the research paper does (red-team RT-03).
    for k, f in PANJ_AFG_FRAC_UNROUNDED.items():
        numer = comp['kokcha'][0] + comp['kunduz_mouth'][0] + f * pmk
        crow.append(dict(measure=f'PERIOD-MEAN 1965-1977, Afghan total (Panj-bank fraction {f:.4f}) / gauged inflow', n_years=None,
                         years='1965-1977 (non-concurrent)', numerator_mean_km3=numer, denominator_mean_km3=inflow, share_of_means_pct=100 * numer / inflow,
                         paper_S1_range_pct=f'{PAPER_SHARE[0]}-{PAPER_SHARE[1]}', note='observed, not naturalised; denominator omits ungauged areas above Kerki'))
    wcsv('grdc_afghan_contribution.csv', crow)

    # ---------- figures ----------
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    credit = f'Source: GRDC (2026), The Global Runoff Data Centre, 56068 Koblenz, Germany; request {REQUEST}. Derived annual means.'
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(kc.index, kc.values * SEC_YR, 'o-', ms=3, label='GRDC 2617110 (daily, complete years)')
    ax.plot(na.index, na.values * SEC_YR, 'x', ms=6, label='NEESPI 17011 (monthly, complete years)')
    ax.set_ylabel('Mean annual flow (km³/yr)'); ax.set_title('Amu Darya at Kerki: observed annual flow (not naturalised)')
    ax.legend(); ax.grid(alpha=.3); fig.text(.01, .01, credit, fontsize=7); fig.tight_layout(rect=(0, .04, 1, 1))
    fig.savefig(os.path.join(FIG, 'grdc_kerki_annual_flow.png'), dpi=200); plt.close(fig)
    sub = A.dropna(subset=['afg_gauged_mouth', 'kerki'])
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.bar(sub.index - .2, sub.share_gauged_mouth_of_kerki_pct, .4, label='Kokcha + Kunduz (mouth) / Kerki')
    ax.bar(sub.index + .2, sub.share_gauged_upper_of_kerki_pct.values, .4, label='Kokcha + upper Kunduz (Char Dara + Pul-i-Chugha) / Kerki')
    pm = [r for r in crow if r['measure'].startswith('PERIOD-MEAN') and 'Afghan total' in r['measure']]
    ax.axhline(pm[1]['share_of_means_pct'], color='k', ls='--', lw=1,
               label=f"1965–77 period-mean Afghan total incl. Panj bank: {pm[0]['share_of_means_pct']:.1f}–{pm[2]['share_of_means_pct']:.1f}% (median proxy {pm[1]['share_of_means_pct']:.1f}%)")
    ax.axhspan(*PAPER_SHARE, color='grey', alpha=.25, label='Paper S1 range 26.77–32.34% (1991–2020 generation)')
    ax.set_ylabel('%'); ax.set_ylim(0, 45); ax.set_title('Observed Afghan tributary shares, GRDC era (observed, not naturalised)'); ax.legend(fontsize=8); ax.grid(alpha=.3)
    fig.text(.01, .01, credit + ' Panj, Vakhsh, Kafirnigan: CA-discharge v1.0; Surkhandarya: NEESPI.', fontsize=6)
    fig.tight_layout(rect=(0, .04, 1, 1)); fig.savefig(os.path.join(FIG, 'grdc_afghan_share_by_year.png'), dpi=200); plt.close(fig)
    vd = pd.DataFrame(vrows)
    if len(vd):
        fig, ax = plt.subplots(figsize=(9, 5))
        for ds, mk in (('ERA5-Land', 'o'), ('TerraClimate', 's')):
            d = vd[(vd.dataset == ds) & vd.annual_ratio_model_to_obs.notna()]
            ax.scatter(d.obs_mean_km3, d.model_mean_km3, marker=mk, label=ds)
        lim = [0.01, max(vd.obs_mean_km3.max(), vd.model_mean_km3.max()) * 1.5]
        ax.plot(lim, lim, 'k-', lw=.8); ax.plot(lim, [l * 1.25 for l in lim], 'k:', lw=.6); ax.plot(lim, [l * .75 for l in lim], 'k:', lw=.6)
        ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlabel('Observed mean annual flow, GRDC (km³/yr)'); ax.set_ylabel('Modelled runoff generation (km³/yr)')
        ax.set_title('Gridded runoff vs GRDC gauges (same complete years; dotted ±25%)'); ax.legend(); ax.grid(alpha=.3, which='both')
        fig.text(.01, .01, credit, fontsize=7); fig.tight_layout(rect=(0, .04, 1, 1))
        fig.savefig(os.path.join(FIG, 'grdc_model_vs_observed.png'), dpi=200); plt.close(fig)
    print('done')


if __name__ == '__main__':
    main()
