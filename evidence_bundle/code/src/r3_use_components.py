"""R3 Item 8: separate gross withdrawals, net consumptive use and return flows (revision memo, screening level).

Inputs (all already in the repository or downloaded to data/raw/R3_sources, which is git-ignored):
  - data/processed/addon/afghan_use_sources.csv, afghan_use_vs_contribution.csv (published Afghan withdrawal estimates,
    satellite-proxy area x water duties)
  - data/raw/addon_docs/wb2004.txt (Ahmad & Wasiq 2004: 13,000 m3/ha gross withdrawal; 40% delivery and application
    efficiency -> 5,200 m3/ha field application; 'net diversion may have been less than 5 bcm, taking into account
    some return flow')
  - data/raw/R3_sources/peer_amu_report_2-1-1.txt (Sorokin 2016, PEER: channel and planning-zone balances 2010-2015,
    collector-drainage water (CDW), return flow, Afghan intakes on the Kokcha and Kunduz)
  - data/processed/efficiency/efficiency_scenarios.csv (downstream efficiency-gain scenarios, lenses A and B)

Definitions used here
  gross withdrawal (W)  water diverted from the river or tributary at the intake.
  return flow (R)       part of W that flows back to the river (collector-drainage discharge to the river) and can be
                        reused downstream. Drainage discharged to lakes, deserts or the Aral Sea does not return to the
                        river; it is a loss from the river but not necessarily consumptive use.
  net depletion (W - R) reduction of river flow caused by the withdrawal.
  net consumptive use   water evapotranspired by crops and evaporated from canals, fields and drains; not measured
                        directly in any source used here. Bounded by field application from above only if field
                        application exceeds crop evapotranspiration, which is not guaranteed.

Outputs: data/processed/r3/r3_item8_use_components.csv, r3_item8_peer_balance.csv, r3_item8_recoverable_fraction.csv
Run: python3 src/r3_use_components.py
"""
import csv, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'processed', 'r3')
os.makedirs(OUT, exist_ok=True)

AFG_GEN_LO, AFG_GEN_HI = 19.62, 22.31      # corrected Afghan generation, km3/yr (research paper Section 4.2)
KERKI_GEN_LO, KERKI_GEN_HI = 68.98, 78.73  # corrected Kerki generation, km3/yr (research paper Section 4.10)
AREA_HA = 405_000                          # satellite proxy, dry-year mean, Afghan contributing area (RP Section 4.4)
DUTY_GROSS = 13_000                        # m3/ha gross diversion (Ahmad & Wasiq 2004)
DUTY_FIELD = 5_200                         # m3/ha field application at 40% delivery and application efficiency (same)
EFF = DUTY_FIELD / DUTY_GROSS              # 0.40

# Return-flow ratio for Afghanistan: no measurement located. Bounds are assumptions: 0 (no return) to the ratio of
# collector-drainage water generated to total water intake in the PEER basin balance (see peer rows below).
def peer_balance():
    """PEER (Sorokin 2016) figures read from the report text; values in km3/yr."""
    rows = [
        # reach, item, low-water year p=90%, average year p=50%, source
        ('Pyandj', 'Kokcha River flow (natural inflow)', 5.35, 6.65, 'PEER Table 1.3 row 2'),
        ('Pyandj', 'Water intake from the Kokcha River (Afghanistan)', 0.40, 0.40, 'PEER Table 1.3 row 3'),
        ('Pyandj', 'Kokcha River: discharge to Pyandj', 4.95, 6.25, 'PEER Table 1.3 row 4'),
        ('Pyandj', 'Return flow (Tajik withdrawals)', 0.84, 0.94, 'PEER Table 1.3 row 8'),
        ('Amu Darya', 'Kunduz River flow (natural inflow)', 5.20, 6.20, 'PEER Table 1.6 row 3'),
        ('Amu Darya', 'Water intake from Kunduz River (Afghanistan)', 1.70, 1.70, 'PEER Table 1.6 row 4'),
        ('Amu Darya', 'Kunduz River: discharge to Amudarya', 3.50, 4.50, 'PEER Table 1.6 row 5'),
        ('Vakhsh', 'Return flow', 3.54, 3.93, 'PEER Table 1.2'),
        ('Kafirnigan', 'Return flow', 1.08, 1.13, 'PEER Table 1.4 row 5'),
        ('Surkhandarya', 'CDW generation', 1.21, 1.26, 'PEER Table 1.5 row 7'),
        ('Surkhandarya', 'Return water', 0.97, 1.01, 'PEER Table 1.5 row 8'),
        ('Middle reaches', 'Return flow from Lebap PZ (Turkmenistan)', 2.55, 2.83, 'PEER Table 1.6 row 16'),
        ('Middle reaches', 'Return flow from Karshi PZ (Uzbekistan)', 0.74, 0.45, 'PEER Table 1.6 row 17'),
        ('Middle reaches', 'Return flow from Bukhara PZ (Uzbekistan)', 1.28, 1.42, 'PEER Table 1.6 row 18'),
        ('Lower reaches', 'Collector-drainage flow generated', 8.24, 9.16, 'PEER Table 1.6 row 29'),
        ('Lower reaches', 'CDW reuse for irrigation', 1.59, 1.77, 'PEER Table 1.6 row 30'),
        ('Lower reaches', 'CDW discharge into lakes', 6.65, 7.39, 'PEER Table 1.6 row 31'),
        ('Lower reaches', 'Return flow: discharge into Amudarya', 0.00, 0.00, 'PEER Table 1.6 row 32'),
        ('Basin', 'Total water intake', 41.02, 45.58, 'PEER Table 1.6'),
        ('Basin', 'Total CDW', 13.05, 14.11, 'PEER Table 1.6'),
        ('Basin', 'Total supply for environmental needs', 4.10, 6.60, 'PEER Table 1.6'),
        ('Basin', 'Total water losses', 6.99, 9.03, 'PEER Table 1.6'),
    ]
    # observed upper-reach CDW discharge to the river, five hydrological years 2010-11 to 2014-15 (Table 1.1 row 3, annual)
    upper_cdw = [0.460, 1.779, 0.776, 0.714, 1.112]
    upper_intake = [8.364, 7.791, 7.707, 7.780, 8.013]
    mid_cdw = [2.771, 2.885, 2.831, 2.790, 3.220]
    rows.append(('Upper reaches', 'CDW discharge into Amudarya, observed mean 2010-11 to 2014-15', '', round(sum(upper_cdw) / 5, 3), 'PEER Table 1.1 row 3'))
    rows.append(('Upper reaches', 'Water intake, observed mean 2010-11 to 2014-15', '', round(sum(upper_intake) / 5, 3), 'PEER Table 1.1 row 2'))
    rows.append(('Middle reaches', 'CDW discharge into Amudarya, observed mean 2010-11 to 2014-15', '', round(sum(mid_cdw) / 5, 3), 'PEER Table 1.1 row 10'))
    return rows

def main():
    pb = peer_balance()
    with open(os.path.join(OUT, 'r3_item8_peer_balance.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['reach', 'item', 'low_water_year_p90_km3', 'average_year_p50_km3', 'source']); w.writerows(pb)

    cdw_ratio_dry, cdw_ratio_avg = 13.05 / 41.02, 14.11 / 45.58   # basin CDW generated / total intake
    cdw_ratio_hi = max(cdw_ratio_dry, cdw_ratio_avg)
    afg_peer = 0.40 + 1.70
    kok_dep = (5.35 - 4.95, 6.65 - 6.25)
    kun_dep = (5.20 - 3.50, 6.20 - 4.50)

    gross_sat = AREA_HA * DUTY_GROSS / 1e9
    field_sat = AREA_HA * DUTY_FIELD / 1e9

    ests = [
        # label, gross withdrawal, field application (None if not derivable), type, source
        ('Protocol 566 assumption', 2.1, None, 'assumed withdrawal', 'Kuchins et al. (2024) Table 3'),
        ('PEER balance, Kokcha 0.4 + Kunduz 1.7', afg_peer, None, 'intake in planning balance', 'Sorokin (2016) Tables 1.3 and 1.6'),
        ('Kuchins et al. (2024)', 2.5, None, 'withdrawal', 'Kuchins et al. (2024) p. 27'),
        ('Ahmad & Wasiq (2004), 1965', 2.5, None, 'diversion', 'Ahmad & Wasiq (2004)'),
        ('Ahmad & Wasiq (2004), 1980s', 5.0, 5.0 * EFF, 'diversion', 'Ahmad & Wasiq (2004)'),
        ('Satellite proxy 405,000 ha x duty', gross_sat, field_sat, 'gross diversion / field application', 'this project; duties from Ahmad & Wasiq (2004)'),
    ]
    rows = []
    for lab, g, fa, typ, src in ests:
        r_hi = g * cdw_ratio_hi   # upper return-flow bound (assumption)
        rows.append(dict(
            estimate=lab, type=typ, source=src,
            gross_withdrawal_km3=round(g, 3),
            field_application_km3=(round(fa, 3) if fa is not None else ''),
            return_flow_to_river_km3=f'0-{r_hi:.3f} (not measured; upper bound = gross x {cdw_ratio_hi:.4f}, assumption)',
            net_river_depletion_km3=f'{g - r_hi:.3f}-{g:.3f}',
            net_consumptive_use_km3='not measured',
            gross_pct_of_afg_generation=f'{100 * g / AFG_GEN_HI:.1f}-{100 * g / AFG_GEN_LO:.1f}',
            depletion_pct_of_afg_generation=f'{100 * (g - r_hi) / AFG_GEN_HI:.1f}-{100 * g / AFG_GEN_LO:.1f}',
        ))
    with open(os.path.join(OUT, 'r3_item8_use_components.csv'), 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)

    # Recoverable fraction wording check (R0 mismatch PP4-f)
    W = 39.5
    gross = []
    for e0 in (0.35, 0.40, 0.50):
        for d in (10, 15):
            gross.append((e0, d, W * d / 100 / (e0 + d / 100)))
    glo, ghi = min(x[2] for x in gross), max(x[2] for x in gross)
    frows = []
    for f, lab in ((1 / 3, '1/3'), (0.4, '0.4 (central)'), (0.5, '1/2')):
        frows.append(dict(recoverable_fraction=lab, gross_reduction_low_km3=round(glo, 3), gross_reduction_high_km3=round(ghi, 3),
                          basin_scale_low_km3=round(glo * f, 3), basin_scale_high_km3=round(ghi * f, 3)))
    with open(os.path.join(OUT, 'r3_item8_recoverable_fraction.csv'), 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(frows[0].keys())); wr.writeheader(); wr.writerows(frows)

    print('efficiency implied by duties', round(EFF, 4))
    print('satellite gross', round(gross_sat, 3), 'field', round(field_sat, 3))
    print('basin CDW/intake dry, avg', round(cdw_ratio_dry, 4), round(cdw_ratio_avg, 4))
    print('PEER Afghan intake', afg_peer, 'Kokcha depletion', kok_dep, 'Kunduz depletion', kun_dep)
    for r in rows:
        print(r)
    for r in frows:
        print(r)
    for r in pb:
        print(r)

if __name__ == '__main__':
    main()
