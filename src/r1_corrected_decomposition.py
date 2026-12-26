"""R1 items 2 and 3: gauge-corrected Afghan volumes on alternative boundaries and periods, Karim-like domain shares,
and the volume/depth decomposition of the difference from Karim et al. (2024).

Gauge correction reproduces src/crosscheck_analyze.py section 6 (variants A and B) for ERA5-Land, GLDAS-2.0 and
TerraClimate, the three products with usable gauge overlap, and is applied to each period's raw component means with the
same gauge-era ratios. Checked against data/processed/crosscheck/reconciliation_screening.csv for 1991-2020.
Boundaries as in src/r1_boundary_rerun.py. FAO_PA volumes use the TerraClimate v1.1 within-component fractions
(approximation).
Run from repo root: /workspace/r1_nc_venv/bin/python src/r1_corrected_decomposition.py"""
import json, sys, glob, re, os
import numpy as np, pandas as pd
sys.path.insert(0, 'src')

OUT = 'data/processed/r1'
X = 'data/processed/crosscheck'
A = pd.read_csv(f'{X}/annual_region_values_screening.csv'); A = A[A.complete]
V = A.pivot_table(index=['dataset', 'year'], columns='rid', values='volume_km3')
RUNOFF = {'ERA5-Land': V.loc['ERA5L_RO'], 'TerraClimate': V.loc['TC_RO'], 'GLDAS-2.0': V.loc['GLDAS20']}
NP, KOK, KUN = '17047', '15-0.000-1M', '14-0.000-1M'
def derived(t):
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
R = {k: derived(v) for k, v in RUNOFF.items()}

# observed annual series (same loader as crosscheck_analyze)
def obs_monthly():
    g = pd.read_csv('data/raw/derived_CA-discharge_monthly_amu.csv')
    g = g.rename(columns={'CODE': 'station'})[['station', 'month', 'q_m3s']]
    n = []
    for f in glob.glob('data/raw/neespi/neespi_*_monthly.csv'):
        i = re.search(r'neespi_(\d+)_', f)[1]
        d = pd.read_csv(f, sep='\t'); d = d[d.Data > -9000]
        st = 'KERKI_17011' if i == '17011' else 'NEESPI_' + i
        n.append(pd.DataFrame(dict(station=st, month=d.Date.str[:7], q_m3s=d.Data)))
    o = pd.concat([g] + n, ignore_index=True)
    p = pd.PeriodIndex(o.month, freq='M')
    o['obs_km3'] = o.q_m3s * p.days_in_month * 86400 / 1e9
    return o
o = obs_monthly(); o['year'] = o.month.str[:4].astype(int)
oy = o.groupby(['station', 'year']).agg(n=('obs_km3', 'size'), obs=('obs_km3', 'sum')).reset_index()
oy = oy[oy.n == 12]
gc = oy[oy.station.isin([NP, KOK])].pivot_table(index='year', columns='station', values='obs').dropna()
np_nk_obs = (gc[NP] - gc[KOK]).mean()
print('NP minus Kokcha observed common years:', list(gc.index), round(np_nk_obs, 4))

VAL = pd.read_csv(f'{X}/validation_ratios_by_dataset_screening.csv')
def ratio(ds, st):
    r = VAL[(VAL.dataset == ds) & (VAL.station == st) & (VAL.n_years >= 3)]
    return float(r.ratio_model_to_obs.iloc[0])
KS = pd.read_csv(f'{X}/kunduz_correction_scenarios_screening.csv')
FRT = pd.read_csv(f'{OUT}/tc_v11_fao_fraction_by_component.csv')
meta = json.load(open(f'{OUT}/boundary_rerun_meta.json'))
areas = json.load(open(f'{X}/region_areas.json'))['areas_km2']
A_CONTRIB = areas['K_Afghanistan'] - areas['BK_ALL']
A_ACTIVE = areas[f'B_{NP}_AFG'] + areas[f'S_{KUN}']
A_FAO = meta['fao_area_km2']
KARIM_A, KARIM_V, KARIM_D = 92041.0, 16.0, 173.8
KARIM_TJK_V, KARIM_TOT = 26.7, 42.7

def fao_fraction(c, yrs):
    s = FRT[(FRT.component == c) & (FRT.year.isin(yrs))]
    return s.tc_v11_component_in_FAO_PA_km3.sum() / s.tc_v11_component_km3.sum()

rows = []
for ds in R:
    t_all = R[ds]
    r_np, r_kok, r_tut, r_kaf = ratio(ds, NP), ratio(ds, KOK), ratio(ds, '17089'), ratio(ds, '17137')
    ks = KS[KS.dataset == ds].model_to_obs_ratio.tolist()
    r_k1, r_k2 = ks[0], ks[1]
    for pn, (y0, y1) in {'1991-2020': (1991, 2020), '2008-2020': (2008, 2020)}.items():
        tt = t_all.loc[y0:y1]; yrs = list(tt.index); t = tt.mean()
        for var in ['A', 'B']:
            kok = t['AFG_Kokcha'] / r_kok
            kun = t['AFG_Kunduz'] / (r_k1 if var == 'A' else r_k2)
            if var == 'A':
                nk = t['AFG_Panj_nonKokcha'] / r_np
                tjk = (t['TJK_Panj_NP'] + t['NP_other']) / r_np
            else:
                clim = t['NP_nonKokcha'] / t_all.loc[[y for y in gc.index if y in t_all.index], 'NP_nonKokcha'].mean()
                nk = np_nk_obs * clim * t['AFG_Panj_nonKokcha'] / t['NP_nonKokcha']
                tjk = np_nk_obs * clim * (1 - t['AFG_Panj_nonKokcha'] / t['NP_nonKokcha'])
            rest = t['AFG_rest']
            vak = t['Vakhsh_TB'] / r_tut; nrest = t['NONAFG_rest'] / r_kaf
            s1 = kok + kun + nk + rest
            tot = s1 + tjk + vak + nrest
            active = kok + kun + nk
            # FAO_PA approximation: distribute corrected Panj-AFG and Kunduz by TC v1.1 fractions; rest by its fraction;
            # add FAO_PA part inside BK (excluded from this study) using raw BK depth, and FAO_PA outside Kerki AFG (TC v1.1).
            f_panj = fao_fraction('AFG_Panj_NP', yrs); f_kun = fao_fraction('AFG_Kunduz', yrs); f_rest = fao_fraction('AFG_rest', yrs)
            f_bk = fao_fraction('BK', yrs)
            panj_corr = kok + nk
            fao = panj_corr * f_panj + kun * f_kun + rest * f_rest + t['BK_ALL'] * f_bk + meta['outside_fao_tc_v11_mean_km3']
            # Karim-like domain: NP catchment (both banks) + Kunduz + Afghan rest (study approximation), and without Afghan rest
            kd_afg = s1; kd_tot = s1 + tjk
            kd_afg_nr = active; kd_tot_nr = active + tjk
            rows.append(dict(dataset=ds, variant=var, period=pn, n_years=len(yrs), first_year=min(yrs), last_year=max(yrs),
                             kokcha=kok, kunduz=kun, panj_nonkokcha=nk, afg_rest=rest, tjk_panj=tjk,
                             S1_contrib_km3=s1, S1_share_pct=100 * s1 / tot, kerki_total_corrected_km3=tot,
                             active_km3=active, FAO_PA_approx_km3=fao,
                             S1_contrib_depth_mm=s1 / A_CONTRIB * 1e6, active_depth_mm=active / A_ACTIVE * 1e6,
                             FAO_PA_approx_depth_mm=fao / A_FAO * 1e6,
                             karim_domain_afg_km3=kd_afg, karim_domain_total_km3=kd_tot, karim_domain_share_pct=100 * kd_afg / kd_tot,
                             karim_domain_no_rest_afg_km3=kd_afg_nr, karim_domain_no_rest_total_km3=kd_tot_nr,
                             karim_domain_no_rest_share_pct=100 * kd_afg_nr / kd_tot_nr,
                             f_panj_in_fao=f_panj, f_kunduz_in_fao=f_kun, f_rest_in_fao=f_rest, f_bk_in_fao=f_bk))
C = pd.DataFrame(rows)
C.insert(0, 'label', 'SCREENING gauge-corrected runoff generation')
C.to_csv(f'{OUT}/corrected_volumes_by_boundary_period.csv', index=False, float_format='%.4f')
pd.set_option('display.width', 300); pd.set_option('display.max_columns', 40)
print(C.drop(columns='label').round(3).to_string(index=False))

# check against published reconciliation for 1991-2020
rec = pd.read_csv(f'{X}/reconciliation_screening.csv')
for _, r in C[C.period == '1991-2020'].iterrows():
    s = rec[(rec.dataset == r.dataset) & (rec.variant == r.variant) & rec.step.str.startswith('S1')].iloc[0]
    print('check', r.dataset, r.variant, round(r.S1_contrib_km3, 4), s.afg_km3, round(r.S1_share_pct, 4), s.afg_share_pct)

# ---------------- item 3 decomposition ----------------
dec = []
for _, r in C.iterrows():
    for bname, v, a in [('S_contrib (this study, 121,023 km2)', r.S1_contrib_km3, A_CONTRIB),
                        ('C_active (NP x AFG + Kunduz, 88,108 km2)', r.active_km3, A_ACTIVE),
                        ('FAO_PA (approx., 95,947 km2)', r.FAO_PA_approx_km3, A_FAO)]:
        d = v / a * 1e6
        dv = v - KARIM_V
        area_eff = (a - KARIM_A) * KARIM_D / 1e6
        depth_eff = a * (d - KARIM_D) / 1e6
        # symmetric (Bennet-type) split
        area_sym = (a - KARIM_A) * (d + KARIM_D) / 2 / 1e6
        depth_sym = (d - KARIM_D) * (a + KARIM_A) / 2 / 1e6
        dec.append(dict(dataset=r.dataset, variant=r.variant, period=r.period, boundary=bname, volume_km3=v, area_km2=a, depth_mm=d,
                        karim_volume_km3=KARIM_V, karim_area_km2=KARIM_A, karim_depth_mm=KARIM_D,
                        volume_diff_km3=dv, volume_ratio=v / KARIM_V, area_ratio=a / KARIM_A, depth_ratio=d / KARIM_D,
                        area_effect_km3_at_karim_depth=area_eff, depth_effect_km3_at_this_area=depth_eff,
                        area_effect_km3_symmetric=area_sym, depth_effect_km3_symmetric=depth_sym))
D = pd.DataFrame(dec)
D.to_csv(f'{OUT}/karim_volume_depth_decomposition.csv', index=False, float_format='%.4f')
print(D[['dataset', 'variant', 'period', 'boundary', 'volume_km3', 'depth_mm', 'volume_diff_km3', 'area_ratio', 'depth_ratio',
         'area_effect_km3_symmetric', 'depth_effect_km3_symmetric']].round(3).to_string(index=False))
