"""AMU-2026 REM-8 cross-check analysis (SCREENING, uncalibrated). Run from the repo root with the repo .venv:
    .venv/bin/python src/crosscheck_analyze.py
Inputs: data/processed/crosscheck/checkpoints/*.json (src/crosscheck_gee.py), observed series used in gates 7-9
(src/validation_compare.obs_monthly), data/processed/validation/station_validation_metrics_screening.csv.
Outputs: data/processed/crosscheck/*.csv. Every number is SCREENING."""
import glob, json, os, sys
import numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from validation_compare import obs_monthly
X = 'data/processed/crosscheck'
LABEL = 'SCREENING (uncalibrated)'
P = (1991, 2020)
NP, KOK, KUN = '17047', '15-0.000-1M', '14-0.000-1M'

# ---------------------------------------------------------------- 1. annual table
def expected(ds, y):
    days = 366 if (y % 4 == 0 and (y % 100 or y % 400 == 0)) else 365
    return {'FLDAS': 12, 'GLDAS20': 8 * days, 'GLDAS21': 8 * days, 'GLDAS22': days, 'CHIRPS_P': 72, 'MOD16_ET': 46, 'PML22_ET': 46,
            'ERA5L_P': 12, 'ERA5L_RO': 12, 'ERA5L_SM': 12, 'TC_RO': 12, 'MOD10A1_SCF': days}[ds]

rows, inv = [], []
for f in sorted(glob.glob(f'{X}/checkpoints/*.json')):
    c = json.load(open(f))
    exp = expected(c['dataset'], c['year'])
    ok = c['n_images'] >= exp - (15 if c['dataset'] == 'MOD10A1_SCF' else 0)
    inv.append(dict(dataset=c['dataset'], year=c['year'], n_images=c['n_images'], expected=exp, complete=ok, seconds=c['seconds'], retrieved_utc=c['retrieved_utc']))
    for r in c['rows']:
        rows.append(dict(dataset=c['dataset'], year=c['year'], complete=ok, **r))
inv = pd.DataFrame(inv); inv.to_csv(f'{X}/checkpoint_inventory_crosscheck.csv', index=False)
A = pd.DataFrame(rows)
A.insert(0, 'label', LABEL)
A.to_csv(f'{X}/annual_region_values_screening.csv', index=False, float_format='%.6f')
A = A[A.complete]
V = A.pivot_table(index=['dataset', 'year'], columns='rid', values='volume_km3')
SN = A[A.dataset == 'MOD10A1_SCF'].pivot_table(index='year', columns='rid', values='snow_area_km2')

# water-balance products P - ET (ET masked pixels contribute 0 -> P-ET is an upper bound where ET is masked)
def pe(et):
    p, e = V.loc['CHIRPS_P'], V.loc[et]
    yrs = p.index.intersection(e.index)
    return (p.loc[yrs] - e.loc[yrs])
WB = {'CHIRPS-MOD16': pe('MOD16_ET'), 'CHIRPS-PML22': pe('PML22_ET')}
RUNOFF = {'ERA5-Land': V.loc['ERA5L_RO'], 'TerraClimate': V.loc['TC_RO'], 'FLDAS': V.loc['FLDAS'], 'GLDAS-2.0': V.loc['GLDAS20'],
          'GLDAS-2.1': V.loc['GLDAS21'], 'GLDAS-2.2 CLSM-DA': V.loc['GLDAS22'], **WB}

def derived(t):
    """Add derived (subtraction) regions to a year x rid table of volumes."""
    t = t.copy()
    t['AFG_exclBK'] = t['K_Afghanistan'] - t['BK_ALL']
    t['TOT_exclBK'] = t[[c for c in t.columns if c.startswith('K_') and c != 'K_ALL']].sum(axis=1) - t['BK_ALL']
    t['NONAFG'] = t['TOT_exclBK'] - t['AFG_exclBK']
    t['AFG_Panj_NP'] = t[f'B_{NP}_AFG']
    t['AFG_Kokcha'] = t[f'S_{KOK}']
    t['AFG_Panj_nonKokcha'] = t[f'B_{NP}_AFG'] - t[f'S_{KOK}']
    t['AFG_Kunduz'] = t[f'S_{KUN}']
    t['AFG_rest'] = t['AFG_exclBK'] - t['AFG_Panj_NP'] - t['AFG_Kunduz']
    t['TJK_Panj_NP'] = t[f'B_{NP}_TJK']
    t['NP_other'] = t[f'S_{NP}'] - t[f'B_{NP}_AFG'] - t[f'B_{NP}_TJK']
    t['NP_nonKokcha'] = t[f'S_{NP}'] - t[f'S_{KOK}']
    t['Vakhsh_TB'] = t['S_17459']
    t['NONAFG_rest'] = t['NONAFG'] - t['TJK_Panj_NP'] - t['NP_other'] - t['Vakhsh_TB']
    return t

COMP = ['AFG_exclBK', 'AFG_Kokcha', 'AFG_Panj_nonKokcha', 'AFG_Kunduz', 'AFG_rest', 'NONAFG', 'TJK_Panj_NP', 'NP_other', 'Vakhsh_TB',
        'NONAFG_rest', 'TOT_exclBK', 'K_Tajikistan', 'BK_ALL']
areas = json.load(open(f'{X}/region_areas.json'))['areas_km2']
ar = pd.DataFrame([areas])
ar = derived(ar).iloc[0]

# ---------------------------------------------------------------- 2. per-dataset Kerki split 1991-2020 (or overlap)
out = []
for ds, t in RUNOFF.items():
    t = derived(t)
    w = t.loc[(t.index >= P[0]) & (t.index <= P[1])]
    e = derived(RUNOFF['ERA5-Land']).loc[w.index]
    for c in COMP:
        out.append(dict(dataset=ds, years=f'{w.index.min()}-{w.index.max()} (n={len(w)})', component=c, area_km2=ar.get(c),
                        mean_km3=w[c].mean(), mm=1e6 * w[c].mean() / ar.get(c) if ar.get(c) else np.nan,
                        share_of_TOT_exclBK_pct=100 * w[c].mean() / w['TOT_exclBK'].mean(),
                        era5l_same_years_km3=e[c].mean(), ratio_to_era5l_same_years=w[c].mean() / e[c].mean()))
S = pd.DataFrame(out); S.insert(0, 'label', LABEL)
S.to_csv(f'{X}/kerki_split_by_dataset_1991_2020_screening.csv', index=False, float_format='%.4f')

# ---------------------------------------------------------------- 3. validation vs gauges (annual volumes, complete years)
o = obs_monthly(); o['year'] = o.month.str[:4].astype(int)
oy = o.groupby(['station', 'year']).agg(n=('obs_km3', 'size'), obs=('obs_km3', 'sum')).reset_index()
oy = oy[oy.n == 12]
val = []
for ds, t in RUNOFF.items():
    for st, g in oy.groupby('station'):
        c = 'S_' + st
        if c not in t.columns:
            continue
        yrs = sorted(set(g.year) & set(t.index))
        if not yrs:
            continue
        ob = g.set_index('year').obs.loc[yrs]; mo = t.loc[yrs, c]
        e = RUNOFF['ERA5-Land'].loc[[y for y in yrs if y in RUNOFF['ERA5-Land'].index], c]
        val.append(dict(dataset=ds, station=st, n_years=len(yrs), years=f'{yrs[0]}-{yrs[-1]}', obs_mean_km3=ob.mean(), model_mean_km3=mo.mean(),
                        ratio_model_to_obs=mo.mean() / ob.mean(), r_annual=np.corrcoef(ob, mo)[0, 1] if len(yrs) > 2 else np.nan,
                        era5l_ratio_same_years=e.mean() / ob.loc[e.index].mean() if len(e) else np.nan,
                        model_mean_1991_2020_km3=t.loc[(t.index >= P[0]) & (t.index <= P[1]), c].mean()))
VAL = pd.DataFrame(val)
names = {}
for f in glob.glob('data/processed/validation/station_delineation_hybas12*.json'):
    for s in json.load(open(f))['stations']:
        names[s['CODE']] = s['NAME_ENG']
VAL.insert(2, 'name', VAL.station.map(names)); VAL.insert(0, 'label', 'SCREENING (model generation vs observed, not naturalised, discharge)')
VAL.to_csv(f'{X}/validation_ratios_by_dataset_screening.csv', index=False, float_format='%.4f')

def ratio(ds, st, min_n=3):
    r = VAL[(VAL.dataset == ds) & (VAL.station == st) & (VAL.n_years >= min_n)]
    return float(r.ratio_model_to_obs.iloc[0]) if len(r) else np.nan

# ---------------------------------------------------------------- 4. Kunduz: gauge-based correction scenarios
kun_st = ['14-0.000-8M', '14-0.000-6M', '14-5.R00-1A', '14-0.000-5S', '14-0.000-4M', '14-0.000-3M', '14-1.R00-2A', '14-1.R00-5A', '14-0.000-2M', '14-0.000-1M', '14-1.1L0-1A']
K = VAL[VAL.station.isin(kun_st)].copy()
K.to_csv(f'{X}/kunduz_gauge_ratios_screening.csv', index=False, float_format='%.4f')
def combined(ds, sts):  # sum of model / sum of obs over the years all listed gauges share
    t = RUNOFF[ds]; g = oy[oy.station.isin(sts)].pivot_table(index='year', columns='station', values='obs').dropna()
    yrs = [y for y in g.index if y in t.index]
    if len(yrs) < 3:
        return np.nan, 0
    return t.loc[yrs, ['S_' + s for s in sts]].sum(axis=1).mean() / g.loc[yrs].sum(axis=1).mean(), len(yrs)
kscen = []
for ds in ['ERA5-Land', 'TerraClimate', 'GLDAS-2.0']:
    up, nup = combined(ds, ['14-0.000-3M', '14-1.R00-2A'])     # Gerdab + Pul-i-Chugha: ~88 % of the Kunduz basin
    head = [ratio(ds, s) for s in ['14-0.000-8M', '14-0.000-6M', '14-5.R00-1A']]  # headwater gauges, least irrigation above
    mouth = ratio(ds, KUN)
    for name, r in [('K1 headwater-gauge bias (median of Dash-i-Safed, Pul-i-Konda Sang, Doshi)', np.nanmedian(head)),
                    ('K2 upper-basin bias (Gerdab + Pul-i-Chugha combined)', up), ('K3 flow at mouth (Kulukh Tepa; includes consumption)', mouth)]:
        kscen.append(dict(dataset=ds, scenario=name, model_to_obs_ratio=r, correction_factor=1 / r,
                          kunduz_model_1991_2020_km3=derived(RUNOFF[ds]).loc[P[0]:P[1], 'AFG_Kunduz'].mean(),
                          kunduz_corrected_km3=derived(RUNOFF[ds]).loc[P[0]:P[1], 'AFG_Kunduz'].mean() / r))
KS = pd.DataFrame(kscen); KS.insert(0, 'label', LABEL)
KS.to_csv(f'{X}/kunduz_correction_scenarios_screening.csv', index=False, float_format='%.4f')

# ---------------------------------------------------------------- 5. Panj banks
proxies = {}
for ds in ['ERA5-Land', 'TerraClimate', 'FLDAS', 'GLDAS-2.0', 'GLDAS-2.1', 'GLDAS-2.2 CLSM-DA', 'CHIRPS-MOD16', 'CHIRPS-PML22']:
    proxies['runoff ' + ds] = RUNOFF[ds]
proxies['precip CHIRPS'] = V.loc['CHIRPS_P']; proxies['precip ERA5-Land'] = V.loc['ERA5L_P']; proxies['snowmelt ERA5-Land'] = V.loc['ERA5L_SM']
proxies['snow-cover area MOD10A1 (km2)'] = SN
bank = []
gauges = {'Gunt-Khorog (TJK only)': '17050', 'Kokcha-Khojaghar (AFG only)': KOK, 'Kokcha-Jurm (AFG only)': '15-0.000-6M',
          'Warduj-Baharak (AFG only)': '15-10.R00-2A', 'Panj-Ishkashim (AFG+TJK)': 'NEESPI_17391', 'Panj-Shidz (AFG+TJK)': 'NEESPI_17043',
          'Panj-Khirmandzho (AFG+TJK)': '17045', 'Panj-Nizhniy Pyandzh (AFG+TJK)': NP}
obs_mean = {k: oy[oy.station == s].obs.mean() for k, s in gauges.items()}
obs_n = {k: int((oy.station == s).sum()) for k, s in gauges.items()}
for pname, t in proxies.items():
    w = t.loc[(t.index >= 1991) & (t.index <= 2020)]
    if 'MOD10A1' not in pname:
        w = derived(w)
    else:
        w = w.copy(); w['AFG_Panj_nonKokcha'] = w[f'B_{NP}_AFG'] - w[f'S_{KOK}']; w['NP_nonKokcha'] = w[f'S_{NP}'] - w[f'S_{KOK}']
        w['TJK_Panj_NP'] = w[f'B_{NP}_TJK']
    m = w.mean()
    rec = dict(proxy=pname, years=f'{w.index.min()}-{w.index.max()} (n={len(w)})',
               AFG_nonKokcha=m['AFG_Panj_nonKokcha'], TJK_Panj_NP=m['TJK_Panj_NP'], NP_total=m[f'S_{NP}'], Kokcha=m[f'S_{KOK}'],
               AFG_share_of_NP_nonKokcha=m['AFG_Panj_nonKokcha'] / m['NP_nonKokcha'],
               AFG_share_of_NP=m[f'B_{NP}_AFG'] / m[f'S_{NP}'],
               AFG_share_Khirmandzho=m[f'B_17045_AFG'] / m['S_17045'], AFG_share_Ishkashim=m['B_NEESPI_17391_AFG'] / m['S_NEESPI_17391'])
    # transferability check: observed runoff per unit of proxy at single-country gauges (climatologies; eras differ)
    for k, s in gauges.items():
        rec['obs_per_proxy ' + k] = (obs_mean[k] / m['S_' + s] * (1000 if 'MOD10A1' in pname else 1)) if m.get('S_' + s) else np.nan
    bank.append(rec)
B = pd.DataFrame(bank)
# E2: observed NP minus observed Kokcha (common years), apportioned by the proxy's AFG share of the non-Kokcha NP catchment
g = oy[oy.station.isin([NP, KOK])].pivot_table(index='year', columns='station', values='obs').dropna()
np_nk_obs = (g[NP] - g[KOK]).mean(); common = f'{g.index.min()}-{g.index.max()} (n={len(g)})'
B['obs_NP_minus_Kokcha_km3'] = np_nk_obs; B['obs_common_years'] = common
B['E2_AFG_nonKokcha_obs_apportioned_km3'] = np_nk_obs * B.AFG_share_of_NP_nonKokcha
B['note'] = 'obs_per_proxy = observed mean (gauge years, 1940s-2020) / proxy mean 1991-2020; for MOD10A1 km3 per 1000 km2 of mean snow-cover area'
B.insert(0, 'label', LABEL)
B.to_csv(f'{X}/panj_bank_split_screening.csv', index=False, float_format='%.4f')

# ---------------------------------------------------------------- 6. reconciliation
def rec_for(ds, afg_nk_mode):
    """Variant A: Kunduz corrected with headwater gauges (K1), both Panj banks corrected with the Nizhniy Pyandzh ratio.
    Variant B: Kunduz corrected with Gerdab+Pul-i-Chugha (K2); Panj = observed Nizhniy Pyandzh minus observed Kokcha
    (common years), scaled to 1991-2020 with the dataset's own change, split by the dataset's own bank shares.
    Sequential adjustment of one dataset's 1991-2020 Afghan share at Kerki (Balkh/Khulm excluded)."""
    t = derived(RUNOFF[ds]).loc[P[0]:P[1]].mean()
    r_np, r_kok, r_tut, r_kaf = ratio(ds, NP), ratio(ds, KOK), ratio(ds, '17089'), ratio(ds, '17137')
    ks = KS[(KS.dataset == ds)].set_index('scenario').model_to_obs_ratio
    r_k1, r_k2, r_k3 = ks.iloc[0], ks.iloc[1], ks.iloc[2]
    steps = []
    afg, tot = t['AFG_exclBK'], t['TOT_exclBK']
    steps.append(('S0 raw model generation (Balkh/Khulm excluded)', afg, tot))
    # S1 model bias, generation definition kept
    kok = t['AFG_Kokcha'] / r_kok
    kun = t['AFG_Kunduz'] / (r_k1 if afg_nk_mode == 'A' else r_k2)
    if afg_nk_mode == 'A':      # NP-reach correction applied to both banks (bias assumed uniform across banks)
        nk = t['AFG_Panj_nonKokcha'] / r_np
    else:                          # observed NP minus Kokcha, AFG part apportioned by the dataset's own bank split, scaled to 1991-2020
        clim = t['NP_nonKokcha'] / derived(RUNOFF[ds]).loc[[y for y in g.index if y in RUNOFF[ds].index], 'NP_nonKokcha'].mean()
        nk = np_nk_obs * clim * t['AFG_Panj_nonKokcha'] / t['NP_nonKokcha']
    rest = t['AFG_rest']
    tjk_np = (t['TJK_Panj_NP'] + t['NP_other']) / r_np
    if afg_nk_mode != 'A':
        tjk_np = np_nk_obs * clim * (1 - t['AFG_Panj_nonKokcha'] / t['NP_nonKokcha'])
    vak = t['Vakhsh_TB'] / r_tut; nrest = t['NONAFG_rest'] / r_kaf
    afg1 = kok + kun + nk + rest; non1 = tjk_np + vak + nrest
    steps.append(('S1 gauge-based bias correction (generation)', afg1, afg1 + non1))
    # S2 area: drop generation on Afghan land outside the Panj(+Kokcha) and Kunduz gauge catchments
    afg2 = afg1 - rest
    steps.append(('S2 actively drained area only (drop AFG_rest)', afg2, afg2 + non1))
    # S3 definition: Kunduz as flow at the mouth (depleted) instead of generation
    afg3 = afg2 - kun + t['AFG_Kunduz'] / r_k3
    steps.append(('S3 Kunduz as observed flow at mouth (consumption removed)', afg3, afg3 + non1))
    # S4 HYPOTHESIS (not verified in the published source): Afghan-bank Panj inflow other than the Kokcha is not credited to
    # Afghanistan (it is measured in the Panj at Tajik gauges). Total unchanged; the volume moves to the non-Afghan side.
    afg4 = afg3 - nk
    steps.append(('S4 HYPOTHESIS: Afghan Panj bank (non-Kokcha) credited to the Panj, not to Afghanistan', afg4, afg3 + non1))
    out = []
    prev = None
    for name, a_, tt in steps:
        sh = 100 * a_ / tt
        out.append(dict(dataset=ds, variant=afg_nk_mode, step=name, afg_km3=a_, total_km3=tt, afg_share_pct=sh,
                        change_pp=(sh - prev) if prev is not None else np.nan,
                        components=f'Kokcha {kok:.2f}; Kunduz {kun:.2f}; Panj non-Kokcha {nk:.2f}; AFG rest {rest:.2f}; TJK-NP {tjk_np:.2f}; Vakhsh {vak:.2f}; other non-AFG {nrest:.2f}'))
        prev = sh
    pub = 100 * 11.7 / 78.46
    out.append(dict(dataset=ds, variant=afg_nk_mode, step='S5 residual vs published 11.7/78.46', afg_km3=11.7, total_km3=78.46, afg_share_pct=pub,
                    change_pp=pub - prev, components='AQUASTAT 2012 Table 3; denominator includes Zeravshan 3.09 and below-Kerki rivers'))
    return out
R = []
for ds in ['ERA5-Land', 'GLDAS-2.0', 'TerraClimate']:
    for mode in ['A', 'B']:
        R += rec_for(ds, mode)
R = pd.DataFrame(R); R.insert(0, 'label', LABEL)
R.to_csv(f'{X}/reconciliation_screening.csv', index=False, float_format='%.4f')
pd.set_option('display.width', 250); pd.set_option('display.max_colwidth', 160)
print(S[S.component.isin(['AFG_exclBK', 'NONAFG', 'TOT_exclBK'])].pivot_table(index='dataset', columns='component', values=['mean_km3', 'share_of_TOT_exclBK_pct']).round(2))
print(KS.round(3).to_string())
print(B[['proxy', 'years', 'AFG_share_of_NP_nonKokcha', 'AFG_share_of_NP', 'E2_AFG_nonKokcha_obs_apportioned_km3']].round(3).to_string())
print(R[['dataset', 'variant', 'step', 'afg_km3', 'total_km3', 'afg_share_pct', 'change_pp']].round(2).to_string())

# ---------------------------------------------------------------- 7. share ranges by definition (across datasets x variants)
rng = R[~R.step.str.startswith('S5')].groupby('step').agg(min_pct=('afg_share_pct', 'min'), max_pct=('afg_share_pct', 'max'),
      era5l_A=('afg_share_pct', lambda x: x.iloc[0]), min_afg_km3=('afg_km3', 'min'), max_afg_km3=('afg_km3', 'max')).reset_index()
rng['era5l_A'] = [R[(R.dataset == 'ERA5-Land') & (R.variant == 'A') & (R.step == s)].afg_share_pct.iloc[0] for s in rng.step]
rng['era5l_B'] = [R[(R.dataset == 'ERA5-Land') & (R.variant == 'B') & (R.step == s)].afg_share_pct.iloc[0] for s in rng.step]
rng.insert(0, 'label', LABEL)
rng.to_csv(f'{X}/afghan_share_ranges_screening.csv', index=False, float_format='%.2f')
print(rng.round(2).to_string())

# ---------------------------------------------------------------- 8. our share in a Karim et al. (2024)-like Panj-Amu domain
# Approximation of their domain: Panj above Nizhniy Pyandzh (both banks) + Kunduz + Afghan rest; Vakhsh, Kafirnigan, Surkhandarya excluded.
kd = []
for ds in ['ERA5-Land', 'GLDAS-2.0', 'TerraClimate']:
    t = derived(RUNOFF[ds]).loc[P[0]:P[1]].mean()
    afg = t['AFG_Panj_NP'] + t['AFG_Kunduz'] + t['AFG_rest']; tot = t[f'S_{NP}'] + t['AFG_Kunduz'] + t['AFG_rest']
    kd.append(dict(dataset=ds, version='raw', afg_km3=afg, total_km3=tot, afg_share_pct=100 * afg / tot))
    for v in ['A', 'B']:
        c = R[(R.dataset == ds) & (R.variant == v) & R.step.str.startswith('S1')].components.iloc[0]
        d = {k.strip().rsplit(' ', 1)[0]: float(k.strip().rsplit(' ', 1)[1]) for k in c.split(';')}
        afg = d['Kokcha'] + d['Kunduz'] + d['Panj non-Kokcha'] + d['AFG rest']; tot = afg + d['TJK-NP']
        kd.append(dict(dataset=ds, version='gauge-corrected ' + v, afg_km3=afg, total_km3=tot, afg_share_pct=100 * afg / tot))
KD = pd.DataFrame(kd); KD.insert(0, 'label', LABEL + '; domain approximates Karim et al. 2024 Panj-Amu (NP catchment + Kunduz + Afghan rest), 1991-2020')
KD.to_csv(f'{X}/panj_amu_domain_share_screening.csv', index=False, float_format='%.3f')
print(KD.round(2).to_string())
