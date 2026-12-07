"""Gate 7-9 groundwork (SCREENING): compare ERA5-Land / TerraClimate runoff volumes over HydroBASINS-12 gauge catchments
with observed discharge. Run with the repo .venv. Inputs: data/processed/validation/{station_delineation_hybas12*.json,
checkpoints/*.json}, data/raw/derived_CA-discharge_monthly_amu.csv (from src/export_station_candidates.py),
data/raw/neespi/neespi_<id>_monthly.csv. Outputs (derived statistics only) in data/processed/validation/."""
import glob, json, os, re
import numpy as np, pandas as pd
V = 'data/processed/validation'
LABEL = 'SCREENING (uncalibrated; modelled runoff generation vs observed, not naturalised, discharge)'

def model_monthly():
    rows = []
    for f in sorted(glob.glob(f'{V}/checkpoints/*.json')):
        c = json.load(open(f))
        for r in c['rows']:
            rows.append(dict(dataset=c['dataset'], station=r['station'], month=r['date'], model_km3=r['runoff_km3'],
                             neg_km3=r['negative_km3'], valid_area_km2=r['valid_area_km2']))
    return pd.DataFrame(rows)

def obs_monthly():
    g = pd.read_csv('data/raw/derived_CA-discharge_monthly_amu.csv')
    g = g.rename(columns={'CODE': 'station'})[['station', 'month', 'q_m3s']]; g['obs_source'] = 'CA-discharge (Zenodo 8147591)'
    n = []
    for f in glob.glob('data/raw/neespi/neespi_*_monthly.csv'):
        i = re.search(r'neespi_(\d+)_', f)[1]
        d = pd.read_csv(f, sep='\t'); d = d[d.Data > -9000]
        st = 'KERKI_17011' if i == '17011' else 'NEESPI_' + i
        n.append(pd.DataFrame(dict(station=st, month=d.Date.str[:7], q_m3s=d.Data, obs_source='UNH/NEESPI station ' + i)))
    o = pd.concat([g] + n, ignore_index=True)
    p = pd.PeriodIndex(o.month, freq='M')
    o['obs_km3'] = o.q_m3s * p.days_in_month * 86400 / 1e9
    return o

def kge(s, o):
    r = np.corrcoef(s, o)[0, 1]; a = s.std() / o.std(); b = s.mean() / o.mean()
    return 1 - np.sqrt((r - 1) ** 2 + (a - 1) ** 2 + (b - 1) ** 2), r, a, b

def nse(s, o):
    return 1 - ((s - o) ** 2).sum() / ((o - o.mean()) ** 2).sum()

def main():
    dl = {}
    for f in glob.glob(f'{V}/station_delineation_hybas12*.json'):
        for s in json.load(open(f))['stations']:
            dl[s['CODE']] = {k: v for k, v in s.items() if k != 'ids'}
    m = model_monthly(); o = obs_monthly()
    j = m.merge(o, on=['station', 'month'])
    j['year'] = j.month.str[:4].astype(int)
    out = []
    for (st, ds), d in j.groupby(['station', 'dataset']):
        d = d.sort_values('month')
        yr = d.groupby('year').agg(n=('month', 'size'), obs=('obs_km3', 'sum'), mod=('model_km3', 'sum'))
        full = yr[yr.n == 12]
        rec = dict(station=st, name=dl.get(st, {}).get('NAME_ENG'), dataset=ds, obs_source=d.obs_source.iloc[0],
                   hybas12_area_km2=dl.get(st, {}).get('sub_area_sum_km2'), ref_area_km2=dl.get(st, {}).get('gpkg_area_km2'),
                   area_ratio=dl.get(st, {}).get('area_ratio_hybas_to_gpkg'), n_months=len(d), first=d.month.iloc[0], last=d.month.iloc[-1],
                   n_full_years=len(full), years=f'{full.index.min()}-{full.index.max()}' if len(full) else None,
                   obs_mean_km3=full.obs.mean() if len(full) else np.nan, model_mean_km3=full['mod'].mean() if len(full) else np.nan,
                   obs_mean_m3s=full.obs.mean() * 1e9 / (365.25 * 86400) if len(full) else np.nan,
                   neg_months=int((d.neg_km3 < 0).sum()), label=LABEL)
        rec['bias_ratio_model_to_obs'] = rec['model_mean_km3'] / rec['obs_mean_km3'] if len(full) else np.nan
        if len(d) >= 24:
            rec['NSE_monthly'] = nse(d.model_km3.values, d.obs_km3.values)
            k, r, a, b = kge(d.model_km3.values, d.obs_km3.values)
            rec.update(KGE_monthly=k, r_monthly=r, alpha_monthly=a, beta_monthly=b)
            # one-month lag sensitivity (model leads obs by one month) - routing/storage delay check
            dd = d.set_index(pd.PeriodIndex(d.month, freq='M'))
            lag = dd.model_km3.shift(1, freq='M').to_frame().join(dd.obs_km3, how='inner').dropna()
            if len(lag) >= 24:
                rec['KGE_monthly_lag1'] = kge(lag.model_km3.values, lag.obs_km3.values)[0]
            clim = d.assign(mm=d.month.str[5:]).groupby('mm')[['model_km3', 'obs_km3']].mean()
            rec['r_mean_seasonal_cycle'] = np.corrcoef(clim.model_km3, clim.obs_km3)[0, 1]
            rec['peak_month_obs'] = clim.obs_km3.idxmax(); rec['peak_month_model'] = clim.model_km3.idxmax()
        if len(full) >= 5:
            rec['r_annual'] = np.corrcoef(full['mod'], full.obs)[0, 1]
        out.append(rec)
    res = pd.DataFrame(out)
    # present-day model climatology per station (1991-2020) for comparison with literature means
    m['year'] = m.month.str[:4].astype(int)
    cl = m[(m.year >= 1991) & (m.year <= 2020)].groupby(['station', 'dataset', 'year']).model_km3.sum().groupby(['station', 'dataset']).mean()
    res['model_mean_1991_2020_km3'] = [cl.get((s, d), np.nan) for s, d in zip(res.station, res.dataset)]
    res.to_csv(f'{V}/station_validation_metrics_screening.csv', index=False, float_format='%.4f')
    # annual pairs (derived) for plotting/review
    ann = j.groupby(['station', 'dataset', 'year']).agg(n=('month', 'size'), obs_km3=('obs_km3', 'sum'), model_km3=('model_km3', 'sum')).reset_index()
    # per-year observed values are committed only for CC-BY CA-discharge stations; UNH/NEESPI-derived years (terms not stated) stay in data/raw
    full_ann = ann[ann.n == 12].drop(columns='n').assign(label=LABEL)
    neespi = full_ann.station.str.startswith('NEESPI_') | (full_ann.station == 'KERKI_17011')
    full_ann[~neespi].to_csv(f'{V}/station_annual_pairs_screening.csv', index=False, float_format='%.4f')
    full_ann[neespi].to_csv('data/raw/derived_neespi_annual_pairs.csv', index=False, float_format='%.4f')
    # Kerki sub-periods (development of withdrawals upstream of the gauge: Karakum Canal head is upstream of Kerki)
    a = ann[(ann.station == 'KERKI_17011') & (ann.n == 12)]
    sub = []
    for lo, hi in [(1936, 1951), (1952, 1960), (1961, 1972), (1973, 1985), (1959, 1985)]:
        for ds, d in a[(a.year >= lo) & (a.year <= hi)].groupby('dataset'):
            sub.append(dict(station='KERKI_17011', period=f'{lo}-{hi}', dataset=ds, n_years=len(d), obs_mean_km3=d.obs_km3.mean(),
                            model_mean_km3=d.model_km3.mean(), ratio=d.model_km3.mean() / d.obs_km3.mean(), label=LABEL))
    o17011 = o[o.station == 'KERKI_17011'].assign(year=lambda x: x.month.str[:4].astype(int))
    oy = o17011.groupby('year').agg(n=('month', 'size'), obs=('obs_km3', 'sum'))
    oy = oy[oy.n == 12]
    for lo, hi in [(1936, 1951), (1952, 1960), (1961, 1972), (1973, 1985), (1936, 1985)]:
        d = oy[(oy.index >= lo) & (oy.index <= hi)]
        sub.append(dict(station='KERKI_17011', period=f'{lo}-{hi}', dataset='observed only', n_years=len(d), obs_mean_km3=d.obs.mean(), label=LABEL))
    sp = pd.DataFrame(sub); sp.to_csv(f'{V}/kerki_subperiods_screening.csv', index=False, float_format='%.3f')
    print(sp.to_string(float_format=lambda x: f'{x:.2f}'))
    pd.set_option('display.width', 250); pd.set_option('display.max_rows', 300)
    print(res[['station', 'name', 'dataset', 'area_ratio', 'years', 'n_full_years', 'obs_mean_km3', 'model_mean_km3', 'bias_ratio_model_to_obs',
               'NSE_monthly', 'KGE_monthly', 'KGE_monthly_lag1', 'r_annual', 'model_mean_1991_2020_km3']].to_string(float_format=lambda x: f'{x:.3f}'))

if __name__ == '__main__':
    main()
