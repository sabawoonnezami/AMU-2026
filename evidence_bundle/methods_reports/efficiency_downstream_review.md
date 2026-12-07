# Downstream irrigation and conveyance efficiency on the Amu Darya: desk review and screening comparison with Qosh Tepa

Status: **desk review, screening level, not a hydrological model.** Prepared 2026-12-06 (Europe/London). Part of the AMU-2026 project.
Companion files (same commit): `data/processed/efficiency/efficiency_figures.csv` (every figure below, with source URL and access date; ids F01-F49, Q01-Q06), `efficiency_scenarios.csv`, `efficiency_scenarios_vs_qosh_tepa.csv`, `qosh_tepa_efficiency_sensitivity.csv`, and `scenario_calc.py` (reproduces all scenario numbers).
All sources were accessed on **2026-12-06**. "Opened" means the document text was read; "excerpt" means only a search-result excerpt was seen (flagged in the CSV). Figures are quoted as published; where sources disagree, a range is shown and the disagreement is stated. The purpose is neutral: to describe how much water downstream systems divert and lose, how large published efficiency gains are, and how those compare in order of magnitude with published Qosh Tepa diversion estimates. It does not assess intent, legality or fairness.

## 1. Key findings (read this first)

1. **Downstream systems divert a lot, and most of it is lost somewhere between intake and crop.** For 2010-15, direct Amu Darya intake of the downstream systems was about **19.7 km³/yr in Turkmenistan** and **19.8 km³/yr in Uzbekistan** (excluding Surkhandarya), about **39.5 km³/yr** together (derived from PEER Table 1.1; F23, F24). Tajikistan's intake in the upper reaches was about 7.8 km³/yr (F25).
2. **Main-canal conveyance efficiency differs sharply between canals.** Published 2010-15 balances give about **0.91 for Amu-Bukhara**, **0.72 for Karshi**, and about **0.66 for Karakum** (derived), while other sources say Karakum delivers only about half (F02, F04, F08, F10). Karakum canal losses were 3.5 km³/yr in the PEER balance (F02), plus about 0.6 km³/yr in associated reservoirs (F03).
3. **Overall (source-to-crop) efficiency is low: roughly 0.3-0.5.** Uzbekistan 0.40 by remote sensing (F36); Khorezm field studies 0.29-0.51 depending on definition (F17); Turkmenistan 0.59 in 1994 (F38); regional mean conveyance about 0.60 with on-farm efficiency below 0.60 (F40). Field application, not only canal seepage, is a large share of the loss (Khorezm field losses 57%; F16).
4. **Published savings from lining and modernisation are real but small relative to the gap.** The two best-documented Amu-basin projects target **0.3 km³/yr (ADB Amu-Bukhara, F14, outcome claim)** and **0.54 km³/yr (World Bank, 8 canals, 259 km, USD 240.5m; F43-F45)**, of which about 0.47 km³/yr falls in Amu-basin regions.
5. **Gross savings are not the same as basin-scale savings.** One basin-scale study finds that basin savings are about **60% lower** than farm-level reductions because drainage and return flows fall when less water is applied (Törnqvist & Jarsjö 2012; F48). The World Bank makes the same point (WB 2023 para 34). A 2026 SIC ICWC policy brief says Uzbekistan's saved water was primarily reallocated to double cropping (F49).
6. **Qosh Tepa estimates span about 6 to 13 km³/yr** (Q01-Q04). The "6-13" range is verified to its sources, but each end rests on different assumptions, and the 6-10 range in news and policy pieces has no identified primary source (Q03).
7. **Screening result.** A +10 to +15 percentage-point gain in overall efficiency across all downstream Amu Darya diversions would, *as a reduction in gross diversions*, be the same order as the Qosh Tepa estimates (about 6.6-11.9 km³/yr vs 6.4-13.0). After allowing for reuse and return flows, the real basin-scale equivalent is roughly **a third to a half of that** (about 2.6-4.7 km³/yr at the central 0.4 factor). Efficiency gains can therefore reduce the pressure but do not by themselves offset a full-development Qosh Tepa. Qosh Tepa's own efficiency matters about as much: its diversion for the same area ranges from about 5 to 12 km³/yr depending on on-farm and canal efficiency (section 6).

## 2. Efficiency terms used

* **Conveyance efficiency** = water delivered at the end of a canal / water entering it. Main canal = intake to the first off-takes; network = to the field gate.
* **Field application efficiency** = water retained in the root zone / water delivered to the field.
* **Overall (system) efficiency** ≈ conveyance × application.
* Sources use different definitions (some "efficiency coefficient", some water-balance discrepancy). Where a value was derived by us it is marked *derived* in the CSV.

## 3. Withdrawals by country

| Country | Quantity | Value | Period | Source (CSV id) |
|---|---|---|---|---|
| Uzbekistan | Total freshwater withdrawal, national, all basins | **42.9 km³/yr** (92.1% agriculture); 49.9 in 2010; peak 58.9 in 2017 | 2022 | FAO AQUASTAT via World Bank WDI (F29) |
| Uzbekistan | "Average annual withdrawals" | 51-53 km³/yr, "about 20% below the limit" | c.2020-24 | SIC ICWC Policy Brief 14, 2026 (F30). **Conflicts** with 42.9 (the WDI series falls from 50.0 in 2020 to 42.5 in 2021; the reason was not checked) |
| Uzbekistan | Direct Amu Darya intake, downstream systems | **19.8 km³/yr** (Karshi 3.8, Amu-Bukhara 4.9, Khorezm 4.1, Karakalpakstan 7.0) | mean 2010-15 | PEER Table 1.1, derived (F24) |
| Turkmenistan | Total freshwater withdrawal, national | **26.2-28.0 km³/yr** (2020-22 values identical, i.e. carried forward); 23.8 in 1994 | 2010-2022 | AQUASTAT via WDI; FAO profile (F31) |
| Turkmenistan | Direct Amu Darya intake | **19.7 km³/yr** (Karakum 10.3, Lebap 3.8, Dashoguz 5.6) | mean 2010-15 | PEER Table 1.1, derived (F23) |
| Turkmenistan | Allocation under Protocol 566 (1987) | 22.0 km³/yr | 1987 | CFTNI 2024 Table 3 (F32) |
| Tajikistan | Total freshwater withdrawal, national | **10.6 km³/yr** (74.5% agriculture); 10.85 in 2010 | 2020-22 | AQUASTAT via WDI (F33); SIC brief gives 11.5-12.8 for national water use |
| Tajikistan | Water intake in Amu basin planning zones | **7.8 km³/yr** (irrigation 6.6) | mean 2010-15 | PEER Table 7.3 (F25) |
| Afghanistan (context) | Amu Darya withdrawal | about 2.5 km³/yr (1987 protocol assumed 2.1) | recent | CFTNI 2024 (F32, F34) |

Notes: (a) the national figures include the Syr Darya basin for Uzbekistan and Tajikistan; (b) Afghanistan's WDI value (20.28 km³/yr) is a single constant for all years and covers all basins, so it was not used; (c) the PEER intake sums are *gross diversions*: they include water that is partly reused after drainage returns to the river (return flow 2.8-3.2 km³/yr in the middle reaches, F26), so they should not be read as net consumption.

## 4. Efficiency by system

| System | Conveyance / network efficiency | Other measures | Losses (km³/yr) | Sources |
|---|---|---|---|---|
| **Karakum (Garagumdarya)** | **about 0.66** (derived from balance); "delivers about half" (WB); losses 40-50% (policy brief); 18% (news-based, CFTNI) | Intake 10.3 km³/yr (2010-15) | Canal 3.47 (33.7% of intake); reservoirs 0.63; Mary/Akhal discrepancy 42-44% of withdrawals | F01-F06; PEER Table 1.10; WB PAD |
| **Amu-Bukhara** | **0.91** (PEER 2010-15); 0.85-0.90 (ADB 2013); target 0.90 by 2020 | Overall irrigation efficiency about 0.40; inter-/on-farm canals 0.80-0.85; intake 4.9-5.3 km³/yr | 0.46 (main network) | F09-F12; PEER Table 1.9; ADB TA 7917 |
| **Karshi** | **0.72** | Intake 3.8-4.4 km³/yr (two tables in one report differ) | 0.78 | F07, F08; PEER Tables 1.1, 1.8 |
| **Amu-Zang (Surkhandarya)** | Part of the WB project: primary-canal average 0.70 (WB) or 0.65 (Govt note) before works, 0.90 after | 72,500 ha; Zang canal 87.7 km | Project saving 0.152 km³/yr in the region | F43-F45; WB PAD; Govt note (both opened) |
| **Tuyamuyun / Khorezm / Karakalpakstan** | Khorezm WUA: **0.76** conveyance; regional inter-/in-farm channels about 0.50 | Field application losses 57% (application about 0.43); overall 0.29-0.51; overall <0.30-0.50 in older literature | Khorezm channel seepage 2.2 km³/yr (modelled); Tuyamuyun reservoir losses 0.3-0.8; river channel losses 2.0-8.5 per year in lower reaches (balance-derived, high uncertainty) | F15-F22, F27, F28; Awan 2011; Rudenko 2015; PEER Table 1.1 |
| **Uzbekistan (national)** | **0.63-0.68** network (0.63 in 1994 FAO; 0.66 WB/MoWR 2020; 0.68 recent policy brief; target 0.73) | System-level 0.40 (WB remote sensing 2016-20) | | F35, F36 |
| **Turkmenistan (national)** | losses 35-50% (policy brief) | Overall 0.59 (1994); 80-92% of canals unlined | | F38, F39 |
| **Tajikistan (national)** | canal efficiency coefficient 0.42 (policy brief) | Network 6,700 km (WB) vs 33,250 km (policy brief) | | F41 |

Conflicts worth knowing:
* **Karakum**: 0.50 (WB), 0.66 (PEER, derived), 0.82 (CFTNI via news). A 2016 balance and a 2025 World Bank statement refer to different periods and methods, and some of the PEER "losses" are balance discrepancies that include unrecorded use and measurement error (PEER describes a 2% positive discrepancy for the canal as a whole but 42-44% for the downstream planning zones).
* **Share of Uzbekistan's canals that are lined**: 19% (2008), 30% (WB 2025), 39% (policy brief 2026).
* **Karshi and Amu-Bukhara intakes**: the PEER report gives different annual values in Table 1.1 and in Tables 1.8-1.9.

## 5. Estimated losses (km³/yr), what can and cannot be said

* Canal-level losses reported for the three big Amu-Darya main canals sum to about **4.7 km³/yr** (Karakum 3.47 + Karshi 0.78 + Amu-Bukhara 0.46; PEER, 2010-15; derived sum). Adding reservoir losses (Karakum system about 0.63, Tuyamuyun 0.3-0.8) brings this to **roughly 5.6-6.1 km³/yr before river-channel losses**, which are several km³/yr more in the PEER balance (F28). This mixes engineering losses with balance discrepancies and should be treated as an order of magnitude only.
* The **overall** gap, derived from gross intake of 39.5 km³/yr and overall efficiency of 0.35-0.50, is **about 20-26 km³/yr of diverted water that does not reach a crop's root zone**. Much of that infiltrates, drains back to the river, recharges groundwater, or is reused downstream. Only the part that evaporates, or goes to saline sinks, is a net loss to the basin, and no source here quantifies that share for the Amu Darya.
* Khorezm alone: modelled channel seepage 2.2 km³/yr (F20).

## 6. Published savings from lining and modernisation, and costs

| Project / study | Scope | Reported saving | Cost | Notes (CSV id) |
|---|---|---|---|---|
| World Bank P504600 (Uzbekistan), 2025-30 | 8 primary canals, 259 km (geomembrane + 12 cm concrete) | 0.54 km³/yr abstraction cut (3,610 → 3,070 Mm³) plus 165.5 GWh/yr; about 0.47 km³/yr in Amu-basin regions | USD 240.5m total (Component 1: USD 206.8m) | F43-F46. Implied **USD 0.38-0.45 per m³/yr** of annual saving, including structures, SCADA, flow metres; EIRR 18.8%. Stated saving is smaller than implied by 0.70 → 0.90 (803 Mm³); the document does not reconcile this |
| ADB Amu-Bukhara (2013-25) | ABMK main-canal structures and pumping | 0.30 km³/yr (ADB outcome claim, method not given) | USD 380m total; only USD 8.7m for the canal-structures output | F13, F14. Cost per m³ cannot be separated because most funding is for pumps |
| Khorezm plastic-lining pilot | 2.6 km small channel | performance ratio 0.49 → 0.89 | USD 15.3k per km | F21. Not comparable with main canals; regional scenario was cost-negative without cotton-yield revenue (F22) |
| Törnqvist & Jarsjö 2012 | Model, Aral Sea basin | 1-6 km³/yr extra discharge to the Aral from improved irrigation; basin saving about 60% lower than on-farm | | F48 |
| Uzbekistan I&D modernisation need | Whole country | | USD 450m/yr (USD 1,400/ha) to 900m/yr (USD 2,500/ha) | F47, World Bank 2023 para 22 |
| Policy claims | Uzbekistan 2025 | "10 km³ saved in 2025", "14 km³ cumulative by 2028 (proposal)" | | F49. Secondary, gross, unverified; savings said to be reallocated to double cropping |

Turkmenistan: no public cost or savings figure for Karakum lining was found (see gaps).

## 7. Screening comparison: efficiency-gain scenarios vs Qosh Tepa diversion estimates

### 7.1 Qosh Tepa estimates (verified to source)

| Estimate | km³/yr | Basis | Source (id) |
|---|---|---|---|
| Low (49% arable area irrigated) | **6.37-6.5** | Derived from the 2019 USAID/AACS study by CFTNI; Faizee et al. give about 6.5 | CFTNI 2024; Faizee 2026 (Q01) |
| Faizee et al. 2026 | **7.1** (about 12% of 58.5 km³ mean Kerki flow, 2010-15) | Net irrigation demand of 550,000 ha at 60% on-farm efficiency, **excluding** canal seepage and evaporation | Faizee 2026 (Q02) |
| News/policy range | **6-10** (CPC: "12-18 percent of average flow") | Primary source not identified | Times of Central Asia 2025; Caspian Policy Center 2026 (Q03) |
| Full development | **13.02** (nearly 1/4 of average flow per Adroit/TCA) | USAID SWIM/AACS 2019 feasibility study (reported unpublished) | CFTNI 2024; Faizee 2026; Adroit 2025 (Q04) |

So "6-13 km³/yr" in the literature is supported, with the 7.1 estimate sitting near the low end and 13 the full-development maximum. Percentages of Kerki flow depend on the denominator: 6.4-13.0 is 11-22% of 58.5 km³ (2010-15 mean) or 8-17% of 78 km³ (long-term; Q06). Reported seepage assumptions are 22% in the first 40 km and 8% afterwards (Q05). Construction status and lining are reported differently by different sources, so the 13 km³ case should not be read as a forecast.

### 7.2 Efficiency-gain scenarios (method)

* **Reference diversion W** = 39.5 km³/yr (Uzbekistan and Turkmenistan direct Amu Darya intake, PEER 2010-15 mean).
* **Lens A (gross diversion reduction at constant crop use):** raising overall efficiency from e₀ to e₀+Δ cuts withdrawals by W × Δ/(e₀+Δ). Baselines e₀ = 0.35, 0.40, 0.50 (assumption A1, bracketing F15-F18, F36, F38, F40); Δ = +5, +10, +15 percentage points (assumption A2).
* **Lens B (basin-scale after reuse):** Lens A × a recoverable fraction. Central 0.4 from Törnqvist & Jarsjö (basin saving about 60% lower than on-farm); the 0.2-0.6 band is **our sensitivity assumption (A3), not a published range**.
* **Lens C:** conveyance-only gain on named main canals using each canal's own baseline.
* Limits: efficiency gains are assumed to apply uniformly; no differences between irrigation systems, no climate change, no change in irrigated area or cropping, no timing (seasonal) analysis, and no reallocation rules. Gross intake includes some water already reused (A4). It is an order-of-magnitude comparison.

### 7.3 Results, Lens A and B (Uzbekistan + Turkmenistan, W = 39.5 km³/yr)

| Δ (pp) | e₀ = 0.35 A / B(0.4) | e₀ = 0.40 A / B(0.4) | e₀ = 0.50 A / B(0.4) | B range at e₀ = 0.40 (factor 0.2-0.6) |
|---|---|---|---|---|
| **+5** | 4.9 / 2.0 | 4.4 / 1.8 | 3.6 / 1.4 | 0.9-2.6 |
| **+10** | 8.8 / 3.5 | 7.9 / 3.2 | 6.6 / 2.6 | 1.6-4.7 |
| **+15** | 11.9 / 4.7 | 10.8 / 4.3 | 9.1 / 3.6 | 2.2-6.5 |

(km³/yr. A = gross diversion reduction. B = basin-scale saving at the central 0.4 factor.) Per-country values and all other combinations are in `efficiency_scenarios.csv`.

### 7.4 Comparison with Qosh Tepa (central baseline e₀ = 0.40)

| Δ (pp) | Lens A as % of QT 6.4 / 7.1 / 10 / 13.0 | Lens B(0.4) as % of QT 6.4 / 7.1 / 10 / 13.0 |
|---|---|---|
| +5 | 69 / 62 / 44 / 34 | 28 / 25 / 18 / 14 |
| +10 | 124 / 111 / 79 / 61 | 50 / 45 / 32 / 24 |
| +15 | 169 / 152 / 108 / 83 | 68 / 61 / 43 / 33 |

How to read it: on a *gross diversion* basis, a +10 pp gain equals or exceeds the low Qosh Tepa estimates (6.4-7.1) but only 60-80% of the 10-13 cases; +15 pp from a low baseline (0.35) nearly equals the full-development 13 km³ (11.9). On a *basin-scale* basis (after reuse), +10 pp is 24-50% and +15 pp is 33-68% of the Qosh Tepa cases. Full-development Qosh Tepa is not offset by any of these scenarios on the basin-scale lens.

### 7.5 Lens C: conveyance only, main canals (km³/yr saved)

| Canal (baseline conveyance, intake) | +5 pp | +10 pp | +15 pp |
|---|---|---|---|
| Karakum (0.66, 10.29) | 0.72 | 1.35 | 1.91 |
| Karakum (0.50 per WB, 10.29) | 0.94 | 1.71 | 2.37 |
| Karshi (0.72, 4.40) | 0.29 | 0.54 | 0.76 |
| Amu-Bukhara (0.91, 5.15) | 0.27 | 0.46 (capped at 1.0) | 0.46 (capped) |

Raising conveyance on the three largest canals by 5-15 points saves roughly **1.3-3.6 km³/yr of gross intake** (sum of the rows above, Karakum at either baseline). That is several times the 0.3-0.54 km³/yr reported for individual projects in section 6, and below the Qosh Tepa estimates.

### 7.6 Cost order of magnitude (low confidence)

Applying the World Bank project ratio of USD 0.38-0.45 per m³/yr of saving to Lens A gives about **USD 1.7-2.0bn for 4.4 km³/yr, 3.0-3.6bn for 7.9, and 4.1-4.9bn for 10.8** (central e₀ = 0.40, +5/+10/+15 pp). This ignores diminishing returns, on-farm costs (USD 1,400-2,500/ha for modernisation per WB 2023), and the fact that the WB project's saving is a gross abstraction cut. It is an extrapolation for scale only.

### 7.7 Qosh Tepa's own efficiency matters equally

The same arithmetic applies to the canal. With Faizee et al.'s net crop requirement of 4.2 km³/yr for 550,000 ha, gross diversion = 4.2 ÷ (on-farm × conveyance efficiency) (`qosh_tepa_efficiency_sensitivity.csv`):

| On-farm eff. \ conveyance eff. | 0.7 | 0.8 | 0.9 | 1.0 |
|---|---|---|---|---|
| 0.5 | 12.0 | 10.5 | 9.3 | 8.4 |
| 0.6 | 10.0 | 8.8 | 7.8 | **7.0** (about Faizee's 7.1) |
| 0.7 | 8.6 | 7.5 | 6.7 | 6.0 |
| 0.8 | 7.5 | 6.6 | 5.8 | 5.3 |

(km³/yr.) The range 5.3-12.0 spans most published estimates. A lined, well-run Qosh Tepa serving the same area would divert noticeably less than an unlined one with flood irrigation, which is where a shared efficiency and monitoring framework could be relevant. This table assumes the full 550,000 ha is cropped with the feasibility crop mix; sources note only about 49% (about 275,000 ha) is currently considered arable (Q01).

## 8. Important caveats

1. **Paper savings vs real savings.** A reduction in gross diversion is not a river-flow gain unless the saved water is left in the river or the diversion cap is lowered (WB 2023 para 34; Törnqvist & Jarsjö 2012). The SIC policy brief describes Uzbek savings being used for double cropping (F49).
2. **Seepage is not always a loss to the basin.** Part returns as drainage (2.8-3.2 km³/yr in the middle reaches, F26), recharges groundwater, or feeds downstream users. Lining can also reduce shallow groundwater supply that farmers use and can change salinity patterns (Khorezm literature, F20-F22).
3. **Balance-derived "losses" include measurement error.** PEER's balance discrepancy of the Amu Darya was 5-15% of flow (F28); Karakum canal "losses" are partly discrepancies.
4. **Single-source figures.** Several values (Karakum 0.50/0.66/0.82, ADB 300 Mm³ saving, Uzbek 10 km³ saving, Tajik canal coefficient 0.42) rest on one policy or press source each and are flagged in the CSV.
5. **Dated figures.** FAO values for Turkmenistan (1994) and Uzbekistan (1994/2005) are old; WDI series for Turkmenistan/Tajikistan/Afghanistan include carried-forward values.
6. **Not a legal or allocation analysis.** Nothing here says what any country is entitled to.

## 9. Gaps and suggested next steps

* **Karakum**: no measured post-2016 conveyance efficiency, no public lining cost or saving; Turkmen sources are scarce. Next: SIC ICWC/BWO Amudarya annual data, Turkmen State Committee for Water Management reports (Russian/Turkmen), FAO Turkmenistan 2020+ materials.
* **Primary documents not opened**: AACS/Adroit 2019 Qosh Tepa feasibility study (unpublished; known via CFTNI and Faizee); Uzbek MoWR 2020 source of the 0.66 figure; ICWC/BWO verification acts; ADB 300 Mm³ saving methodology; Turkmen.news 2023 article (Russian) for 18%.
* **Per-canal data for Amu-Zang and Tuyamuyun systems**: only project-level (WB) and regional (PEER) numbers were found.
* **Net consumptive loss** of Amu Darya irrigation (evaporation + saline sinks) is not quantified in the sources; a remote-sensing ET budget (the project's gauge/satellite work) could provide it.
* **Tajikistan** efficiency is poorly documented (0.42 from a single policy brief; network length conflicts 6,700 vs 33,250 km).
* **Afghan side**: no efficiency data for existing Afghan irrigation in the Amu basin were gathered in this review.
* The recoverable-fraction factor (0.4) comes from one study (Aral basin cotton areas); it could be re-estimated with this project's own runoff results and the return-flow data.

## 10. Sources (accessed 2026-12-06)

Opened (text read):
* PEER project, Sorokin A.G. (2016), *Research report 2.1 ASBmm adjustment*, SIC ICWC: https://cawater-info.net/projects/peer-amudarya/pdf/report_2-1-1_en.pdf
* World Bank (2025), *National Irrigation and Energy Efficiency Improvement Project (P504600)* PAD: https://documents1.worldbank.org/curated/en/099042825213520583/pdf/BOSIB-8068c24d-2c9c-4d0d-9622-98d13b511cb2.pdf
* Government of Uzbekistan project information note: https://api-portal.gov.uz/uploads/25/2025/12/02/dcdee042-06d2-a2e3-2d01-c8edccdeceb6_media_.pdf
* World Bank (2023), *Uzbekistan: Policy Perspectives for Irrigation and Drainage Sector Reform*: https://documents1.worldbank.org/curated/en/099022824155511451/pdf/P173250-ad71e03d-6335-4530-b2fa-dc0dd0e51758.pdf
* SIC ICWC Policy Brief No. 14 (2026), Ishanov J., *Irrigation Water Saving Methods in Central Asian Countries*: https://www.cawater-info.net/library/eng/sic-icwc-policy-brief-14-2026_e.pdf
* ADB TA 7917 (2013), *Amu Bukhara Irrigation System Rehabilitation (Feasibility Study)*: https://www.adb.org/sites/default/files/project-documents/44458-012-tacr-01a.pdf
* ADB (2013), *Report and Recommendation of the President, Amu Bukhara Irrigation System Rehabilitation Project*: https://www.adb.org/sites/default/files/project-documents/44458-013-uzb-rrp.pdf
* ADB feature page (project summary, 300 Mm³/yr claim): https://www.adb.org/news/features/uzbekistan-long-journey-modern-water-systems-nourishing-farms-families
* Awan U.K. et al. (2011), Water Resour Manage 25:2467-2485, doi:10.1007/s11269-011-9821-2: https://cawater-info.net/amudarya-knowledge-base/papers/awan-et-al.pdf ; Tropentag 2009 abstract: https://www.tropentag.de/2009/abstracts/links/Awan_9YgxysGV.pdf
* Siderius C., Schoumans O. (2008), NEWATER D2.3.1 Baseline Amudarya: https://www.cawater-info.net/amudarya-knowledge-base/papers/d231-amudarya-newater-en.pdf
* FAO (2012), *Irrigation in Central Asia in figures: Uzbekistan profile*: https://openknowledge.fao.org/server/api/core/bitstreams/04340419-518f-4d46-b6f1-3dcaa0d1b230/content ; FAO Water Report 15, Turkmenistan: https://www.fao.org/4/W6240E/w6240e18.htm
* Rudenko I. et al. (2015), *Economic Feasibility Study of Canal Plastic Lining in the Aral Sea Basin*, IntechOpen: https://www.intechopen.com/chapters/47496
* Törnqvist R., Jarsjö J. (2012), Water Resour Manage 26:949-962, doi:10.1007/s11269-011-9819-9 (abstract): https://ideas.repec.org/a/spr/waterr/v26y2012i4p949-962.html
* Kuchins A. et al. (2024), CFTNI, *Afghanistan's Qoshtepa Canal and Water Security in Central Asia*: https://cftni.org/wp-content/uploads/2024/11/2024-11-26-CFTNI-Afghanistans-qoshtepa-canal-and-water-security-in-central-asia.pdf
* Faizee M.H. et al. (2026), *The Qosh Tepa Canal: Implications for Amu Darya Hydrology and Regional Hydropolitics*: https://www.cawater-info.net/afghanistan/pdf/faizee-et-al.pdf
* Times of Central Asia (2025-10-02): https://timesca.com/afghanistans-qosh-tepa-canal-raises-water-security-concerns/ ; Caspian Policy Center (2026-08-14): https://caspianpolicy.org/research/water-security/afghanistans-qosh-tepa-canal-and-the-limits-of-central-asias-water-governance
* World Bank WDI API, indicator ER.H2O.FWTL.K3 (from FAO AQUASTAT), countries UZB, TKM, TJK, AFG: https://api.worldbank.org/v2/country/UZB/indicator/ER.H2O.FWTL.K3?format=json
* Ovezberdyyeva (MSc thesis, Greifswald), Turkmenistan water management: https://cawater-info.net/bk/iwrm/pdf/ovezberdyyeva_e.pdf (low reliability; used once, flagged)

Excerpt only (not independently opened): Asia-Plus (2026-08-10) https://asiaplus.news/en/2026/08/10/kosh-tepa-big-water-or-big-threat-for-central-asia/ ; Adroit Associates case study (2025) https://adroitassociates.org/media/documents/publications/2025/test/Large-Scale-Technical-Feasibility-Studies-for-the-Qosh-Tepa-Canal-Irrigation-Project.pdf (text downloaded; only the "up to 13 bcm" statement used).

AI assistance disclosure: searches, extraction, arithmetic and drafting were done with an AI assistant; all numbers should be checked against the cited documents before external use.
