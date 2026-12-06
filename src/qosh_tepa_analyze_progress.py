"""Turn station-quarter indices into excavated length / water-presence time series (SCREENING).
Detection: signal = B11(centre) - mean B11(flanks), then a rolling median over 7 stations (3.5 km) along the line.
A station-quarter is 'canal-like' if |rolling median| exceeds the 99th percentile of the same statistic over the two
placebo lines (+-3 km) in the same quarter. Year flag = canal-like in >=2 valid
quarters (>=1 if only one valid quarter). Runs shorter than 3 stations (1.5 km) are removed. Placebo lines are put
through exactly the same rules to estimate the false-positive length.
Water: water_freq(centre) >= max(0.10, placebo p99) in the quarter.
Outputs: progress_by_year_screening.csv, water_by_quarter_screening.csv, station_year_flags_screening.csv
"""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
from qosh_tepa_common import OUT
SUF = '_narrow' if os.environ.get('NARROW') == '1' else ''
d = pd.read_csv(os.path.join(OUT, f'station_quarter_indices{SUF}_screening.csv')).drop_duplicates(['year','quarter','station','line','role'])
p = d.pivot_table(index=['year','quarter','station','line'], columns='role', values=['b11','water_freq','n_valid']).reset_index()
p.columns = ['_'.join([c for c in col if c]) for col in p.columns]
p['sig'] = p['b11_centre'] - (p['b11_flankL'] + p['b11_flankR']) / 2
p = p.sort_values(['year','quarter','line','station'])
# consistent-sign statistic: rolling median of the signed signal over 7 stations (3.5 km) along each line
p['msig'] = p.groupby(['year','quarter','line']).sig.transform(lambda s: s.rolling(7, center=True, min_periods=4).median())
p['n'] = p['n_valid_centre']
p['valid'] = p['n'].fillna(0) >= 2
pl = p[p.line != 'route']
thr = pl[pl.valid].groupby(['year','quarter']).msig.apply(lambda s: np.nanpercentile(np.abs(s.dropna()), 99)).rename('thr_sig').reset_index()
wthr = pl[pl.valid].groupby(['year','quarter']).water_freq_centre.apply(lambda s: np.nanpercentile(s.dropna(), 99) if s.notna().any() else np.nan).rename('thr_w').reset_index()
p = p.merge(thr, on=['year','quarter'], how='left').merge(wthr, on=['year','quarter'], how='left')
p['canal_like'] = p.valid & (p.msig.abs() > p.thr_sig)
p['water'] = p.valid & (p.water_freq_centre >= np.maximum(0.10, p.thr_w))
def runfilter(flags, minrun=3):
    f = flags.astype(int).values.copy(); out = np.zeros_like(f); i = 0
    while i < len(f):
        if f[i]:
            j = i
            while j < len(f) and f[j]: j += 1
            if j - i >= minrun: out[i:j] = 1
            i = j
        else: i += 1
    return out.astype(bool)
rows = []; flags = []
for (y, line), g in p.groupby(['year','line']):
    ns = g.station.max() + 1
    cl = g.groupby('station').apply(lambda s: pd.Series(dict(nlike=int(s.canal_like.sum()), nvalid=int(s.valid.sum())))).reindex(range(ns)).fillna(0)
    yr = ((cl.nlike >= 2) | ((cl.nvalid == 1) & (cl.nlike >= 1)))
    rf = runfilter(yr)
    # contiguous-from-intake length with <=2 km gaps allowed
    k = 0; gap = 0; last = -1
    for i, v in enumerate(rf):
        if v: last = i; gap = 0
        else:
            gap += 1
            if gap > 4: break
    contig_km = (last + 1) * 0.5 if last >= 0 else 0.0
    rows.append(dict(year=y, line=line, flagged_km=rf.sum()*0.5, contiguous_from_intake_km=contig_km,
                     valid_quarters_median=float(cl.nvalid.median())))
    for i in range(ns): flags.append((y, line, i, bool(rf[i]), int(cl.nlike.iloc[i]), int(cl.nvalid.iloc[i])))
prog = pd.DataFrame(rows)
route = prog[prog.line == 'route'].set_index('year'); plc = prog[prog.line != 'route'].groupby('year').flagged_km.mean()
out = route[['flagged_km','contiguous_from_intake_km','valid_quarters_median']].copy(); out['placebo_flagged_km_mean_of_2'] = plc
out.to_csv(os.path.join(OUT, f'progress_by_year{SUF}_screening.csv'))
pd.DataFrame(flags, columns=['year','line','station','flag_year','n_quarters_canal_like','n_valid_quarters']).to_csv(os.path.join(OUT, f'station_year_flags{SUF}_screening.csv'), index=False)
wr = []
for (y, q, line), g in p.groupby(['year','quarter','line']):
    wr.append(dict(year=y, quarter=q, line=line, water_km=g.water.sum()*0.5, valid_stations=int(g.valid.sum()), median_water_freq=g.water_freq_centre.median(), thr_sig=g.thr_sig.iloc[0], thr_w=g.thr_w.iloc[0]))
w = pd.DataFrame(wr); w.to_csv(os.path.join(OUT, f'water_by_quarter{SUF}_screening.csv'), index=False)
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
print(out.round(2).to_string()); print(w[w.line=='route'].pivot(index='year', columns='quarter', values='water_km').round(1))
print(w[w.line!='route'].groupby(['year','quarter']).water_km.mean().unstack().round(1))
if os.environ.get('DEBUG'):
    x = p[(p.line=='route')&(p.year==2025)&(p.quarter==3)].copy(); x['km']=x.station*0.5
    x['seg']=(x.km//10)*10
    print(x.groupby('seg').agg(sig_med=('msig','median'),sig_abs_med=('msig',lambda s:s.abs().median()),like=('canal_like','mean'),thr=('thr_sig','first'),wf=('water_freq_centre','median'),n=('n','median')).round(3))
p[p.line == 'route'][['year','quarter','station','n','sig','msig','thr_sig','canal_like','water_freq_centre','thr_w','water']].to_csv(os.path.join(OUT, f'route_station_quarter_detail{SUF}_screening.csv'), index=False)
