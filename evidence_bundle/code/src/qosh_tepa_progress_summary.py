"""Charts and segment table for canal excavation/water-presence (SCREENING). Uses the NARROW-rectangle run (primary)."""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
from qosh_tepa_common import OUT, MAPS
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fl = pd.read_csv(os.path.join(OUT, 'station_year_flags_narrow_screening.csv'))
pr = pd.read_csv(os.path.join(OUT, 'progress_by_year_narrow_screening.csv'), index_col='year')
det = pd.read_csv(os.path.join(OUT, 'route_station_quarter_detail_narrow_screening.csv'))
years = list(range(2017, 2027)); nseg = 23
def segfrac(df, col):
    m = np.zeros((len(years), nseg))
    for i, y in enumerate(years):
        g = df[df.year == y]
        for s in range(nseg):
            x = g[(g.station >= s*20) & (g.station < (s+1)*20)]
            m[i, s] = x[col].mean() if len(x) else np.nan
    return m
route = fl[fl.line == 'route']; plc = fl[fl.line != 'route']
M = segfrac(route, 'flag_year'); MP = segfrac(plc, 'flag_year')
rows = []
for i, y in enumerate(years):
    ok = np.where(M[i] >= 0.5)[0]
    frontier = (ok.max() + 1) * 10 if len(ok) else 0
    rows.append(dict(year=y, flagged_km=pr.loc[y, 'flagged_km'], placebo_flagged_km_mean=pr.loc[y, 'placebo_flagged_km_mean_of_2'],
                     frontier_km_last_10km_window_ge50pct=frontier, segments_ge50pct=int((M[i] >= 0.5).sum()), n_10km_segments=nseg))
out = pd.DataFrame(rows); out.to_csv(os.path.join(OUT, 'progress_summary_by_year_screening.csv'), index=False)
print(out.to_string(index=False))
seg = pd.DataFrame(M, index=years, columns=[f'km{s*10}-{(s+1)*10}' for s in range(nseg)]); seg.round(2).to_csv(os.path.join(OUT, 'progress_flag_fraction_by_10km_segment_screening.csv'))
# water: station-quarter -> segment x quarter-index heatmap
det['t'] = (det.year - 2017) * 4 + (det.quarter - 1)
W = np.full((40, nseg), np.nan)
for t in range(40):
    g = det[det.t == t]
    for s in range(nseg):
        x = g[(g.station >= s*20) & (g.station < (s+1)*20)]
        if len(x): W[t, s] = x.water.mean()
wq = pd.read_csv(os.path.join(OUT, 'water_by_quarter_narrow_screening.csv')); wr = wq[wq.line == 'route'].sort_values(['year','quarter']); wp = wq[wq.line != 'route'].groupby(['year','quarter']).water_km.mean().reset_index().sort_values(['year','quarter'])
fig = plt.figure(figsize=(15, 9)); gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.15])
a0 = fig.add_subplot(gs[0, 0]); a0.bar(out.year-0.2, out.flagged_km, 0.4, label='canal-like km along traced line', color='C0'); a0.bar(out.year+0.2, out.placebo_flagged_km_mean, 0.4, label='same rule on placebo lines (false-positive km)', color='C3')
a0.set_ylabel('km (of 229 km traced)'); a0.legend(fontsize=7); a0.set_title('Canal-like linear signature (Sentinel-2 SWIR), km by year', fontsize=9); a0.grid(alpha=.3)
a1 = fig.add_subplot(gs[0, 1]); x = np.arange(40); lab = [f"{2017+t//4}Q{t%4+1}" for t in x]
a1.plot(x, wr.water_km.values, 'o-', label='water-like km in canal centre (route)'); a1.plot(x, wp.water_km.values, 's--', color='C3', label='placebo lines'); a1.set_xticks(x[::2]); a1.set_xticklabels(lab[::2], rotation=60, fontsize=6)
a1.set_ylabel('km with water-like pixels'); a1.set_title('Water presence in canal centre by quarter (2026Q4 partial; winter snow/ice/cloud shadow can cause artefacts)', fontsize=8); a1.legend(fontsize=7); a1.grid(alpha=.3)
a2 = fig.add_subplot(gs[1, 0]); im = a2.imshow(M, aspect='auto', cmap='viridis', vmin=0, vmax=1, extent=[0, 230, len(years)-0.5, -0.5]); a2.set_yticks(range(len(years))); a2.set_yticklabels(years); a2.set_xlabel('km from intake (east) westwards along traced line')
a2.set_title('Share of each 10 km segment flagged canal-like (year)', fontsize=9); fig.colorbar(im, ax=a2, fraction=0.03)
a3 = fig.add_subplot(gs[1, 1]); im = a3.imshow(W, aspect='auto', cmap='Blues', vmin=0, vmax=1, extent=[0, 230, 39.5, -0.5]); a3.set_yticks(range(0, 40, 4)); a3.set_yticklabels(lab[::4]); a3.set_xlabel('km from intake'); a3.set_title('Share of each 10 km segment with water-like signal (quarter)', fontsize=9); fig.colorbar(im, ax=a3, fraction=0.03)
a3.axvline(75.6, color='r', lw=0.8, ls='--'); a3.text(77, 2, 'km 75.6\n(reported 2023 spill)', color='r', fontsize=6)
fig.suptitle('Qosh Tepa canal - satellite watch of construction and water presence (SCREENING)', fontsize=11); fig.tight_layout(); fig.savefig(os.path.join(MAPS, 'qt_construction_water_timeline.png'), dpi=90)
# first quarter with water in first 100 km
print(wr[wr.water_km >= 5][['year','quarter','water_km']].head(8).to_string(index=False))
wq2 = wr.set_index(['year','quarter']).water_km
print(wq2.loc[2022:2026].round(1).unstack().to_string())
