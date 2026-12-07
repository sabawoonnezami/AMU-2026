"""REM-9 analysis 3: can downstream efficiency savings plus lining of Qosh Tepa offset Qosh Tepa's depletion? (SCREENING)

Definitions (all km3/yr):
  D        Qosh Tepa intake scenario: 6.37, 7.1, 10.0, 13.02 (sources in reports/efficiency_downstream_review.md, Q01-Q04).
  L_u      unlined conveyance loss fraction. Feasibility study as reported by Kuchins et al. (2024): 22% loss in the first 40 km,
           8% in the rest. Read sequentially: 1-(0.78*0.92)=0.2824 (main reading); additive 0.30 is a sensitivity.
  L_l      lined loss fraction: ASSUMPTION 0.05 and 0.10 (not sourced for Qosh Tepa; concrete-lined canals still lose some water).
  lining saving at constant delivery: D - D*(1-L_u)/(1-L_l).
  r        fraction of Qosh Tepa intake that returns to the Amu (drainage/seepage return): ASSUMPTION 0, 0.1, 0.2.
  depletion of Amu by Qosh Tepa = D*(1-r).  After lining: D_l*(1-r).
  downstream gross saving G (Lens A, from data/processed/efficiency/efficiency_scenarios_vs_qosh_tepa.csv, W=39.5, e0 in
           {0.35, 0.40, 0.50}, +5/+10/+15 pp) and basin-scale net = G*f with f in {1/3, 1/2} (brief) and 0.4 (Tornqvist & Jarsjo 2012).
  offset ratio = (net downstream saving + lining saving*(1-r)) / unlined depletion.  >=1 means fully offset on an annual-volume basis.
  Also: efficiency gain (pp) needed for full offset, solving W*d/(e0+d)*f = target.
Limits: annual volumes only (no seasonal timing), no change in cropped area, saved water assumed left in the river.
"""
import csv, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'processed', 'addon')
W = 39.5
QT = {'QT_low_6.37 (CFTNI 2024 from AACS 2019)': 6.37, 'QT_Faizee_2026_7.1 (excl. conveyance losses)': 7.1,
      'QT_press_high_10': 10.0, 'QT_AACS_2019_full_13.02': 13.02}

def main():
    rows, need = [], []
    for qn, D in QT.items():
        for Lu_lab, Lu in (('sequential 0.2824', 1 - 0.78 * 0.92), ('additive 0.30', 0.30)):
            for Ll in (0.05, 0.10):
                Dl = D * (1 - Lu) / (1 - Ll)
                lin = D - Dl
                for r in (0.0, 0.1, 0.2):
                    dep = D * (1 - r)
                    for e0 in (0.35, 0.40, 0.50):
                        for dpp in (5, 10, 15):
                            d = dpp / 100
                            G = W * d / (e0 + d)
                            for f_lab, f in (('1/3', 1 / 3), ('0.4', 0.4), ('1/2', 0.5)):
                                net = G * f
                                off = net + lin * (1 - r)
                                rows.append(dict(qt_case=qn, qt_intake=D, unlined_loss=Lu_lab, lined_loss=Ll, lining_saving=round(lin, 3),
                                                 return_frac=r, qt_depletion_unlined=round(dep, 3), e0=e0, delta_pp=dpp, downstream_gross=round(G, 3),
                                                 recoverable_f=f_lab, downstream_net=round(net, 3), total_offset=round(off, 3),
                                                 offset_ratio=round(off / dep, 3), fully_offset=off >= dep))
                        for f_lab, f in (('1/3', 1 / 3), ('0.4', 0.4), ('1/2', 0.5)):
                            target = dep - lin * (1 - r)
                            Wf = W * f
                            dreq = target * e0 / (Wf - target) if Wf > target else float('inf')
                            need.append(dict(qt_case=qn, qt_intake=D, unlined_loss=Lu_lab, lined_loss=Ll, return_frac=r, e0=e0, recoverable_f=f_lab,
                                             residual_after_lining=round(target, 3), required_gain_pp=round(100 * dreq, 1) if (np.isfinite(dreq) and e0 + dreq <= 1) else 'not reachable (would need efficiency >100%)',
                                             max_possible_net_if_e0_to_1=round(W * (1 - e0) * f, 2)))
    for name, rr in (('qosh_offset_scenarios.csv', rows), ('qosh_offset_required_gain.csv', need)):
        with open(os.path.join(OUT, name), 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rr[0].keys())); w.writeheader(); w.writerows(rr)
    # headline: main reading (sequential, lined 0.05, r=0), e0=0.40
    print('case | lining saving | required pp (f=1/3, 0.4, 1/2) at e0=0.40, r=0, Ll=0.05')
    for qn, D in QT.items():
        sel = [n for n in need if n['qt_case'] == qn and n['unlined_loss'].startswith('seq') and n['lined_loss'] == 0.05 and n['return_frac'] == 0.0 and n['e0'] == 0.40]
        lin = [r for r in rows if r['qt_case'] == qn and r['unlined_loss'].startswith('seq') and r['lined_loss'] == 0.05][0]['lining_saving']
        print(qn, lin, [s['required_gain_pp'] for s in sel])
    ok = [r for r in rows if r['fully_offset']]
    print('share of scenario rows fully offset:', round(len(ok) / len(rows), 3))
    for qn in QT:
        sub = [r for r in rows if r['qt_case'] == qn]
        print(qn, 'fully offset in', sum(r['fully_offset'] for r in sub), 'of', len(sub), '; offset ratio range', min(r['offset_ratio'] for r in sub), max(r['offset_ratio'] for r in sub))

if __name__ == '__main__':
    main()
