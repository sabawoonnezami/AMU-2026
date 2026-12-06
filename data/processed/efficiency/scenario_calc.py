#!/usr/bin/env python3
"""Screening scenarios: downstream Amu Darya irrigation efficiency gains vs Qosh Tepa diversion estimates.
All inputs are cited in efficiency_figures.csv (ids in comments). Assumptions are labelled A1..A4 in
reports/efficiency_downstream_review.md. This is a screening arithmetic, not a hydrological model.
Run: python3 scenario_calc.py  -> writes efficiency_scenarios.csv (same folder)
"""
import csv, os
here = os.path.dirname(os.path.abspath(__file__))

# PEER report Table 1.1 (2010-11..2014-15), Mm3/yr, annual intake  (figures ids F01,F20-F27)
peer = {
 "Garagumdarya (Karakum) intake": [8964,10533,10502,10308,11143],
 "Lebap PZ intake (TKM)":         [3552,3613,3763,3899,3998],
 "Dashoguz intake (TKM)":         [4208,6639,5783,5615,5902],
 "Karshi Main Canal intake (UZB)":[3715,4063,3803,3700,3648],
 "Amu-Bukhara Main Canal intake (UZB)":[4760,4898,4808,4884,5294],
 "Khorezm PZ intake (UZB)":       [2836,4520,3979,4173,4850],
 "Karakalpakstan intake (UZB)":   [5058,8208,6858,6954,8063],
}
mean = {k: sum(v)/len(v)/1000 for k,v in peer.items()}  # km3
tkm = sum(mean[k] for k in mean if "TKM" in k or "Karakum" in k)
uzb = sum(mean[k] for k in mean if "UZB" in k)
W = {"TKM_amu_intake": tkm, "UZB_amu_intake_excl_Surkhandarya": uzb, "UZB+TKM": tkm+uzb}

# Qosh Tepa diversion estimates (km3/yr) - ids Q01..Q06
qt = {"QT_low_6.37 (CFTNI 2024 from AACS 2019, 49% arable area)":6.37,
      "QT_Faizee_2026_7.1 (net on-farm demand, 550k ha, excl. canal losses)":7.1,
      "QT_press_range_high_10":10.0,
      "QT_AACS_2019_full_development_13.02":13.02}

# Efficiency-gain scenarios
e0_list = [0.35,0.40,0.50]   # A1: baseline overall (source-to-crop) efficiency, bracketing F-rows (29-36% Khorezm; 40% UZB WB; ~50% regional/TKM)
deltas  = [0.05,0.10,0.15]   # +5/+10/+15 percentage points
recov   = [0.2,0.4,0.6]      # A3: fraction of gross withdrawal reduction that is real basin-scale saving (0.4 central from Tornqvist&Jarsjo 2012: basin saving ~60% lower than on-farm)

rows=[]
for e0 in e0_list:
    for d in deltas:
        frac = d/(e0+d)              # share of gross withdrawal avoided at constant crop consumption
        for scope,w in W.items():
            gross = w*frac
            rows.append(dict(lens="A_gross_withdrawal_reduction", scope=scope, baseline_withdrawal_km3=round(w,2),
                             e0=e0, delta_pp=int(d*100), recoverable_fraction=1.0,
                             saving_km3=round(gross,2)))
            for r in recov:
                rows.append(dict(lens="B_basin_scale_after_reuse", scope=scope, baseline_withdrawal_km3=round(w,2),
                                 e0=e0, delta_pp=int(d*100), recoverable_fraction=r, saving_km3=round(gross*r,2)))

# Lens C: conveyance-only on named main canals (PEER 2010-15 intake and conveyance baselines)
canals = {"Karakum (implied eff 0.66 from Table 1.10)":(10.29,0.66),
          "Karakum (World Bank 'delivers half')":(10.29,0.50),
          "Karshi MC (Table 1.8: 0.72)":(4.40,0.72),
          "Amu-Bukhara MC (Table 1.9: 0.91)":(5.15,0.91)}
for name,(intake,ec) in canals.items():
    for d in deltas:
        new = min(ec+d,1.0)
        rows.append(dict(lens="C_main_canal_conveyance_only", scope=name, baseline_withdrawal_km3=intake,
                         e0=ec, delta_pp=int(d*100), recoverable_fraction=1.0,
                         saving_km3=round(intake*(1-ec/new),2)))

with open(os.path.join(here,"efficiency_scenarios.csv"),"w",newline="") as f:
    w_=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w_.writeheader(); w_.writerows(rows)

# Comparison table vs Qosh Tepa: central row (UZB+TKM, e0=0.40) for lens A and B(0.4)
comp=[]
for d in deltas:
    for e0 in e0_list:
        frac=d/(e0+d); a=W["UZB+TKM"]*frac; b=a*0.4
        for qn,qv in qt.items():
            comp.append(dict(delta_pp=int(d*100), e0=e0, lensA_km3=round(a,2), lensB_0p4_km3=round(b,2),
                             qt_case=qn, qt_km3=qv, A_over_QT=round(a/qv,2), B_over_QT=round(b/qv,2)))
with open(os.path.join(here,"efficiency_scenarios_vs_qosh_tepa.csv"),"w",newline="") as f:
    w_=csv.DictWriter(f,fieldnames=list(comp[0].keys())); w_.writeheader(); w_.writerows(comp)
print({k:round(v,2) for k,v in mean.items()}); print({k:round(v,2) for k,v in W.items()})

# Lens D: Qosh Tepa own-efficiency sensitivity. Net crop irrigation requirement for 550,000 ha = 4.2 km3/yr
# (Faizee et al. 2026 Table 7, rounded). Gross diversion = net / (on-farm eff x conveyance eff).
net = 4.2
rowsD=[]
for onfarm in [0.5,0.6,0.7,0.8]:
    for conv in [0.7,0.8,0.9,1.0]:
        rowsD.append(dict(onfarm_eff=onfarm, conveyance_eff=conv, net_requirement_km3=net,
                          gross_diversion_km3=round(net/(onfarm*conv),2)))
with open(os.path.join(here,"qosh_tepa_efficiency_sensitivity.csv"),"w",newline="") as f:
    w_=csv.DictWriter(f,fieldnames=list(rowsD[0].keys())); w_.writeheader(); w_.writerows(rowsD)
for r in rowsD: print(r)
