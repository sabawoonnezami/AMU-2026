"""
Split-sample gauge skill test (monthly & annual KGE with r/beta/gamma, NSE, PBIAS)
and like-for-like 2008-2020 comparison with Karim et al. (2024).
Reads GRDC daily files from gitignored data/raw/grdc/grdc_92084/ and writes ONLY
derived summary statistics to data/processed/r2/ (no raw GRDC series redistributed).
"""
import os, glob, json, math
import numpy as np
import pandas as pd

ROOT = '/workspace/AMU-2026'
RAW_GRDC = os.path.join(ROOT, 'data/raw/grdc/grdc_92084')
VAL_CKPT = os.path.join(ROOT, 'data/processed/validation/checkpoints')
OUT = os.path.join(ROOT, 'data/processed/r2')

# --- 1. Load GRDC daily -> monthly (same rule as src/grdc_validation.py: >=90% days valid) ---
def parse_grdc(path):
    meta = {}
    rows = []
    with open(path, encoding='latin-1') as f:
        for line in f:
            if line.startswith('#'):
                if ':' in line:
                    k, v = line[1:].split(':', 1)
                    meta[k.strip()] = v.strip()
            elif line.startswith('YYYY') or not line.strip():
                continue
            else:
                parts = line.strip().split(';')
                if len(parts) >= 3:
                    rows.append((parts[0].strip(), float(parts[2].strip())))
    if not rows:
        return meta, pd.Series(dtype=float)
    df = pd.DataFrame(rows, columns=['date', 'q'])
    df['date'] = pd.to_datetime(df['date'])
    s = df.set_index('date')['q']
    return meta, s

def grdc_monthly_km3(s, min_frac=0.9):
    valid = s.where(s > -998)
    g = valid.groupby(valid.index.to_period('M'))
    cnt, mean = g.count(), g.mean()
    ndays = pd.Series([p.days_in_month for p in mean.index], index=mean.index)
    m_m3s = mean[cnt >= np.ceil(min_frac * ndays - 1e-9)]
    # convert m3/s to km3/month: m3/s * days * 86400 / 1e9
    days_ok = pd.Series([p.days_in_month for p in m_m3s.index], index=m_m3s.index)
    return (m_m3s * days_ok * 86400.0 / 1e9)

# Load GRDC station match table from data/derived/grdc_model_validation.csv
gv = pd.read_csv(os.path.join(ROOT, 'data/derived/grdc_model_validation.csv'))
grdc_map = gv[gv['dataset'] == 'ERA5-Land'][['grdc_no', 'station', 'river', 'country', 'hybas12_station']].drop_duplicates()

grdc_obs_monthly = {}
for _, row in grdc_map.iterrows():
    p = os.path.join(RAW_GRDC, f"{int(row['grdc_no'])}_Q_Day.Cmd.txt")
    if os.path.exists(p):
        _, s = parse_grdc(p)
        grdc_obs_monthly[row['hybas12_station']] = (grdc_monthly_km3(s), f"GRDC ({int(row['grdc_no'])})", f"{row['river'].title()}, {row['station'].title()}")

# --- 2. Load CA-discharge monthly -> km3/month ---
ca = pd.read_csv(os.path.join(ROOT, 'data/raw/derived_CA-discharge_monthly_amu.csv'))
ca = ca[ca['complete'] == True].copy()
ca['period'] = pd.PeriodIndex(ca['month'], freq='M')
ca['days'] = ca['period'].dt.days_in_month
ca['km3'] = ca['q_m3s'] * ca['days'] * 86400.0 / 1e9
ca_obs_monthly = {code: grp.set_index('period')['km3'] for code, grp in ca.groupby('CODE')}

# --- 3. Load monthly model checkpoints (ERA5-Land, TerraClimate) ---
def load_monthly_model(ds):
    recs = []
    for p in sorted(glob.glob(os.path.join(VAL_CKPT, f"{ds}_*.json"))):
        d = json.load(open(p))
        for r in d.get('rows', []):
            recs.append((r['station'], r['date'], r['runoff_km3']))
    df = pd.DataFrame(recs, columns=['station', 'date', 'km3'])
    df = df.drop_duplicates(['station', 'date'])
    df['period'] = pd.PeriodIndex(df['date'], freq='M')
    return {st: grp.set_index('period')['km3'].sort_index() for st, grp in df.groupby('station')}

mod_monthly = {
    'ERA5-Land': load_monthly_model('ERA5-Land'),
    'TerraClimate': load_monthly_model('TerraClimate'),
}

# --- 4. Load annual model series from crosscheck (for GLDAS-2.0, plus ERA5-Land & TerraClimate check) ---
arv = pd.read_csv(os.path.join(ROOT, 'data/processed/crosscheck/annual_region_values_screening.csv'))
arv_comp = arv[arv['complete'] == True].copy()
gldas_ann = {}
for rid, grp in arv_comp[arv_comp['dataset'] == 'GLDAS20'].groupby('rid'):
    if rid.startswith('S_'):
        gldas_ann[rid[2:]] = grp.set_index('year')['volume_km3'].sort_index()

# --- 5. Define core Amu Darya gauges (all calibration + key GRDC/CA-discharge gauges) ---
CORE_GAUGES = [
    # (hybas12_code, display_name, bank_country, prefer_source)
    ('KERKI_17011', 'Amu Darya, Kerki', 'Basin outlet', 'GRDC'),
    ('17047', 'Panj, Nizhniy Pyandzh', 'AFG / TJK', 'CA'),
    ('17045', 'Panj, Khirmandzho', 'AFG / TJK', 'CA'),
    ('17050', 'Gunt, Khorog', 'Tajikistan', 'CA'),
    ('17089', 'Vakhsh, Tutkaul', 'TJK / KGZ', 'CA'),
    ('NEESPI_17082', 'Vakhsh, Garm', 'Tajikistan', 'GRDC'),
    ('17137', 'Kafirnigan, Tartki', 'Tajikistan', 'CA'),
    ('15-0.000-1M', 'Kokcha, Khojaghar', 'Afghanistan', 'GRDC'),
    ('15-10.R00-1A', 'Warduj, Shashpul', 'Afghanistan', 'GRDC'),
    ('14-0.000-1M', 'Kunduz, Kulukh Tepa', 'Afghanistan', 'GRDC'),
    ('14-0.000-2M', 'Kunduz, Char Dara', 'Afghanistan', 'GRDC'),
    ('14-0.000-3M', 'Kunduz, Gerdab', 'Afghanistan', 'CA'),
    ('14-1.1L0-1A', 'Bangi, Pul-i-Bangi', 'Afghanistan', 'CA'),
    ('14-5.R00-1A', 'Andarab, Doshi', 'Afghanistan', 'GRDC'),
    ('14-1.R00-2A', 'Taluqan, Pul-i-Chugha', 'Afghanistan', 'GRDC'),
]

# --- 6. Skill metrics: KGE-2012 (r, beta, gamma), NSE, PBIAS ---
def calc_metrics(obs, sim):
    obs = np.asarray(obs, dtype=float)
    sim = np.asarray(sim, dtype=float)
    mask = np.isfinite(obs) & np.isfinite(sim)
    obs, sim = obs[mask], sim[mask]
    if len(obs) < 3 or np.std(obs, ddof=0) == 0 or np.mean(obs) == 0 or np.mean(sim) == 0:
        return dict(kge=np.nan, r=np.nan, beta=np.nan, gamma=np.nan, nse=np.nan, pbias=np.nan)
    r = float(np.corrcoef(obs, sim)[0, 1]) if np.std(sim, ddof=0) > 0 else np.nan
    mu_o, mu_s = float(np.mean(obs)), float(np.mean(sim))
    sd_o, sd_s = float(np.std(obs, ddof=0)), float(np.std(sim, ddof=0))
    beta = mu_s / mu_o
    cv_o = sd_o / mu_o
    cv_s = sd_s / mu_s
    gamma = cv_s / cv_o if cv_o > 0 else np.nan
    kge = 1.0 - math.sqrt((r - 1.0)**2 + (beta - 1.0)**2 + (gamma - 1.0)**2) if np.isfinite(r) and np.isfinite(gamma) else np.nan
    denom = float(np.sum((obs - mu_o)**2))
    nse = 1.0 - float(np.sum((sim - obs)**2)) / denom if denom > 0 else np.nan
    pbias = 100.0 * (float(np.sum(sim)) - float(np.sum(obs))) / float(np.sum(obs))
    return dict(kge=kge, r=r, beta=beta, gamma=gamma, nse=nse, pbias=pbias)

def split_sample_monthly_and_annual(obs_m, sim_m):
    # Align monthly series, restrict to complete calendar years (12 months present in both)
    df = pd.DataFrame({'obs': obs_m, 'sim': sim_m}).dropna()
    if df.empty:
        return None
    df['year'] = df.index.year
    yc = df.groupby('year').size()
    full_years = sorted(yc[yc == 12].index.tolist())
    if len(full_years) < 6:
        return None
    mid = len(full_years) // 2
    p1_yrs, p2_yrs = full_years[:mid], full_years[mid:]
    df = df[df['year'].isin(full_years)]
    ann = df.groupby('year')[['obs', 'sim']].sum()

    results = []
    for fold_name, cal_yrs, val_yrs in [('Fold1_cal1_val2', p1_yrs, p2_yrs), ('Fold2_cal2_val1', p2_yrs, p1_yrs)]:
        ratio_cal = float(ann.loc[cal_yrs, 'sim'].sum() / ann.loc[cal_yrs, 'obs'].sum())
        # Monthly validation
        m_val = df[df['year'].isin(val_yrs)]
        m_raw = calc_metrics(m_val['obs'].values, m_val['sim'].values)
        m_cor = calc_metrics(m_val['obs'].values, (m_val['sim'] / ratio_cal).values)
        # Annual validation
        a_val = ann.loc[val_yrs]
        a_raw = calc_metrics(a_val['obs'].values, a_val['sim'].values)
        a_cor = calc_metrics(a_val['obs'].values, (a_val['sim'] / ratio_cal).values)
        results.append(dict(
            fold=fold_name,
            n_cal_yrs=len(cal_yrs), cal_span=f"{min(cal_yrs)}-{max(cal_yrs)}",
            n_val_yrs=len(val_yrs), val_span=f"{min(val_yrs)}-{max(val_yrs)}",
            ratio_cal=ratio_cal,
            m_raw=m_raw, m_cor=m_cor, a_raw=a_raw, a_cor=a_cor,
            n_total_yrs=len(full_years), full_span=f"{min(full_years)}-{max(full_years)}"
        ))
    return results

def split_sample_annual_only(obs_a, sim_a):
    df = pd.DataFrame({'obs': obs_a, 'sim': sim_a}).dropna()
    full_years = sorted(df.index.tolist())
    if len(full_years) < 6:
        return None
    mid = len(full_years) // 2
    p1_yrs, p2_yrs = full_years[:mid], full_years[mid:]
    results = []
    for fold_name, cal_yrs, val_yrs in [('Fold1_cal1_val2', p1_yrs, p2_yrs), ('Fold2_cal2_val1', p2_yrs, p1_yrs)]:
        ratio_cal = float(df.loc[cal_yrs, 'sim'].sum() / df.loc[cal_yrs, 'obs'].sum())
        a_val = df.loc[val_yrs]
        a_raw = calc_metrics(a_val['obs'].values, a_val['sim'].values)
        a_cor = calc_metrics(a_val['obs'].values, (a_val['sim'] / ratio_cal).values)
        results.append(dict(
            fold=fold_name,
            n_cal_yrs=len(cal_yrs), cal_span=f"{min(cal_yrs)}-{max(cal_yrs)}",
            n_val_yrs=len(val_yrs), val_span=f"{min(val_yrs)}-{max(val_yrs)}",
            ratio_cal=ratio_cal,
            m_raw=None, m_cor=None, a_raw=a_raw, a_cor=a_cor,
            n_total_yrs=len(full_years), full_span=f"{min(full_years)}-{max(full_years)}"
        ))
    return results

rows = []
for code, name, country, pref in CORE_GAUGES:
    if pref == 'GRDC' and code in grdc_obs_monthly:
        obs_m, obs_src, _ = grdc_obs_monthly[code]
    elif code in ca_obs_monthly:
        obs_m, obs_src = ca_obs_monthly[code], 'CA-discharge'
    elif code in grdc_obs_monthly:
        obs_m, obs_src, _ = grdc_obs_monthly[code]
    else:
        print("MISSING OBS:", code, name)
        continue

    # Annual obs from complete calendar years
    df_o = pd.DataFrame({'obs': obs_m})
    df_o['year'] = df_o.index.year
    yc = df_o.groupby('year').size()
    obs_a = df_o[df_o['year'].isin(yc[yc == 12].index)].groupby('year')['obs'].sum()

    # ERA5-Land & TerraClimate (monthly + annual)
    for ds in ['ERA5-Land', 'TerraClimate']:
        if code not in mod_monthly[ds]:
            print("MISSING MOD:", ds, code, name)
            continue
        res = split_sample_monthly_and_annual(obs_m, mod_monthly[ds][code])
        if res is None:
            print("TOO FEW YRS:", ds, code, name)
            continue
        for r in res:
            for scale, raw_d, cor_d in [('monthly', r['m_raw'], r['m_cor']), ('annual', r['a_raw'], r['a_cor'])]:
                rows.append(dict(
                    station=code, name=name, country=country, obs_source=obs_src,
                    dataset=ds, timescale=scale, fold=r['fold'],
                    n_total_yrs=r['n_total_yrs'], full_span=r['full_span'],
                    cal_span=r['cal_span'], val_span=r['val_span'], ratio_cal=r['ratio_cal'],
                    kge_raw=raw_d['kge'], r_raw=raw_d['r'], beta_raw=raw_d['beta'], gamma_raw=raw_d['gamma'],
                    nse_raw=raw_d['nse'], pbias_raw=raw_d['pbias'],
                    kge_cor=cor_d['kge'], r_cor=cor_d['r'], beta_cor=cor_d['beta'], gamma_cor=cor_d['gamma'],
                    nse_cor=cor_d['nse'], pbias_cor=cor_d['pbias'],
                ))

    # GLDAS-2.0 (annual only)
    if code in gldas_ann:
        res = split_sample_annual_only(obs_a, gldas_ann[code])
        if res is not None:
            for r in res:
                raw_d, cor_d = r['a_raw'], r['a_cor']
                rows.append(dict(
                    station=code, name=name, country=country, obs_source=obs_src,
                    dataset='GLDAS-2.0', timescale='annual', fold=r['fold'],
                    n_total_yrs=r['n_total_yrs'], full_span=r['full_span'],
                    cal_span=r['cal_span'], val_span=r['val_span'], ratio_cal=r['ratio_cal'],
                    kge_raw=raw_d['kge'], r_raw=raw_d['r'], beta_raw=raw_d['beta'], gamma_raw=raw_d['gamma'],
                    nse_raw=raw_d['nse'], pbias_raw=raw_d['pbias'],
                    kge_cor=cor_d['kge'], r_cor=cor_d['r'], beta_cor=cor_d['beta'], gamma_cor=cor_d['gamma'],
                    nse_cor=cor_d['nse'], pbias_cor=cor_d['pbias'],
                ))
        else:
            print("GLDAS TOO FEW YRS:", code, name)
    else:
        print("GLDAS MISSING:", code, name)

df_res = pd.DataFrame(rows)
df_res.to_csv(os.path.join(OUT, 'split_sample_skill_folds.csv'), index=False, float_format='%.4f')

# Mean across the 2 swapped folds per gauge x dataset x timescale
grp_cols = ['station', 'name', 'country', 'obs_source', 'dataset', 'timescale', 'n_total_yrs', 'full_span']
num_cols = ['kge_raw', 'r_raw', 'beta_raw', 'gamma_raw', 'nse_raw', 'pbias_raw',
            'kge_cor', 'r_cor', 'beta_cor', 'gamma_cor', 'nse_cor', 'pbias_cor']
# Also compute mean |PBIAS| across folds so opposing signs don't cancel!
df_res['abs_pbias_raw'] = df_res['pbias_raw'].abs()
df_res['abs_pbias_cor'] = df_res['pbias_cor'].abs()
df_mean = df_res.groupby(grp_cols, sort=False)[num_cols + ['abs_pbias_raw', 'abs_pbias_cor']].mean().reset_index()
df_mean.to_csv(os.path.join(OUT, 'split_sample_skill_by_gauge.csv'), index=False, float_format='%.4f')

# Summary medians by dataset x timescale
summ = df_mean.groupby(['dataset', 'timescale']).agg(
    n_gauges=('station', 'count'),
    med_kge_raw=('kge_raw', 'median'),
    med_kge_cor=('kge_cor', 'median'),
    med_r=('r_cor', 'median'),
    med_beta_raw=('beta_raw', 'median'),
    med_beta_cor=('beta_cor', 'median'),
    med_gamma=('gamma_cor', 'median'),
    med_nse_raw=('nse_raw', 'median'),
    med_nse_cor=('nse_cor', 'median'),
    med_abs_pbias_raw=('abs_pbias_raw', 'median'),
    med_abs_pbias_cor=('abs_pbias_cor', 'median'),
).reset_index()
summ.to_csv(os.path.join(OUT, 'split_sample_skill_summary.csv'), index=False, float_format='%.3f')

print("=== SPLIT-SAMPLE SUMMARY (MEDIANS ACROSS CORE GAUGES) ===")
print(summ.to_string(index=False))

print("\n=== MONTHLY SKILL BY GAUGE (ERA5-Land, mean of 2 swapped folds) ===")
cols_show = ['name', 'obs_source', 'n_total_yrs', 'kge_raw', 'kge_cor', 'r_cor', 'beta_raw', 'beta_cor', 'gamma_cor', 'nse_raw', 'nse_cor', 'abs_pbias_raw', 'abs_pbias_cor']
print(df_mean[(df_mean['dataset']=='ERA5-Land') & (df_mean['timescale']=='monthly')][cols_show].to_string(index=False, float_format=lambda x: f"{x:.2f}"))

print("\n=== ANNUAL SKILL BY GAUGE (ERA5-Land, mean of 2 swapped folds) ===")
print(df_mean[(df_mean['dataset']=='ERA5-Land') & (df_mean['timescale']=='annual')][cols_show].to_string(index=False, float_format=lambda x: f"{x:.2f}"))

print("\n=== ANNUAL SKILL BY GAUGE (TerraClimate & GLDAS-2.0, mean of 2 swapped folds) ===")
for ds in ['TerraClimate', 'GLDAS-2.0']:
    print(f"-- {ds} --")
    print(df_mean[(df_mean['dataset']==ds) & (df_mean['timescale']=='annual')][['name','n_total_yrs','kge_raw','kge_cor','r_cor','beta_cor','gamma_cor','nse_raw','nse_cor','abs_pbias_raw','abs_pbias_cor']].to_string(index=False, float_format=lambda x: f"{x:.2f}"))
