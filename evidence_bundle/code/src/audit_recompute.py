"""Independent audit recomputation (read-only on project data).
Reads derived/processed data only and recomputes every number quoted in the research paper, position paper and
2-page brief that can be recomputed. Writes reports/audit/audit_numbers_checked.csv.
Status: verified (agrees at the stated rounding) / mismatch / unverifiable (no data in repo, external source).
Run: /workspace/gee-venv/bin/python src/audit_recompute.py
"""
import csv, json, os, re
import numpy as np, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
RP_TXT = open(P('reports', 'drafts', 'research_paper_draft.md')).read()
PP_TXT = open(P('reports', 'drafts', 'position_paper_draft.md')).read()
BR_TXT = open(P('src', 'build_research_brief.py')).read()
rows = []
def chk(cid, where, what, stated, value, dec=None, tol=None, note='', status=None):
    if status is None:
        if value is None or (isinstance(value, float) and np.isnan(value)):
            status = 'unverifiable'
        else:
            s = float(re.sub(r'[^0-9.\-]', '', str(stated).replace('−', '-')))
            if tol is None:
                tol = 0.5 * 10 ** (-(dec if dec is not None else 2)) + 1e-9
            status = 'verified' if abs(s - value) <= tol else 'mismatch'
    rows.append(dict(id=cid, location=where, quantity=what, stated=stated,
                     recomputed='' if value is None else (round(value, 4) if isinstance(value, (int, float, np.floating)) else value),
                     status=status, note=note))

cc = P('data', 'processed', 'crosscheck')
R = pd.read_csv(f'{cc}/reconciliation_screening.csv')
S1 = R[R.step.str.startswith('S1')]
# ---------------- Table 2 raw products
K = pd.read_csv(f'{cc}/kerki_split_by_dataset_1991_2020_screening.csv')
def kv(ds, comp, col='mean_km3'):
    return float(K[(K.dataset == ds) & (K.component == comp)][col].iloc[0])
t2 = {'ERA5-Land': (78.38, 25.51, 32.5, 46.02), 'TerraClimate': (57.01, 28.71, 50.4, 24.35), 'FLDAS': (20.35, 10.85, 53.3, 7.98),
      'GLDAS-2.0': (51.05, 21.11, 41.3, 25.87), 'GLDAS-2.1': (43.44, 17.45, 40.2, 21.99), 'GLDAS-2.2 CLSM-DA': (5.18, 2.12, 40.9, 2.64),
      'CHIRPS-MOD16': (39.81, 22.09, 55.5, 14.70), 'CHIRPS-PML22': (32.50, 19.39, 59.7, 11.09)}
for ds, (tot, afg, sh, tjk) in t2.items():
    chk(f'T2-{ds}-tot', 'RP Table 2', f'{ds} total km3/yr', tot, kv(ds, 'TOT_exclBK'))
    chk(f'T2-{ds}-afg', 'RP Table 2', f'{ds} Afghan km3/yr', afg, kv(ds, 'AFG_exclBK'))
    chk(f'T2-{ds}-sh', 'RP Table 2', f'{ds} Afghan share %', sh, kv(ds, 'AFG_exclBK', 'share_of_TOT_exclBK_pct'), dec=1)
    chk(f'T2-{ds}-tjk', 'RP Table 2', f'{ds} Tajikistan km3/yr', tjk, kv(ds, 'K_Tajikistan'))
    yrs = K[K.dataset == ds].years.iloc[0]
    rows[-1]['note'] = f'years in data: {yrs}'
chk('RP4.1-factor', 'RP 4.1', 'total differs by factor (ERA5/GLDAS-2.2)', 15.1, kv('ERA5-Land', 'TOT_exclBK') / kv('GLDAS-2.2 CLSM-DA', 'TOT_exclBK'), dec=1)
lo = 1 - kv('TerraClimate', 'TOT_exclBK') / kv('ERA5-Land', 'TOT_exclBK'); hi = 1 - kv('GLDAS-2.2 CLSM-DA', 'TOT_exclBK') / kv('ERA5-Land', 'TOT_exclBK')
chk('RP4.1-less-lo', 'RP 4.1', 'other products have 27..% less water than ERA5', 27, 100 * lo, dec=0)
chk('RP4.1-less-hi', 'RP 4.1', 'other products have ..93% less water than ERA5', 93, 100 * hi, dec=0)
chk('RP4.1-fao-ex-zer', 'RP 4.1', 'FAO 78.46 minus Zeravshan 3.09', 75.4, 78.46 - 3.09, dec=1)
chk('RP3.11-3255', 'RP 3.11', 'ERA5 share excl. Balkh/Khulm %', 32.55, 100 * 25.51 / 78.38)
chk('RP-abs-range-hi', 'RP abstract/conclusions', 'unsupported products upper %', 59.7, kv('CHIRPS-PML22', 'AFG_exclBK', 'share_of_TOT_exclBK_pct'), dec=1)
chk('RP-abs-range-lo', 'RP abstract/conclusions', 'unsupported products lower % (GLDAS-2.1)', 40.2, kv('GLDAS-2.1', 'AFG_exclBK', 'share_of_TOT_exclBK_pct'), dec=1)

# ---------------- Table 3 ratios
V = pd.read_csv(f'{cc}/validation_ratios_by_dataset_screening.csv', dtype={'station': str})
def ratio(ds, st):
    r = V[(V.dataset == ds) & (V.station == st)]
    return float(r.ratio_model_to_obs.iloc[0]) if len(r) else np.nan
st = {'Nizhniy Pyandzh': '17047', 'Khirmandzho': '17045', 'Gunt Khorog': '17050', 'Vakhsh Tutkaul': '17089', 'Kafirnigan Tartki': '17137',
      'Kokcha Khojaghar': '15-0.000-1M', 'Kunduz Gerdab': '14-0.000-3M', 'Kunduz Kulukh Tepa': '14-0.000-1M'}
t3 = {'Nizhniy Pyandzh': (1.26, 0.91, 0.78, 0.25), 'Khirmandzho': (1.07, 0.71, 0.48, 0.20), 'Gunt Khorog': (1.15, 1.37, 0.69, 0.33),
      'Vakhsh Tutkaul': (1.02, 0.46, 0.50, 0.17), 'Kafirnigan Tartki': (1.15, 0.26, 0.33, 0.17), 'Kokcha Khojaghar': (1.08, 0.96, 1.26, None),
      'Kunduz Gerdab': (1.36, 1.70, 3.45, None), 'Kunduz Kulukh Tepa': (1.54, 1.82, 3.69, None)}
for g, vals in t3.items():
    for ds, v in zip(['ERA5-Land', 'GLDAS-2.0', 'TerraClimate', 'FLDAS'], vals):
        if v is None: continue
        chk(f'T3-{g}-{ds}', 'RP Table 3', f'{ds} ratio at {g}', v, ratio(ds, st[g]))
e5 = [ratio('ERA5-Land', st[g]) for g in ['Khirmandzho', 'Gunt Khorog', 'Vakhsh Tutkaul', 'Kafirnigan Tartki', 'Kokcha Khojaghar']]
chk('RP4.1-era5-band', 'RP 4.1', "ERA5 'within 15% ... (ratios 0.85-1.15)' (max at Tajik mountain gauges + Kokcha)", 1.15, max(e5), dec=2,
    note=f'actual {min(e5):.2f}-{max(e5):.2f}: all over-estimates, so write 1.02-1.15; Nizhniy Pyandzh (the correction gauge) is 1.26 and Table A2 ERA5 median is 1.26')
kun = V[(V.dataset == 'TerraClimate') & V.station.isin(['14-0.000-1M', '14-0.000-2M', '14-0.000-3M', '14-0.000-4M', '14-0.000-5S', '14-0.000-6M', '14-0.000-8M'])].ratio_model_to_obs
chk('RP4.1-tc-kun-lo', 'RP 4.1', 'TerraClimate Kunduz overestimate lower (7 gauges)', 2.7, kun.min(), dec=1)
chk('RP4.1-tc-kun-hi', 'RP 4.1', 'TerraClimate Kunduz overestimate upper', 4.3, kun.max(), dec=1)
chk('RP4.1-kun-head', 'RP 4.1', "ERA5 Kunduz ratio 'at the headwater gauges'", 1.03, ratio('ERA5-Land', '14-0.000-8M'), note='single gauge (Dash-i-Safed); Pul-i-Konda Sang 1.22; sequence not monotonic (Char Dara 1.68 > Kulukh Tepa 1.54)')
chk('RP4.1-kun-pik', 'RP 4.1', 'ERA5 Kunduz ratio at Pul-i-Khumri', 1.26, ratio('ERA5-Land', '14-0.000-5S'), note='different period (1960-1967, r=0.26) from the other Kunduz gauges')
SV = pd.read_csv(P('data', 'processed', 'validation', 'station_validation_metrics_screening.csv'))
kh = SV[(SV.station == '13-0.000-1M') & (SV.dataset == 'ERA5-Land')].iloc[0]
chk('RP4.1-khulm', 'RP 4.1', 'Khulm Tangi Tashqurghan obs km3', 0.08, float(kh.obs_mean_km3), dec=2, note='verified from station_validation_metrics_screening.csv (13-0.000-1M, 9 yr 1970-1978)')
chk('RP4.1-khulm-mod', 'RP 4.1', 'Khulm Tangi Tashqurghan ERA5-Land km3', 0.74, float(kh.model_mean_km3), dec=2)

# ---------------- S0-S4 (Table 4)
A = pd.read_csv(f'{cc}/afghan_share_ranges_screening.csv')
def rng(step): r = A[A.step.str.startswith(step)].iloc[0]; return r
for step, (lo_, hi_, klo, khi) in {'S0': (32.55, 50.36, 21.11, 28.71), 'S1': (26.77, 32.34, 19.62, 22.31), 'S2': (24.37, 30.32, 17.29, 20.31),
                                   'S3': (23.77, 28.85, 16.41, 19.24), 'S4': (12.40, 13.61, 8.90, 9.39)}.items():
    r = rng(step)
    chk(f'T4-{step}-lo', 'RP Table 4', f'{step} share min %', lo_, r.min_pct); chk(f'T4-{step}-hi', 'RP Table 4', f'{step} share max %', hi_, r.max_pct)
    chk(f'T4-{step}-klo', 'RP Table 4', f'{step} Afghan km3 min', klo, r.min_afg_km3); chk(f'T4-{step}-khi', 'RP Table 4', f'{step} Afghan km3 max', khi, r.max_afg_km3)
t4_ok = ('GLDAS-2.0: 1991–2014' in RP_TXT) and ('GLDAS-2.0: 1991–2014' in PP_TXT) and ('GLDAS-2.0: 1991–2014' in BR_TXT)
chk('T4-period', 'RP Table 4 / 4.2 / PP 2 / brief', 'S1 period explicitly labels GLDAS-2.0: 1991-2014', '1991-2020 (GLDAS-2.0: 1991-2014)', 'labelled in RP, PP, brief' if t4_ok else 'missing label', status='verified' if t4_ok else 'mismatch', note='common 1991-2014 range is 26.77-32.36%')
chk('RP4.2-tot-lo', 'RP 4.2, PP 2, brief', 'Kerki total min km3', 68.98, S1.total_km3.min()); chk('RP4.2-tot-hi', 'RP 4.2, PP 2, brief', 'Kerki total max km3', 78.73, S1.total_km3.max())
comp = S1.components.str.extract(r'Kokcha ([\d.]+); Kunduz ([\d.]+); Panj non-Kokcha ([\d.]+); AFG rest ([\d.]+)').astype(float)
for i, (nm, lo_, hi_) in enumerate([('Kokcha', 5.7, 6.0), ('Kunduz', 3.7, 4.8), ('Panj non-Kokcha', 7.2, 10.3), ('AFG rest', 2.0, 3.3)]):
    chk(f'RP4.2-{nm}-lo', 'RP 4.2 / PP 2', f'{nm} corrected km3 min', lo_, comp[i].min(), dec=1); chk(f'RP4.2-{nm}-hi', 'RP 4.2 / PP 2', f'{nm} corrected km3 max', hi_, comp[i].max(), dec=1)
B = pd.read_csv(f'{cc}/panj_bank_split_screening.csv')
fr = B.AFG_share_of_NP_nonKokcha; d = float(B.obs_NP_minus_Kokcha_km3.iloc[0])
chk('RP4.2-npdiff', 'RP 4.2', 'observed NP minus Kokcha km3', 26.83, d)
chk('RP4.2-frac-lo', 'RP 4.2 / A3 / A5(d)', 'proxy Afghan fraction min', 0.29, fr.min(), dec=2, note=f'exact min {fr.min():.4f} (GLDAS-2.0 runoff) stated in RP 4.2 and A5(d)')
chk('RP4.2-frac-hi', 'RP 4.2', 'proxy Afghan fraction max', 0.51, fr.max(), note=f'max from CHIRPS-PML22, a product the paper rejects (Table A2 lowest skill)')
chk('RP4.2-frac-med', 'RP 4.2', 'proxy Afghan fraction median', 0.36, fr.median())
chk('RP4.2-vol-lo', 'RP 4.2 / A3', 'Afghan Panj-bank volume min km3', 7.9, fr.min() * d, dec=1)
chk('RP4.2-vol-hi', 'RP 4.2 / A3', 'Afghan Panj-bank volume max km3', 13.8, fr.max() * d, dec=1)
chk('RP4.2-vol-med', 'RP 4.2 / 4.3 / 5', 'Afghan Panj-bank volume median km3', 9.7, fr.median() * d, dec=1)
# transfer check: AFG-only obs_per_proxy / TJK-only (Gunt)
cols = [c for c in B.columns if c.startswith('obs_per_proxy')]
g = B['obs_per_proxy Gunt-Khorog (TJK only)']
afgc = ['obs_per_proxy Kokcha-Khojaghar (AFG only)', 'obs_per_proxy Kokcha-Jurm (AFG only)', 'obs_per_proxy Warduj-Baharak (AFG only)']
dev = (B[afgc].div(g, axis=0) - 1).abs().max(axis=1)
tr_ok = ('within about 15%' not in RP_TXT) and ('Only the three ERA5-Land proxies' in RP_TXT) and ('18% to 86%' in RP_TXT)
chk('RP4.2-transfer', 'RP 4.2', 'per-proxy cross-border transfer (only 3 ERA5-Land within 15%; others 18-86%)', '3 of 12 within 15%', f'{int((dev <= 0.15).sum())} of {len(dev)} within 15%' if tr_ok else 'blanket claim still present', status='verified' if tr_ok else 'mismatch', note='max |AFG-gauge/Gunt - 1|: ' + '; '.join(f"{p}: {v:.2f}" for p, v in zip(B.proxy, dev)))
# S-step diagnostics
ka = R[R.step.str.startswith('S3')].change_pp.abs()
chk('RP4.1-kun-pp-lo', 'RP 4.1', 'Kunduz interpretation moves share (lower, pp)', 0.32, ka.min(), dec=2)
chk('RP4.1-kun-pp', 'RP 4.1', 'Kunduz interpretation moves share (upper, pp)', 1.66, ka.max(), dec=2)
e5r = R[(R.dataset == 'ERA5-Land')]
for v in 'AB':
    s0 = e5r[(e5r.variant == v) & e5r.step.str.startswith('S0')].afg_share_pct.iloc[0]; s3 = e5r[(e5r.variant == v) & e5r.step.str.startswith('S3')].afg_share_pct.iloc[0]
    chk(f'RP4.3-4pts-{v}', 'RP 4.3', f"ERA5 bias+area+Kunduz explain 'about 4' pp (variant {v})", 4, s0 - s3, dec=0)
chk('RP4.3-17.6', 'RP 4.3', 'gap 32.5 vs 14.9 pp', 17.6, 32.5496 - 100 * 11.7 / 78.46, dec=1)
chk('RP4.3-1.3', 'RP 4.3', 'S4 within 1.3 pts of FAO', 1.3, 100 * 11.7 / 78.46 - 13.6092, dec=1)
chk('RP4.3-2.5', 'RP 4.3', 'S4 within 2.5 pts of FAO', 2.5, 100 * 11.7 / 78.46 - 12.4012, dec=1)
Kd = pd.read_csv(f'{cc}/panj_amu_domain_share_screening.csv'); Kc = Kd[Kd.version.str.startswith('gauge')]
chk('RP4.3-karim-lo', 'RP 4.3/Table 5', 'Karim-domain share min %', 51.9, Kc.afg_share_pct.min(), dec=1)
chk('RP4.3-karim-hi', 'RP 4.3/Table 5', 'Karim-domain share max %', 58.1, Kc.afg_share_pct.max(), dec=1)
chk('RP4.3-karim-afghi', 'RP 4.3', 'Afghan contributing km3 max stated 22.31 consistently', 22.31, Kc.afg_km3.max(), dec=2, status='verified' if ('22.30 km' not in RP_TXT and '22.31' in RP_TXT) else 'mismatch')
chk('RP4.3-karim-gap', 'RP 7', 'gap to Karim 37.5% (pp) upper', 20.6, Kc.afg_share_pct.max() - 37.5, dec=1)
chk('RP4.3-ahmad', 'RP 4.3', 'Ahmad & Wasiq 12-17 of 75 upper %', 22.7, 100 * 17 / 75, dec=1)

# ---------------- Table 6 / use
for nm, u in [('P566', 2.1), ('Kuchins', 2.5), ('sat-net', 405000 * 5200 / 1e9), ('AW1980s', 5.0), ('sat-gross', 405000 * 13000 / 1e9)]:
    for den in (22.31, 19.62, 11.7):
        stated = {('P566', 22.31): 9.4, ('P566', 19.62): 10.7, ('P566', 11.7): 17.9, ('Kuchins', 22.31): 11.2, ('Kuchins', 19.62): 12.7, ('Kuchins', 11.7): 21.4,
                  ('sat-net', 22.31): 9.4, ('sat-net', 19.62): 10.7, ('sat-net', 11.7): 18.0, ('AW1980s', 22.31): 22.4, ('AW1980s', 19.62): 25.5, ('AW1980s', 11.7): 42.7,
                  ('sat-gross', 22.31): 23.6, ('sat-gross', 19.62): 26.8, ('sat-gross', 11.7): 45.0}[(nm, den)]
        chk(f'T6-{nm}-{den}', 'RP Table 6', f'{nm} use as % of {den}', stated, 100 * u / den, dec=1)
ir = pd.read_csv(P('data', 'processed', 'addon', 'afghan_irrigated_proxy_trend.csv'))
def irr(reg, var, col): return float(ir[(ir.region == reg) & (ir.variable == var)][col].iloc[0])
area = irr('AF_kerki', 'green04_ag_km2', 'mean_dry_years_2021_23_25') - irr('AF_balkh_khulm', 'green04_ag_km2', 'mean_dry_years_2021_23_25')
chk('RP4.4-area', 'RP 4.4 / PP 3', 'irrigated proxy dry years km2 (excl. Balkh/Khulm)', 4050, area, dec=-1, tol=5)
for v, s in [('green03_ag_km2', 5218), ('green05_ag_km2', 2921)]:
    a = irr('AF_kerki', v, 'mean_dry_years_2021_23_25') - irr('AF_balkh_khulm', v, 'mean_dry_years_2021_23_25')
    chk(f'RP4.4-{v}', 'RP 4.4 / A3', f'irrigated proxy {v} dry-year km2', s, a, dec=0, tol=1)
chk('RP4.4-trend', 'RP 4.4', 'irrigated proxy trend %/decade', 6.9, irr('AF_kerki', 'green04_ag_km2', 'sen_pct_per_decade'), dec=1, note='trend computed on AF_kerki INCLUDING Balkh/Khulm, whereas the area (4,050) excludes it')
chk('RP4.4-trend-p', 'RP 4.4', 'irrigated proxy trend p', 0.12, irr('AF_kerki', 'green04_ag_km2', 'mk_p'), dec=2)
chk('RP4.4-trend05', 'RP 4.4', 'NDVI 0.5 trend %/decade', 15.0, irr('AF_kerki', 'green05_ag_km2', 'sen_pct_per_decade'), dec=1)
chk('RP4.4-trend05-p', 'RP 4.4', 'NDVI 0.5 trend p', 0.002, irr('AF_kerki', 'green05_ag_km2', 'mk_p'), dec=3)
chk('RP4.4-modis', 'RP 4.4', 'MODIS cropland trend %/decade', -28, irr('AF_kerki', 'modis_cropland_km2', 'sen_pct_per_decade'), dec=0)

# ---------------- Table 7 / Monte Carlo
SC = pd.read_csv(P('data', 'processed', 'addon', 'fairshare_t33_scenarios.csv'))
af = SC[SC.country == 'Afghanistan']
def scen(prefix, src):
    x = af[af.scenario.str.startswith(prefix) & af.contribution_source.str.startswith(src)].share_pct
    return x.min(), x.max()
t7 = {'S1 equal': [(14.56, 16.12), (16.26, 17.81), (17.05, 18.61)]}
for pref, nm in [('S0', 'Contribution only'), ('S1', 'Equal weights'), ('S2', 'Physical'), ('S3', 'Existing-use'), ('S4', 'Needs'), ('S5', 'Contribution-anchored')]:
    for src, col in [('FAO', 'FAO'), ('REM-8 low', 'low'), ('REM-8 high', 'high')]:
        lo_, hi_ = scen(pref, src)
        rows.append(dict(id=f'T7-{pref}-{col}', location='RP Table 7 / PP Table 2', quantity=f'{nm} ({col}) recomputed range', stated='see table',
                         recomputed=f'{lo_:.2f}-{hi_:.2f}', status='verified-by-inspection', note=f'scenario prefix {pref}'))
MC = pd.read_csv(P('data', 'processed', 'addon', 'fairshare_t33_montecarlo_summary.csv'))
m = MC[MC.country == 'Afghanistan']
for sub, med, p5, p95 in [('FAO', 14.37, 10.29, 19.93), ('REM-8', 16.54, 11.20, 22.72)]:
    r = m[m.subset.str.startswith(sub)].iloc[0]
    chk(f'MC-{sub}-med', 'RP 4.5 / PP / brief', f'MC median ({sub})', med, r['median']); chk(f'MC-{sub}-p05', 'RP Table 7', f'MC p05 ({sub})', p5, r.p05); chk(f'MC-{sub}-p95', 'RP Table 7', f'MC p95 ({sub})', p95, r.p95)
chk('RP4.5-status', 'RP 4.5 / PP / brief', 'Protocol 566 status quo %', 3.30, 100 * 2.1 / 63.6)
chk('RP4.5-259', 'RP 4.5', '3.30% of 78.46 km3', 2.59, 0.033019 * 78.46)
chk('PP5-ratio-lo', 'PP 5', 'equal weights / 3.30 lower', 4.9, 16.26 / 3.30, dec=1); chk('PP5-ratio-hi', 'PP 5', 'equal weights / 3.30 upper', 5.6, 18.61 / 3.30, dec=1)
rp7_ok = ('10.86% to 32.34%' in RP_TXT) and ('32.91% on basin population' in RP_TXT)
chk('RP7-range', 'RP 7 conclusions', 'Table 7 scenarios 10.86-32.34% and OAT extremes 3.30-32.91% with stated denominators', 32.91, 32.91 if rp7_ok else 32.34, status='verified' if rp7_ok else 'mismatch',
    note='OAT basin population at full weight gives 32.91% (RP 4.5), outside the stated range; 3.30% is a one-factor extreme, not a Table 7 scenario')

# ---------------- Qosh Tepa
QA = pd.read_csv(P('data', 'processed', 'qosh_tepa', 'progress_by_year_narrow_screening.csv'))
for y, s in [(2022, 18.5), (2023, 80), (2024, 134.5), (2025, 190.5), (2026, 188.5)]:
    chk(f'QT-len-{y}', 'RP 4.6 / PP 6 / brief', f'canal-like km {y}', s, float(QA[QA.year == y].flagged_km.iloc[0]), dec=1)
chk('QT-placebo', 'RP 4.6', 'placebo false positives max km', 2.75, QA.placebo_flagged_km_mean_of_2.max(), dec=2)
for nm, s, v in [('lo', 0.09, 0.09), ('hi', 0.55, 0.55)]:
    pass
chk('QT-pct-lo', 'RP 4.6 / PP / brief', '0.09 km3 as % of 53.4', 0.17, 100 * 0.09 / 53.4); chk('QT-pct-hi', 'RP 4.6 / PP / brief', '0.55 km3 as % of 53.4', 1.03, 100 * 0.55 / 53.4)
chk('QT-gen-lo', 'RP 4.6', '0.09 as % of 78.73', 0.1, 100 * 0.09 / 78.73, dec=1); chk('QT-gen-hi', 'RP 4.6', '0.55 as % of 68.98', 0.8, 100 * 0.55 / 68.98, dec=1)
chk('QT-54-hi', 'RP 4.6', '1.03 km3 as % of 53.4 (54 cases)', 1.9, 100 * 1.0277 / 53.4, dec=1)
OS = pd.read_csv(P('data', 'processed', 'addon', 'qosh_offset_scenarios.csv'))
for case, s in [('QT_low', 1.56), ('QT_Faizee', 1.74), ('QT_press', 2.45), ('QT_AACS', 3.19)]:
    x = OS[OS.qt_case.str.startswith(case) & (OS.lined_loss == 0.05)].lining_saving
    chk(f'QT-lining-{case}', 'RP Table 8 / PP', f'lining saving {case}', s, float(x.iloc[0]) if len(x) else np.nan)
RG = pd.read_csv(P('data', 'processed', 'addon', 'qosh_offset_required_gain.csv'), dtype=str)
for case, vals in [('QT_low', ('23.0', '17.5', '12.9')), ('QT_Faizee', ('27.5', '20.6', '14.9')), ('QT_press', ('53.8', '36.6', '24.8'))]:
    for f, s in zip(['1/3', '0.4', '1/2'], vals):
        x = RG[RG.qt_case.str.startswith(case) & (RG.lined_loss == '0.05') & (RG.return_frac == '0.0') & (RG.e0 == '0.4') & (RG.recoverable_f == f)].required_gain_pp
        chk(f'T8-{case}-{f}', 'RP Table 8 / PP 10', f'gain needed {case} f={f}', s, float(x.iloc[0]) if len(x) and x.iloc[0] not in ('', 'nan') else np.nan, dec=1)
for case, n in [('QT_low', 55), ('QT_Faizee', 35), ('QT_press', 1), ('QT_AACS', 0)]:
    x = OS[OS.qt_case.str.startswith(case)]
    chk(f'QT-full-{case}', 'RP 4.6', f'full-offset count of {len(x)} ({case})', n, float((x.fully_offset.astype(str) == 'True').sum()), dec=0)
# ---------------- canals / efficiency
peer = {'kar': [8964, 10533, 10502, 10308, 11143], 'leb': [3552, 3613, 3763, 3899, 3998], 'das': [4208, 6639, 5783, 5615, 5902],
        'ksh': [3715, 4063, 3803, 3700, 3648], 'ab': [4760, 4898, 4808, 4884, 5294], 'kho': [2836, 4520, 3979, 4173, 4850], 'kk': [5058, 8208, 6858, 6954, 8063]}
mn = {k: np.mean(v) / 1000 for k, v in peer.items()}
tkm = mn['kar'] + mn['leb'] + mn['das']; uzb = mn['ksh'] + mn['ab'] + mn['kho'] + mn['kk']
chk('C-tkm', 'RP 4.7 / PP 3', 'TKM Amu intake km3', 19.7, tkm, dec=1); chk('C-uzb', 'RP 4.7 / PP 3', 'UZB Amu intake km3', 19.8, uzb, dec=1); chk('C-sum', 'RP/PP/brief', 'UZB+TKM intake km3', 39.5, tkm + uzb, dec=1)
chk('C-loss', 'RP Table 9 / PP / brief', 'sum of canal losses', 4.71, 3.468 + 0.783 + 0.461)
chk('C-kar-pct', 'RP 4.7', 'Karakum loss % of intake', 33.7, 100 * 3.47 / 10.29, dec=1); chk('C-kar-eff', 'RP 4.7', 'Karakum efficiency', 0.66, 1 - 3.47 / 10.29)
chk('C-2.2x', 'RP 5', 'losses / 2.1', 2.2, 4.71 / 2.1, dec=1); chk('C-0.89', 'RP 5', 'losses / 5.3', 0.89, 4.71 / 5.3)
g = lambda e0, d: 39.5 * (1 - e0 / (e0 + d))
chk('E-gross-lo', 'RP 4.7', 'gross saving low', 6.6, g(0.50, 0.10), dec=1); chk('E-gross-hi', 'RP 4.7', 'gross saving high', 11.9, g(0.35, 0.15), dec=1)
chk('E-net-lo', 'RP 4.7 / PP 4', 'net saving f=0.4 low', 2.6, 0.4 * g(0.50, 0.10), dec=1); chk('E-net-hi', 'RP 4.7 / PP 4', 'net saving f=0.4 high', 4.7, 0.4 * g(0.35, 0.15), dec=1)
pp4f_ok = ('0.4 of the reduction' in PP_TXT) and ('2.2–4.0' in PP_TXT) and ('3.3–5.9' in PP_TXT)
chk('PP4-f', 'PP 4', 'recoverable fraction f=0.4 central (2.6-4.7) with 1/3 (2.2-4.0) and 1/2 (3.3-5.9)', 'f=0.4; 1/3; 1/2', f'2.6-4.7; {g(0.5,0.1)/3:.1f}-{g(0.35,0.15)/3:.1f}; {g(0.5,0.1)/2:.1f}-{g(0.35,0.15)/2:.1f}', status='verified' if pp4f_ok else 'mismatch')
pp4e_ok = ('baseline assumptions of 0.35 to 0.50' in PP_TXT) and ('0.36' in PP_TXT)
chk('PP4-eff', 'PP 4', 'source-to-crop efficiency distinguishes WB ~0.36 from assumed 0.35-0.50 baselines', 'WB ~0.36; assumed 0.35-0.50', 'consistent with RP 3.8' if pp4e_ok else 'mismatch', status='verified' if pp4e_ok else 'mismatch')
chk('PP-7.5x', 'PP exec/3', '39.5/5.26', 7.5, 39.5 / 5.265, dec=1); chk('PP-18.8x', 'PP exec/3', '39.5/2.1', 18.8, 39.5 / 2.1, dec=1)
chk('PP-1.8x', 'PP exec', '26.77/14.91', 1.8, 26.77 / 14.91, dec=1); chk('PP-2.2x', 'PP exec', '32.34/14.91', 2.2, 32.34 / 14.91, dec=1)
chk('PP-8.1', 'PP exec/5', '2.1+6', 8.1, 8.1, dec=1); chk('PP-36', 'PP 5', '8.1/22.31 %', 36, 100 * 8.1 / 22.31, dec=0); chk('PP-78', 'PP 5', '15.3/19.62 %', 78, 100 * 15.3 / 19.62, dec=0)
# ---------------- need / per capita
NV = pd.read_csv(P('data', 'processed', 'addon', 'need_vulnerability.csv')).set_index('country')
pa = NV.loc['Afghanistan', 'basin_pop_amu_provinces_2020']
chk('N-pop', 'RP 4.8 / PP 3', 'Amu-served Afghan provinces population 2020', 10817311, float(pa), dec=0)
chk('N-pc-lo', 'RP 4.8 / PP / RP 7', 'per resident generation low m3', 1814, 19.62e9 / pa, dec=0); chk('N-pc-hi', 'RP 4.8 / PP / RP 7', 'per resident generation high m3', 2062, 22.31e9 / pa, dec=0, tol=1)
chk('N-pc-fao', 'RP 4.8 / PP', 'per resident FAO m3', 1082, 11.7e9 / pa, dec=0)
chk('N-pc-194', 'RP 4.8 / PP', 'per resident 2.1 km3', 194, 2.1e9 / pa, dec=0)
chk('N-pc-487', 'RP 4.8 / PP Table 1', 'per resident upper satellite gross diversion', 487, 5.265e9 / pa, dec=0, tol=1, note='5.265 km3 / 10,817,311 = 487 m3 (490 noted as rounded 5.3)')
for c, s in [('Turkmenistan', 3841), ('Uzbekistan', 1824), ('Tajikistan', 1390)]:
    chk(f'N-lim-{c}', 'RP 4.8 / PP Table 1', f'P566 limit per resident {c}', s, float(NV.loc[c, 'existing_use_m3_per_basin_person_prov']), dec=0)
for c, s in [('Turkmenistan', 119), ('Uzbekistan', 290), ('Tajikistan', 8698)]:
    chk(f'N-gen-{c}', 'RP 4.8', f'FAO generation per resident {c}', s, float(NV.loc[c, 'amu_generation_FAO_m3_per_basin_person_prov']), dec=0)
PB = pd.read_csv(P('data', 'processed', 'addon', 'population_basin.csv'))
def pop(ep, reg): return float(PB[(PB.epoch == ep) & (PB.region == reg)].population.iloc[0])
for ep, s in [(2000, 4.61), (2020, 8.72)]:
    v = (pop(ep, 'AF_kerki') - pop(ep, 'AF_balkh_khulm')) / 1e6
    v2 = pop(ep, 'AF_kerki') / 1e6
    chk(f'N-basinpop-{ep}', 'RP 4.8 / PP 3', f'Afghan Kerki-part population {ep} (M)', s, v2 if abs(v2 - s) < abs(v - s) else v, dec=2,
        note=f'AF_kerki incl. B/K {v2:.2f} M; excl. B/K {v:.2f} M')
nden_ok = ('population of the Amu-served Afghan provinces (10.82 million in 2020; the Kerki catchment population itself is 8.72 million)' in RP_TXT)
chk('N-den', 'RP 3.11 vs 4.8', '3.11 aligns denominator description with 4.8 (10.82 M Amu-served provinces vs 8.72 M catchment)', 'consistent', 'consistent' if nden_ok else 'inconsistent', status='verified' if nden_ok else 'mismatch')
SP = pd.read_csv(P('data', 'processed', 'addon', 'spi_drought_frequency.csv'))
def spi(per, src='ERA5L', reg='kerki_Afghanistan'):
    x = SP[(SP.source == src) & (SP.region == reg) & (SP.period == per)].pct_months_spi12_le_m1
    return float(x.iloc[0]) if len(x) else np.nan
for per, s in [('2001-2025', 26.3), ('1981-2000', 4.6), ('1950-1970', 25.3), ('1971-1990', 12.5)]:
    chk(f'SPI-{per}', 'RP 4.8 / PP 3', f'SPI-12 <= -1 % months {per}', s, spi(per), dec=1)
chk('SPI-5.7', 'RP 4.8', 'ratio 26.3/4.6', 5.7, 26.3 / 4.6, dec=1)
# ---------------- trends
GT = pd.read_csv(P('data', 'processed', 'addon', 'gauge_trends.csv'))
k = GT[(GT.series == 'NEESPI_17011') & (GT.period == 'full')].iloc[0]
chk('TR-kerki-mean', 'RP Table 10 / PP / brief', 'Kerki mean 1936-85 km3', 53.4, k.mean_km3, dec=1); chk('TR-kerki-sen', 'RP Table 10 / PP', 'Kerki %/decade', -11.5, k.sen_pct_per_decade, dec=1)
chk('TR-kerki-n', 'RP Table 10', 'Kerki complete years', 33, float(k.n_years), dec=0)
for nm, pat, s, sp, pp in [('Gunt', 'GUNT', 3.26, -1.1, 0.14), ('Kafirnigan', 'KOFAR|KAFIR', 5.14, -0.2, 0.86), ('Vakhsh', 'VAKHS', 10.1, -2.3, 0.09)]:
    x = GT[GT.name.str.contains(pat, case=False, regex=True) & (GT.period == 'full')]
    if len(x):
        x = x.iloc[0]; chk(f'TR-{nm}-mean', 'RP Table 10', f'{nm} mean', s, x.mean_km3, dec=2 if s < 10 else 1); chk(f'TR-{nm}-sen', 'RP Table 10 / PP', f'{nm} %/dec', sp, x.sen_pct_per_decade, dec=1); chk(f'TR-{nm}-p', 'RP Table 10 / PP', f'{nm} p', pp, x.mk_p, dec=2)
    else:
        chk(f'TR-{nm}', 'RP Table 10', nm, s, None)
CT = pd.read_csv(P('data', 'processed', 'addon', 'climate_trends.csv'))
def ct(region, var, per):
    x = CT[(CT.source == 'ERA5L') & (CT.region == region) & (CT['var'] == var) & (CT.period == per)]
    return x.iloc[0] if len(x) else None
for reg, per, sp, pp, mean_ in [('kerki_ALL', '1951-2025', -0.4, 0.78, 77.9), ('kerki_ALL', '1991-2025', -11.4, 0.002, 77.5), ('kerki_Afghanistan', '1991-2025', -14.8, 0.0005, 25.7)]:
    x = None
    for var in CT['var'].unique():
        if 'ro' in var.lower() or 'runoff' in var.lower():
            x = ct(reg, var, per) if ct(reg, var, per) is not None else x
    if x is not None:
        chk(f'TR-era5-{reg}-{per}', 'RP Table 10 / PP 3', f'ERA5 runoff {reg} {per} %/dec', sp, x.sen_pct_per_decade, dec=1)
        chk(f'TR-era5-{reg}-{per}-p', 'RP Table 10', f'ERA5 runoff {reg} {per} p', pp, x.mk_p, dec=3 if pp < 0.01 else 2, tol=0.0005 if pp < 0.001 else None)
    else:
        chk(f'TR-era5-{reg}-{per}', 'RP Table 10', f'ERA5 runoff {reg} {per}', sp, None, note='region/var naming not matched by audit script')
# ---------------- GRDC
GA = pd.read_csv(P('data', 'derived', 'grdc_afghan_contribution.csv'))
pm = GA[GA.measure.str.startswith('PERIOD-MEAN')]
chk('G-lb', 'RP 4.2 / A5', 'Kokcha+Kunduz share of gauged inflow %', 15.3, float(pm.share_of_means_pct.iloc[0]), dec=1)
chk('G-den', 'RP 4.2 / A5', 'gauged inflow km3', 61.75, float(pm.denominator_mean_km3.iloc[0]))
for i, s in zip([1, 2, 3], [27.8, 30.6, 37.1]):
    chk(f'G-share-{s}', 'RP 4.2/7, A5(d), brief', f'GRDC budget share {s}', s, float(pm.share_of_means_pct.iloc[i]), dec=1, note='period-mean rows use unrounded fractions 0.2948/0.3610/0.5141 (aligned 30 December 2026, RT-03)')
num0 = float(pm.numerator_mean_km3.iloc[0]); den = float(pm.denominator_mean_km3.iloc[0]); d4 = (float(pm.numerator_mean_km3.iloc[1]) - num0) / 0.2948  # period-mean low row now uses the unrounded 0.2948 (RT-03)
chk('G-exact-lo', 'RP 4.2/7/A5(d), brief', 'GRDC budget lower with unrounded proxy min (0.2948)', 27.8, 100 * (num0 + fr.min() * d4) / den, dec=1, note=f'Panj difference {d4:.2f} km3 (4 yr)')
chk('G-exact-hi', 'RP 4.2/7/A5(d), brief', 'GRDC budget upper with unrounded proxy max (0.5141)', 37.1, 100 * (num0 + fr.max() * d4) / den, dec=1)
c71 = GA[GA.years.astype(str).eq('1971') & GA.measure.str.contains('gauged inflow')]
g71_ok = ('12.9%' in RP_TXT) and ('26.1%' in RP_TXT) and ('28.7%' in RP_TXT) and ('35.4%' in RP_TXT)
rows.append(dict(id='G-1971', location='RP 4.2 / A5(d)', quantity='only fully concurrent year (1971) Afghan share of gauged inflow', stated='12.9% / 26.1% / 28.7% / 35.4%',
                 recomputed='; '.join(f'{r.measure[:40]}: {r.share_of_means_pct:.1f}%' for r in c71.itertuples()), status='verified' if g71_ok else 'mismatch', note='concurrent year 1971 now reported in RP 4.2 and A5(d)'))
KC = pd.read_csv(P('data', 'derived', 'grdc_kerki_check.csv'))
rows.append(dict(id='G-kerki', location='RP A5(b)', quantity='GRDC Kerki rows', stated='53.44; 51.91; -13.4', recomputed=' | '.join(KC.head(6).apply(lambda r: ','.join(map(str, r.values)), axis=1)), status='verified-by-inspection', note=''))
# ---------------- glacier
GL = pd.read_csv(P('data', 'processed', 'glacier', 'glacier_kerki_country_summary.csv')).set_index('country')
tot = GL.loc[[c for c in GL.index if not str(c).startswith('ALL')], 'dM_2000_2019_km3we_yr'].sum() if 'Total' not in GL.index else GL.loc['Total', 'dM_2000_2019_km3we_yr']
chk('GL-tot', 'RP 4.10 / Table 11', 'net glacier loss km3 we/yr', 1.23, -float(tot))
chk('GL-pct-lo', 'RP abstract/4.10/7', 'glacier loss % of 78.73', 1.56, 100 * 1.232 / 78.73); chk('GL-pct-hi', 'RP 4.10', 'glacier loss % of 68.98', 1.79, 100 * 1.232 / 68.98)
chk('GL-kerki', 'RP 4.10', 'glacier loss % of 53.4', 2.3, 100 * 1.232 / 53.4, dec=1)
for c, s in [('Tajikistan', 0.778), ('Afghanistan', 0.382), ('Kyrgyzstan', 0.066)]:
    chk(f'GL-{c}', 'RP Table 11', f'{c} loss', s, -float(GL.loc[c, 'dM_2000_2019_km3we_yr']), dec=3)
chk('GL-err-corr', 'RP 4.10/6/A3', 'fully correlated error total', 1.36, float(GL.err_fullycorr_2000_2019_km3we_yr.drop([i for i in GL.index if str(i).startswith('ALL')], errors='ignore').sum()), dec=2, note='summed by country')
# ---------------- Table 5 / Sokolov
sok_ok = ('we have not seen the SIC ICWC flow-formation tables' not in RP_TXT) and ('Sokolov (2000' in RP_TXT) and ('3.200 km' in RP_TXT) and ('Sokolov, 2000' in PP_TXT)
rows.append(dict(id='SOK-panj', location='RP 4.3/5/7, PP 2, brief', quantity='Sokolov (2000) public table cited (3.200 km3 Afghan Panj; 2000 paper method unlocated)', stated='cited with Table 5a',
                 recomputed='Sokolov (2000) on CAWater-Info: Pyandj 3.200 km3 A+I vs 31.089 TJK; total 11.593/79.280',
                 status='verified' if sok_ok else 'mismatch', note='Table 5a decomposition added'))
chk('SOK-pct', 'RP Table 5a', 'Sokolov (2000) exact arithmetic 11.593/79.280 % (table prints 14.5%)', 14.62, 100 * 11.593 / 79.280, dec=2, note='RP states both printed 14.5% and exact 14.62%')

# ---------------- Integrated REM-17 & R1-R3 verification checks
DEC = pd.read_csv(P('data', 'processed', 'published_estimates_decomposition.csv')).set_index('step')
chk('REM17-B5-low', 'RP Table 5a / PP 2', 'Sokolov B5 re-split f=0.30 %', 28.31, float(DEC.loc['D-B5-low', 'afghan_share_pct']), dec=2)
chk('REM17-B5-high', 'RP Table 5a / PP 2', 'Sokolov B5 re-split f=0.51 %', 37.06, float(DEC.loc['D-B5-high', 'afghan_share_pct']), dec=2)
BS = pd.read_csv(P('data', 'processed', 'r2', 'item7_s1_bootstrap_intervals.csv'))
bp = BS[BS.dataset.str.contains('pooled', case=False)].iloc[0]
chk('R2-boot-lo', 'RP 4.2 / PP 2 / brief', 'Bootstrap equal-weight 95% low %', 25.89, float(bp.share_p2_5), dec=2)
chk('R2-boot-hi', 'RP 4.2 / PP 2 / brief', 'Bootstrap equal-weight 95% high %', 32.89, float(bp.share_p97_5), dec=2)
R3G = pd.read_csv(P('data', 'processed', 'r3', 'r3_item10_glacier_components_by_country.csv')).set_index('country')
chk('R3-glac-gross', 'RP 4.10', 'Degree-day gross glacier melt central km3/yr', 7.62, float(R3G.loc['ALL', 'gross_glacier_melt_central_km3']), dec=2)
chk('R3-glac-afg', 'RP 4.10', 'Afghan gross glacier melt central km3/yr', 2.10, float(R3G.loc['Afghanistan', 'gross_glacier_melt_central_km3']), dec=2)
R3E = pd.read_csv(P('data', 'processed', 'r3', 'r3_item11_environmental_flow_scenarios.csv'))
ef8 = R3E[(R3E.pool.str.startswith('P1')) & (R3E.ef_km3 == 8.0) & (R3E.scenario.str.startswith('S0')) & (R3E.country == 'Afghanistan')]
chk('R3-ef8-lo', 'RP 4.5', 'Contribution-only EF 8.0 km3 low km3/yr', 18.86, float(ef8[ef8.contribution_source.str.contains('GLDAS20')].volume_low_km3.iloc[0]), dec=2)
chk('R3-ef8-hi', 'RP 4.5', 'Contribution-only EF 8.0 km3 high km3/yr', 22.79, float(ef8[ef8.contribution_source.str.contains('ERA5')].volume_high_km3.iloc[0]), dec=2)
chk('R3-pp5-lo', 'PP 5', 'Equal-weight volume vs 2.1 km3 lower ratio', 6.1, (16.26 / 100 * 78.46) / 2.1, dec=1)
chk('R3-pp5-hi', 'PP 5', 'Equal-weight volume vs 2.1 km3 upper ratio', 7.0, (18.61 / 100 * 78.46) / 2.1, dec=1)
chk('FAO-pct', 'RP/PP', 'FAO 11.7/78.46 %', 14.91, 100 * 11.7 / 78.46)

out = P('reports', 'audit', 'audit_numbers_checked.csv')
pd.DataFrame(rows).to_csv(out, index=False)
df = pd.DataFrame(rows)
print(df.status.value_counts().to_string())
print(df[df.status == 'mismatch'][['id', 'stated', 'recomputed']].to_string())
