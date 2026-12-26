# AMU-2026 Revision Stream R3: Water Use (Item 8), Glaciers (Item 10) and Allocation Scenarios (Item 11)

**Date:** 26 December 2026
**Scope:** External review Items 8, 10 and 11, and the position-paper wording issue on the recoverable fraction flagged in `reports/revisions/R0_audit_legal_fao.md` (mismatch 8, `PP4-f`). Review Item 13 is ignored, as instructed.
**Status:** Revision memo at screening level. Neither `reports/drafts/research_paper_draft.md` nor `reports/drafts/position_paper_draft.md` has been edited. The proposed wording below is for the single final integration pass. Nothing here is peer-reviewed or publication-ready, and nothing here is a legal claim. The 9 km³ figure is not used.

---

## 0. Summary

| Item | Finding | Main consequence for the papers |
|---|---|---|
| 8. Withdrawals, consumptive use, return flows | The range "2.1–5.3 km³/yr" mixes two different quantities. Its lower end, 2.11 km³, is the satellite area × 5,200 m³/ha, which is **field application** (gross duty × 0.40). Its upper end, 5.26 km³, is the same area × 13,000 m³/ha, which is **gross diversion**. Published figures of 2.1–2.5 km³ are withdrawals. No source used here measures Afghan return flow or net consumptive use. | Describe 2.1–5.3 km³ as a range from field application to gross diversion, not as "withdrawals" or "use". Give gross withdrawal, field application and return flow separately. |
| 8 / R0 `PP4-f` | 2.6–4.7 km³ is the gross reduction of 6.58–11.85 km³ × **f = 0.4**. With f = ⅓ it is 2.19–3.95 km³; with f = ½ it is 3.29–5.93 km³. | PP Section 4 must name f = 0.4 as the central value and give ⅓ and ½ as sensitivities (2.2–4.0 and 3.3–5.9 km³). |
| 10. Glaciers | Net glacier mass loss is 1.232 km³/yr. A degree-day estimate of gross melt on the glacier surfaces (snow on glaciers plus ice), 2000–2019, gives **7.62 km³/yr centrally (range 4.62–11.34)** across lapse rates of 5.0–8.0 °C/km and degree-day factors of 4–8 mm °C⁻¹ d⁻¹. Net loss is about 16% of central gross melt. ERA5-Land snowmelt over the Kerki catchment averages 85.9 km³/yr (2000–2019), a modelled snowmelt total, not snowmelt runoff. | Keep net mass loss (1.6–1.8% of corrected Kerki generation) separate from glacier melt (about 6–16%). The sentence "On either measure glaciers supply a low-single-digit share of present flow" holds for net loss only. |
| 11. Allocation | The 3.30% status-quo reference is 2.1 of 63.6 km³ (limits). As a share of the 78.46 km³ pool it is 2.68%. PP Section 5 compares percentages across these two denominators ("4.9 to 5.6 times"). In volumes, 16.26–18.61% of 78.46 km³ is 12.76–14.60 km³, which is **6.1–7.0 times** 2.1 km³. Reserving an environmental flow of 3.15–8.0 km³ first lowers every volume in proportion but leaves the shares unchanged. In dry years (observed Kerki flow ≤ the 20th percentile, index 0.706) and in the driest year (1989, index 0.552), volumes fall further. | State the denominator of every percentage. Compare volumes with volumes. Add environmental-flow and drought cases as illustrations. |

---

## 1. Item 8: gross withdrawals, net consumptive use and return flows

### 1.1 Definitions used

- **Gross withdrawal (W):** water diverted from the river or a tributary at the intake.
- **Field application:** water reaching the field, about W × delivery and application efficiency.
- **Return flow (R):** the part of W that flows back to the river through collector drains and can be reused downstream. Drainage discharged to lakes, depressions or the Aral Sea leaves the river but is not necessarily consumed.
- **Net river depletion:** W − R.
- **Net consumptive use:** evapotranspiration by crops plus evaporation from canals, fields and drains. None of the sources used here measures it for Afghanistan.

### 1.2 Afghan estimates separated by quantity (`data/processed/r3/r3_item8_use_components.csv`)

Ahmad & Wasiq (2004, pp. 22–23) give a gross withdrawal of about 13,000 m³/ha and, "assuming a delivery and application efficiency rate of 40 percent", a field application of 5,200 m³/ha, which they say is consistent with crop water requirements. They add that "net diversion may have been less than 5 bcm, taking into account some return flow". The satellite proxy area is 405,000 ha (research paper Section 4.4).

For return flow, no Afghan measurement was located. The bounds are therefore **assumptions**: from 0 up to gross withdrawal × 0.3181. The factor 0.3181 is the ratio of collector-drainage water generated to total intake in the PEER basin balance for the low-water year (13.05 of 41.02 km³; 14.11 of 45.58 km³, or 0.3096, in the average year; Sorokin, 2016, Table 1.6). It is an upper bound on drainage generated, not a measured return to the river.

| Estimate | Gross withdrawal (km³/yr) | Field application (km³/yr) | Return flow to river (km³/yr) | Net river depletion (km³/yr) | Gross as % of Afghan generation 19.62–22.31 |
|---|---|---|---|---|---|
| Protocol 566 assumption | 2.1 | – | 0–0.668 (assumed) | 1.43–2.10 | 9.4–10.7 |
| PEER balance: Kokcha 0.4 + Kunduz 1.7 | 2.1 | – | 0–0.668 (assumed) | 1.43–2.10 | 9.4–10.7 |
| Kuchins et al. (2024) | 2.5 | – | 0–0.795 (assumed) | 1.71–2.50 | 11.2–12.7 |
| Ahmad & Wasiq (2004), 1965 diversion | 2.5 | – | 0–0.795 (assumed) | 1.71–2.50 | 11.2–12.7 |
| Ahmad & Wasiq (2004), 1980s diversion | 5.0 | 2.00 | 0–1.591 (assumed) | 3.41–5.00 | 22.4–25.5 |
| Satellite proxy, 405,000 ha | 5.265 (× 13,000 m³/ha) | 2.106 (× 5,200 m³/ha) | 0–1.675 (assumed) | 3.59–5.27 | 23.6–26.8 |

Net consumptive use is **not measured** for any row. Field application is an upper bound on crop consumptive use only if field application exceeds crop evapotranspiration, which is not established here.

**PEER planning balance (Sorokin, 2016).** The balance books Afghan intake of 0.4 km³/yr from the Kokcha (Table 1.3) and 1.7 km³/yr from the Kunduz (Table 1.6), 2.1 km³/yr together, in both the low-water and the average year. The Kokcha's natural inflow minus its discharge to the Panj equals 0.4 km³ (5.35 − 4.95; 6.65 − 6.25), and the Kunduz figures give 1.7 km³ (5.2 − 3.5; 6.2 − 4.5). The balance therefore treats Afghan intake as net depletion and books no Afghan return flow. This is a planning convention, not a measurement. The figures are in `data/processed/r3/r3_item8_peer_balance.csv`.

### 1.3 Downstream return flows (PEER, Sorokin, 2016)

| Reach | Item | Low-water year (km³) | Average year (km³) | Source |
|---|---|---|---|---|
| Vakhsh | Return flow | 3.54 | 3.93 | Table 1.2 |
| Pyandj | Return flow | 0.84 | 0.94 | Table 1.3 |
| Kafirnigan | Return flow | 1.08 | 1.13 | Table 1.4 |
| Surkhandarya | Collector-drainage water generated / return water | 1.21 / 0.97 | 1.26 / 1.01 | Table 1.5 |
| Middle reaches | Return flow to the Amu Darya (Lebap, Karshi, Bukhara) | 4.57 | 4.70 | Table 1.6, rows 16–18 |
| Lower reaches | Collector-drainage flow generated | 8.24 | 9.16 | Table 1.6, row 29 |
| Lower reaches | Reused for irrigation | 1.59 | 1.77 | Table 1.6, row 30 |
| Lower reaches | Discharged into lakes | 6.65 | 7.39 | Table 1.6, row 31 |
| Lower reaches | Returned to the Amu Darya | 0 | 0 | Table 1.6, row 32 |
| Basin | Total water intake | 41.02 | 45.58 | Table 1.6 |
| Basin | Total collector-drainage water | 13.05 (32%) | 14.11 (31%) | Table 1.6 |
| Basin | Total supply for environmental needs | 4.1 | 6.6 | Table 1.6 |

Observed means for 2010–11 to 2014–15 (Table 1.1): collector-drainage discharge to the river was 0.968 km³/yr in the upper reaches (intake 7.931 km³/yr) and 2.899 km³/yr in the middle reaches.

The downstream picture shows why gross withdrawal, return flow and consumption must be kept apart. About 31–32% of basin intake becomes collector-drainage water, but in the lower reaches none of it returns to the river: it is reused or discharged into lakes. A reduction in gross diversion therefore does not translate one-for-one into river flow, which is the basis of the recoverable fraction f.

### 1.4 The recoverable-fraction wording (R0 mismatch `PP4-f`)

Gross reduction in downstream diversion for gains of 10–15 percentage points from baselines of 0.35–0.50, on 39.5 km³/yr of intake: **6.583–11.850 km³/yr** (`data/processed/r3/r3_item8_recoverable_fraction.csv`).

| Recoverable fraction f | Basin-scale saving (km³/yr) |
|---|---|
| ⅓ | 2.194–3.950 (2.2–4.0) |
| 0.4 (central) | 2.633–4.740 (2.6–4.7) |
| ½ | 3.292–5.925 (3.3–5.9) |

Position paper Section 4 says the saving is "about 2.6–4.7 km³ a year at the central assumption" and then calls "the assumption behind that range, a recoverable fraction of one third to one half". The first clause is right; the second is not, because 2.6–4.7 uses f = 0.4 only. This matches R0.

### 1.5 Proposed wording (British English)

**Research paper, Section 3.4 (last sentence).** Replace *"Area was converted to withdrawal with published water duties of 5,200 m³/ha (net use at an assumed 40% delivery and application efficiency) to 13,000 m³/ha (gross diversion) (Ahmad & Wasiq, 2004)."* with:
> "Area was converted to volume with two published water duties: 13,000 m³/ha for gross diversion, and 5,200 m³/ha for water applied to the field at an assumed 40% delivery and application efficiency (Ahmad & Wasiq, 2004). The two duties measure different quantities, and neither is net consumptive use."

**Research paper, Section 4.4.** Replace *"At published duties the mapped area implies 2.1–5.3 km³/yr (Table 6). Set against the corrected generation of 19.62–22.31 km³/yr, Afghan withdrawals amount to 9.4–26.8% of the water Afghanistan generates."* with:
> "At the published duties, the mapped area implies a gross diversion of 5.26 km³/yr and a field application of 2.11 km³/yr (Table 6). The published withdrawal estimates of 2.1–2.5 km³/yr, including the 2.1 km³/yr booked for Afghanistan in the PEER planning balance (0.4 km³ from the Kokcha and 1.7 km³ from the Kunduz; Sorokin, 2016), sit at the lower end. Set against the corrected generation of 19.62–22.31 km³/yr, gross diversion of 2.1–5.3 km³/yr is 9.4–26.8% of the water Afghanistan generates. Part of any diversion returns to the rivers, so net depletion of river flow is smaller than gross diversion. Ahmad and Wasiq (2004) note that net diversion may have been less than 5 km³ for this reason. No measurement of Afghan return flow or consumptive use was found, so neither is estimated here."

**Research paper, Table 6 caption and header.** Change the caption to "Afghan withdrawal and field-application estimates as a share of corrected Afghan generation", and label the row "405,000 ha × 5,200 m³/ha" as "field application" and the row "405,000 ha × 13,000 m³/ha" as "gross diversion".

**Position paper, executive summary and Section 3.** Replace "Afghanistan uses 2.1–5.3 km³ a year from Amu-feeding rivers" and "Satellite mapping … implies 2.1–5.3 km³ a year" with:
> "Afghanistan withdraws an estimated 2.1–5.3 km³ a year from Amu-feeding rivers when gross diversion is counted; the water applied to the fields is about 2.1 km³ on the satellite-mapped area (Nezami, 2026)."

Where the range is compared with downstream intake (Section 3, "7.5 to 18.8 times"), keep the comparison on a gross-withdrawal basis and say so.

**Position paper, Section 4 (recoverable fraction).** Replace *"and that after allowing for reuse and return flows the real basin-scale saving would be about 2.6–4.7 km³ a year at the central assumption (Nezami, 2026b). The assumption behind that range, a recoverable fraction of one third to one half, is ours and not a published number."* with:
> "and that, after allowing for reuse and return flows, the basin-scale saving would be about 2.6–4.7 km³ a year at the central assumption that 0.4 of the reduction in diversion becomes extra river flow (Nezami, 2026b). If that recoverable fraction were one third or one half, the saving would be 2.2–4.0 or 3.3–5.9 km³ a year. These fractions are our assumptions and not published numbers."

In the same paragraph, "Source-to-crop efficiency is low across the downstream systems, roughly 0.3 to 0.5" should be presented as the baseline assumption (0.35–0.50 in research paper Section 3.8), as R0 notes (`PP4-eff`).

---

## 2. Item 10: glacier runoff and snowmelt separated from glacier mass loss

### 2.1 Data and method

The saved temperature file `data/processed/r3/glacier_centroid_t2m_clim_2000_2019.csv` was checked and used without a new download. It has 11,671 unique RGI 6.0 identifiers, all matching the 11,671 glaciers in `glacier_kerki_rgi6_hugonnet_per_glacier.csv`, with no missing values. The download log `logs/r3/glacier_degree_day_gee.log` records "rows 11671 of 11671".

`src/r3_glacier_snow_components.py` estimates gross melt on each glacier surface with a degree-day method:
- The ERA5-Land cell temperature is adjusted from the cell's mean elevation to the glacier's median elevation (RGI 6.2 `Zmed`) with a lapse rate of 6.5 °C/km (5.0 and 8.0 as sensitivities). Glaciers lie on average 392 m above their ERA5-Land cell.
- Positive degree-days are summed from the monthly mean temperatures for 2000–2019.
- The degree-day factor is 6 mm °C⁻¹ d⁻¹ centrally (4 and 8 as sensitivities).

This estimates the melt of snow and ice on glaciers. It is not glacier runoff in the strict sense, because refreezing and evaporation are not subtracted. Monthly means understate positive degree-days when daily temperatures cross 0 °C, so the estimate is biased low by an amount not quantified here. The method is uncalibrated.

### 2.2 Results (`data/processed/r3/r3_item10_glacier_components_by_country.csv`)

| Country | Area (km²) | Net mass loss (km³/yr) | Gross glacier melt, central (km³/yr) | Gross glacier melt, range (km³/yr) | Net loss as % of central gross melt | Balanced melt, central (km³/yr) |
|---|---|---|---|---|---|---|
| Tajikistan | 6,753.9 | 0.778 | 5.130 | 3.113–7.623 | 15.2 | 4.352 |
| Afghanistan | 2,388.9 | 0.382 | 2.102 | 1.257–3.154 | 18.2 | 1.720 |
| Kyrgyzstan | 565.3 | 0.066 | 0.274 | 0.176–0.393 | 24.1 | 0.208 |
| Uzbekistan | 22.8 | 0.006 | 0.114 | 0.068–0.168 | 5.2 | 0.108 |
| China and Pakistan | 5.6 | 0.0004 | 0.001 | 0.000–0.003 | – | – |
| Total | 9,736.5 | 1.232 | 7.621 | 4.615–11.342 | 16.2 | 6.388 |

"Balanced melt" is central gross melt minus net loss. It approximates the melt of snow and ice that accumulation replaces each year.

Shares of corrected Kerki generation (68.98–78.73 km³/yr):
- Net mass loss, total: 1.57–1.79%.
- Gross glacier melt, central: 9.68–11.05%.
- Gross glacier melt, full sensitivity range: 5.86–16.44%.

Afghanistan holds 27.6% of central gross glacier melt (27.2–27.8% across the sensitivity runs), compared with 24.5% of glacier area and 31.0% of net mass loss. Afghan gross glacier melt of 2.102 km³/yr (1.257–3.154) is 9.4–10.7% of Afghan generation (19.62–22.31 km³/yr). Afghan net loss of 0.382 km³/yr is 1.7–1.9% of Afghan generation.

Sensitivity grid (`r3_item10_degree_day_sensitivity.csv`), total gross melt in km³/yr:

| Lapse rate (°C/km) | DDF 4 | DDF 6 | DDF 8 |
|---|---|---|---|
| 5.0 | 5.671 | 8.506 | 11.342 |
| 6.5 | 5.080 | 7.621 | 10.161 |
| 8.0 | 4.615 | 6.923 | 9.230 |

### 2.3 Comparison with published estimates

| Source | Domain | Glacier-related quantity | Value |
|---|---|---|---|
| Armstrong et al. (2019), Supplement Table S1 | Amu Darya above Chatly, above 2,000 m, 2001–2014 | Exposed glacier ice melt 6.6 km³ (8%); snow on ice 3.7 km³ (4%) | 10.3 km³ together (12%) |
| Miles et al. (2021), Supplement Table 5 | Amu Darya, 2000–2016 | Total glacier ablation 5.5 Gt/yr; imbalance 1.8 Gt/yr; balance ratio 66% | imbalance ≈ 33% of ablation |
| Khanal et al. (2021) | Amu Darya upstream, above 2,000 m, 268,280 km² | Glacier melt (includes snowmelt on glacier surfaces) | 4.4% of runoff |
| This study | Kerki catchment, 2000–2019 | Gross glacier melt, degree-day, uncalibrated | 7.62 km³/yr (4.62–11.34) |
| This study | Kerki catchment, 2000–2019 | Net mass loss (Hugonnet et al., 2021) | 1.232 km³/yr |

The degree-day range overlaps the published glacier-melt volumes. The share of ablation that is imbalance differs: about 33% in Miles et al. (2021) against about 16% of central gross melt here. The domains, periods and definitions differ, and the degree-day estimate is uncalibrated, so this difference is reported and not interpreted.

### 2.4 Snowmelt (`data/processed/r3/r3_item10_snowmelt_era5land.csv`)

ERA5-Land snowmelt, averaged over 2000–2019, by country part of the Kerki catchment: Tajikistan 45.054, Afghanistan 33.488, Uzbekistan 4.270, Kyrgyzstan 2.640, Turkmenistan 0.271, China 0.184, Pakistan 0.009, total 85.935 km³/yr (1991–2020: 87.883). This is modelled snowmelt, including snow on glaciers. It is larger than total generation because not all melt becomes runoff, so it must not be read as snowmelt runoff. For runoff components, Armstrong et al. (2019) give snow on land as 56.4 km³ (65%) and Khanal et al. (2021) give snowmelt as 74.4% of runoff.

### 2.5 Proposed wording (British English)

**Research paper, Section 3.9.** Add after "Total glacier melt also includes the part replaced by snowfall each year, is larger, and was not computed.":
> "To separate the two, gross melt on the glacier surfaces was estimated with a degree-day method. Monthly ERA5-Land temperatures for 2000–2019 at each glacier centroid were adjusted from the ERA5-Land cell elevation to the glacier's median elevation with a lapse rate of 6.5 °C km⁻¹ (5.0 and 8.0 as sensitivities), and positive degree-days were multiplied by a degree-day factor of 6 mm °C⁻¹ d⁻¹ (4 and 8 as sensitivities). The estimate is uncalibrated, and monthly means understate degree-days near 0 °C."

**Research paper, Section 4.10.** Replace *"Net mass loss is storage loss, not the glacier contribution to flow, which is larger (Section 3.9). One cryosphere–hydrology model puts glacier melt at 4.4% of runoff from the Amu Darya's upstream area of 268,280 km² (Khanal et al., 2021). On either measure glaciers supply a low-single-digit share of present flow."* with:
> "Net mass loss is storage loss, not the glacier contribution to flow, which is larger (Section 3.9). The degree-day estimate puts gross melt of snow and ice on the glacier surfaces at 7.62 km³/yr centrally, with a sensitivity range of 4.62–11.34 km³/yr, or 5.9–16.4% of corrected Kerki generation. Of this, about 1.23 km³/yr is net storage loss and the rest is melt replaced by accumulation. Afghanistan accounts for 2.10 km³/yr (1.26–3.15) of gross glacier melt, 27.6% of the total, and Tajikistan for 5.13 km³/yr (3.11–7.62). Published estimates of glacier melt are of the same order: 10.3 km³/yr for exposed ice and snow on ice above Chatly (Armstrong et al., 2019), and 5.5 Gt/yr of total ablation, of which 1.8 Gt/yr is imbalance (Miles et al., 2021). One cryosphere–hydrology model puts glacier melt at 4.4% of runoff from the Amu Darya's upstream area of 268,280 km² (Khanal et al., 2021). Net storage loss is a low-single-digit share of present flow; gross glacier melt is larger, of the order of 6–16% on our estimate. Seasonal snowmelt is larger still: snow on land supplies 65% of the melt and rain components above Chatly (Armstrong et al., 2019)."

**Research paper, Section 6.** Replace "Net Tajik glacier mass loss, 0.78 km³/yr or 1.0–1.1% of corrected Kerki generation (Section 4.10), bounds the non-renewable water the gauged Tajik flow can contain." Keep this sentence; it concerns storage loss and remains correct. Add: "The degree-day estimate of gross glacier melt is uncalibrated and uses monthly mean temperatures."

**Position paper.** No glacier statement was found in the position paper, so no change is proposed there.

---

## 3. Item 11: allocation scenarios with environmental flows, consistent basin definitions and drought constraints

### 3.1 Basin definitions (`data/processed/r3/r3_item11_basin_definitions.csv`)

| Pool | km³/yr | 2.1 km³ as % of pool | 26.77% of pool (km³) | 32.34% of pool (km³) |
|---|---|---|---|---|
| P1 FAO (2012) whole basin, including 3.09 Zeravshan | 78.46 | 2.68 | 21.00 | 25.37 |
| P2 FAO (2012) excluding Zeravshan | 75.37 | 2.79 | 20.18 | 24.37 |
| P3 corrected Kerki generation, low | 68.98 | 3.04 | 18.47 | 22.31 |
| P3 corrected Kerki generation, high | 78.73 | 2.67 | 21.08 | 25.46 |
| P4 Protocol 566 available resources (SIC ICWC Policy Brief 13, 2026) | 74.07 | 2.84 | 19.83 | 23.95 |
| P4 Protocol 566 regulated resources (same) | 62.10 | 3.38 | 16.62 | 20.08 |
| P5 Protocol 566 limits, 61.5 + 2.1 | 63.60 | 3.30 | 17.03 | 20.57 |
| P6 observed Kerki mean, 1936–1985 (not naturalised) | 53.44 | 3.93 | 14.31 | 17.28 |

The percentage columns that apply a share to a pool are illustrations of the denominator effect. A contribution share belongs with its own total: 32.34% is 22.306 of 68.9795 km³, and 26.77% is 19.622 of 73.2932 km³ (`r3_item11_paired_contribution_volumes.csv`).

**Mixed denominators.** The status-quo reference of 3.30% is 2.1 of 63.6 km³. Both papers say so in a note. But PP Section 5 then says equal weights "give 16.26–18.61%, which is 4.9 to 5.6 times the 3.30% of Protocol 566". That divides a share of 78.46 km³ by a share of 63.6 km³. In volumes, 16.26–18.61% of 78.46 km³ is 12.76–14.60 km³, which is 6.08–6.95 times 2.1 km³. On one denominator, 2.1 km³ is 2.68% of 78.46 km³, and 16.26–18.61% is 6.1–7.0 times that.

### 3.2 Environmental flows

Reported requirements for the Amu Darya delta and sanitary releases:
- Protocol 566 set a sanitary flow of 3.15 km³/yr and a minimum of 100 m³/s through the Takhiatash hydroscheme (SIC ICWC Policy Brief 13, 2026).
- A NATO-supported study recommended 8 km³ in high-flow years, 4.6 km³ in average years and at least 3.1 km³ in low-flow years for the delta (same brief).
- SIC ICWC studies give about 8 km³ in high-flow years, 4.6 km³ in average years and at least 3.5 km³ in low-flow years (same brief; SIC ICWC Water Yearbook 2023).
- Actual inflow to the southern Aral Sea area averaged 4.42 km³/yr in 2013–2024, with a low of 1.32 km³ in 2018–2021 (Policy Brief 13). In 2023, 2.71 km³ reached the delta (Yearbook 2023).

These are requirements reported by the regional commission. They bind only the states that adopted them, and Afghanistan is not among them. They are used here as illustrative reservations.

**Method.** The environmental flow is reserved first, and each country's volume is its T33 share × (pool − EF). The shares themselves do not change. The T33 shares were reused from `fairshare_t33_scenarios.csv` and `fairshare_t33_montecarlo_summary.csv`; the weighting model was not re-run.

Afghanistan's volume on the 78.46 km³ pool (`r3_item11_environmental_flow_scenarios.csv`):

| Scenario | Share (%) | No reservation (km³) | EF 3.15 (km³) | EF 4.6 (km³) | EF 8.0 (km³) |
|---|---|---|---|---|---|
| Contribution only, FAO 2012 | 14.91 | 11.70 | 11.23 | 11.01 | 10.51 |
| Contribution only, corrected low | 26.77 | 21.00 | 20.16 | 19.77 | 18.86 |
| Contribution only, corrected high | 32.34 | 25.37 | 24.36 | 23.89 | 22.79 |
| Equal weights, corrected low | 16.26–17.81 | 12.76–13.97 | 12.25–13.41 | 12.01–13.15 | 11.46–12.55 |
| Equal weights, corrected high | 17.05–18.61 | 13.38–14.60 | 12.84–14.02 | 12.59–13.75 | 12.01–13.11 |
| Needs emphasis, corrected low | 28.05–31.28 | 22.01–24.54 | 21.12–23.56 | 20.72–23.10 | 19.76–22.04 |
| Contribution-anchored, corrected low | 20.64–21.54 | 16.19–16.90 | 15.54–16.22 | 15.24–15.91 | 14.54–15.18 |
| Monte Carlo median, corrected | 16.54 | 12.98 | 12.46 | 12.22 | 11.65 |
| Status-quo reference 3.30% (applied to 78.46) | 3.30 | 2.59 | 2.49 | 2.44 | 2.33 |

On each corrected estimate's own Kerki total, the contribution-only Afghan volume with 8.0 km³ reserved is 17.48–19.98 km³, against 19.62–22.31 km³ with none reserved.

**Sensitivity: Smakhtin rule.** The global environmental-water-requirement rule of Smakhtin et al. (2004) was applied to the observed NEESPI monthly flows at Kerki (`r3_item11_smakhtin_ewr_kerki.csv`). The monthly flow exceeded 90% of the time is 608.5 m³/s, or 36.0% of the monthly mean, over the 33 complete years. The high-flow component is therefore zero, and the requirement is 36.0% of mean flow, about 19.2 km³/yr of the observed mean of 53.44 km³. The record is not naturalised, and the rule describes a flow regime rather than a delivery to the delta. It is reported as a sensitivity only and is not used in the scenarios.

### 3.3 Drought constraints (`r3_item11_drought_index.csv`, `r3_item11_drought_scenarios.csv`)

Observed GRDC Kerki calendar-year flow, 36 complete years between 1936 and 1989 (derived annual means):
- Mean: 51.91 km³.
- 20th percentile: 43.14 km³.
- Eight years at or below the 20th percentile: 1971, 1974, 1977, 1981, 1982, 1983, 1986 and 1989. Their mean is 36.62 km³, an index of **0.7055** relative to the mean.
- Driest year: 1989, 28.67 km³, an index of **0.5524**.

The record is depleted by upstream withdrawals and has a downward trend, so the index is indicative. It is applied to the corrected generation pools as an assumption.

Rules illustrated:
- **Proportional:** the environmental reservation and all allocations are scaled by the drought index.
- **Environment protected:** the reservation stays at the low-flow delta requirement of 3.5 km³, and the shortage falls on users in proportion to their shares.

Afghanistan's volume, corrected contribution only, on the P3 pools:

| Case | Corrected low, 26.77% (km³) | Corrected high, 32.34% (km³) |
|---|---|---|
| Average year, EF 4.6 | 17.23–19.84 | 20.82–23.97 |
| Dry year, proportional | 12.16–14.00 | 14.69–16.91 |
| Dry year, environment protected at 3.5 | 12.09–13.93 | 14.61–16.83 |
| Driest year, proportional | 9.52–10.96 | 11.50–13.24 |
| Driest year, environment protected at 3.5 | 9.26–10.70 | 11.19–12.93 |

The range in each cell spans the low and high P3 pools. Because the environment is protected at 3.5 km³, which is below the 4.6 km³ average-year reservation, the protected rule gives almost the same user volumes as the proportional rule in dry years. In the driest year it gives slightly less, because 3.5 km³ is more than 4.6 × 0.5524 = 2.54 km³.

For comparison, the PEER planning balances set intake in a low-water year (90% probability) at 90% of the limit for most users (Sorokin, 2016, Tables 1.2–1.6). The position paper already proposes a flow-based agreement with defined normal, dry and very dry years (Section 10, Step 4).

### 3.4 Proposed wording (British English)

**Research paper, Section 3.5.** Add:
> "Shares were converted to volumes on stated pools. The 78.46 km³/yr pool is the FAO (2012) basin total, which includes 3.09 km³/yr of the Zeravshan. The status-quo reference of 3.30% is 2.1 of 63.6 km³ of limits, so comparisons with it are made in volumes. Two further illustrations were added: an environmental flow of 3.15, 3.5, 4.6 or 8.0 km³/yr reserved before allocation (Protocol 566 sanitary flow and the delta requirements reported by SIC ICWC), and dry-year cases in which available water is scaled by the observed Kerki dry-year index (0.706 for years at or below the 20th percentile; 0.552 for 1989)."

**Research paper, Section 4.5.** Add after Table 7:
> "Reserving an environmental flow before allocation reduces every volume in proportion and leaves the shares unchanged. With 8.0 km³/yr reserved from the 78.46 km³ pool, a contribution-only rule gives Afghanistan 18.86–22.79 km³/yr, against 21.00–25.37 km³/yr with none reserved. In a dry year with the observed index of 0.706, the same rule gives 12.16–16.91 km³/yr on the corrected Kerki generation pools after a 4.6 km³ reservation scaled with the flow. These are illustrations, not proposed allocations."

**Research paper, Section 7.** The range "3.30% to 32.34%" mixes denominators, as R0 notes (`RP7-range`). State the denominator of each figure.

**Position paper, Section 5.** Replace *"Even equal weights on all seven factors give 16.26–18.61%, which is 4.9 to 5.6 times the 3.30% of Protocol 566 (Nezami, 2026)."* with:
> "Even equal weights on all seven factors give 16.26–18.61% of the 78.46 km³ pool, or 12.76–14.60 km³ a year, which is 6.1 to 7.0 times the 2.1 km³ that Protocol 566 assumed for Afghanistan (Nezami, 2026)."

**Position paper, Section 5 or Section 10.** Optional addition:
> "Any agreed share would have to respect the needs of the river itself. The regional commission reports delta requirements of 3.5 km³ in low-flow years, 4.6 km³ in average years and 8 km³ in high-flow years (SIC ICWC, 2026). Reserving such a flow before sharing reduces each party's volume in proportion but does not change the shares. In dry years a share of flow, rather than a fixed volume, spreads the shortage."

---

## 4. Files

Scripts:
- `src/r3_glacier_degree_day_gee.py` (earlier run; Earth Engine download of glacier-centroid temperatures)
- `src/r3_use_components.py` (Item 8)
- `src/r3_glacier_snow_components.py` (Item 10)
- `src/r3_allocation_scenarios.py` (Item 11)

Data:
- `data/processed/r3/glacier_centroid_t2m_clim_2000_2019.csv` (derived from ERA5-Land and GMTED2010 in Earth Engine)
- `data/processed/r3/r3_item8_use_components.csv`
- `data/processed/r3/r3_item8_peer_balance.csv`
- `data/processed/r3/r3_item8_recoverable_fraction.csv`
- `data/processed/r3/r3_item10_glacier_components_by_country.csv`
- `data/processed/r3/r3_item10_degree_day_sensitivity.csv`
- `data/processed/r3/r3_item10_snowmelt_era5land.csv`
- `data/processed/r3/r3_item11_basin_definitions.csv`
- `data/processed/r3/r3_item11_environmental_flow_scenarios.csv`
- `data/processed/r3/r3_item11_drought_index.csv`
- `data/processed/r3/r3_item11_drought_scenarios.csv`
- `data/processed/r3/r3_item11_smakhtin_ewr_kerki.csv`
- `data/processed/r3/r3_item11_paired_contribution_volumes.csv`

Log: `logs/r3/glacier_degree_day_gee.log`.

Not committed: source PDFs and text extracts in `data/raw/R3_sources/` (git-ignored), including the PEER report (Sorokin, 2016), and `notes/`.

## 5. Unresolved points

1. Afghan return flow and net consumptive use are not measured in any source located. The return-flow bounds are assumptions based on the basin ratio of collector-drainage water to intake.
2. The degree-day estimate of gross glacier melt is uncalibrated, uses monthly mean temperatures, and does not subtract refreezing. Daily temperatures would reduce the monthly-mean bias.
3. The drought index comes from observed, depleted and trending Kerki flow, and is applied to generation pools as an assumption.
4. The environmental-flow figures are requirements reported by SIC ICWC. Their legal status for Afghanistan is not assessed here.
5. References added in the proposed wording (Sorokin, 2016; Miles et al., 2021; Armstrong et al., 2019; Smakhtin et al., 2004; SIC ICWC Policy Brief 13, 2026) need the APA 7 and Scite check in the integration pass.
