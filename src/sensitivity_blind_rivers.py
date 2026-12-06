"""Sensitivity (SCREENING): Afghanistan's Kerki contribution with the DEM-connected Balkhab+Khulm subtree removed.
Literature (World Bank/Ahmad & Wasiq 2004; FAO AQUASTAT 2012; CAWater-info) states these 'blind' rivers do not reach the Amu.
Uses data/processed/national_runoff_summary_screening.csv (gate 4-6 output)."""
import pandas as pd
s = pd.read_csv('data/processed/national_runoff_summary_screening.csv')
rows = []
for (per, ds), d in s.groupby(['period', 'dataset']):
    k = d[d.domain == 'kerki'].set_index('country'); b = d[d.domain == 'balkh_khulm'].set_index('country')
    tot = k.loc['ALL (whole domain)', 'mean_annual_km3'] if 'ALL (whole domain)' in k.index else k.mean_annual_km3.sum()
    afg = k.loc['Afghanistan', 'mean_annual_km3']
    bk_afg = b.loc['Afghanistan', 'mean_annual_km3'] if 'Afghanistan' in b.index else 0.0
    bk_all = b.loc['ALL (whole domain)', 'mean_annual_km3'] if 'ALL (whole domain)' in b.index else b.mean_annual_km3.sum()
    countries = k.drop(index=[c for c in k.index if c.startswith('ALL')])
    csum = countries.mean_annual_km3.sum()
    rows.append(dict(period=per, dataset=ds, years_used=k.years_used.iloc[0], kerki_total_km3=tot, afg_kerki_km3=afg, afg_share_pct=100 * afg / csum,
                     balkh_khulm_afg_km3=bk_afg, balkh_khulm_all_km3=bk_all, afg_excl_blind_km3=afg - bk_afg,
                     kerki_total_excl_blind_km3=tot - bk_all, afg_share_excl_blind_pct=100 * (afg - bk_afg) / (csum - bk_afg),
                     tjk_share_excl_blind_pct=100 * countries.loc['Tajikistan', 'mean_annual_km3'] / (csum - bk_afg),
                     label='SCREENING (uncalibrated)'))
r = pd.DataFrame(rows)
r.to_csv('data/processed/validation/afghanistan_kerki_excl_blind_rivers_screening.csv', index=False, float_format='%.3f')
print(r.to_string(float_format=lambda x: f'{x:.2f}'))
