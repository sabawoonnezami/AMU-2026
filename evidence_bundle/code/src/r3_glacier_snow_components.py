"""R3 Item 10: separate glacier runoff (total melt on glaciers) and snowmelt from net glacier mass loss.

Inputs
  - data/processed/r3/glacier_centroid_t2m_clim_2000_2019.csv  monthly ERA5-Land 2 m temperature climatology 2000-2019 and
    ERA5-Land grid-cell mean elevation at each RGI 6.0 glacier centroid (src/r3_glacier_degree_day_gee.py; log logs/r3/)
  - data/processed/glacier/glacier_kerki_rgi6_hugonnet_per_glacier.csv  glacier area, country, Hugonnet et al. (2021) mass change
  - data/raw/glacier/rgi62_stats.csv  RGI 6.2 median elevation (Zmed); raw table not redistributed
  - data/processed/crosscheck/checkpoints/ERA5L_SM_*.json  ERA5-Land annual snowmelt by country part of the Kerki catchment

Method (screening, uncalibrated)
  Degree-day melt on each glacier: T_glacier = T_cell - lapse x (Zmed - cell_elev) / 1000.
  PDD = sum over months of max(T_glacier, 0) x days in month (February 28.25).
  Melt (m w.e./yr) = DDF (mm per degC day) x PDD / 1000; volume = melt x area.
  This is the melt of snow and ice on the glacier surface, i.e. gross glacier melt. It is not glacier runoff in the strict
  sense (refreezing and evaporation are not subtracted) and it is not net mass loss.
  Net mass loss is storage loss: gross ablation minus accumulation. Gross glacier melt is therefore larger than net mass
  loss by roughly the amount of accumulation that melts each year.
  Sensitivities: lapse 5.0, 6.5, 8.0 degC/km; DDF 4, 6, 8 mm degC-1 d-1 (range spanning typical snow and ice factors).
  Monthly-mean temperatures underestimate positive degree-days when daily temperatures cross 0 degC, so the estimate is
  biased low by an unquantified amount.

Outputs: data/processed/r3/r3_item10_glacier_components_by_country.csv, r3_item10_degree_day_sensitivity.csv,
         r3_item10_snowmelt_era5land.csv
Run: python3 src/r3_glacier_snow_components.py
"""
import glob, json, os
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'processed', 'r3')
DAYS = np.array([31, 28.25, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31])
KERKI_GEN = (68.98, 78.73)
AFG_GEN = (19.62, 22.31)
ORDER = ['Tajikistan', 'Afghanistan', 'Kyrgyzstan', 'Uzbekistan', 'China', 'Pakistan']

def load():
    t = pd.read_csv(os.path.join(ROOT, 'data', 'processed', 'r3', 'glacier_centroid_t2m_clim_2000_2019.csv'))
    g = pd.read_csv(os.path.join(ROOT, 'data', 'processed', 'glacier', 'glacier_kerki_rgi6_hugonnet_per_glacier.csv'))
    s = pd.read_csv(os.path.join(ROOT, 'data', 'raw', 'glacier', 'rgi62_stats.csv'), usecols=['RGIId', 'Zmed'])
    m = g[['RGIId', 'country', 'Area', 'dM_0019']].merge(t, on='RGIId', how='left').merge(s, on='RGIId', how='left')
    assert len(m) == 11671 and m.notna().all().all(), 'missing glacier records'
    return m

def melt(m, lapse, ddf):
    T = m[[f't2m_m{i:02d}' for i in range(1, 13)]].values
    Tc = T - lapse * (m.Zmed.values - m.cell_elev_m.values)[:, None] / 1000.0
    pdd = (np.clip(Tc, 0, None) * DAYS).sum(1)
    vol = pdd * ddf / 1000.0 * m.Area.values / 1000.0   # km3 w.e./yr
    return pdd, vol

def main():
    m = load()
    sens = []
    for lapse in (5.0, 6.5, 8.0):
        for ddf in (4.0, 6.0, 8.0):
            pdd, vol = melt(m, lapse, ddf)
            row = dict(lapse_C_per_km=lapse, ddf_mm_per_C_day=ddf, pdd_area_weighted=round(float((pdd * m.Area.values).sum() / m.Area.sum()), 1),
                       melt_total_km3=round(float(vol.sum()), 3))
            for c in ORDER:
                row[f'melt_{c}_km3'] = round(float(vol[(m.country == c).values].sum()), 3)
            sens.append(row)
    pd.DataFrame(sens).to_csv(os.path.join(OUT, 'r3_item10_degree_day_sensitivity.csv'), index=False)

    _, central = melt(m, 6.5, 6.0)
    allv = np.array([melt(m, l, d)[1] for l in (5.0, 6.5, 8.0) for d in (4.0, 6.0, 8.0)])
    rows = []
    tot_loss = -m.dM_0019.sum()
    for c in ORDER + ['ALL']:
        sel = np.ones(len(m), bool) if c == 'ALL' else (m.country == c).values
        loss = -m.dM_0019.values[sel].sum()
        cen = central[sel].sum()
        lo, hi = allv[:, sel].sum(1).min(), allv[:, sel].sum(1).max()
        rows.append(dict(country=c, glaciers=int(sel.sum()), area_km2=round(m.Area.values[sel].sum(), 1),
                         net_mass_loss_km3=round(loss, 3),
                         gross_glacier_melt_central_km3=round(cen, 3), gross_glacier_melt_low_km3=round(lo, 3), gross_glacier_melt_high_km3=round(hi, 3),
                         net_loss_share_of_gross_melt_central_pct=round(100 * loss / cen, 1) if cen > 0 else '',
                         balanced_melt_central_km3=round(cen - loss, 3),
                         net_loss_pct_of_kerki_generation=f'{100 * loss / KERKI_GEN[1]:.2f}-{100 * loss / KERKI_GEN[0]:.2f}',
                         gross_melt_central_pct_of_kerki_generation=f'{100 * cen / KERKI_GEN[1]:.2f}-{100 * cen / KERKI_GEN[0]:.2f}'))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, 'r3_item10_glacier_components_by_country.csv'), index=False)

    # ERA5-Land snowmelt (model snowmelt, includes snow on glaciers; not snowmelt runoff)
    vals = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'data', 'processed', 'crosscheck', 'checkpoints', 'ERA5L_SM_*.json'))):
        d = json.load(open(f))
        for r in d['rows']:
            if r['rid'].startswith('K_'):
                vals.setdefault(r['rid'][2:], {})[d['year']] = r['volume_km3']
    srows = []
    for k, v in vals.items():
        a = [v[y] for y in v if 2000 <= y <= 2019]
        b = [v[y] for y in v if 1991 <= y <= 2020]
        srows.append(dict(region='Kerki catchment' if k == 'ALL' else k, n_years_2000_2019=len(a), snowmelt_2000_2019_km3=round(sum(a) / len(a), 3),
                          n_years_1991_2020=len(b), snowmelt_1991_2020_km3=round(sum(b) / len(b), 3)))
    pd.DataFrame(srows).to_csv(os.path.join(OUT, 'r3_item10_snowmelt_era5land.csv'), index=False)

    pd.set_option('display.width', 250)
    print(pd.DataFrame(sens).to_string())
    print(df.to_string())
    print(pd.DataFrame(srows).to_string())
    print('total net loss', round(tot_loss, 4))

if __name__ == '__main__':
    main()
