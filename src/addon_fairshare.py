"""REM-9 analysis 2: transparent multi-criteria 'equitable and reasonable' allocation scenarios (SCREENING).

Shares are normalised criterion scores: share_i = sum_k w_k * x_ik / sum_j x_jk  (for 'inverse' criteria x -> 1/x).
This is an illustrative accounting device, NOT a legal method: neither the 1997 UN Watercourses Convention (Art. 6)
nor the Helsinki Rules assign weights; Art. 6(3) says weight is determined by comparison with other factors and
the result is reached on the basis of all factors together. Every input is listed in fairshare_inputs.csv with its source.
Outputs: data/processed/addon/fairshare_inputs.csv, fairshare_scenarios.csv, fairshare_montecarlo_summary.csv,
fairshare_oat_sensitivity.csv
"""
import csv, glob, json, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'data', 'processed', 'addon')
CK = os.path.join(OUT, 'checkpoints')
C = ['Afghanistan', 'Kyrgyzstan', 'Tajikistan', 'Turkmenistan', 'Uzbekistan']
POOL = {'FAO_78.46': 78.46}
SEED = 20261206

def ghsl(epoch=2020):
    reg = [r for p in glob.glob(os.path.join(CK, f'pop_region_{epoch}_*.json')) for r in json.load(open(p))['rows']]
    basin = {r['region'].split('_', 1)[1]: r['sum'] for r in reg if r['region'].startswith('domainA_')}
    kerki = {r['region'].split('_', 1)[1]: r['sum'] for r in reg if r['region'].startswith('kerki_')}
    nat = {}
    for c in C:
        rows = json.load(open(os.path.join(CK, f'pop_gaul1_{epoch}_{c}.json')))['rows']
        nat[c] = sum(r.get('sum') or 0 for r in rows)
    prov = {}
    for c in C:
        rows = json.load(open(os.path.join(CK, f'pop_gaul1_{epoch}_{c}.json')))['rows']
        prov[c] = sum((r.get('sum') or 0) for r in rows if r.get('ADM1_NAME') in AMU_PROVINCES[c])
    return basin, kerki, nat, prov

# Province-based 'Amu-served' sets (ASSUMPTION, GAUL 2015 level-1 names): provinces whose irrigation/water supply is mainly
# from the Amu Darya system incl. Zarafshan/Kashkadarya and the Karakum canal (Ahal, Mary). Kyrgyzstan: only the Alai valley
# drains to the Amu, so the topographic value is used instead.
AMU_PROVINCES = {
    'Afghanistan': {'Badakhshan', 'Takhar', 'Kunduz', 'Baghlan', 'Balkh', 'Samangan', 'Jawzjan', 'Faryab', 'Sar-e-Pul'},
    'Tajikistan': {'Badakhshoni Kuni', 'Khatlon', 'Tadzhikistan Territories'},
    'Turkmenistan': {'Chardzhou', 'Mary', 'Tashauz', 'Ahal'},
    'Uzbekistan': {'Karakalpakstan', 'Khorezm', 'Bukhara', 'Navoiy', 'Kashkadarya', 'Samarkand', 'Surkhandarya'},
    'Kyrgyzstan': set(),
}

def inputs():
    basin, kerki, nat, prov = ghsl(2020)
    prov['Kyrgyzstan'] = basin['Kyrgyzstan']
    wdi_pop = {'Afghanistan': 43844111, 'Kyrgyzstan': 7343064, 'Tajikistan': 10786734, 'Turkmenistan': 7618847, 'Uzbekistan': 37053428}
    irwr = {'Afghanistan': 47.15, 'Kyrgyzstan': 48.93, 'Tajikistan': 63.46, 'Turkmenistan': 1.405, 'Uzbekistan': 16.34}
    fao_contrib = {'Afghanistan': 11.70, 'Kyrgyzstan': 1.93, 'Tajikistan': 59.45, 'Turkmenistan': 0.68, 'Uzbekistan': 4.70}
    undern = {'Afghanistan': 27.8, 'Kyrgyzstan': 4.8, 'Tajikistan': 8.0, 'Turkmenistan': 4.1, 'Uzbekistan': 2.5}
    X = {
     'contribution_FAO2012': (fao_contrib, 'direct', 'FAO (2012) AQUASTAT Aral Sea basin overview, Table 3 (IRSWR, km3/yr; TJK includes 3.09 Zeravshan)'),
     'contribution_ERA5L_kerki': ({'Afghanistan': 26.4992, 'Kyrgyzstan': 2.3702, 'Tajikistan': 46.0242, 'Turkmenistan': 0.0462, 'Uzbekistan': 4.3291}, 'direct',
                                  'This project, data/processed/national_runoff_summary_screening.csv (ERA5-Land, Kerki, 1991-2020; SCREENING, uncalibrated)'),
     'contribution_TC_kerki': ({'Afghanistan': 30.2445, 'Kyrgyzstan': 1.5417, 'Tajikistan': 24.3497, 'Turkmenistan': 0.2645, 'Uzbekistan': 2.1157}, 'direct',
                               'This project, same file (TerraClimate, Kerki, 1991-2020; SCREENING; known Pamir low bias and Hindu Kush high bias, U-20)'),
     'basin_area_FAO': ({'Afghanistan': 166000, 'Kyrgyzstan': 7800, 'Tajikistan': 125450, 'Turkmenistan': 359730, 'Uzbekistan': 364630}, 'direct',
                        'FAO (2012) Table 1, Amu Darya area by country (km2)'),
     'basin_population_GHSL2020': (basin, 'direct', 'This project: GHSL GHS_POP P2023A epoch 2020 summed over topographic domain A country parts (src/addon_gee.py)'),
     'basin_population_provinces2020': (prov, 'direct', 'This project: GHSL 2020 summed over Amu-served GAUL level-1 provinces (ASSUMED list in src/addon_fairshare.py; KGZ = topographic)'),
     'pop_dependence_share_provinces': ({c: prov[c] / nat[c] for c in C}, 'direct', 'Derived: province-based Amu population / GHSL national'),
     'pop_dependence_share': ({c: basin[c] / nat[c] for c in C}, 'direct', 'Derived: GHSL 2020 basin population / GHSL 2020 national population (GAUL level-1 sum)'),
     'existing_use_Protocol566': ({'Afghanistan': 2.1, 'Kyrgyzstan': 0.4, 'Tajikistan': 9.5, 'Turkmenistan': 22.0, 'Uzbekistan': 29.6}, 'direct',
                                  'Protocol 566 (1987) limits as tabulated by Kuchins et al. (2024) Table 3 from Ahmad & Wasiq (2004); AFG 2.1 = assumed Afghan withdrawal'),
     'existing_use_alt': ({'Afghanistan': 5.0, 'Kyrgyzstan': 0.4, 'Tajikistan': 9.8, 'Turkmenistan': 22.0, 'Uzbekistan': 23.6}, 'direct',
                          'ICWC temporary limits Oct 2022-Oct 2023 (UZB 23.6, TKM 22, TJK 9.8) as reported by Ilkhamov (2023); KGZ 0.4 from Protocol 566; AFG 5.0 = Ahmad & Wasiq (2004) 1980s diversion from Amu-feeding tributaries'),
     'alternatives_IRWR_outside_Amu_per_capita': ({c: max(irwr[c] - fao_contrib[c], 0.05) * 1e9 / wdi_pop[c] for c in C}, 'inverse',
                          'Derived: (WDI ER.H2O.INTR.K3 2022 - FAO Amu IRSWR) / WDI SP.POP.TOTL 2025, m3/person; lower = fewer alternatives = higher score. Floors at 0.05 km3'),
     'irrigated_area_FAO': ({'Afghanistan': 1.3, 'Kyrgyzstan': 0.1, 'Tajikistan': 0.5, 'Turkmenistan': 1.8, 'Uzbekistan': 2.3}, 'direct',
                            'FAO (2012) text: area equipped for irrigation in the Amu Darya basin (Mha), citing Sokolov 2009, Horsman 2008, Rout 2008'),
     'irrigated_area_alt': ({'Afghanistan': 0.385, 'Kyrgyzstan': 0.1, 'Tajikistan': 0.5, 'Turkmenistan': 1.8, 'Uzbekistan': 2.3}, 'direct',
                            'As above but AFG = 0.385 Mha on rivers with permanent flow to the Amu (Ahmad & Wasiq 2004)'),
     'need_undernourished_in_basin': ({c: undern[c] / 100 * basin[c] for c in C}, 'direct',
                            'Derived: WDI SN.ITK.DEFC.ZS (2024; UZB value 2.5 is the reporting floor) x GHSL 2020 basin population'),
    }
    rows = []
    for k, (v, d, s) in X.items():
        for c in C:
            rows.append(dict(criterion=k, country=c, value=round(v[c], 4), direction=d, source=s))
    rows += [dict(criterion='ghsl_national_population_2020', country=c, value=round(nat[c]), direction='info', source='GHSL 2020 sum of GAUL level-1 provinces') for c in C]
    rows += [dict(criterion='ghsl_kerki_population_2020', country=c, value=round(kerki[c]), direction='info', source='GHSL 2020 Kerki catchment country part') for c in C]
    return X, rows

def norm(vals, direction):
    v = np.array([vals[c] for c in C], float)
    if direction == 'inverse':
        v = 1.0 / v
    return v / v.sum()

CRIT7 = ['contribution', 'basin_area', 'basin_population', 'pop_dependence', 'existing_use', 'alternatives', 'irrigated_area']

def matrix(X, contrib='contribution_FAO2012', use='existing_use_Protocol566', irr='irrigated_area_FAO', need=False, popv='topo'):
    pk = 'basin_population_GHSL2020' if popv == 'topo' else 'basin_population_provinces2020'
    dk = 'pop_dependence_share' if popv == 'topo' else 'pop_dependence_share_provinces'
    cols = {'contribution': X[contrib], 'basin_area': X['basin_area_FAO'], 'basin_population': X[pk],
            'pop_dependence': X[dk], 'existing_use': X[use], 'alternatives': X['alternatives_IRWR_outside_Amu_per_capita'],
            'irrigated_area': X[irr]}
    if need:
        cols['need'] = ({c: X['need_undernourished_in_basin'][0][c] / X['basin_population_GHSL2020'][0][c] * X[pk][0][c] for c in C}, 'direct')
    return {k: norm(v[0], v[1]) for k, v in cols.items()}

def alloc(M, w):
    tot = sum(w.values())
    return sum(M[k] * (w[k] / tot) for k in w)

def main():
    X, rows = inputs()
    with open(os.path.join(OUT, 'fairshare_inputs.csv'), 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)
    eq7 = {k: 1 for k in CRIT7}
    scen = [
     ('S0a pure contribution (FAO 2012)', 'contribution_FAO2012', {'contribution': 1}, False),
     ('S0b pure contribution (project ERA5-Land, screening)', 'contribution_ERA5L_kerki', {'contribution': 1}, False),
     ('S0c pure contribution (project TerraClimate, screening)', 'contribution_TC_kerki', {'contribution': 1}, False),
     ('S1a equal weights, 7 factors (FAO contribution)', 'contribution_FAO2012', eq7, False),
     ('S1b equal weights, 7 factors (ERA5-Land contribution)', 'contribution_ERA5L_kerki', eq7, False),
     ('S2 physical-geography emphasis (contribution 0.4, area 0.2, population 0.2, use 0.2) FAO', 'contribution_FAO2012',
      {'contribution': 0.4, 'basin_area': 0.2, 'basin_population': 0.2, 'existing_use': 0.2}, False),
     ('S3 existing-use emphasis (use 0.5, others 0.5/6) FAO', 'contribution_FAO2012', {**{k: 0.5 / 6 for k in CRIT7}, 'existing_use': 0.5}, False),
     ('S4 needs emphasis (pop 0.25, need 0.2, alternatives 0.2, dependence 0.1, contribution 0.15, use 0.1) FAO', 'contribution_FAO2012',
      {'basin_population': 0.25, 'need': 0.2, 'alternatives': 0.2, 'pop_dependence': 0.1, 'contribution': 0.15, 'existing_use': 0.1}, True),
     ('S5a contribution-anchored (contribution 0.5, others 0.5/6) FAO', 'contribution_FAO2012', {**{k: 0.5 / 6 for k in CRIT7}, 'contribution': 0.5}, False),
     ('S5b contribution-anchored (contribution 0.5, others 0.5/6) ERA5-Land', 'contribution_ERA5L_kerki', {**{k: 0.5 / 6 for k in CRIT7}, 'contribution': 0.5}, False),
     ('Ref status quo: Protocol 566 limits incl. assumed AFG 2.1', 'contribution_FAO2012', {'existing_use': 1}, False),
    ]
    srows = []
    for name, contrib, w, need in scen:
        for use, irr, popv in (('existing_use_Protocol566', 'irrigated_area_FAO', 'topo'), ('existing_use_alt', 'irrigated_area_alt', 'topo'),
                               ('existing_use_Protocol566', 'irrigated_area_FAO', 'prov')):
            if ('pure contribution' in name or name.startswith('Ref')) and (use != 'existing_use_Protocol566' or popv != 'topo'):
                continue
            M = matrix(X, contrib, use, irr, need, popv)
            s = alloc(M, w)
            for c, v in zip(C, s):
                srows.append(dict(scenario=name, population_basis='topographic domain A' if popv == 'topo' else 'Amu-served provinces (assumed list)', use_and_irrigated_variant='Protocol566 + FAO irrigated' if use == 'existing_use_Protocol566' else 'alt (AFG use 5.0, ICWC 2022 limits; AFG irrigated 0.385 Mha)',
                                  weights=json.dumps({k: round(x, 4) for k, x in w.items()}), country=c, share_pct=round(100 * v, 2), km3_of_78_46=round(78.46 * v, 2)))
    with open(os.path.join(OUT, 'fairshare_scenarios.csv'), 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(srows[0].keys())); wr.writeheader(); wr.writerows(srows)
    # Monte Carlo: Dirichlet(1) weights over 7 factors; contribution source and use/irrigated variant drawn at random
    rng = np.random.default_rng(SEED)
    N = 20000
    res = {c: [] for c in C}; resd = {}
    variants = [(cs, u, pv) for cs in ('contribution_FAO2012', 'contribution_ERA5L_kerki', 'contribution_TC_kerki') for u in (0, 1) for pv in ('topo', 'prov')]
    mats = {v: matrix(X, v[0], ['existing_use_Protocol566', 'existing_use_alt'][v[1]], ['irrigated_area_FAO', 'irrigated_area_alt'][v[1]], False, v[2]) for v in variants}
    by_src = {v[0]: {c: [] for c in C} for v in variants}
    for i in range(N):
        w = dict(zip(CRIT7, rng.dirichlet(np.ones(7))))
        v = variants[rng.integers(len(variants))]
        s = alloc(mats[v], w)
        for c, x in zip(C, s):
            res[c].append(x); by_src[v[0]][c].append(x)
    mrows = []
    for label, dd in [('all contribution sources', res)] + [(k, v) for k, v in by_src.items()]:
        for c in C:
            a = np.array(dd[c]) * 100
            mrows.append(dict(subset=label, country=c, n=len(a), p05=round(np.percentile(a, 5), 2), p25=round(np.percentile(a, 25), 2), median=round(np.median(a), 2),
                              p75=round(np.percentile(a, 75), 2), p95=round(np.percentile(a, 95), 2), median_km3_of_78_46=round(78.46 * np.median(a) / 100, 2)))
    with open(os.path.join(OUT, 'fairshare_montecarlo_summary.csv'), 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(mrows[0].keys())); wr.writeheader(); wr.writerows(mrows)
    # One-at-a-time: weight of factor k from 0 to 1 (others equal share of the remainder), FAO and ERA5L contribution
    orows = []
    for cs in ('contribution_FAO2012', 'contribution_ERA5L_kerki'):
        M = matrix(X, cs)
        for k in CRIT7:
            for wk in np.round(np.linspace(0, 1, 11), 2):
                w = {j: (1 - wk) / 6 for j in CRIT7}; w[k] = wk
                s = alloc(M, w)
                orows.append(dict(contribution_source=cs, factor=k, weight=wk, **{f'{c}_pct': round(100 * x, 2) for c, x in zip(C, s)}))
    with open(os.path.join(OUT, 'fairshare_oat_sensitivity.csv'), 'w', newline='') as f:
        wr = csv.DictWriter(f, fieldnames=list(orows[0].keys())); wr.writeheader(); wr.writerows(orows)
    for r in srows:
        if r['country'] == 'Afghanistan':
            print(r['scenario'][:70], '|', r['population_basis'][:10], '|', r['use_and_irrigated_variant'][:12], '|', r['share_pct'], '%', r['km3_of_78_46'], 'km3')
    for r in mrows:
        if r['country'] == 'Afghanistan':
            print('MC', r)
    for k, (v, d, s) in X.items():
        print(k, {c: round(v[c], 3) for c in C})

if __name__ == '__main__':
    main()
