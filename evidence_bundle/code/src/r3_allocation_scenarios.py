"""R3 Item 11: allocation scenarios with environmental flows, consistent basin definitions and drought constraints.

Reuses the T33 fair-share shares (data/processed/addon/fairshare_t33_scenarios.csv, fairshare_t33_montecarlo_summary.csv)
without re-running the weighting model. Illustrative accounting only; not a legal method. The 9 km3 figure is not used.

Basin definitions (km3/yr)
  P1 78.46  FAO (2012) AQUASTAT internal renewable surface water, whole Amu Darya basin incl. 3.09 Zeravshan (Tajikistan)
  P2 75.37  P1 minus 3.09 Zeravshan (research paper Section 4.1: 'the 75.4 km3/yr obtained from the FAO (2012) basin total')
  P3 68.98-78.73  gauge-corrected generation above Kerki, six estimates (research paper Section 4.10)
  P4 74.07 available / 62.10 regulated  Protocol 566 resources as described by SIC ICWC Policy Brief 13 (2026)
  P5 63.60  Protocol 566 limits: 61.5 for four states + 2.1 assumed for Afghanistan
  P6 53.44  observed Kerki mean flow 1936-1985 (not naturalised)

Environmental-flow reservations (km3/yr), delta / sanitary requirements reported by SIC ICWC
  3.15 Protocol 566 sanitary flow; 3.1 NATO-supported recommendation, low-flow years; 3.5 SIC, low-flow years;
  4.6 NATO-supported recommendation, average years; 8.0 high-flow years (and 2013 national report)

Drought: observed GRDC Kerki annual flow, calendar years, derived annual means (data/derived/grdc_annual_means.csv).
  Dry-year index = flow in dry years / long-term mean. Applied to generation pools as an assumption (observed flow is
  depleted and trending, so the index is indicative).

Outputs: data/processed/r3/r3_item11_*.csv
Run: python3 src/r3_allocation_scenarios.py
"""
import csv, os
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'processed', 'r3')
C = ['Afghanistan', 'Kyrgyzstan', 'Tajikistan', 'Turkmenistan', 'Uzbekistan']

POOLS = [
    ('P1 FAO 2012 whole basin incl. Zeravshan', 78.46),
    ('P2 FAO 2012 excl. Zeravshan (3.09)', 78.46 - 3.09),
    ('P3 corrected Kerki generation, low', 68.98),
    ('P3 corrected Kerki generation, high', 78.73),
    ('P4 Protocol 566 available resources', 74.07),
    ('P4 Protocol 566 regulated resources', 62.10),
    ('P5 Protocol 566 limits incl. assumed AFG 2.1', 63.60),
    ('P6 observed Kerki mean 1936-1985', 53.44),
]
EFLOWS = [
    ('none reserved', 0.0),
    ('Protocol 566 sanitary flow', 3.15),
    ('delta requirement, low-flow year (NATO-supported, SIC brief)', 3.10),
    ('delta requirement, low-flow year (SIC)', 3.50),
    ('delta requirement, average year (NATO-supported, SIC brief)', 4.60),
    ('delta requirement, high-flow year / 8 km3 (SIC)', 8.00),
]

def scenario_shares():
    s = pd.read_csv(os.path.join(ROOT, 'data', 'processed', 'addon', 'fairshare_t33_scenarios.csv'))
    out = []
    for (sc, src), g in s.groupby(['scenario', 'contribution_source'], sort=False):
        for c in C:
            v = g[g.country == c].share_pct
            out.append(dict(scenario=sc, contribution_source=src, country=c, share_low_pct=v.min(), share_high_pct=v.max()))
    mc = pd.read_csv(os.path.join(ROOT, 'data', 'processed', 'addon', 'fairshare_t33_montecarlo_summary.csv'))
    for _, r in mc.iterrows():
        out.append(dict(scenario='Monte Carlo median', contribution_source=r.subset, country=r.country, share_low_pct=r['median'], share_high_pct=r['median']))
    return pd.DataFrame(out)

def smakhtin():
    """Smakhtin, Revenga & Doll (2004) global EWR rule applied to observed NEESPI Kerki monthly flows (not naturalised).
    Q90 = monthly flow exceeded 90% of the time (10th percentile of monthly means). Reported as a sensitivity only:
    the rule gives an annual volume linked to the flow regime, not a delta delivery requirement."""
    m = pd.read_csv(os.path.join(ROOT, 'data', 'raw', 'neespi', 'neespi_17011_monthly.csv'), sep='\t')
    m['year'] = m.Date.str[:4].astype(int)
    m.loc[m.Data < 0, 'Data'] = np.nan
    cnt = m.groupby('year').Data.count()
    full = cnt[cnt == 12].index
    out = []
    for lab, yrs in (('all complete years', list(full)), ('1936-1960', [y for y in full if y <= 1960]), ('1961-1985', [y for y in full if y > 1960])):
        s = m[m.year.isin(yrs)].Data.dropna()
        q90 = float(np.percentile(s, 10)); mar = float(s.mean()); ratio = q90 / mar
        hfr = 0.20 if ratio < 0.10 else 0.15 if ratio < 0.20 else 0.07 if ratio < 0.30 else 0.0
        ewr = ratio + hfr
        out.append(dict(period=lab, n_years=len(yrs), monthly_mean_m3s=round(mar, 1), q90_m3s=round(q90, 1), q90_share_of_mean=round(ratio, 4),
                        hfr_share=hfr, ewr_share_of_mean=round(ewr, 4), ewr_km3_of_observed_kerki_mean_53_44=round(ewr * 53.44, 2)))
    pd.DataFrame(out).to_csv(os.path.join(OUT, 'r3_item11_smakhtin_ewr_kerki.csv'), index=False)
    return out

def paired_contribution_volumes():
    """Contribution-only volumes on each estimate's own Kerki total (consistent pairing), with EF reserved first."""
    c = pd.read_csv(os.path.join(ROOT, 'data', 'processed', 'addon', 'fairshare_t33_contributions.csv'))
    rows = []
    for v, g in c.groupby('variant', sort=False):
        tot = float(g.kerki_total_km3.iloc[0])
        for ename, ef in EFLOWS:
            row = dict(variant=v, kerki_total_km3=tot, environmental_reservation=ename, ef_km3=ef, allocatable_km3=round(tot - ef, 3))
            for cc in C:
                share = float(g[g.country == cc].km3.iloc[0]) / tot
                row[f'{cc}_share_pct'] = round(100 * share, 2)
                row[f'{cc}_km3'] = round(share * (tot - ef), 3)
            rows.append(row)
    pd.DataFrame(rows).to_csv(os.path.join(OUT, 'r3_item11_paired_contribution_volumes.csv'), index=False)
    return rows

def main():
    sh = scenario_shares()
    # 1. Basin definitions: status-quo and contribution volumes on each pool
    rows = []
    for name, pool in POOLS:
        rows.append(dict(pool=name, pool_km3=round(pool, 2),
                         afg_2_1_as_pct_of_pool=round(100 * 2.1 / pool, 2),
                         afg_contribution_26_77pct_km3=round(0.2677 * pool, 2),
                         afg_contribution_32_34pct_km3=round(0.3234 * pool, 2),
                         note=('limits, not resources' if name.startswith('P5') else ('observed, not naturalised' if name.startswith('P6') else 'resource or generation'))))
    pd.DataFrame(rows).to_csv(os.path.join(OUT, 'r3_item11_basin_definitions.csv'), index=False)

    # 2. Environmental flow reserved first; country volumes = share x (pool - EF). Shares of the allocatable pool unchanged.
    rows = []
    for _, r in sh.iterrows():
        for pname, pool in POOLS:
            if pname.startswith(('P5', 'P6')):
                continue
            for ename, ef in EFLOWS:
                alloc = pool - ef
                rows.append(dict(scenario=r.scenario, contribution_source=r.contribution_source, country=r.country,
                                 share_low_pct=r.share_low_pct, share_high_pct=r.share_high_pct,
                                 pool=pname, pool_km3=round(pool, 2), environmental_reservation=ename, ef_km3=ef,
                                 allocatable_km3=round(alloc, 2),
                                 volume_low_km3=round(r.share_low_pct / 100 * alloc, 2), volume_high_km3=round(r.share_high_pct / 100 * alloc, 2),
                                 volume_low_no_ef_km3=round(r.share_low_pct / 100 * pool, 2), volume_high_no_ef_km3=round(r.share_high_pct / 100 * pool, 2)))
    ef_df = pd.DataFrame(rows)
    ef_df.to_csv(os.path.join(OUT, 'r3_item11_environmental_flow_scenarios.csv'), index=False)

    # 3. Drought index from observed Kerki annual flow (derived GRDC annual means)
    g = pd.read_csv(os.path.join(ROOT, 'data', 'derived', 'grdc_annual_means.csv'))
    k = g[(g.station == 'KERKI') & (g.year_type == 'calendar')].copy()
    mean = k.km3.mean()
    p20 = np.percentile(k.km3, 20)
    dry = k[k.km3 <= p20]
    idx_dry = dry.km3.mean() / mean
    idx_min = k.km3.min() / mean
    drows = [dict(series='GRDC Kerki calendar-year flow', n_years=len(k), years=f'{k.year.min()}-{k.year.max()}',
                  mean_km3=round(mean, 2), p20_km3=round(p20, 2), n_dry_years=len(dry), dry_years=' '.join(str(y) for y in sorted(dry.year)),
                  dry_mean_km3=round(dry.km3.mean(), 2), min_km3=round(k.km3.min(), 2), min_year=int(k.loc[k.km3.idxmin(), 'year']),
                  dry_index=round(idx_dry, 4), min_index=round(idx_min, 4))]
    pd.DataFrame(drows).to_csv(os.path.join(OUT, 'r3_item11_drought_index.csv'), index=False)

    # 4. Drought scenarios on P3 pools, contribution-only and equal-weight and status-quo shares, Afghanistan and all countries
    rows = []
    for _, r in sh.iterrows():
        for pname, pool in POOLS:
            if not pname.startswith('P3'):
                continue
            for dname, ix, ef_normal, ef_dry in (
                ('average year', 1.0, 4.60, 4.60),
                ('dry year (mean of years <= p20), proportional cut incl. environment', idx_dry, 4.60, 4.60 * idx_dry),
                ('dry year, environment protected at low-flow delta requirement 3.5', idx_dry, 4.60, 3.50),
                ('driest year, proportional cut incl. environment', idx_min, 4.60, 4.60 * idx_min),
                ('driest year, environment protected at low-flow delta requirement 3.5', idx_min, 4.60, 3.50),
            ):
                avail = pool * ix
                alloc = max(avail - ef_dry, 0)
                rows.append(dict(scenario=r.scenario, contribution_source=r.contribution_source, country=r.country,
                                 share_low_pct=r.share_low_pct, share_high_pct=r.share_high_pct, pool=pname, pool_km3=pool,
                                 drought_case=dname, drought_index=round(ix, 4), available_km3=round(avail, 2), ef_km3=round(ef_dry, 2),
                                 allocatable_km3=round(alloc, 2),
                                 volume_low_km3=round(r.share_low_pct / 100 * alloc, 2), volume_high_km3=round(r.share_high_pct / 100 * alloc, 2)))
    dd = pd.DataFrame(rows)
    dd.to_csv(os.path.join(OUT, 'r3_item11_drought_scenarios.csv'), index=False)

    for r in smakhtin():
        print('SMAKHTIN', r)
    for r in paired_contribution_volumes():
        if r['environmental_reservation'] in ('none reserved', 'delta requirement, high-flow year / 8 km3 (SIC)'):
            print('PAIRED', r['variant'], r['kerki_total_km3'], r['environmental_reservation'][:12], 'AFG', r['Afghanistan_share_pct'], r['Afghanistan_km3'])
    pd.set_option('display.width', 250); pd.set_option('display.max_columns', 30)
    print(pd.DataFrame(rows[:0]))
    print(pd.read_csv(os.path.join(OUT, 'r3_item11_basin_definitions.csv')).to_string())
    print(drows)
    a = ef_df[(ef_df.country == 'Afghanistan')]
    print(a[a.pool.str.startswith('P3')][['scenario', 'contribution_source', 'share_low_pct', 'share_high_pct', 'pool', 'environmental_reservation', 'volume_low_km3', 'volume_high_km3']].to_string())

if __name__ == '__main__':
    main()
