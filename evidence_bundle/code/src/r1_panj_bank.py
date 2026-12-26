"""R1 item 4: dependence of the ungauged Afghan Panj bank (outside the Kokcha) on the proxies, and alternative
attribution methods.

Base quantity: observed Panj at Nizhniy Pyandzh minus observed Kokcha at Khojaghar, common complete years
1965, 1966, 1967, 1971, 1978 (n=5), mean 26.8282 km3/yr (as in the study).
Study method: Afghan share of that difference = proxy volume on AFG_Panj_nonKokcha / proxy volume on NP_nonKokcha,
12 proxies, range 0.2948-0.5141, median 0.36.

Alternatives computed here:
  M1  proxy share (study), each proxy, with leave-one-out ranges and product-family groupings
  M2  area share (Afghan non-Kokcha bank area / non-Kokcha NP catchment area)
  M3  bank-specific bias correction: Afghan-bank proxy x (obs/proxy at Kokcha Khojaghar), Tajik-bank proxy x (obs/proxy at Gunt Khorog)
  M4  transfer of gauged Afghan specific yield: Kokcha observed depth x Afghan non-Kokcha bank area (independent of the Panj difference)
  M5  upstream-reach check: observed increments between Panj gauges (Ishkashim, Shidz, Khirmandzho, Nizhniy Pyandzh) and
      Kokcha, with proxy bank shares for each reach
  M6  equal split (0.5) as a neutral reference
Then propagation to the Afghan share of Kerki generation (S1, six corrected estimates) and to the GRDC 1965-1977 budget.
Run from repo root: /workspace/r1_nc_venv/bin/python src/r1_panj_bank.py"""
import json, glob, re
import numpy as np, pandas as pd

OUT = 'data/processed/r1'
X = 'data/processed/crosscheck'
B = pd.read_csv(f'{X}/panj_bank_split_screening.csv')
DIFF = float(B.obs_NP_minus_Kokcha_km3.iloc[0])
areas = json.load(open(f'{X}/region_areas.json'))['areas_km2']
A_AFG_NK = areas['B_17047_AFG'] - areas['S_15-0.000-1M']
A_NP_NK = areas['S_17047'] - areas['S_15-0.000-1M']
A_KOK = areas['S_15-0.000-1M']
print('areas: AFG nonKokcha', round(A_AFG_NK, 2), 'NP nonKokcha', round(A_NP_NK, 2), 'Kokcha', round(A_KOK, 2))

rows = []
for _, r in B.iterrows():
    f = r.AFG_share_of_NP_nonKokcha
    # M3 bank-specific bias correction using single-country gauges
    r_afg = r['obs_per_proxy Kokcha-Khojaghar (AFG only)']
    r_tjk = r['obs_per_proxy Gunt-Khorog (TJK only)']
    a_c = r.AFG_nonKokcha * r_afg
    t_c = r.TJK_Panj_NP * r_tjk
    f3 = a_c / (a_c + t_c)
    # alternative Afghan reference gauges: median of the three Afghan gauges
    r_afg_med = np.median([r['obs_per_proxy Kokcha-Khojaghar (AFG only)'], r['obs_per_proxy Kokcha-Jurm (AFG only)'], r['obs_per_proxy Warduj-Baharak (AFG only)']])
    a_m = r.AFG_nonKokcha * r_afg_med
    f3b = a_m / (a_m + t_c)
    rows.append(dict(proxy=r.proxy, years=r.years, M1_proxy_share=f, M1_volume_km3=DIFF * f,
                     transfer_ratio_AFG_Kokcha_over_TJK_Gunt=r_afg / r_tjk,
                     M3_bias_corrected_share=f3, M3_volume_km3=DIFF * f3,
                     M3b_median_AFG_gauge_share=f3b, M3b_volume_km3=DIFF * f3b))
M = pd.DataFrame(rows)
area_share = A_AFG_NK / A_NP_NK
M.to_csv(f'{OUT}/panj_bank_methods_by_proxy.csv', index=False, float_format='%.4f')
pd.set_option('display.width', 250); pd.set_option('display.max_columns', 20)
print(M.round(4).to_string(index=False))

# leave-one-out
loo = []
f = M.M1_proxy_share.values
for i, p in enumerate(M.proxy):
    g = np.delete(f, i)
    loo.append(dict(left_out=p, min=g.min(), max=g.max(), median=np.median(g)))
LOO = pd.DataFrame(loo)
LOO.to_csv(f'{OUT}/panj_bank_leave_one_out.csv', index=False, float_format='%.4f')
print(LOO.round(4).to_string(index=False))

# ---------- observed series ----------
def obs_monthly():
    g = pd.read_csv('data/raw/derived_CA-discharge_monthly_amu.csv')
    g = g.rename(columns={'CODE': 'station'})[['station', 'month', 'q_m3s']]
    n = []
    for fp in glob.glob('data/raw/neespi/neespi_*_monthly.csv'):
        i = re.search(r'neespi_(\d+)_', fp)[1]
        d = pd.read_csv(fp, sep='\t'); d = d[d.Data > -9000]
        st = 'KERKI_17011' if i == '17011' else 'NEESPI_' + i
        n.append(pd.DataFrame(dict(station=st, month=d.Date.str[:7], q_m3s=d.Data)))
    o = pd.concat([g] + n, ignore_index=True)
    p = pd.PeriodIndex(o.month, freq='M')
    o['obs_km3'] = o.q_m3s * p.days_in_month * 86400 / 1e9
    return o
o = obs_monthly(); o['year'] = o.month.str[:4].astype(int)
oy = o.groupby(['station', 'year']).agg(n=('obs_km3', 'size'), obs=('obs_km3', 'sum')).reset_index()
oy = oy[oy.n == 12]
W = oy.pivot_table(index='year', columns='station', values='obs')
print('stations:', [c for c in W.columns if str(c) in ('17047', '17045', '15-0.000-1M', 'NEESPI_17043', 'NEESPI_17391', '17050')])
for s in ['17047', '17045', '15-0.000-1M', 'NEESPI_17043', 'NEESPI_17391']:
    if s in W:
        t = W[s].dropna(); print(s, 'years', list(t.index), 'mean', round(t.mean(), 3))

# M4 Kokcha specific yield
kok = W['15-0.000-1M'].dropna()
kok_depth_mm = kok.mean() / A_KOK * 1e6
m4_vol = kok.mean() / A_KOK * A_AFG_NK
m4_share = m4_vol / DIFF
print('Kokcha observed mean', round(kok.mean(), 4), 'n', len(kok), 'depth mm', round(kok_depth_mm, 2),
      'M4 volume', round(m4_vol, 4), 'M4 share of diff', round(m4_share, 4))

# M5 reaches: upstream stations
reach_rows = []
chain = [('NEESPI_17391', 'Ishkashim'), ('NEESPI_17043', 'Shidz'), ('17045', 'Khirmandzho'), ('17047', 'Nizhniy Pyandzh')]
for s, nm in chain:
    if s in W:
        t = W[s].dropna()
        reach_rows.append(dict(station=s, name=nm, n_years=len(t), years=f'{t.index.min()}-{t.index.max()}', mean_km3=t.mean()))
RC = pd.DataFrame(reach_rows)
print(RC.round(3).to_string(index=False))

# ---------- M5 upstream reaches ----------
# Khirmandzho (17045) is upstream of the Kokcha confluence; Shidz and Ishkashim further upstream.
# Reach increments are computed on years complete at both stations of the reach.
def common(sts):
    return W[sts].dropna()
reaches = [
    ('Ishkashim -> Shidz', 'NEESPI_17391', 'NEESPI_17043', None),
    ('Shidz -> Khirmandzho', 'NEESPI_17043', '17045', None),
    ('Khirmandzho -> Nizhniy Pyandzh (includes Kokcha)', '17045', '17047', '15-0.000-1M'),
    ('Ishkashim -> Nizhniy Pyandzh (includes Kokcha)', 'NEESPI_17391', '17047', '15-0.000-1M'),
    ('above Ishkashim', None, 'NEESPI_17391', None),
]
rr = []
for name, up, dn, sub in reaches:
    sts = [s for s in [up, dn, sub] if s]
    c = common(sts)
    inc = c[dn] - (c[up] if up else 0) - (c[sub] if sub else 0)
    rr.append(dict(reach=name, n_years=len(c), years=' '.join(map(str, c.index)), upstream_km3=c[up].mean() if up else 0.0,
                   downstream_km3=c[dn].mean(), kokcha_subtracted_km3=c[sub].mean() if sub else 0.0,
                   increment_km3=inc.mean(), increment_min=inc.min(), increment_max=inc.max()))
RR = pd.DataFrame(rr)
# proxy Afghan shares for upstream station catchments (from the proxy table)
px = B[['proxy', 'AFG_share_Ishkashim', 'AFG_share_Khirmandzho', 'AFG_share_of_NP_nonKokcha', 'AFG_share_of_NP']].copy()
# catchment bank areas
for code in ['17045', 'NEESPI_17043', 'NEESPI_17391']:
    print(code, 'AFG', areas.get(f'B_{code}_AFG'), 'TJK', areas.get(f'B_{code}_TJK'), 'S', areas.get(f'S_{code}'))
RR.to_csv(f'{OUT}/panj_reach_increments_observed.csv', index=False, float_format='%.4f')
px.to_csv(f'{OUT}/panj_upstream_proxy_shares.csv', index=False, float_format='%.4f')
print(RR.round(3).to_string(index=False))
print(px.round(4).to_string(index=False))

# ---------- M5b: reach-resolved attribution of the Panj difference (NP minus Kokcha) ----------
# The Panj difference is the sum of: flow above Ishkashim, Ishkashim->Shidz, Shidz->Khirmandzho, and the
# Khirmandzho->NP increment excluding the Kokcha. Each term is split by the proxy Afghan share of that reach's
# contributing area, built from the saved bank-split regions. Reach means use each reach's own common years
# (non-concurrent), and are rescaled so that the terms sum to the study's NP-minus-Kokcha difference (26.8282).
AA = pd.read_csv(f'{X}/annual_region_values_screening.csv'); AA = AA[AA.complete]
VV = AA.pivot_table(index=['dataset', 'year'], columns='rid', values='volume_km3')
SNp = AA[AA.dataset == 'MOD10A1_SCF'].pivot_table(index='year', columns='rid', values='snow_area_km2')
def pe(et):
    p, e = VV.loc['CHIRPS_P'], VV.loc[et]; yrs = p.index.intersection(e.index); return p.loc[yrs] - e.loc[yrs]
PR = {'runoff ERA5-Land': VV.loc['ERA5L_RO'], 'runoff TerraClimate': VV.loc['TC_RO'], 'runoff FLDAS': VV.loc['FLDAS'],
      'runoff GLDAS-2.0': VV.loc['GLDAS20'], 'runoff GLDAS-2.1': VV.loc['GLDAS21'], 'runoff GLDAS-2.2 CLSM-DA': VV.loc['GLDAS22'],
      'runoff CHIRPS-MOD16': pe('MOD16_ET'), 'runoff CHIRPS-PML22': pe('PML22_ET'), 'precip CHIRPS': VV.loc['CHIRPS_P'],
      'precip ERA5-Land': VV.loc['ERA5L_P'], 'snowmelt ERA5-Land': VV.loc['ERA5L_SM'], 'snow-cover area MOD10A1 (km2)': SNp}
def bank(t, code, side):
    return t[f'B_{code}_{side}']
reach_defs = {
    'above Ishkashim': lambda t, s: bank(t, 'NEESPI_17391', s),
    'Ishkashim -> Shidz': lambda t, s: bank(t, 'NEESPI_17043', s) - bank(t, 'NEESPI_17391', s),
    'Shidz -> Khirmandzho': lambda t, s: bank(t, '17045', s) - bank(t, 'NEESPI_17043', s),
    'Khirmandzho -> NP excl. Kokcha': lambda t, s: (bank(t, '17047', s) - bank(t, '17045', s) - (t['S_15-0.000-1M'] if s == 'AFG' else 0)),
}
inc_mean = dict(zip(RR.reach, RR.increment_km3))
obs_reach = {'above Ishkashim': inc_mean['above Ishkashim'], 'Ishkashim -> Shidz': inc_mean['Ishkashim -> Shidz'],
             'Shidz -> Khirmandzho': inc_mean['Shidz -> Khirmandzho'],
             'Khirmandzho -> NP excl. Kokcha': inc_mean['Khirmandzho -> Nizhniy Pyandzh (includes Kokcha)']}
sum_reach = sum(obs_reach.values())
scale = DIFF / sum_reach
print('reach sum', round(sum_reach, 4), 'study difference', round(DIFF, 4), 'scale', round(scale, 4))
m5 = []
share_rows = []
for pname, t in PR.items():
    t = t.loc[(t.index >= 1991) & (t.index <= 2020)]
    m = t.mean()
    afg_total = 0.0
    for rn, fn in reach_defs.items():
        a, tj = fn(m, 'AFG'), fn(m, 'TJK')
        sh = a / (a + tj) if (a + tj) != 0 else np.nan
        share_rows.append(dict(proxy=pname, reach=rn, proxy_AFG=a, proxy_TJK=tj, afg_share=sh))
        afg_total += obs_reach[rn] * scale * sh
    m5.append(dict(proxy=pname, M5_reach_resolved_AFG_km3=afg_total, M5_share_of_diff=afg_total / DIFF))
M5 = pd.DataFrame(m5)
SH = pd.DataFrame(share_rows)
SH.to_csv(f'{OUT}/panj_reach_proxy_shares.csv', index=False, float_format='%.4f')
print(SH.pivot(index='proxy', columns='reach', values='afg_share').round(4).to_string())
print(M5.round(4).to_string(index=False))
M = M.merge(M5, on='proxy')
M.to_csv(f'{OUT}/panj_bank_methods_by_proxy.csv', index=False, float_format='%.4f')

# ---------- summary of methods ----------
summ = []
def add(method, vals, note):
    vals = np.asarray(vals, float)
    summ.append(dict(method=method, n=len(vals), share_min=vals.min(), share_median=np.median(vals), share_max=vals.max(),
                     volume_min_km3=vals.min() * DIFF, volume_median_km3=np.median(vals) * DIFF, volume_max_km3=vals.max() * DIFF, note=note))
add('M1 proxy share (study method)', M.M1_proxy_share, '12 proxies, uncorrected')
add('M2 area share', [area_share], f'AFG non-Kokcha bank {A_AFG_NK:.2f} / NP non-Kokcha {A_NP_NK:.2f} km2')
add('M3 bank-specific bias correction (Kokcha Khojaghar vs Gunt Khorog)', M.M3_bias_corrected_share, 'proxy x obs/proxy at single-country gauges')
add('M3b as M3 with median of three Afghan gauges', M.M3b_median_AFG_gauge_share, 'Afghan gauges: Kokcha Khojaghar, Kokcha Jurm, Warduj Baharak')
add('M4 Kokcha specific-yield transfer', [m4_share], f'Kokcha observed {kok.mean():.4f} km3 / {A_KOK:.2f} km2 = {kok_depth_mm:.2f} mm x {A_AFG_NK:.2f} km2 = {m4_vol:.4f} km3')
add('M5 reach-resolved proxy split', M.M5_share_of_diff, f'reach increments sum {sum_reach:.4f} km3, scaled by {scale:.4f}')
add('M6 equal split', [0.5], 'reference only')
SM = pd.DataFrame(summ)
SM.to_csv(f'{OUT}/panj_bank_method_summary.csv', index=False, float_format='%.4f')
print(SM.round(4).to_string(index=False))
json.dump(dict(diff_km3=DIFF, reach_sum_km3=sum_reach, scale=scale, area_share=area_share, m4_volume_km3=m4_vol, m4_share=m4_share,
               kokcha_obs_mean_km3=float(kok.mean()), kokcha_obs_years=int(len(kok)), obs_reach=obs_reach),
          open(f'{OUT}/panj_bank_meta.json', 'w'), indent=1)

# ---------- propagation to the Afghan share ----------
# (a) Kerki generation, S1 gauge-corrected: replace the Afghan Panj-bank component by DIFF x share, and give the
#     remainder of that estimate's corrected non-Kokcha Panj (both banks, afg + tjk) to the Tajik side, keeping its total fixed.
C = pd.read_csv(f'{OUT}/corrected_volumes_by_boundary_period.csv')
C = C[C.period == '1991-2020']
prop = []
methods = {
    'M1 proxy share (study)': (M.M1_proxy_share.min(), M.M1_proxy_share.max()),
    'M2 area share': (area_share, area_share),
    'M3 bias-corrected proxy': (M.M3_bias_corrected_share.min(), M.M3_bias_corrected_share.max()),
    'M3b bias-corrected, median Afghan gauge': (M.M3b_median_AFG_gauge_share.min(), M.M3b_median_AFG_gauge_share.max()),
    'M4 Kokcha specific-yield transfer': (m4_share, m4_share),
    'M5 reach-resolved proxy split': (M.M5_share_of_diff.min(), M.M5_share_of_diff.max()),
    'M6 equal split': (0.5, 0.5),
}
for _, r in C.iterrows():
    panj_nk_corr = r.panj_nonkokcha + r.tjk_panj
    for mname, (lo, hi) in methods.items():
        for bound, f in [('low', lo), ('high', hi)]:
            afg = r.kokcha + r.kunduz + r.afg_rest + panj_nk_corr * f
            prop.append(dict(basis='Kerki generation S1 (1991-2020; GLDAS-2.0 1991-2014)', dataset=r.dataset, variant=r.variant,
                             method=mname, bound=bound, afg_bank_share_of_diff=f, afg_bank_km3=panj_nk_corr * f,
                             corrected_nonKokcha_panj_km3=panj_nk_corr, afg_km3=afg, total_km3=r.kerki_total_corrected_km3,
                             afg_share_pct=100 * afg / r.kerki_total_corrected_km3,
                             study_S1_afg_bank_km3=r.panj_nonkokcha, study_S1_share_pct=r.S1_share_pct))
# (b) GRDC/observed budget 1965-1977 as in the research paper Appendix A5(d): Kokcha + Kunduz mouth 9.4785, gauged inflow 61.7519,
#     Panj difference 26.11 (4 common years)
GK, GI, GD = 9.4785, 61.7519, 26.11
for mname, (lo, hi) in methods.items():
    for bound, f in [('low', lo), ('high', hi)]:
        afg = GK + GD * f
        prop.append(dict(basis='Observed budget 1965-1977 (Appendix A5(d))', dataset='observed', variant='', method=mname, bound=bound,
                         afg_bank_share_of_diff=f, afg_bank_km3=GD * f, afg_km3=afg, total_km3=GI, afg_share_pct=100 * afg / GI))
P = pd.DataFrame(prop)
P.to_csv(f'{OUT}/panj_bank_share_propagation.csv', index=False, float_format='%.4f')
agg = P.groupby(['basis', 'method']).agg(bank_share_low=('afg_bank_share_of_diff', 'min'), bank_share_high=('afg_bank_share_of_diff', 'max'),
                                         afg_share_low=('afg_share_pct', 'min'), afg_share_high=('afg_share_pct', 'max')).reset_index()
agg.to_csv(f'{OUT}/panj_bank_share_propagation_summary.csv', index=False, float_format='%.4f')
print(agg.round(3).to_string(index=False))
print(P[P.basis.str.startswith('Kerki')][['dataset', 'variant', 'corrected_nonKokcha_panj_km3', 'study_S1_afg_bank_km3', 'study_S1_share_pct']].drop_duplicates().round(3).to_string(index=False))
