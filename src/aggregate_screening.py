"""AMU-2026 SCREENING aggregation of GEE checkpoints -> monthly/annual CSVs and summary tables.
Run: .venv/bin/python src/aggregate_screening.py   (needs pandas). All outputs are SCREENING (uncalibrated).
"""
import glob, json, os
import pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'data', 'processed')
LABEL = 'SCREENING (uncalibrated modelled runoff generation; not natural discharge)'
PERIODS = [(1991, 2020), (2008, 2020), (2016, 2025), (2021, 2025)]
ALL = 'ALL (whole domain)'

rows, meta = [], []
for f in sorted(glob.glob(os.path.join(P, 'checkpoints', '*.json'))):
    c = json.load(open(f))
    meta.append({k: c[k] for k in ('dataset', 'year', 'n_images', 'expected_images', 'n_rows', 'seconds', 'retrieved_utc', 'asset', 'band', 'to_metres')})
    for r in c['rows']:
        rows.append({'dataset': c['dataset'], **r})
m = pd.DataFrame(rows)
m['year'] = m.date.str[:4].astype(int); m['month'] = m.date.str[5:7].astype(int)
m['water_year'] = m.year + (m.month >= 10).astype(int)
m.insert(0, 'label', LABEL)
m = m.sort_values(['dataset', 'domain', 'country', 'date'])
cols = ['label', 'dataset', 'domain', 'country', 'region_area_km2', 'date', 'year', 'month', 'water_year',
        'runoff_km3', 'negative_km3', 'positive_km3', 'valid_area_km2']
m[cols].to_csv(os.path.join(P, 'national_runoff_monthly_screening.csv'), index=False, float_format='%.6f')
pd.DataFrame(meta).to_csv(os.path.join(P, 'checkpoint_inventory.csv'), index=False)

def annual(kind):
    g = m.groupby(['dataset', 'domain', 'country', kind]).agg(
        n_months=('runoff_km3', 'size'), runoff_km3=('runoff_km3', 'sum'), negative_km3=('negative_km3', 'sum'),
        positive_km3=('positive_km3', 'sum'), region_area_km2=('region_area_km2', 'first')).reset_index()
    g = g.rename(columns={kind: 'year'}); g['year_type'] = 'calendar' if kind == 'year' else 'water_year_Oct-Sep'
    g['complete'] = g.n_months == 12
    return g
a = pd.concat([annual('year'), annual('water_year')])
a.insert(0, 'label', LABEL)
a['runoff_mm'] = a.runoff_km3 / a.region_area_km2 * 1e6
a.to_csv(os.path.join(P, 'national_runoff_annual_screening.csv'), index=False, float_format='%.6f')

cal = a[(a.year_type == 'calendar') & a.complete]
out = []
for dom in sorted(cal.domain.unique()):
    for (y0, y1) in PERIODS:
        w = cal[(cal.domain == dom) & cal.year.between(y0, y1)]
        for ds in ['ERA5-Land', 'TerraClimate']:
            wd = w[w.dataset == ds]
            if wd.empty: continue
            years = sorted(wd.year.unique())
            tot = wd[wd.country != ALL].groupby('year').runoff_km3.sum().mean()
            for ctry, gg in wd.groupby('country'):
                out.append({'domain': dom, 'period': f'{y0}-{y1}', 'dataset': ds, 'country': ctry,
                            'years_used': f'{years[0]}-{years[-1]} (n={len(years)})',
                            'mean_annual_km3': gg.runoff_km3.mean(),
                            'share_pct': (100 * gg.runoff_km3.mean() / tot) if ctry != ALL else 100 * gg.runoff_km3.mean() / tot,
                            'mean_runoff_mm': gg.runoff_mm.mean(), 'area_km2': gg.region_area_km2.iloc[0]})
s = pd.DataFrame(out)
# ERA5-Land / TerraClimate ratio over common complete years in each window
rat = []
for (dom, per, ctry), gg in s.groupby(['domain', 'period', 'country']):
    y0, y1 = map(int, per.split('-'))
    w = cal[(cal.domain == dom) & (cal.country == ctry) & cal.year.between(y0, y1)]
    p = w.pivot_table(index='year', columns='dataset', values='runoff_km3')
    if {'ERA5-Land', 'TerraClimate'} <= set(p.columns):
        p = p.dropna()
        rat.append({'domain': dom, 'period': per, 'country': ctry,
                    'ratio_ERA5L_to_TC_common_years': p['ERA5-Land'].mean() / p['TerraClimate'].mean() if p['TerraClimate'].mean() else float('nan'),
                    'common_years': f'{p.index.min()}-{p.index.max()} (n={len(p)})'})
rat = pd.DataFrame(rat, columns=['domain', 'period', 'country', 'ratio_ERA5L_to_TC_common_years', 'common_years'])
s = s.merge(rat, on=['domain', 'period', 'country'], how='left')
s.insert(0, 'label', LABEL)
s.to_csv(os.path.join(P, 'national_runoff_summary_screening.csv'), index=False, float_format='%.4f')

# negative-runoff audit
neg = m.groupby(['dataset', 'domain']).agg(sum_negative_km3=('negative_km3', 'sum'), sum_positive_km3=('positive_km3', 'sum'),
                                           months_with_negative=('negative_km3', lambda x: int((x < 0).sum())), rows=('negative_km3', 'size')).reset_index()
neg['negative_as_pct_of_positive'] = 100 * neg.sum_negative_km3.abs() / neg.sum_positive_km3
neg.to_csv(os.path.join(P, 'negative_runoff_audit_screening.csv'), index=False, float_format='%.6f')
worst = m[m.country == ALL].nsmallest(10, 'negative_km3')[['dataset', 'domain', 'date', 'negative_km3', 'positive_km3']]
worst.to_csv(os.path.join(P, 'negative_runoff_worst_months_screening.csv'), index=False, float_format='%.6f')

# volume closure: sum of countries vs whole-domain row
vc = m.pivot_table(index=['dataset', 'domain', 'date'], columns=m.country == ALL, values='runoff_km3', aggfunc='sum')
vc.columns = ['sum_countries', 'whole_domain']
vc['diff_pct'] = 100 * (vc.sum_countries - vc.whole_domain) / vc.whole_domain.abs()
vcs = vc.groupby(level=[0, 1]).agg(max_abs_diff_pct=('diff_pct', lambda x: x.abs().max()), sum_countries=('sum_countries', 'sum'), whole_domain=('whole_domain', 'sum'))
vcs.to_csv(os.path.join(P, 'volume_closure_screening.csv'), float_format='%.6f')

# context years vs brief figures (2025)
ctx = a[(a.country == ALL) & a.year.isin([2024, 2025]) & a.complete][['dataset', 'domain', 'year_type', 'year', 'runoff_km3']]
ctx.to_csv(os.path.join(P, 'context_2024_2025_screening.csv'), index=False, float_format='%.3f')
print(neg.to_string()); print(vcs.to_string()); print(ctx.to_string())
