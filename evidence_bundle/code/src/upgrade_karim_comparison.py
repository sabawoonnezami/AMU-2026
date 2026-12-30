"""
Like-for-like comparison with Karim et al. (2024) on 2008-2020 (GLDAS-2.0: 2008-2014).
Computes our gauge-corrected Afghan volume, non-Afghan (Tajikistan/Kyrgyzstan) volume,
total volume, and Afghan share across three domain definitions corresponding to
Karim et al. (2024):
  D1: Panj + Kokcha + Kunduz only (Afghan C_active or FAO_PA + Tajik Panj; excludes Vakhsh & Kafirnigan)
  D2: Upper Amu with Vakhsh & Kafirnigan (Afghan C_active or FAO_PA + Tajikistan + Kyrgyzstan above Kerki)
  D3: Full Kerki catchment (excluding Balkh-Khulm), 2008-2020 (for context alongside 1991-2020)
Uses the exact same gauge-correction ratios and Panj bank split as src/r1_corrected_decomposition.py
and data/processed/r1/corrected_volumes_by_boundary_period.csv.
"""
import os
import pandas as pd

ROOT = '/workspace/AMU-2026'
OUT = os.path.join(ROOT, 'data/processed/r2')

# Load our existing gauge-corrected decomposition for 2008-2020 and 1991-2020
cv = pd.read_csv(os.path.join(ROOT, 'data/processed/r1/corrected_volumes_by_boundary_period.csv'))
# Load country areas
import json
areas = json.load(open(os.path.join(ROOT, 'data/processed/country_areas.json')))['domains']['kerki']['LSIB2017']['parts_km2']
b_areas = pd.read_csv(os.path.join(ROOT, 'data/processed/r1/boundary_areas.csv')).set_index('boundary')['area_km2'].to_dict()

# Also check how Kerki total is decomposed into Afghan + Tajik/Kyrgyz + UZB/TKM in r1_corrected_decomposition.py
# In cv: kerki_total_corrected_km3 = S1_contrib_km3 + non_afg_kerki_km3
# Let's check exact non-Afghan components (Tajik Panj, Vakhsh, Kafirnigan, Surkhandarya/UZB/TKM) from annual_region_values_screening.csv
arv = pd.read_csv(os.path.join(ROOT, 'data/processed/crosscheck/annual_region_values_screening.csv'))
arv = arv[arv['complete'] == True]

# Print what r1_corrected_decomposition.py puts into kerki_total_corrected_km3 by reading the relevant lines
src_r1 = open(os.path.join(ROOT, 'src/r1_corrected_decomposition.py')).read()
for line in src_r1.split('\n'):
    if any(k in line for k in ['kerki_tot', 'vakhsh', 'kafir', 'uzb', 'tkm', 'tjk', 'non_afg', 'other']):
        print("R1:", line[:120])

# Build clean comparison table for 2008-2020 from cv
sub = cv[cv['period'] == '2008-2020'].copy()
rows = []
for _, r in sub.iterrows():
    ds, var = r['dataset'], r['variant']
    yr_span = f"{int(r['first_year'])}-{int(r['last_year'])}"
    # Non-Afghan above Kerki (includes Tajik Panj + Vakhsh + Kafirnigan + Surkhandarya/UZB/TKM)
    non_afg_kerki = r['kerki_total_corrected_km3'] - r['S1_contrib_km3']
    # Non-Afghan Panj only = tjk_panj
    tjk_panj = r['tjk_panj']
    # Other non-Afghan above Kerki (Vakhsh + Kafirnigan + UZB/TKM) = non_afg_kerki - tjk_panj
    vakhsh_kaf_other = non_afg_kerki - tjk_panj

    for afg_label, afg_vol, afg_area in [
        ('FAO_PA (95,947 km2)', r['FAO_PA_approx_km3'], b_areas['FAO_PA']),
        ('C_active (88,131 km2)', r['active_km3'], b_areas['C_active']),
    ]:
        # D1: Panj-Amu without Vakhsh/Kafirnigan (Afghan + Tajik Panj)
        tot_d1 = afg_vol + tjk_panj
        sh_d1 = 100.0 * afg_vol / tot_d1
        # D2: Full Upper Amu above Kerki (Afghan Panj-Amu + all non-Afghan above Kerki, 150,290 km2)
        tot_d2 = afg_vol + non_afg_kerki
        sh_d2 = 100.0 * afg_vol / tot_d2
        rows.append(dict(
            dataset=ds, variant=var, years=yr_span, afg_boundary=afg_label,
            afg_area_km2=round(afg_area, 0),
            afg_km3=afg_vol, afg_depth_mm=1e6 * afg_vol / afg_area,
            tjk_panj_km3=tjk_panj,
            d1_total_km3=tot_d1, d1_afg_share_pct=sh_d1,
            non_afg_kerki_km3=non_afg_kerki,
            vakhsh_kaf_other_km3=vakhsh_kaf_other,
            d2_total_km3=tot_d2, d2_afg_share_pct=sh_d2,
            full_kerki_afg_km3=r['S1_contrib_km3'],
            full_kerki_total_km3=r['kerki_total_corrected_km3'],
            full_kerki_share_pct=r['S1_share_pct'],
        ))

df_k = pd.DataFrame(rows)
df_k.to_csv(os.path.join(OUT, 'karim_like_for_like_2008_2020.csv'), index=False, float_format='%.3f')

print("\n=== KARIM ET AL. (2024) BENCHMARK (2008-2020) ===")
print("Afghan Panj-Amu: 16.0 km3/yr over 92,041 km2 (173.8 mm/yr)")
print("Neighbouring Tajikistan: 26.7 km3/yr over 146,250 km2 (182.6 mm/yr)")
print("Total Panj-Amu: 42.7 km3/yr over 238,291 km2 | Afghan share: 37.5%")

print("\n=== THIS STUDY ON 2008-2020 (GLDAS-2.0: 2008-2014) ===")
cols = ['dataset','variant','years','afg_boundary','afg_km3','afg_depth_mm','tjk_panj_km3','d1_total_km3','d1_afg_share_pct','non_afg_kerki_km3','d2_total_km3','d2_afg_share_pct']
print(df_k[cols].to_string(index=False, float_format=lambda x: f"{x:.2f}"))

print("\n=== SUMMARY RANGES (ERA5-Land & TerraClimate 2008-2020; all 3 incl. GLDAS-2.0 2008-2014) ===")
for lbl, m in [('ERA5-Land + TerraClimate (2008-2020)', df_k['dataset']!='GLDAS-2.0'),
               ('All 3 products (GLDAS-2.0: 2008-2014)', pd.Series(True, index=df_k.index))]:
    s = df_k[m & (df_k['afg_boundary']=='FAO_PA (95,947 km2)')]
    s2 = df_k[m & (df_k['afg_boundary']=='C_active (88,131 km2)')]
    print(f"\n{lbl}:")
    print(f"  FAO_PA (95,947 km2): Afg {s.afg_km3.min():.2f}-{s.afg_km3.max():.2f} km3 ({s.afg_depth_mm.min():.1f}-{s.afg_depth_mm.max():.1f} mm)")
    print(f"    D1 (Panj+Kokcha+Kunduz, 161,152 km2): TJK Panj {s.tjk_panj_km3.min():.2f}-{s.tjk_panj_km3.max():.2f}, Total {s.d1_total_km3.min():.2f}-{s.d1_total_km3.max():.2f}, Share {s.d1_afg_share_pct.min():.1f}-{s.d1_afg_share_pct.max():.1f}%")
    print(f"    D2 (Upper Amu incl. Vakhsh+Kaf, 246,237 km2): Non-Afg {s.non_afg_kerki_km3.min():.2f}-{s.non_afg_kerki_km3.max():.2f}, Total {s.d2_total_km3.min():.2f}-{s.d2_total_km3.max():.2f}, Share {s.d2_afg_share_pct.min():.1f}-{s.d2_afg_share_pct.max():.1f}%")
    print(f"  C_active (88,131 km2): Afg {s2.afg_km3.min():.2f}-{s2.afg_km3.max():.2f} km3 ({s2.afg_depth_mm.min():.1f}-{s2.afg_depth_mm.max():.1f} mm)")
    print(f"    D1 (153,336 km2): Total {s2.d1_total_km3.min():.2f}-{s2.d1_total_km3.max():.2f}, Share {s2.d1_afg_share_pct.min():.1f}-{s2.d1_afg_share_pct.max():.1f}%")
    print(f"    D2 (238,421 km2): Total {s2.d2_total_km3.min():.2f}-{s2.d2_total_km3.max():.2f}, Share {s2.d2_afg_share_pct.min():.1f}-{s2.d2_afg_share_pct.max():.1f}%")
