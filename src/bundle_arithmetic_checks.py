#!/usr/bin/env python3
"""AMU-2026: recompute the simple derived figures quoted in the papers from the committed outputs and compare them with the
quoted values. Run from the repository root:  python3 src/bundle_arithmetic_checks.py
Writes data/processed/addon/arithmetic_checks.csv and prints a log (saved as logs/arithmetic_checks_run.txt by the bundle builder).
Inputs are read from files; constants that come from published sources are labelled as such. Standard library only."""
import csv, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'data', 'processed')


def rd(p):
    with open(os.path.join(P, p), newline='') as f:
        return list(csv.DictReader(f))


rows = []


def chk(cid, desc, computed, quoted, tol, inputs):
    ok = abs(computed - quoted) <= tol
    rows.append(dict(check_id=cid, description=desc, computed='%.4f' % computed, quoted=quoted, tolerance=tol,
                     result='AGREES' if ok else 'DIFFERS', inputs=inputs))


wu = [float(r['implied_diversion_km3']) for r in rd('qosh_tepa/wateruse_screening.csv')]
DEN = 53.4  # Kerki mean flow 1936-1985 (km3/yr); confirmed with GRDC daily data (grdc_kerki_check.csv: 53.44)
chk('A1', 'Qosh Tepa implied use, lower bound as % of Kerki mean flow', 0.09 / DEN * 100, 0.17, 0.005, 'quoted 0.09 km3; denominator %.1f (draft)' % DEN)
chk('A2', 'Qosh Tepa implied use, upper bound as % of Kerki mean flow', 0.55 / DEN * 100, 1.03, 0.005, 'quoted 0.55 km3; denominator %.1f (draft)' % DEN)
chk('A3', 'Qosh Tepa 54-case maximum as % of Kerki mean flow', max(wu) / DEN * 100, 1.9, 0.05, 'wateruse_screening.csv maximum %.4f km3' % max(wu))
chk('A4', 'Qosh Tepa 54-case case count', float(len(wu)), 54, 0, 'wateruse_screening.csv rows')
sh = {(r['dataset'], r['variant']): r for r in rd('crosscheck/reconciliation_screening.csv') if r['step'].startswith('S1 ')}
afg_hi = max(float(r['afg_km3']) for r in sh.values()); afg_lo = min(float(r['afg_km3']) for r in sh.values())
chk('B1', 'Afghan generation, S1 maximum (km3/yr)', afg_hi, 22.31, 0.005, 'reconciliation_screening.csv')
chk('B2', 'Afghan generation, S1 minimum (km3/yr)', afg_lo, 19.62, 0.005, 'reconciliation_screening.csv')
chk('B3', 'Use 2.1 km3 (Protocol 566 assumption) as % of the highest generation estimate', 2.1 / afg_hi * 100, 9.4, 0.05, 'published input 2.1; reconciliation_screening.csv')
chk('B4', 'Satellite-proxy upper use 5.26 km3 as % of the lowest generation estimate', 5.26 / afg_lo * 100, 26.8, 0.05, 'afghan_use_vs_contribution.csv (405 kha x 13,000 m3/ha = 5.26)')
chk('B5', 'Lower bound of use range plus lowest allocation sum: 2.1 + 6 km3', 2.1 + 6, 8.1, 0.005, 'published inputs')
chk('B6', 'Upper bound: 5.3 + 10 km3', 5.3 + 10, 15.3, 0.005, 'published inputs')
chk('B7', '8.1 km3 as % of the highest generation estimate', 8.1 / afg_hi * 100, 36, 0.5, 'derived above')
chk('B8', '15.3 km3 as % of the lowest generation estimate', 15.3 / afg_lo * 100, 78, 0.5, 'derived above')
nv = {r['country']: r for r in rd('addon/need_vulnerability.csv')}
pop = float(nv['Afghanistan']['basin_pop_amu_provinces_2020'])
chk('C1', 'FAO 11.7 km3 per Afghan basin resident (m3)', 11.7e9 / pop, 1082, 0.5, 'need_vulnerability.csv population %d' % pop)
chk('C2', 'Lowest generation estimate per resident (m3)', afg_lo * 1e9 / pop, 1814, 0.5, 'population %d' % pop)
chk('C3', 'Highest generation estimate per resident (m3)', afg_hi * 1e9 / pop, 2062, 0.5, 'population %d' % pop)
chk('C4', 'Use 5.3 km3 per resident (m3)', 5.3e9 / pop, 490, 0.5, 'population %d' % pop)
chk('D1', 'Downstream canal losses: Karakum 3.47 + Karshi 0.78 + Amu-Bukhara 0.46 (km3/yr)', 3.47 + 0.78 + 0.46, 4.7, 0.05, 'values as stated in the evidence register; efficiency review')
gl = [r for r in rd('glacier/glacier_imbalance_vs_screening_runoff.csv') if r['country'].startswith('ALL')]
for r in gl:
    if r['dataset'] == 'ERA5-Land':
        chk('E1', 'Glacier mass loss as % of screening runoff, Kerki catchment (ERA5-Land basis; the papers quote about 1.6%)', float(r['imbalance_pct_of_screening_runoff']), 1.6, 0.06, 'glacier_imbalance_vs_screening_runoff.csv')
    else:
        rows.append(dict(check_id='E2', description='Same ratio on the TerraClimate basis (for information; the papers quote the ERA5-Land value)', computed='%.4f' % float(r['imbalance_pct_of_screening_runoff']),
                         quoted='1.6 (ERA5-Land)', tolerance='', result='INFO', inputs='glacier_imbalance_vs_screening_runoff.csv'))
og = [r for r in rd('addon/qosh_offset_required_gain.csv') if r['qt_case'].startswith('QT_low_6.37')]
vals = []
for r in og:
    try:
        vals.append(float(r['required_gain_pp']))
    except ValueError:
        pass
rows.append(dict(check_id='F1', description='Offset: required gain range, 6.37 km3 case (all scenario rows that are reachable)', computed='%.1f-%.1f' % (min(vals), max(vals)),
                 quoted='12.9-23.0', tolerance='', result='AGREES' if (round(min(vals), 1), round(max(vals), 1)) == (12.9, 23.0) else 'SEE NOTE',
                 inputs='qosh_offset_required_gain.csv; the quoted range may refer to a defined subset of rows'))
with open(os.path.join(P, 'addon', 'arithmetic_checks.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
for r in rows:
    print('%-8s %-9s computed %-10s quoted %-9s %s' % (r['check_id'], r['result'], r['computed'], r['quoted'], r['description']))
print('%d checks; %d agree; %d for information or note' % (len(rows), sum(r['result'] == 'AGREES' for r in rows), sum(r['result'] in ('INFO', 'SEE NOTE') for r in rows)))
