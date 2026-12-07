"""T33 (REM-7 step 1): re-run the REM-9 fair-share scenarios, Monte Carlo and one-at-a-time sensitivity on the REM-8
gauge-corrected contribution range (S1 'generation' step, six product x variant estimates in
data/processed/crosscheck/reconciliation_screening.csv: Afghan share 26.77-32.34 %, Afghan 19.62-22.31 km3, Kerki totals
68.98-78.73 km3). FAO/AQUASTAT 2012 is kept as the comparison. SCREENING; illustrative accounting device, not a legal method.

Assumption (documented): REM-8 corrects Afghan vs non-Afghan generation only. The non-Afghan corrected total is split among
Tajikistan, Kyrgyzstan, Uzbekistan and Turkmenistan in proportion to their raw ERA5-Land Kerki generation 1991-2020
(46.0242 / 2.3702 / 4.3291 / 0.0462 km3). This affects only the non-Afghan split, not Afghanistan's contribution share.

Outputs (data/processed/addon/): fairshare_t33_contributions.csv, fairshare_t33_scenarios.csv,
fairshare_t33_montecarlo_summary.csv, fairshare_t33_oat_sensitivity.csv. The REM-9 files (fairshare_*.csv) are kept unchanged
for provenance; the T33 files supersede them for reporting.
"""
import csv, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import addon_fairshare as F

ROOT = F.ROOT; OUT = F.OUT; C = F.C; CRIT7 = F.CRIT7
POOL = 78.46
SEED = 20261207
ERA5_NONAFG = {'Kyrgyzstan': 2.3702, 'Tajikistan': 46.0242, 'Turkmenistan': 0.0462, 'Uzbekistan': 4.3291}

def rem8_variants():
    p = os.path.join(ROOT, 'data', 'processed', 'crosscheck', 'reconciliation_screening.csv')
    out = {}
    for r in csv.DictReader(open(p)):
        if not r['step'].startswith('S1'):
            continue
        afg, tot = float(r['afg_km3']), float(r['total_km3'])
        non = tot - afg; s = sum(ERA5_NONAFG.values())
        v = {'Afghanistan': afg, **{c: non * ERA5_NONAFG[c] / s for c in ERA5_NONAFG}}
        key = f"contribution_REM8_{r['dataset'].replace('-', '').replace('.', '')}_{r['variant']}"
        out[key] = (v, 'direct', f"REM-8 S1 gauge-corrected generation, {r['dataset']} variant {r['variant']} (afg {afg:.4f} of {tot:.4f} km3); non-AFG split by raw ERA5-Land country ratios (assumption)", tot)
    return out

def main():
    X, _ = F.inputs()
    R = rem8_variants()
    for k, (v, d, s, tot) in R.items():
        X[k] = (v, d, s)
    shares = {k: 100 * v[0]['Afghanistan'] / sum(v[0].values()) for k, v in R.items()}
    lo = min(shares, key=shares.get); hi = max(shares, key=shares.get)
    # contributions file
    crow = []
    for k, (v, d, s, tot) in R.items():
        for c in C:
            crow.append(dict(variant=k, country=c, km3=round(v[c], 4), share_pct=round(100 * v[c] / tot, 2), kerki_total_km3=round(tot, 4), source=s))
    with open(os.path.join(OUT, 'fairshare_t33_contributions.csv'), 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(crow[0].keys())); wr.writeheader(); wr.writerows(crow)
    eq7 = {k: 1 for k in CRIT7}
    W = [
     ('S0 pure contribution', {'contribution': 1}, False),
     ('S1 equal weights, 7 factors', eq7, False),
     ('S2 physical-geography emphasis (contribution 0.4, area 0.2, population 0.2, use 0.2)', {'contribution': 0.4, 'basin_area': 0.2, 'basin_population': 0.2, 'existing_use': 0.2}, False),
     ('S3 existing-use emphasis (use 0.5, others 0.5/6)', {**{k: 0.5 / 6 for k in CRIT7}, 'existing_use': 0.5}, False),
     ('S4 needs emphasis (pop 0.25, need 0.2, alternatives 0.2, dependence 0.1, contribution 0.15, use 0.1)', {'basin_population': 0.25, 'need': 0.2, 'alternatives': 0.2, 'pop_dependence': 0.1, 'contribution': 0.15, 'existing_use': 0.1}, True),
     ('S5 contribution-anchored (contribution 0.5, others 0.5/6)', {**{k: 0.5 / 6 for k in CRIT7}, 'contribution': 0.5}, False),
     ('Ref status quo (Protocol 566 limits incl. assumed AFG 2.1)', {'existing_use': 1}, False),
    ]
    srcs = [('FAO 2012 (comparison)', 'contribution_FAO2012'), ('REM-8 low (' + lo + ')', lo), ('REM-8 high (' + hi + ')', hi)]
    srows = []
    for name, w, need in W:
        for slabel, cs in srcs:
            if name.startswith('Ref') and cs != 'contribution_FAO2012':
                continue
            for use, irr, popv in (('existing_use_Protocol566', 'irrigated_area_FAO', 'topo'), ('existing_use_alt', 'irrigated_area_alt', 'topo'),
                                   ('existing_use_Protocol566', 'irrigated_area_FAO', 'prov')):
                if (name.startswith('S0') or name.startswith('Ref')) and (use != 'existing_use_Protocol566' or popv != 'topo'):
                    continue
                M = F.matrix(X, cs, use, irr, need, popv)
                s = F.alloc(M, w)
                tot = R[cs][3] if cs in R else None
                for c, v in zip(C, s):
                    srows.append(dict(scenario=name, contribution_source=slabel,
                                      population_basis='topographic domain A' if popv == 'topo' else 'Amu-served provinces (assumed list)',
                                      use_and_irrigated_variant='Protocol566 + FAO irrigated' if use == 'existing_use_Protocol566' else 'alt (AFG use 5.0, ICWC 2022 limits; AFG irrigated 0.385 Mha)',
                                      weights=json.dumps({k: round(x, 4) for k, x in w.items()}), country=c, share_pct=round(100 * v, 2),
                                      km3_of_78_46=round(POOL * v, 2), km3_of_variant_kerki_total=(round(tot * v, 2) if tot else '')))
    with open(os.path.join(OUT, 'fairshare_t33_scenarios.csv'), 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(srows[0].keys())); wr.writeheader(); wr.writerows(srows)
    # Monte Carlo: Dirichlet(1) over 7 factors; REM-8 set = 6 S1 estimates x 2 use variants x 2 population bases; FAO set for comparison
    rng = np.random.default_rng(SEED)
    N = 20000
    mrows = []
    for label, cset in (('REM-8 corrected (6 S1 estimates)', list(R.keys())), ('FAO 2012 (comparison)', ['contribution_FAO2012'])):
        variants = [(cs, u, pv) for cs in cset for u in (0, 1) for pv in ('topo', 'prov')]
        mats = {v: F.matrix(X, v[0], ['existing_use_Protocol566', 'existing_use_alt'][v[1]], ['irrigated_area_FAO', 'irrigated_area_alt'][v[1]], False, v[2]) for v in variants}
        res = {c: [] for c in C}
        for i in range(N):
            w = dict(zip(CRIT7, rng.dirichlet(np.ones(7))))
            v = variants[rng.integers(len(variants))]
            for c, x in zip(C, F.alloc(mats[v], w)):
                res[c].append(x)
        for c in C:
            a = np.array(res[c]) * 100
            mrows.append(dict(subset=label, country=c, n=N, p05=round(np.percentile(a, 5), 2), p25=round(np.percentile(a, 25), 2), median=round(np.median(a), 2),
                              p75=round(np.percentile(a, 75), 2), p95=round(np.percentile(a, 95), 2), median_km3_of_78_46=round(POOL * np.median(a) / 100, 2)))
    with open(os.path.join(OUT, 'fairshare_t33_montecarlo_summary.csv'), 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(mrows[0].keys())); wr.writeheader(); wr.writerows(mrows)
    orows = []
    for slabel, cs in srcs:
        M = F.matrix(X, cs)
        for k in CRIT7:
            for wk in np.round(np.linspace(0, 1, 11), 2):
                w = {j: (1 - wk) / 6 for j in CRIT7}; w[k] = wk
                s = F.alloc(M, w)
                orows.append(dict(contribution_source=slabel, factor=k, weight=wk, **{f'{c}_pct': round(100 * x, 2) for c, x in zip(C, s)}))
    with open(os.path.join(OUT, 'fairshare_t33_oat_sensitivity.csv'), 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(orows[0].keys())); wr.writeheader(); wr.writerows(orows)
    print('REM-8 S1 Afghan contribution shares:', {k: round(v, 2) for k, v in shares.items()})
    import collections
    agg = collections.OrderedDict()
    for r in srows:
        if r['country'] == 'Afghanistan':
            agg.setdefault((r['scenario'], r['contribution_source']), []).append((r['share_pct'], r['km3_of_78_46']))
    for (sc, src), v in agg.items():
        p = [x[0] for x in v]; k = [x[1] for x in v]
        print(f'{sc[:40]:40s} | {src[:40]:40s} | {min(p)}-{max(p)} % | {min(k)}-{max(k)} km3')
    for r in mrows:
        if r['country'] == 'Afghanistan':
            print('MC', r)
    for r in orows:
        if r['weight'] in (0.0, 1.0):
            print('OAT', r['contribution_source'][:12], r['factor'], r['weight'], r['Afghanistan_pct'])

if __name__ == '__main__':
    main()
