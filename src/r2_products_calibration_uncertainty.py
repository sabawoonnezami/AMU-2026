"""AMU-2026 revision stream R2: review items 5 (units and scale), 6 (modern calibration, out-of-sample
tests, post-1992 gauges) and 7 (uncertainty propagation).

Run from the repo root:  /workspace/gee-venv/bin/python src/r2_products_calibration_uncertainty.py
Inputs (all already saved; no new downloads, no Earth Engine call):
  data/raw/stac_r2/*.json                                   Earth Engine STAC metadata (saved 19 Dec 2026)
  data/processed/crosscheck/checkpoints/*.json              annual regional volumes (src/crosscheck_gee.py)
  data/processed/crosscheck/{reconciliation,panj_bank_split,kunduz_correction_scenarios}_screening.csv
  data/raw/derived_CA-discharge_monthly_amu.csv, data/raw/neespi/*.csv   observed discharge (via validation_compare.obs_monthly)
Outputs: data/processed/r2/*.csv. Observed series are used only to compute derived statistics; no raw
gauge values are written. Every share is a modelled runoff-generation share, not a water right.
"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from validation_compare import obs_monthly

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
X = 'data/processed/crosscheck'
OUT = 'data/processed/r2'
os.makedirs(OUT, exist_ok=True)
RNG = np.random.default_rng(20261226)
NB = 10000
NP, KOK, KUN = '17047', '15-0.000-1M', '14-0.000-1M'
HEAD = ['14-0.000-8M', '14-0.000-6M', '14-5.R00-1A']
UPPER = ['14-0.000-3M', '14-1.R00-2A']
PRODUCTS = ['ERA5-Land', 'GLDAS-2.0', 'TerraClimate']

# ------------------------------------------------------------------ load saved annual volumes
A = pd.read_csv(f'{X}/annual_region_values_screening.csv')
A = A[A.complete]
V = A.pivot_table(index=['dataset', 'year'], columns='rid', values='volume_km3')
SN = A[A.dataset == 'MOD10A1_SCF'].pivot_table(index='year', columns='rid', values='snow_area_km2')

def pe(et):
    p, e = V.loc['CHIRPS_P'], V.loc[et]
    yrs = p.index.intersection(e.index)
    return p.loc[yrs] - e.loc[yrs]

RUNOFF = {'ERA5-Land': V.loc['ERA5L_RO'], 'TerraClimate': V.loc['TC_RO'], 'FLDAS': V.loc['FLDAS'],
          'GLDAS-2.0': V.loc['GLDAS20'], 'GLDAS-2.1': V.loc['GLDAS21'], 'GLDAS-2.2 CLSM-DA': V.loc['GLDAS22'],
          'CHIRPS-MOD16': pe('MOD16_ET'), 'CHIRPS-PML22': pe('PML22_ET')}

def derived(t):
    t = t.copy()
    t['AFG_exclBK'] = t['K_Afghanistan'] - t['BK_ALL']
    t['TOT_exclBK'] = t[[c for c in t.columns if c.startswith('K_') and c != 'K_ALL']].sum(axis=1) - t['BK_ALL']
    t['NONAFG'] = t['TOT_exclBK'] - t['AFG_exclBK']
    t['AFG_Kokcha'] = t[f'S_{KOK}']
    t['AFG_Panj_nonKokcha'] = t[f'B_{NP}_AFG'] - t[f'S_{KOK}']
    t['AFG_Kunduz'] = t[f'S_{KUN}']
    t['AFG_rest'] = t['AFG_exclBK'] - t[f'B_{NP}_AFG'] - t['AFG_Kunduz']
    t['TJK_Panj_NP'] = t[f'B_{NP}_TJK']
    t['NP_other'] = t[f'S_{NP}'] - t[f'B_{NP}_AFG'] - t[f'B_{NP}_TJK']
    t['NP_nonKokcha'] = t[f'S_{NP}'] - t[f'S_{KOK}']
    t['Vakhsh_TB'] = t['S_17459']
    t['NONAFG_rest'] = t['NONAFG'] - t['TJK_Panj_NP'] - t['NP_other'] - t['Vakhsh_TB']
    return t

D = {k: derived(v) for k, v in RUNOFF.items()}

o = obs_monthly(); o['year'] = o.month.str[:4].astype(int)
oy = o.groupby(['station', 'year']).agg(n=('obs_km3', 'size'), obs=('obs_km3', 'sum')).reset_index()
oy = oy[oy.n == 12]
OBS = {st: g.set_index('year').obs.sort_index() for st, g in oy.groupby('station')}

def pairs(ds, st, years=None):
    """model and observed annual volumes for complete common years."""
    t = RUNOFF[ds]; g = OBS.get(st)
    if g is None or 'S_' + st not in t.columns:
        return None
    yrs = sorted(set(g.index) & set(t.index))
    if years is not None:
        yrs = [y for y in yrs if y in years]
    return pd.DataFrame({'mod': t.loc[yrs, 'S_' + st], 'obs': g.loc[yrs]})

def ratio_of(p):
    return p['mod'].mean() / p['obs'].mean()

# ================================================================== ITEM 5: units and scale audit
stac = {}
for f in sorted(glob.glob('data/raw/stac_r2/*.json')):
    d = json.load(open(f))
    stac[d['id']] = d

def band(asset, name):
    for b in stac[asset]['summaries']['eo:bands']:
        if b['name'] == name:
            return b
    return {}

inv = pd.read_csv(f'{X}/checkpoint_inventory_crosscheck.csv')
areas = json.load(open(f'{X}/region_areas.json'))['areas_km2']

def depth_stats(dsname):
    k = A[(A.dataset == dsname) & (A.rid == 'K_ALL')]
    dep = k.volume_km3 * 1e6 / k.total_area_km2
    return len(k), int(k.year.min()), int(k.year.max()), dep.mean(), dep.min(), dep.max()

spec = [
 # product, asset, bands, native units, scale in STAC, conversion applied in src/crosscheck_gee.py, cadence, checkpoint dataset
 ('ERA5-Land', 'ECMWF/ERA5_LAND/MONTHLY_AGGR', ['runoff_sum'], 'ERA5L_RO'),
 ('TerraClimate', 'IDAHO_EPSCOR/TERRACLIMATE', ['ro'], 'TC_RO'),
 ('FLDAS Noah', 'NASA/FLDAS/NOAH01/C/GL/M/V001', ['Qs_tavg', 'Qsb_tavg'], 'FLDAS'),
 ('GLDAS-2.0 Noah', 'NASA/GLDAS/V20/NOAH/G025/T3H', ['Qs_acc', 'Qsb_acc'], 'GLDAS20'),
 ('GLDAS-2.1 Noah', 'NASA/GLDAS/V021/NOAH/G025/T3H', ['Qs_acc', 'Qsb_acc'], 'GLDAS21'),
 ('GLDAS-2.2 CLSM GRACE-DA', 'NASA/GLDAS/V022/CLSM/G025/DA1D', ['Qs_tavg', 'Qsb_tavg'], 'GLDAS22'),
 ('CHIRPS (P of both balances)', 'UCSB-CHG/CHIRPS/PENTAD', ['precipitation'], 'CHIRPS_P'),
 ('MOD16A2GF (ET of CHIRPS-MOD16)', 'MODIS/061/MOD16A2GF', ['ET'], 'MOD16_ET'),
]
conv = {
 'ERA5-Land': 'monthly sum in m used as is (x1)',
 'TerraClimate': 'mm / 1000 -> m (no scale factor; STAC gives none for ro)',
 'FLDAS Noah': '(Qs_tavg + Qsb_tavg) [kg m-2 s-1] x seconds in month / 1000 -> m per month',
 'GLDAS-2.0 Noah': '(Qs_acc + Qsb_acc) [kg m-2 per 3 h] / 1000 -> m, summed over all 3-hourly steps',
 'GLDAS-2.1 Noah': '(Qs_acc + Qsb_acc) [kg m-2 per 3 h] / 1000 -> m, summed over all 3-hourly steps',
 'GLDAS-2.2 CLSM GRACE-DA': '(Qs_tavg + Qsb_tavg) [kg m-2 s-1] x 86400 / 1000 -> m per day, summed',
 'CHIRPS (P of both balances)': 'mm per pentad / 1000 -> m, summed over 72 pentads',
 'MOD16A2GF (ET of CHIRPS-MOD16)': 'ET x 0.1 -> kg m-2 per 8 days / 1000 -> m; fill >= 32700 masked',
}
rows = []
for prod, asset, bands, ck in spec:
    b = [band(asset, n) for n in bands]
    ext = stac[asset]['extent']['temporal']['interval'][0]
    cad = stac[asset].get('gee:interval', {})
    n, y0, y1, dm, dmin, dmax = depth_stats(ck)
    ii = inv[inv.dataset == ck]
    rows.append(dict(product=prod, ee_asset=asset, bands='+'.join(bands),
                     stac_units='; '.join(str(x.get('gee:units')) for x in b),
                     stac_scale='; '.join(str(x.get('gee:scale')) for x in b),
                     cadence=f"{cad.get('interval')} {cad.get('unit')}" if cad else '',
                     stac_start=ext[0][:10], stac_end=(ext[1] or '')[:10],
                     conversion_in_code=conv[prod], years_reduced=f'{y0}-{y1}', n_years=n,
                     images_per_year=f"{ii.n_images.min()}-{ii.n_images.max()}",
                     kerki_mean_depth_mm=dm, kerki_min_depth_mm=dmin, kerki_max_depth_mm=dmax,
                     negative_region_years=int((A[A.dataset == ck].volume_km3 < 0).sum())))
# PML-V2.2a has no saved STAC file; metadata taken from the run log and checkpoint
n, y0, y1, dm, dmin, dmax = depth_stats('PML22_ET')
ii = inv[inv.dataset == 'PML22_ET']
rows.append(dict(product='PML-V2.2a (ET of CHIRPS-PML22)', ee_asset='projects/pml_evapotranspiration/PML/OUTPUT/PML_V22a', bands='ET',
                 stac_units='not in saved STAC set; run log: int, mm/day x 100', stac_scale='0.01 (EE catalog, per run log)',
                 cadence='8 day', stac_start='2000-03 (run log)', stac_end='2024-12 (run log)',
                 conversion_in_code='ET x 0.01 x days covered by composite (8, fewer at year end) / 1000 -> m',
                 years_reduced=f'{y0}-{y1}', n_years=n, images_per_year=f"{ii.n_images.min()}-{ii.n_images.max()}",
                 kerki_mean_depth_mm=dm, kerki_min_depth_mm=dmin, kerki_max_depth_mm=dmax,
                 negative_region_years=int((A[A.dataset == 'PML22_ET'].volume_km3 < 0).sum())))
U = pd.DataFrame(rows)
U.to_csv(f'{OUT}/item5_units_scale_audit.csv', index=False, float_format='%.2f')
print(U[['product', 'stac_units', 'stac_scale', 'stac_end', 'images_per_year', 'kerki_mean_depth_mm']].to_string())

# water-balance products and ET masking
wb = []
for nm in ['CHIRPS-MOD16', 'CHIRPS-PML22']:
    t = RUNOFF[nm].loc[2001:2020]
    wb.append(dict(product=nm, years='2001-2020', kerki_total_exclBK_km3=derived(t)['TOT_exclBK'].mean(),
                   afghan_exclBK_km3=derived(t)['AFG_exclBK'].mean()))
for et in ['MOD16_ET', 'PML22_ET']:
    g = A[(A.dataset == et) & (A.year.between(2001, 2020))]
    for rid in ['K_ALL', 'K_Afghanistan', 'K_Tajikistan']:
        gg = g[g.rid == rid]
        wb.append(dict(product=et, years='2001-2020', region=rid, valid_area_fraction=(gg.valid_area_km2 / gg.total_area_km2).mean()))
pd.DataFrame(wb).to_csv(f'{OUT}/item5_water_balance_and_masks.csv', index=False, float_format='%.4f')

# period coverage: which years each product contributes to a nominal 1991-2020 window
pc = []
for ds, t in RUNOFF.items():
    yrs = [y for y in t.index if 1991 <= y <= 2020]
    pc.append(dict(product=ds, first_year_available=int(t.index.min()), last_year_available=int(t.index.max()),
                   years_in_1991_2020_window=len(yrs), window_used=f'{min(yrs)}-{max(yrs)}'))
PC = pd.DataFrame(pc); PC.to_csv(f'{OUT}/item5_period_coverage.csv', index=False)
print(PC.to_string())

# ================================================================== reconciliation engine (re-implementation of src/crosscheck_analyze.py)
gcom = oy[oy.station.isin([NP, KOK])].pivot_table(index='year', columns='station', values='obs').dropna()

def kunduz_ratios(ds):
    head = [ratio_of(pairs(ds, s)) for s in HEAD]
    t = RUNOFF[ds]
    gg = oy[oy.station.isin(UPPER)].pivot_table(index='year', columns='station', values='obs').dropna()
    yrs = [y for y in gg.index if y in t.index]
    up = t.loc[yrs, ['S_' + s for s in UPPER]].sum(axis=1).mean() / gg.loc[yrs].sum(axis=1).mean()
    return float(np.median(head)), float(up), ratio_of(pairs(ds, KUN))

def s1(ds, variant, period=(1991, 2020), ratios=None, np_nk_obs=None, clim_years=None):
    """Return S1 components and share. ratios: dict overriding r_np, r_kok, r_tut, r_kaf, r_k1, r_k2."""
    t = D[ds].loc[period[0]:period[1]].mean()
    r = dict(r_np=ratio_of(pairs(ds, NP)), r_kok=ratio_of(pairs(ds, KOK)), r_tut=ratio_of(pairs(ds, '17089')),
             r_kaf=ratio_of(pairs(ds, '17137')))
    r['r_k1'], r['r_k2'], _ = kunduz_ratios(ds)
    if ratios:
        r.update(ratios)
    npo = (gcom[NP] - gcom[KOK]).mean() if np_nk_obs is None else np_nk_obs
    kok = t['AFG_Kokcha'] / r['r_kok']
    kun = t['AFG_Kunduz'] / (r['r_k1'] if variant == 'A' else r['r_k2'])
    if variant == 'A':
        nk = t['AFG_Panj_nonKokcha'] / r['r_np']
        tjk = (t['TJK_Panj_NP'] + t['NP_other']) / r['r_np']
    else:
        cy = [y for y in gcom.index if y in D[ds].index] if clim_years is None else clim_years
        clim = t['NP_nonKokcha'] / D[ds].loc[cy, 'NP_nonKokcha'].mean()
        frac = t['AFG_Panj_nonKokcha'] / t['NP_nonKokcha']
        nk = npo * clim * frac
        tjk = npo * clim * (1 - frac)
    rest = t['AFG_rest']
    vak = t['Vakhsh_TB'] / r['r_tut']; nrest = t['NONAFG_rest'] / r['r_kaf']
    afg = kok + kun + nk + rest; non = tjk + vak + nrest
    return dict(kok=kok, kun=kun, nk=nk, rest=rest, tjk=tjk, vak=vak, nrest=nrest, afg=afg, tot=afg + non,
                share=100 * afg / (afg + non), **r)

base = []
for ds in PRODUCTS:
    for v in 'AB':
        for per, lab in [((1991, 2020), 'nominal 1991-2020 (as published)'), ((1991, 2014), 'common 1991-2014'), ((2001, 2014), 'common 2001-2014')]:
            s = s1(ds, v, per)
            yrs = D[ds].loc[per[0]:per[1]].index
            base.append(dict(dataset=ds, variant=v, period_label=lab, years_used=f'{yrs.min()}-{yrs.max()}', n_years=len(yrs),
                             **{k: s[k] for k in ['kok', 'kun', 'nk', 'rest', 'tjk', 'vak', 'nrest', 'afg', 'tot', 'share']},
                             **{k: s[k] for k in ['r_np', 'r_kok', 'r_tut', 'r_kaf', 'r_k1', 'r_k2']}))
BASE = pd.DataFrame(base)
BASE.to_csv(f'{OUT}/s1_reproduction_and_common_period.csv', index=False, float_format='%.4f')
print(BASE[['dataset', 'variant', 'period_label', 'years_used', 'afg', 'tot', 'share']].round(3).to_string())
pub = pd.read_csv(f'{X}/reconciliation_screening.csv')
pub = pub[pub.step.str.startswith('S1')][['dataset', 'variant', 'afg_km3', 'total_km3', 'afg_share_pct']]
chk = BASE[BASE.period_label.str.startswith('nominal')].merge(pub, on=['dataset', 'variant'])
chk['share_diff'] = chk.share - chk.afg_share_pct
print('reproduction max abs share diff vs published reconciliation:', chk.share_diff.abs().max())

# ================================================================== ITEM 6: post-1992 gauges, stationarity, out-of-sample
inv_st = pd.read_csv('data/processed/validation/station_inventory.csv').set_index('station')
post = []
for st, g in OBS.items():
    p = g[g.index >= 1993]
    if len(p) == 0:
        continue
    rec = dict(station=st, name=inv_st.name.get(st), river=inv_st.river.get(st), country=inv_st.country.get(st),
               complete_years_total=len(g), first_complete=int(g.index.min()), last_complete=int(g.index.max()),
               complete_years_from_1993=len(p), years_from_1993=f'{p.index.min()}-{p.index.max()}',
               complete_years_to_1992=int((g.index <= 1992).sum()),
               has_region=('S_' + st) in RUNOFF['ERA5-Land'].columns)
    post.append(rec)
POST = pd.DataFrame(post).sort_values('station')
POST.to_csv(f'{OUT}/item6_post1992_gauge_inventory.csv', index=False)
print(POST.to_string())

# stationarity: ratio in gauge era (<=1992) vs later (>=1993), same station
stat = []
for st in POST.station:
    for ds in RUNOFF:
        a = pairs(ds, st); 
        if a is None or len(a) == 0:
            continue
        e = a[a.index <= 1992]; l = a[a.index >= 1993]
        if len(e) >= 5 and len(l) >= 5:
            # bootstrap CI of ratio change
            def br(p):
                idx = RNG.integers(0, len(p), (2000, len(p)))
                return p['mod'].values[idx].mean(1) / p['obs'].values[idx].mean(1)
            ch = br(l) / br(e)
            stat.append(dict(station=st, name=inv_st.name.get(st), dataset=ds, n_early=len(e), early_years=f'{e.index.min()}-{e.index.max()}',
                             n_late=len(l), late_years=f'{l.index.min()}-{l.index.max()}', ratio_early=ratio_of(e), ratio_late=ratio_of(l),
                             change_pct=100 * (ratio_of(l) / ratio_of(e) - 1), change_pct_lo95=100 * (np.percentile(ch, 2.5) - 1),
                             change_pct_hi95=100 * (np.percentile(ch, 97.5) - 1),
                             obs_change_pct=100 * (l.obs.mean() / e.obs.mean() - 1), model_change_pct=100 * (l['mod'].mean() / e['mod'].mean() - 1)))
STAT = pd.DataFrame(stat)
STAT.to_csv(f'{OUT}/item6_ratio_stationarity.csv', index=False, float_format='%.4f')
print(STAT[['station', 'dataset', 'n_early', 'n_late', 'ratio_early', 'ratio_late', 'change_pct', 'change_pct_lo95', 'change_pct_hi95']].round(3).to_string())

# out-of-sample tests of the multiplicative correction
oos = []
def eval_oos(ds, st, cal, test, design):
    if len(cal) < 4 or len(test) < 3:
        return
    rc = ratio_of(cal)
    corr = test['mod'] / rc
    err = corr / test.obs - 1
    # uncorrected
    err0 = test['mod'] / test.obs - 1
    oos.append(dict(design=design, dataset=ds, station=st, name=inv_st.name.get(st), n_cal=len(cal), cal_years=f'{cal.index.min()}-{cal.index.max()}',
                    n_test=len(test), test_years=f'{test.index.min()}-{test.index.max()}', ratio_cal=rc, ratio_test=ratio_of(test),
                    corrected_volume_bias_pct=100 * (corr.mean() / test.obs.mean() - 1),
                    corrected_median_abs_annual_pct_err=100 * np.median(np.abs(err)),
                    uncorrected_volume_bias_pct=100 * (test['mod'].mean() / test.obs.mean() - 1)))

for st in sorted(OBS):
    for ds in RUNOFF:
        a = pairs(ds, st)
        if a is None or len(a) < 8:
            continue
        # T1 chronological split within the record: first half -> second half
        h = len(a) // 2
        eval_oos(ds, st, a.iloc[:h], a.iloc[h:], 'T1 first half -> second half')
        eval_oos(ds, st, a.iloc[h:], a.iloc[:h], 'T1b second half -> first half')
        # T2 gauge era -> post-1992
        e = a[a.index <= 1992]; l = a[a.index >= 1993]
        eval_oos(ds, st, e, l, 'T2 <=1992 -> >=1993')
OOS = pd.DataFrame(oos)
OOS.to_csv(f'{OUT}/item6_out_of_sample_tests.csv', index=False, float_format='%.4f')
summ = OOS.groupby(['design', 'dataset']).agg(n_stations=('station', 'count'),
        median_abs_corrected_bias_pct=('corrected_volume_bias_pct', lambda x: np.median(np.abs(x))),
        max_abs_corrected_bias_pct=('corrected_volume_bias_pct', lambda x: np.max(np.abs(x))),
        median_abs_uncorrected_bias_pct=('uncorrected_volume_bias_pct', lambda x: np.median(np.abs(x)))).reset_index()
summ.to_csv(f'{OUT}/item6_out_of_sample_summary.csv', index=False, float_format='%.2f')
print(summ.round(2).to_string())
print(OOS[OOS.design.str.startswith('T2')][['dataset', 'station', 'n_cal', 'n_test', 'ratio_cal', 'ratio_test', 'corrected_volume_bias_pct']].round(3).to_string())

# spatial transfer: ratio at one gauge applied to another (leave-one-gauge) within the same era
# sensitivity of S1 to post-1992 ratios at the gauges that have them (Vakhsh Tutkaul), others unchanged
sens = []
for ds in PRODUCTS:
    rt_all = ratio_of(pairs(ds, '17089'))
    pl = pairs(ds, '17089'); late = pl[pl.index >= 1993]; early = pl[pl.index <= 1992]
    for v in 'AB':
        b = s1(ds, v)
        s_late = s1(ds, v, ratios=dict(r_tut=ratio_of(late)))
        s_early = s1(ds, v, ratios=dict(r_tut=ratio_of(early)))
        sens.append(dict(dataset=ds, variant=v, r_tut_all=rt_all, r_tut_early=ratio_of(early), r_tut_late=ratio_of(late),
                         share_base=b['share'], share_tut_late=s_late['share'], share_tut_early=s_early['share']))
SENS = pd.DataFrame(sens)
SENS.to_csv(f'{OUT}/item6_s1_sensitivity_post1992_vakhsh.csv', index=False, float_format='%.4f')
print(SENS.round(3).to_string())

# ================================================================== ITEM 7: uncertainty propagation
def boot_ratio(p, n=NB):
    idx = RNG.integers(0, len(p), (n, len(p)))
    return p['mod'].values[idx].mean(1) / p['obs'].values[idx].mean(1)

def boot_kunduz(ds, n=NB):
    heads = [pairs(ds, s) for s in HEAD]
    years = sorted(set.intersection(*[set(h.index) for h in heads]))
    Hm = np.array([h.loc[years, 'mod'].values for h in heads])   # 3 x ny
    Ho = np.array([h.loc[years, 'obs'].values for h in heads])
    idx = RNG.integers(0, len(years), (n, len(years)))
    rr = np.stack([Hm[i][idx].mean(1) / Ho[i][idx].mean(1) for i in range(3)])
    k1 = np.median(rr, axis=0)
    t = RUNOFF[ds]
    gg = oy[oy.station.isin(UPPER)].pivot_table(index='year', columns='station', values='obs').dropna()
    yrs = [y for y in gg.index if y in t.index]
    m = t.loc[yrs, ['S_' + s for s in UPPER]].sum(axis=1).values; ob = gg.loc[yrs].sum(axis=1).values
    idx2 = RNG.integers(0, len(yrs), (n, len(yrs)))
    k2 = m[idx2].mean(1) / ob[idx2].mean(1)
    return k1, k2

def boot_npdiff(n=NB):
    d = (gcom[NP] - gcom[KOK]).values
    idx = RNG.integers(0, len(d), (n, len(d)))
    return d[idx].mean(1), d

MC = {}
rows = []
for ds in PRODUCTS:
    rn = boot_ratio(pairs(ds, NP)); rk = boot_ratio(pairs(ds, KOK)); rt = boot_ratio(pairs(ds, '17089')); rf = boot_ratio(pairs(ds, '17137'))
    k1, k2 = boot_kunduz(ds)
    nd, draw = boot_npdiff()
    for v in 'AB':
        shares = np.empty(NB); afgs = np.empty(NB)
        for i in range(NB):
            s = s1(ds, v, ratios=dict(r_np=rn[i], r_kok=rk[i], r_tut=rt[i], r_kaf=rf[i], r_k1=k1[i], r_k2=k2[i]), np_nk_obs=nd[i])
            shares[i] = s['share']; afgs[i] = s['afg']
        MC[(ds, v)] = shares
        b = s1(ds, v)
        rows.append(dict(dataset=ds, variant=v, years=f"{D[ds].loc[1991:2020].index.min()}-{D[ds].loc[1991:2020].index.max()}",
                         share_point=b['share'], share_mc_median=np.median(shares), share_p2_5=np.percentile(shares, 2.5),
                         share_p97_5=np.percentile(shares, 97.5), afg_point=b['afg'], afg_p2_5=np.percentile(afgs, 2.5),
                         afg_p97_5=np.percentile(afgs, 97.5),
                         n_np=len(pairs(ds, NP)), n_kok=len(pairs(ds, KOK)), n_tut=len(pairs(ds, '17089')), n_kaf=len(pairs(ds, '17137')),
                         n_npdiff_years=len(gcom)))
# pooled: each draw picks one of the six estimates at random (equal weight) -> structural + sampling
pool = np.concatenate([MC[k] for k in MC])
pick = np.concatenate([MC[k][RNG.integers(0, NB, NB)] for k in MC])
rows.append(dict(dataset='pooled six estimates (equal weight)', variant='A+B', share_point=np.nan, share_mc_median=np.median(pick),
                 share_p2_5=np.percentile(pick, 2.5), share_p97_5=np.percentile(pick, 97.5),
                 share_min_envelope=min(np.percentile(MC[k], 2.5) for k in MC), share_max_envelope=max(np.percentile(MC[k], 97.5) for k in MC)))
MCR = pd.DataFrame(rows)
MCR.to_csv(f'{OUT}/item7_s1_bootstrap_intervals.csv', index=False, float_format='%.4f')
print(MCR.round(3).to_string())
print('NP-Kokcha common years', list(gcom.index), (gcom[NP] - gcom[KOK]).round(3).tolist())

# gauge-ratio sampling intervals themselves
gr = []
for ds in PRODUCTS:
    for st, lab in [(NP, 'Nizhniy Pyandzh'), (KOK, 'Kokcha Khojaghar'), ('17089', 'Vakhsh Tutkaul'), ('17137', 'Kafirnigan Tartki')]:
        p = pairs(ds, st); brr = boot_ratio(p, 4000)
        gr.append(dict(dataset=ds, station=st, gauge=lab, n_years=len(p), years=f'{p.index.min()}-{p.index.max()}', ratio=ratio_of(p),
                       p2_5=np.percentile(brr, 2.5), p97_5=np.percentile(brr, 97.5)))
    k1, k2 = boot_kunduz(ds, 4000)
    r1, r2, _ = kunduz_ratios(ds)
    gr.append(dict(dataset=ds, station='headwater median', gauge='Kunduz K1', ratio=r1, p2_5=np.percentile(k1, 2.5), p97_5=np.percentile(k1, 97.5)))
    gr.append(dict(dataset=ds, station='Gerdab+Pul-i-Chugha', gauge='Kunduz K2', ratio=r2, p2_5=np.percentile(k2, 2.5), p97_5=np.percentile(k2, 97.5)))
pd.DataFrame(gr).to_csv(f'{OUT}/item7_gauge_ratio_bootstrap.csv', index=False, float_format='%.4f')

# stationarity sensitivity: scale the Vakhsh ratio by the late/early change; for Panj and Afghan gauges no later data exist,
# so apply the largest observed late/early change among Tajik/Uzbek gauges with both periods as a bound (reported, not a CI)
stsens = []
for ds in PRODUCTS:
    sub = STAT[(STAT.dataset == ds)]
    for v in 'AB':
        b = s1(ds, v)['share']
        rec = dict(dataset=ds, variant=v, share_base=b)
        for _, r in sub.iterrows():
            f = r.ratio_late / r.ratio_early
            # apply the same relative change to the Panj ratio and to the Kokcha ratio separately and together
            rec[f'share_if_Panj_ratio_changes_as_{r.station}'] = s1(ds, v, ratios=dict(r_np=b and s1(ds, v)['r_np'] * f))['share']
        stsens.append(rec)
pd.DataFrame(stsens).to_csv(f'{OUT}/item7_stationarity_sensitivity.csv', index=False, float_format='%.4f')

# proxy transfer across the border (audit RP4.2-transfer)
B = pd.read_csv(f'{X}/panj_bank_split_screening.csv')
tr = []
for _, r in B.iterrows():
    g = r['obs_per_proxy Gunt-Khorog (TJK only)']
    af = {k: r['obs_per_proxy ' + k] for k in ['Kokcha-Khojaghar (AFG only)', 'Kokcha-Jurm (AFG only)', 'Warduj-Baharak (AFG only)']}
    dev = {k: v / g - 1 for k, v in af.items()}
    mx = max(dev, key=lambda k: abs(dev[k]))
    tr.append(dict(proxy=r.proxy, afg_share_of_NP_nonKokcha=r.AFG_share_of_NP_nonKokcha, gunt_obs_per_proxy=g,
                   **{f'ratio_to_gunt {k}': 1 + d for k, d in dev.items()},
                   max_abs_dev_pct=100 * abs(dev[mx]), signed_dev_at_max_pct=100 * dev[mx], within_15pct=abs(dev[mx]) <= 0.15,
                   afg_median_obs_per_proxy=float(np.median(list(af.values()))), afg_median_to_gunt=float(np.median(list(af.values()))) / g))
TR = pd.DataFrame(tr)
TR.to_csv(f'{OUT}/proxy_transfer_across_border.csv', index=False, float_format='%.4f')
print(TR[['proxy', 'afg_share_of_NP_nonKokcha', 'max_abs_dev_pct', 'signed_dev_at_max_pct', 'within_15pct', 'afg_median_to_gunt']].round(3).to_string())

# proxy bank-fraction uncertainty propagated to variant-B-type S1: replace each dataset's own bank fraction by each of the 12 proxies
pf = []
fracs = B.set_index('proxy').AFG_share_of_NP_nonKokcha
for ds in PRODUCTS:
    t = D[ds].loc[1991:2020].mean()
    s = s1(ds, 'B')
    cy = [y for y in gcom.index if y in D[ds].index]
    clim = t['NP_nonKokcha'] / D[ds].loc[cy, 'NP_nonKokcha'].mean()
    npo = (gcom[NP] - gcom[KOK]).mean()
    own = t['AFG_Panj_nonKokcha'] / t['NP_nonKokcha']
    for pname, f in fracs.items():
        nk = npo * clim * f; tjk = npo * clim * (1 - f)
        afg = s['kok'] + s['kun'] + nk + s['rest']; non = tjk + s['vak'] + s['nrest']
        pf.append(dict(dataset=ds, proxy=pname, proxy_fraction=f, own_fraction=own, afg_panj_nonKokcha_km3=nk, share=100 * afg / (afg + non)))
PF = pd.DataFrame(pf)
PF.to_csv(f'{OUT}/item7_proxy_fraction_propagation.csv', index=False, float_format='%.4f')
print(PF.groupby('dataset').share.agg(['min', 'median', 'max']).round(2).to_string())
print('done')
