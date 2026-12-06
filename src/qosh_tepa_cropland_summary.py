"""Summarise command-area-proxy greenness change and a rough water-use screening (SCREENING).
Reads command_area_greenness_screening.csv. Writes command_area_summary_screening.csv, wateruse_screening.csv and a chart.
"""
import os, sys, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
from qosh_tepa_common import OUT, MAPS
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
d = pd.read_csv(os.path.join(OUT, 'command_area_greenness_screening.csv'))
S = ['S0-2','S2-5','S5-10','S10-20','S20-25']
area_S = d[d.band.isin(S) & (d.year == 2025)].band_area_km2.sum(); area_N = d[(d.band == 'N3-12_control') & (d.year == 2025)].band_area_km2.iloc[0]
ratio = area_S / area_N
rows = []
for th in ('0p3', '0p35', '0p45'):
    for y in range(2017, 2027):
        s = d[d.band.isin(S) & (d.year == y)]; n = d[(d.band == 'N3-12_control') & (d.year == y)]
        g = s[f'summer_green_{th}'].sum(); new = s[f'summer_new_{th}'].sum()
        gn = n[f'summer_green_{th}'].iloc[0]; nn = n[f'summer_new_{th}'].iloc[0]
        rows.append(dict(threshold=th.replace('p', '.'), year=y, proxy_area_km2=area_S, summer_green_km2=g, summer_new_vs_2019_21_union_km2=new,
                         control_area_km2=area_N, control_summer_green_km2=gn, control_new_km2=nn, control_new_scaled_to_proxy_area_km2=nn*ratio,
                         net_new_km2=new - nn*ratio, near_canal_0p3_to_5km_new_km2=s[s.band.isin(['S0-2','S2-5'])][f'summer_new_{th}'].sum()))
sm = pd.DataFrame(rows); sm.to_csv(os.path.join(OUT, 'command_area_summary_screening.csv'), index=False)
pd.set_option('display.width', 250)
print('proxy area', area_S, 'control area', area_N)
print(sm[sm.threshold == '0.35'].round(1).to_string(index=False))
for th in ('0.3', '0.45'): print(th, sm[(sm.threshold == th) & (sm.year >= 2022)][['year', 'summer_new_vs_2019_21_union_km2', 'net_new_km2']].round(1).to_string(index=False))
# baseline single-year greenness (2019-2020 mean; 2021 was a drought year in N Afghanistan per general reporting - not verified here)
b = sm[(sm.threshold == '0.35')].set_index('year')
print('mean summer_green 2019-20', b.loc[[2019, 2020], 'summer_green_km2'].mean(), '2019-21', b.loc[[2019, 2020, 2021], 'summer_green_km2'].mean())
# chart
fig, ax = plt.subplots(1, 2, figsize=(13, 4.5))
for th, ls in (('0.3', ':'), ('0.35', '-'), ('0.45', '--')):
    x = sm[sm.threshold == th]; ax[0].plot(x.year, x.summer_new_vs_2019_21_union_km2, ls, marker='o', color='C0', label=f'command-area proxy, NDVI>{th}')
    ax[0].plot(x.year, x.control_new_scaled_to_proxy_area_km2, ls, marker='s', color='C3', label=f'north control (scaled), NDVI>{th}')
ax[0].set_ylabel('km2 of summer-green area NOT green in any of 2019-21'); ax[0].set_title('"New" summer-green area vs 2019-21 baseline union\n(SCREENING; proxy strip 0.3-25 km south of canal)', fontsize=9)
ax[0].legend(fontsize=7); ax[0].grid(alpha=.3)
x = sm[sm.threshold == '0.35']
ax[1].bar(x.year - 0.2, x.summer_green_km2, 0.4, label='command-area proxy: all summer-green', color='C2')
ax[1].bar(x.year + 0.2, x.control_summer_green_km2 * ratio, 0.4, label='north control (scaled to proxy area)', color='C3')
ax[1].set_ylabel('km2 (NDVI>0.35, Jul 1 - Sep 15 max)'); ax[1].set_title('Summer-green area by year\n(2017-18 sparse S2 coverage; wet/dry-year effects not removed)', fontsize=9)
ax[1].legend(fontsize=7); ax[1].grid(alpha=.3)
fig.tight_layout(); fig.savefig(os.path.join(MAPS, 'qt_greenness_change_chart.png'), dpi=100)
# water-use screening
IWR = dict(low=0.83, central=0.95, high=1.76)   # m net irrigation requirement; Faizee et al. 2026 Table 7: melon 830, cotton 947, maize 956, orchards 1760 mm
EFF = dict(net_only=1.0, eff0p6=0.6, eff0p4=0.4)
wr = []
for y in (2025, 2026):
    lvl = float(b.loc[y, 'summer_green_km2'] - b.loc[[2019, 2020, 2021], 'summer_green_km2'].mean())
    for lab, th, col in (('area_low_level_change_vs_2019_21_mean', '0.35', 'LEVEL'), ('area_central_net_new_0.35', '0.35', 'net_new_km2'), ('area_high_new_0.30_no_control', '0.3', 'summer_new_vs_2019_21_union_km2')):
        A = lvl if col == 'LEVEL' else float(sm[(sm.threshold == th) & (sm.year == y)][col].iloc[0])
        for il, iv in IWR.items():
            for el, ev in EFF.items():
                wr.append(dict(year=y, area_case=lab, area_km2=A, area_ha=A*100, net_iwr_m=iv, iwr_case=il, efficiency_case=el, efficiency=ev, implied_diversion_km3=A*iv/1000/ev))
w = pd.DataFrame(wr); w.to_csv(os.path.join(OUT, 'wateruse_screening.csv'), index=False)
print(w[(w.iwr_case == 'central') & (w.year == 2025)].round(3).to_string(index=False))
print('range 2025/26 (all cases) km3:', w.implied_diversion_km3.min(), w.implied_diversion_km3.max())
print('range excluding high IWR & net-only:', w[(w.iwr_case != 'high') & (w.efficiency_case != 'net_only')].implied_diversion_km3.agg(['min', 'max']).round(2).tolist())
# Landsat context chart (2013-2026)
ls = pd.read_csv(os.path.join(OUT, 'landsat_summer_green_screening.csv'))
if len(ls):
    fig, ax = plt.subplots(figsize=(8, 4)); pr_ = ls[ls.region.str.startswith('proxy')].set_index('year'); co = ls[ls.region.str.startswith('control')].set_index('year')
    ax.plot(pr_.index, pr_.summer_green_km2_ndvi0p35, 'o-', color='C2', label='command-area proxy (0.3-25 km south)')
    ax.plot(co.index, co.summer_green_km2_ndvi0p35 * (pr_.area_km2.iloc[0] / co.area_km2.iloc[0]), 's--', color='C3', label='north control (scaled to proxy area)')
    ax.axvspan(2021.5, 2026.5, color='k', alpha=.06); ax.set_ylabel('km2 summer-green (Landsat 8/9, NDVI>0.35)'); ax.set_title('Landsat summer-green area 2013-2026 (SCREENING; grey = canal-works period)', fontsize=9); ax.legend(fontsize=7); ax.grid(alpha=.3)
    fig.tight_layout(); fig.savefig(os.path.join(MAPS, 'qt_landsat_summer_green_2013_2026.png'), dpi=100)
