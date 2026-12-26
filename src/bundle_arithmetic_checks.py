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
# Glacier: the papers quote 1.6–1.8% (1.56–1.79%) of corrected Kerki generation (68.98–78.73 km3), not of screening runoff.
tot = [float(r['total_km3']) for r in sh.values()]
loss = 1.232  # Table 11 total, km3 we/yr
chk('E1a', 'Glacier mass loss as % of highest corrected Kerki generation', loss / max(tot) * 100, 1.56, 0.005, 'Table 11 total 1.232 km3; reconciliation_screening.csv S1 totals')
chk('E1b', 'Glacier mass loss as % of lowest corrected Kerki generation', loss / min(tot) * 100, 1.79, 0.005, 'Table 11 total 1.232 km3; reconciliation_screening.csv S1 totals')
chk('E1c', 'Glacier mass loss as % of observed Kerki mean 53.4 km3', loss / DEN * 100, 2.3, 0.05, 'Table 11; denominator %.1f' % DEN)
gl = [r for r in rd('glacier/glacier_imbalance_vs_screening_runoff.csv') if r['country'].startswith('ALL')]
for r in gl:
    tag = 'E2a' if r['dataset'] == 'ERA5-Land' else 'E2b'
    q = 1.55 if r['dataset'] == 'ERA5-Land' else 2.10
    chk(tag, 'Same mass loss as %% of uncorrected %s screening runoff (named for comparison; not the paper headline)' % r['dataset'],
        float(r['imbalance_pct_of_screening_runoff']), q, 0.005, 'glacier_imbalance_vs_screening_runoff.csv')

# Offset: the quoted 12.9–23.0 (and 14.9–27.5) points are the central-assumption rows of Table 8, not every reachable scenario.
def offset_gain(prefix):
    out = []
    for r in rd('addon/qosh_offset_required_gain.csv'):
        if (r['qt_case'].startswith(prefix) and r['e0'] == '0.4' and r['lined_loss'] == '0.05'
                and r['return_frac'] == '0.0' and r['unlined_loss'].startswith('sequential')
                and r['recoverable_f'] in ('1/3', '0.4', '1/2')):
            out.append(float(r['required_gain_pp']))
    return out

def chk_range(cid, desc, vals, quoted, inputs):
    comp = '%.1f-%.1f' % (min(vals), max(vals))
    ok = (round(min(vals), 1), round(max(vals), 1)) == quoted
    rows.append(dict(check_id=cid, description=desc, computed=comp, quoted='%.1f-%.1f' % quoted, tolerance='',
                     result='AGREES' if ok else 'DIFFERS', inputs=inputs))

chk_range('F1', 'Offset required-gain range, 6.37 km3 case, Table 8 central assumptions (e0=0.40, lined loss 0.05, no return flow, sequential unlined loss, f=1/3, 0.4, 1/2)',
          offset_gain('QT_low_6.37'), (12.9, 23.0),
          'qosh_offset_required_gain.csv; the same filter on all reachable rows would give a wider range (documented previously as 8.2–31.4)')
chk_range('F2', 'Offset required-gain range, 7.1 km3 case, same central assumptions',
          offset_gain('QT_Faizee_2026_7.1'), (14.9, 27.5), 'qosh_offset_required_gain.csv; Table 8')

# Position-paper ratios (PP-B-04), from their stated inputs.
downstream = 39.5  # Turkmenistan 19.7 + Uzbekistan 19.8, 2010–2015, Sorokin (2016) as derived
chk('G1a', 'Downstream intake versus Afghan use, lower ratio (39.5 / 5.3)', downstream / 5.3, 7.5, 0.05, 'Sorokin 2016 derived 39.5 km3; use upper bound 5.3 km3')
chk('G1b', 'Downstream intake versus Afghan use, upper ratio (39.5 / 2.1)', downstream / 2.1, 18.8, 0.05, 'Sorokin 2016 derived 39.5 km3; use lower bound 2.1 km3')
s1eq = [float(r['share_pct']) for r in rd('addon/fairshare_t33_scenarios.csv')
        if r['country'] == 'Afghanistan' and r['scenario'].startswith('S1 equal') and r['contribution_source'].startswith('REM-8')]
p566 = [float(r['share_pct']) for r in rd('addon/fairshare_t33_scenarios.csv')
        if r['country'] == 'Afghanistan' and r['scenario'].startswith('Ref')][0]
chk('G2a', 'Equal-weight volume (on 78.46 km3) versus Protocol 566 (2.1 km3), lower ratio', (min(s1eq) / 100.0 * 78.46) / 2.1, 6.1, 0.05, 'fairshare_t33_scenarios.csv S1 equal weights, REM-8 sources, min %.2f%% of 78.46 = %.2f km3 vs 2.1 km3' % (min(s1eq), min(s1eq)/100*78.46))
chk('G2b', 'Equal-weight volume (on 78.46 km3) versus Protocol 566 (2.1 km3), upper ratio', (max(s1eq) / 100.0 * 78.46) / 2.1, 7.0, 0.05, 'fairshare_t33_scenarios.csv S1 equal weights, REM-8 sources, max %.2f%% of 78.46 = %.2f km3 vs 2.1 km3' % (max(s1eq), max(s1eq)/100*78.46))
chk('G4', 'Upper satellite gross diversion per resident of Amu-served Afghan provinces', 5.265e9 / 10817311.0, 487.0, 0.5, '405,000 ha x 13,000 m3/ha = 5.265 km3 divided by 10,817,311 residents')
s1_pct = [float(r[k]) for r in sh.values() for k in r if 'share' in k.lower() or k.endswith('_pct')]
# fallback: from km3
if not s1_pct:
    s1_pct = [float(r['afg_km3']) / float(r['total_km3']) * 100 for r in sh.values()]
fao = 11.7 / 78.46 * 100
chk('G3a', 'Corrected generation share versus FAO 14.91%, lower ratio', min(s1_pct) / fao, 1.8, 0.05, 'S1 share min %.2f; FAO 11.7 of 78.46 km3 = %.2f' % (min(s1_pct), fao))
chk('G3b', 'Corrected generation share versus FAO 14.91%, upper ratio', max(s1_pct) / fao, 2.2, 0.05, 'S1 share max %.2f; FAO 11.7 of 78.46 km3 = %.2f' % (max(s1_pct), fao))
with open(os.path.join(P, 'addon', 'arithmetic_checks.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)
for r in rows:
    print('%-8s %-9s computed %-10s quoted %-9s %s' % (r['check_id'], r['result'], r['computed'], r['quoted'], r['description']))
print('%d checks; %d agree; %d for information or note' % (len(rows), sum(r['result'] == 'AGREES' for r in rows), sum(r['result'] in ('INFO', 'SEE NOTE') for r in rows)))
