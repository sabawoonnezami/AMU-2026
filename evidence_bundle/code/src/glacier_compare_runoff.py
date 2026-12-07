"""SCREENING: put the glacier mass-loss 'imbalance' term next to the uncalibrated runoff screening, by country.
Reads data/processed/glacier/glacier_kerki_country_summary.csv and data/processed/national_runoff_summary_screening.csv
(kerki, 1991-2020). Glacier mass loss (km3 w.e./yr, 2000-2019) / screening runoff (km3/yr, 1991-2020). Different periods,
different (uncalibrated) products: indicative ratio only."""
import os, pandas as pd
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g = pd.read_csv(f'{ROOT}/data/processed/glacier/glacier_kerki_country_summary.csv').set_index('country')
r = pd.read_csv(f'{ROOT}/data/processed/national_runoff_summary_screening.csv')
r = r[(r.domain == 'kerki') & (r.period == '1991-2020')]
rows = []
for ds in ['ERA5-Land', 'TerraClimate']:
    x = r[r.dataset == ds].set_index('country').mean_annual_km3
    for c in ['Afghanistan', 'Tajikistan', 'Kyrgyzstan', 'Uzbekistan', 'ALL (Kerki catchment)']:
        key = 'ALL (whole domain)' if c.startswith('ALL') else c
        loss = -g.loc[c, 'dM_2000_2019_km3we_yr']
        rows.append(dict(label='SCREENING', dataset=ds, country=c, glacier_mass_loss_km3we_yr_2000_2019=round(loss, 4),
                         screening_runoff_km3_yr_1991_2020=x[key], imbalance_pct_of_screening_runoff=round(100 * loss / x[key], 2)))
out = pd.DataFrame(rows)
out.to_csv(f'{ROOT}/data/processed/glacier/glacier_imbalance_vs_screening_runoff.csv', index=False)
print(out.to_string())
