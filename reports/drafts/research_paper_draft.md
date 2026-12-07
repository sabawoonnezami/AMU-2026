<!-- DRAFT ONLY. Not submitted, not peer reviewed, not for circulation. Prepared 2026-12-07 for the author's review. -->
<!-- Format follows Journal of Hydrology: Regional Studies (structured abstract, highlights, numbered sections, CRediT, declarations). See reports/drafts/submission_notes.md for the Water International variant. -->

# Reassessing Afghanistan's Share of Amu Darya Flow Formation: Evidence from Reanalysis, Historical Gauges and Satellite Monitoring

*DRAFT for the author's review. Not submitted and not peer reviewed.*

**Sabawoon Nezami**\
Independent Researcher, United Kingdom\
ORCID: [0009-0001-9520-3876](https://orcid.org/0009-0001-9520-3876)\
Corresponding author: Sabawoon Nezami, [author email]

## Highlights
- Gauge-corrected reanalysis puts Afghanistan at 26.8–32.3% of Kerki flow generation
- Published shares of 13–38% differ mainly in how they define and bound the quantity
- Booking the Afghan Panj bank to the Panj would reproduce AQUASTAT's 15%
- Afghan withdrawals of 2.1–5.3 km³/yr are roughly a tenth to a quarter of generation
- No quantity of water appears in the 1946 or 1958 Soviet–Afghan frontier texts

## Abstract
**Study region:** The Amu Darya basin above the Kerki gauge (285,860 km²), shared by Afghanistan, Tajikistan, Kyrgyzstan, Uzbekistan and Turkmenistan.

**Study focus:** Published estimates of Afghanistan's share of Amu Darya flow range from about 13% to 38%. We recompute the share from open data for 1991–2020 with eight gridded runoff and water-balance products. The products are corrected against 1930s–1990s gauge records, and the published figures are reconciled step by step. We then set the result against Afghan water use mapped from MODIS, illustrative allocation scenarios built on the factors of the 1997 UN Watercourses Convention, a Sentinel-2 record of the Qosh Tepa canal, and long-term gauge and reanalysis trends.

**New hydrological insights for the region:** After gauge correction, Afghanistan generates 26.8–32.3% (19.6–22.3 km³/yr) of runoff above Kerki. Products that place the share at 40–60% fail validation in the Tajik mountains. The 14.9% AQUASTAT figure is reproduced only if flow from the Afghan bank of the Panj is booked to the Panj. That is a hypothesis we cannot yet test against primary tables. Afghan withdrawals of 2.1–5.3 km³/yr are 9–27% of the corrected generation. Near-natural headwater gauges show no significant long-term trend. The often-quoted Soviet-era "9 km³" Afghan entitlement could not be found in the treaty texts.

**Keywords:** Amu Darya; Afghanistan; transboundary water; ERA5-Land; runoff attribution; Qosh Tepa

## 1. Introduction
The Amu Darya carries most of the surface water that reaches the southern Aral Sea basin, and nearly all of it is generated in the mountains of Tajikistan and northern Afghanistan. Since 1987 the river has been divided among Uzbekistan, Turkmenistan, Tajikistan and Kyrgyzstan under Protocol 566 and the institutions that followed it. Those arrangements did not include Afghanistan (Kamil, 2021; Wegerich, 2008). For most of that period the omission had few physical consequences, because Afghan withdrawals from the Amu system were small. Construction of the Qosh Tepa canal in northern Afghanistan since 2022 has changed that. Downstream assessments now discuss diversions of 6–13 km³/yr (Faizee et al., 2026; Overland et al., 2025; Bamgboye et al., 2026), and the question of how much of the river Afghanistan generates has moved from footnote to negotiating issue.

The literature does not answer that question consistently. FAO's AQUASTAT overview credits Afghanistan with 11.7 km³/yr of an Amu basin total of 78.46 km³/yr, or 14.9% (FAO, 2012). The regional Scientific Information Center of the Interstate Commission for Water Coordination (SIC ICWC), as quoted by Faizee et al. (2026), gives 13–15%. A 1992 donor-commissioned report gives "approximately 25 to 30 percent" (Nathan Associates & Louis Berger International, 1992), and Klemm and Shobair (2010) give 22 km³/yr, or 27.5%. The only calibrated hydrological model of the Afghan side, Karim et al. (2024), attributes 37.5% of water yield in its Panj–Amu domain to Afghan territory. The figures differ by a factor of almost three. Few of the sources say how their numbers were built, and none publishes the code or the intermediate tables.

This paper sets out to make those choices explicit and to test them with data anyone can reproduce. We compute the country split of runoff generation above the Kerki gauge for 1991–2020 from eight gridded products, correct each against the historical gauge network, and move step by step from our definition towards the published ones to see which choices produce which numbers. We then place the result alongside four quantities that bear on any discussion of allocation: Afghanistan's current water use, scenario allocations built on the factors listed in Article 6 of the 1997 UN Watercourses Convention (United Nations, 1997), the satellite record of Qosh Tepa and the scale of measures that could offset it, and long-term trends in flow. We also trace the provenance of a figure that recurs in the regional literature: a Soviet-era entitlement of about 9 km³/yr for Afghanistan.

We do not argue for an allocation. The UN Watercourses Convention gives no weights to its factors, and a hydrological study cannot supply them. The aim is narrower: to establish, as far as open data allow, what the physical and documentary record shows, and where it is still uncertain.

## 2. Study area
The Amu Darya forms at the confluence of the Panj and the Vakhsh. The Panj rises in the Pamir and the Hindu Kush and runs for most of its length along the Afghan–Tajik border. Its main Afghan tributaries are the Kokcha and, below the confluence, the Kunduz. The Vakhsh drains the Alai and central Tajikistan, and the Kafirnigan and Surkhandarya join from the north. Below Termez the river crosses the Turan lowland, where it gains almost no water and loses much of its flow to irrigation and evaporation.

We use the Kerki gauge in Turkmenistan as the outlet, because it is the last long-record station above the large downstream intakes. The HydroBASINS level-8 catchment above Kerki covers 285,860 km² (Lehner & Grill, 2013). Afghanistan's part is 135,570 km². Of this, 14,547 km² drains to the Balkh and Khulm rivers. These rivers end in irrigation and desert before reaching the Amu, as the gauge record confirms (Section 4.1), so we exclude them and report an Afghan contributing area of 121,023 km². Tajikistan holds 110,614 km² of the catchment. Kyrgyzstan, Uzbekistan and Turkmenistan hold smaller areas, and China and Pakistan have negligible slivers.

## 3. Data and methods
### 3.1 Runoff and water-balance products
Table 1 lists the eight products. ERA5-Land (Muñoz-Sabater et al., 2021) and TerraClimate (Abatzoglou et al., 2018) were the starting pair. FLDAS (McNally et al., 2017), three versions of GLDAS (Rodell et al., 2004), and two water balances built from CHIRPS precipitation (Funk et al., 2015) minus MODIS MOD16 (Mu et al., 2011) or PML-V2 (Zhang et al., 2019) evapotranspiration were added as independent checks. All were reduced in Google Earth Engine on their native grids. Annual totals were summed by HydroBASINS catchment, cut by the US Department of State LSIB 2017 country boundaries (U.S. Department of State, 2017). Volume closure against the catchment area was within 0.12%.

**Table 1.** Gridded products used for runoff generation.

| Product | Variable | Grid | Years used |
|---|---|---|---|
| ERA5-Land | runoff | 0.1° | 1951–2025 |
| TerraClimate | runoff | 1/24° | 1958–2024 |
| FLDAS Noah | surface + subsurface runoff | 0.1° | 1982–2025 |
| GLDAS-2.0 Noah | surface + subsurface runoff | 0.25° | 1950–2014 |
| GLDAS-2.1 Noah | surface + subsurface runoff | 0.25° | 2001–2025 |
| GLDAS-2.2 CLSM (GRACE-DA) | surface + subsurface runoff | 0.25° | 2004–2025 |
| CHIRPS − MOD16 | P − ET | 0.05° / 500 m | 2001–2020 |
| CHIRPS − PML-V2.2a | P − ET | 0.05° / 500 m | 2001–2020 |

The quantity throughout is **runoff generation**: water that leaves the land surface within a country's territory, before routing, regulation or abstraction. It is not discharge at a border and it is not a water right. The distinction matters, because several published figures measure something closer to flow at a gauge after upstream use.

### 3.2 Gauge data and correction
Observed annual flows came from the CA-discharge collection (Marti et al., 2023), which includes 34 Afghan gauges for 1960–1978 from USGS records (Olson & Williams-Sether, 2010), and from the R-ArcticNET-derived archive for the former Soviet Union (Bodo, 2000). Each gauge catchment was delineated on HydroBASINS level 12. We compared modelled and observed volumes over complete calendar years common to both. Monthly skill was poor almost everywhere: ERA5-Land Nash–Sutcliffe efficiency was below zero at nearly every key gauge, because the gridded runoff is not routed and has no glacier storage. We therefore use only annual volume ratios.

The correction divides each component of the catchment by the model-to-observed ratio of the gauge that best represents it. The Kokcha is corrected at Khojaghar and the Kunduz above Kulukh Tepa. Both banks of the Panj are handled together above Nizhniy Pyandzh, the Vakhsh with the Tutkaul gauge above the Nurek reservoir, and the rest of the non-Afghan area with the Kafirnigan at Tartki.

Two variants bracket the treatment of the Panj and the Kunduz. Variant A corrects both Panj banks with the Nizhniy Pyandzh ratio and the Kunduz with the median of three headwater gauges. Variant B sets the Panj to observed flow minus the Kokcha, apportioned by bank, and corrects the Kunduz with the upper-basin gauges. Three products overlap the gauge era well enough to be corrected (ERA5-Land, GLDAS-2.0 and TerraClimate), which gives six corrected estimates.

The Afghan bank of the Panj outside the Kokcha (29,419 km²) is ungauged. We estimated its share of the observed Panj flow from twelve proxies: runoff, precipitation, snowmelt and snow cover from the products above. We checked the transfer at single-country gauges on either bank: Gunt at Khorog in Tajikistan, and the Kokcha and Warduj in Afghanistan.

### 3.3 Reconciliation with published figures
Starting from the corrected generation share (step S1), we apply in sequence the definitional choices that could separate our figure from the published 14.9%. Step S2 removes the 32,915 km² of the Afghan area that is lowland and not actively drained. Step S3 replaces Kunduz generation with observed flow at its mouth, which takes out consumption inside that basin. Step S4 books the Afghan bank of the Panj outside the Kokcha to the Panj rather than to Afghanistan.

S4 is a hypothesis about bookkeeping, not a hydrological correction. We include it because the Panj is gauged on the Tajik bank, and a flow-formation table built from gauges could attribute it that way.

### 3.4 Afghan water use
We compiled published estimates of Afghan withdrawals from Amu-feeding rivers (Table 6). We also mapped summer-irrigated land from MODIS MOD13Q1 NDVI (Didan, 2021) for 2001–2025. A pixel counts as irrigated when its June–September maximum NDVI is at least 0.4 (0.3 and 0.5 as sensitivities). Pixels must also lie inside a cropland mask (MCD12Q1 cropland in any year, Friedl & Sulla-Menashe, 2022; or GFSAD1000 crop classes, Teluguntla et al., 2016), below 2,500 m, and outside permanent water (Pekel et al., 2016). In these lowlands rainfed wheat has senesced by June, so summer greenness mostly indicates irrigation. Wet years can keep some highland rainfed crops green, so we report the mean of dry years (2021, 2022, 2023, 2025). Area was converted to withdrawal with published water duties of 5,200 m³/ha (field application) to 13,000 m³/ha (gross diversion) (Ahmad & Wasiq, 2004).

### 3.5 Allocation scenarios
To show how the choice of factors drives an allocation, we built a transparent multi-criteria model in the style of Gari et al. (2020, 2023). Each country's share is the weighted sum of its normalised scores on seven factors. Three are physical or demographic: contribution (generation), basin area and basin population. Two describe dependence: the share of the national population living in the basin, and renewable water available outside the Amu, which is scored inversely. The last two describe use, as existing withdrawals and irrigated area. A needs scenario adds the number of undernourished people in the basin. Inputs come from FAO (2012), the World Bank's World Development Indicators (World Bank, 2026), GHSL population for 2020 (Schiavina et al., 2023) and the Protocol 566 limits as tabulated by Kuchins et al. (2024). We ran named weighting scenarios and a Monte Carlo of 20,000 random weight sets drawn from a flat Dirichlet distribution. The contribution factor takes either the FAO (2012) values or the six corrected estimates from Section 3.2. Article 6 of the Convention assigns no weights. The scenarios are a sensitivity device, not a legal method.

### 3.6 Qosh Tepa
Canal construction and water presence were traced on Sentinel-2 surface reflectance for 2017–2026. The canal was located along a 228.7 km centreline digitised from 2025 imagery. Each year we flagged a 500 m station as canal-like when the shortwave-infrared contrast between the canal centre and its flanks exceeded the 99th percentile of the same statistic on placebo lines 3 km away. Water was flagged where the modified normalised difference water index exceeded 0.1. To ask what could offset the canal's withdrawal, we combined two terms, both under stated assumptions. The first is lining the canal itself. Kuchins et al. (2024) report that the 2019 feasibility study expects a loss of 22% in the first 40 km and 8% thereafter if the canal is unlined; we compare this with a lined loss of 5–10%. The second is efficiency gains in the 39.5 km³/yr of downstream intake in Uzbekistan and Turkmenistan (SIC ICWC PEER data for 2010–2015; Sorokin, 2016). Only a fraction f = ⅓ to ½ of downstream savings was counted as real at basin scale, following Törnqvist and Jarsjö (2012).

### 3.7 Need, drought and trends
Population was summed from GHSL R2023A at 100 m. Food insecurity is taken from the IPC analysis for September 2025 to September 2026 (IPC, 2025). The 12-month Standardised Precipitation Index (SPI-12; McKee et al., 1993) was computed from ERA5-Land and CHIRPS precipitation with a gamma fit on 1991–2020. Annual flow trends were tested with the Mann–Kendall test (Mann, 1945), corrected for lag-1 autocorrelation where significant (Yue & Wang, 2004), and Sen's slope (Sen, 1968).

### 3.8 Corrections made during the analysis
Two earlier screening numbers were revised during the work, and both revisions are kept in the record. The first-pass ERA5-Land share of 33.4% included the Balkh and Khulm basins. Gauges on those rivers show that their water does not reach the Amu, and removing them gives 32.55% (25.51 of 78.38 km³/yr). The second revision concerns the first-pass comparison, which treated 14.9% as "the" published figure. A literature search showed a range of 13–38%, and the comparison is now made against that range with each source's definition (Table 5). Neither revision changes the method.

## 4. Results
### 4.1 Raw products disagree, and the disagreement has a pattern
Uncorrected, the products put Afghanistan's share of generation above Kerki between 32.5% and 59.7% (Table 2). They also disagree on the total, by a factor of fifteen. ERA5-Land produces 78.38 km³/yr, close to the roughly 75 km³/yr implied by AQUASTAT for the Kerki domain. Every other product loses 25–93% of the total.

**Table 2.** Mean annual generation above Kerki by product (km³/yr; Balkh/Khulm excluded).

| Product | Years | Total | Afghanistan | Afghan share | Tajikistan |
|---|---|---|---|---|---|
| ERA5-Land | 1991–2020 | 78.38 | 25.51 | 32.5% | 46.02 |
| TerraClimate | 1991–2020 | 57.01 | 28.71 | 50.4% | 24.35 |
| FLDAS | 1991–2020 | 20.35 | 10.85 | 53.3% | 7.98 |
| GLDAS-2.0 | 1991–2014 | 51.05 | 21.11 | 41.3% | 25.87 |
| GLDAS-2.1 | 2001–2020 | 43.44 | 17.45 | 40.2% | 21.99 |
| GLDAS-2.2 CLSM-DA | 2004–2020 | 5.18 | 2.12 | 40.9% | 2.64 |
| CHIRPS − MOD16 | 2001–2020 | 39.81 | 22.09 | 55.5% | 14.70 |
| CHIRPS − PML22 | 2001–2020 | 32.50 | 19.39 | 59.7% | 11.09 |

The gauges show where the missing water is (Table 3). ERA5-Land is within 15% of observed flow at the Tajik mountain gauges and at the Kokcha (ratios 0.85–1.15). Every other product falls short in Tajikistan. TerraClimate reaches 0.33 on the Kafirnigan and 0.50 on the Vakhsh, while it overestimates the Kunduz by a factor of 2.5–3.7. FLDAS reaches only 0.17–0.39 of observed flow, and the GLDAS-2.2 assimilation product 0.05–0.09. CHIRPS-based balances collapse in the Vakhsh (0.05–0.19), where satellite precipitation is known to under-catch snowfall at high elevation (Beck et al., 2017). The result is systematic. The worse a product does in the Pamir and Alai, the higher Afghanistan's share appears. The 40–60% figures are therefore a symptom of missing Tajik runoff, not evidence about Afghan generation, and we do not use them as estimates.

**Table 3.** Ratio of modelled to observed annual flow at selected gauges (complete common years).

| Gauge | Bank / country | ERA5-Land | GLDAS-2.0 | TerraClimate | FLDAS |
|---|---|---|---|---|---|
| Panj, Nizhniy Pyandzh | both | 1.26 | 0.91 | 0.78 | 0.25 |
| Panj, Khirmandzho | both | 1.07 | 0.71 | 0.48 | 0.20 |
| Gunt, Khorog | Tajikistan | 1.15 | 1.37 | 0.69 | 0.33 |
| Vakhsh, Tutkaul | Tajikistan/Kyrgyzstan | 1.02 | 0.46 | 0.50 | 0.17 |
| Kafirnigan, Tartki | Tajikistan | 1.15 | 0.26 | 0.33 | 0.17 |
| Kokcha, Khojaghar | Afghanistan | 1.08 | 0.96 | 1.26 | – |
| Kunduz, Gerdab | Afghanistan | 1.36 | 1.70 | 3.45 | – |
| Kunduz, Kulukh Tepa (near mouth) | Afghanistan | 1.54 | 1.82 | 3.69 | – |

The Kunduz ratios need a brief note because they are the largest ERA5-Land departure. The ratio rises steadily downstream, from 1.03 at the headwater gauges to 1.26 at Pul-i-Khumri and 1.54 near the mouth, through the irrigated valleys of Baghlan and Kunduz. That pattern is what one would expect if observed flow is depleted by use as well as by any model bias. Whichever interpretation is adopted, the corrected Kunduz volume lies between 3.2 km³/yr (flow at the mouth) and 4.8 km³/yr (generation corrected with headwater gauges) in all three products. The choice moves Afghanistan's total share by 0.2–1 percentage point.

Gauges on the Balkh and Khulm confirm the exclusion described in Section 2. The Khulm at Tangi Tashqurghan carries 0.08 km³/yr against 0.74 km³/yr of ERA5-Land generation upstream.

### 4.2 Corrected generation: 26.8–32.3%
After correction, the three products converge (Table 4, step S1). Afghanistan generates 19.62–22.31 km³/yr of a Kerki total of 68.98–78.73 km³/yr, a share of 26.77–32.34%. The lower bound comes from GLDAS-2.0 and TerraClimate after large corrections, the upper from ERA5-Land, which needed the least. The largest and least certain component is the Afghan bank of the Panj outside the Kokcha, at 7.2–10.3 km³/yr. The Kokcha adds 5.7–6.0 km³/yr, the Kunduz 3.7–4.8 km³/yr and the remaining area 2.0–3.3 km³/yr. These are not statistical confidence intervals. They are the spread across three corrected products and two correction variants.

The Afghan Panj bank deserves its own scrutiny, because it is the largest component and it is ungauged. The observed difference between Nizhniy Pyandzh and the Kokcha is 26.83 km³/yr over the five years with complete records at both (1965–1978). Twelve proxies place the Afghan share of that difference at 0.30–0.51 (median 0.36), or 7.9–13.8 km³/yr (median 9.7). The proxies transfer across the border within about 15% at single-country gauges. The exception is snow-cover area, which under-weights the Afghan bank.

**Table 4.** Afghan share of generation above Kerki under successive definitions (1991–2020, %).

| Step | Definition | Range across products and variants | Afghan km³/yr |
|---|---|---|---|
| S0 | Raw generation, Balkh/Khulm excluded | 32.55–50.36 | 21.11–28.71 |
| S1 | Gauge-corrected generation | **26.77–32.34** | **19.62–22.31** |
| S2 | Actively drained area only | 24.37–30.32 | 17.29–20.31 |
| S3 | Kunduz as observed flow at its mouth | 23.77–28.85 | 16.41–19.24 |
| S4 | *Hypothesis:* Afghan Panj bank (non-Kokcha) booked to the Panj | 12.40–13.61 | 8.90–9.39 |
| – | Published, FAO (2012) | 14.9 | 11.7 |

### 4.3 Why the published figures differ
Table 5 sets each published figure beside the step whose definition matches it. Most of the apparent disagreement goes away once definitions are aligned. The generation-based estimates from 1992 (25–30%) and 2010 (27.5%), and the Afghan government figure of about 30% reported by Faizee et al. (2026), all fall within or next to our S1 range. Ahmad and Wasiq (2004) compile flows at gauges and give about 12 km³/yr for rivers that reach the Amu and about 17 km³/yr for all northern rivers. That is roughly 16–23% of their 75 km³/yr basin mean, and our flow-based S3 value sits at or just above their upper end.

**Table 5.** Published estimates and the closest step of this study.

| Source | Afghan figure | What it measures | Closest step | This study |
|---|---|---|---|---|
| Nathan Associates & Louis Berger (1992) | 25–30% | runoff generation | S1 | 26.8–32.3% |
| Ahmad & Wasiq (2004) | ~12–17 km³ of ~75 (~16–23%) | compiled flows; river set varies | S3 | 23.8–28.9% |
| Klemm & Shobair (2010) | 22 of 80 km³ (27.5%) | generation (authors' estimates) | S1 | 26.8–32.3% (19.6–22.3 km³) |
| FAO AQUASTAT (2012) | 11.7 of 78.46 km³ (14.9%) | internal renewable flow, whole basin | S4 (hypothesis) | 12.4–13.6% |
| SIC ICWC via Faizee et al. (2026) | 13–15% | regional flow-formation split | S4 (hypothesis) | 12.4–13.6% |
| Karim et al. (2024) | 16.0 of 42.7 km³ (37.5%) | calibrated water yield, Panj–Amu domain, 2008–2020 | approximate same domain | 51.9–58.1% |

Only one tested choice is large enough to bridge the gap to the low cluster, and that is the attribution of the Afghan Panj bank. For ERA5-Land, model bias, active area and Kunduz consumption together explain about 4 of the 17.6 points between 32.5% and 14.9%. Booking the roughly 10 km³/yr from the Afghan bank outside the Kokcha to the Panj lowers Afghanistan's share to 12.4–13.6%. Afghanistan is then left with the Kokcha and the Kunduz at their gauges, 8.9–9.4 km³/yr against AQUASTAT's 11.7. That brings the share within 1.3–2.5 points of the published value. **This is a numerical consistency, not a finding about how the published figure was built.** The AQUASTAT text does not state how it splits the border river, and we have not seen the SIC ICWC flow-formation tables from which the 11.7 km³ derives. It is also possible that our estimate for the ungauged Afghan bank is too high.

The one substantive disagreement is with Karim et al. (2024), the only other calibrated model. Their domain covers the Afghan side of the Panj–Amu basin and its Tajik headwaters, and excludes the Vakhsh. We could approximate that domain but not reproduce it. In the approximation our Afghan share is 51.9–58.1% after correction, against their 37.5%. The totals are similar (36.9–42.1 km³/yr against 42.7), but our Afghan part is 4–6 km³/yr larger. Four explanations are possible: the domains differ; their period (2008–2020) is shorter than ours; their Tajik headwaters may extend beyond our Nizhniy Pyandzh catchment; or our proxy-based Afghan-bank estimate is too high. Matching their sub-catchments is the most direct test, and until it is done we treat the Afghan-bank volume as the least certain part of the result.

### 4.4 Afghan use compared with generation
Published estimates of Afghan withdrawals from Amu-feeding rivers are 2.1 km³/yr (the figure assumed in Protocol 566), about 2.5 km³/yr (Kuchins et al., 2024) and about 2 km³/yr (FAO, 2012). Ahmad and Wasiq (2004) give 2.5 km³/yr in 1965 and about 5.0 km³/yr in the 1980s from 385,000 ha on rivers with permanent flow to the Amu.

The satellite proxy finds 4,050 km² (about 405,000 ha) of summer-irrigated land in the Afghan contributing area in dry years. The range is 2,921–5,218 km² across the 0.3–0.5 NDVI thresholds. This is close to the 385,000 ha reported by Ahmad and Wasiq (2004). At published duties the mapped area implies 2.1–5.3 km³/yr (Table 6). Set against the corrected generation of 19.62–22.31 km³/yr, Afghan withdrawals amount to 9.4–26.8% of the water Afghanistan generates. The irrigated proxy rose 6.9% per decade over 2001–2025, but the trend is not significant (p = 0.12). The area above the stricter 0.5 threshold rose 15.0% per decade (p = 0.002). The MODIS land-cover cropland series shows an implausibly steep decline (−28% per decade) that contradicts the NDVI record. We regard it as a classification artefact in rainfed land and do not use it.

**Table 6.** Afghan withdrawal estimates as a share of corrected Afghan generation.

| Estimate | km³/yr | % of 22.31 | % of 19.62 | % of FAO 11.7 |
|---|---|---|---|---|
| Protocol 566 assumption | 2.1 | 9.4 | 10.7 | 17.9 |
| Kuchins et al. (2024) | 2.5 | 11.2 | 12.7 | 21.4 |
| 405,000 ha × 5,200 m³/ha | 2.11 | 9.4 | 10.7 | 18.0 |
| Ahmad & Wasiq (2004), 1980s | 5.0 | 22.4 | 25.5 | 42.7 |
| 405,000 ha × 13,000 m³/ha | 5.26 | 23.6 | 26.8 | 45.0 |

Afghan withdrawals are thus small relative to Afghan generation on any definition we tested. Klemm and Shobair (2010) reached a similar conclusion from different data, putting Afghan use at about 7% of basin use. What the satellite record adds is a dated, reproducible area estimate that can be repeated each year.

### 4.5 Allocation scenarios
Table 7 shows Afghanistan's share of a 78.46 km³/yr pool under each weighting. The three columns give the contribution factor from FAO (2012) and from the two ends of the corrected range. A rule based on contribution alone gives Afghanistan 14.91% with the FAO input, against 26.77–32.34% with the corrected range. Once other factors carry weight, the effect of the contribution estimate shrinks. Under equal weights, the corrected range raises Afghanistan's share by only 1–2 points over FAO. In the Monte Carlo the median moves from 14.37% to 16.54%, because contribution is one factor in seven.

**Table 7.** Afghanistan's share under illustrative weightings (% of 78.46 km³/yr; ranges span the use and population variants).

| Scenario | FAO 2012 contribution | Corrected, low (26.77%) | Corrected, high (32.34%) |
|---|---|---|---|
| Contribution only | 14.91 | 26.77 | 32.34 |
| Equal weights (7 factors) | 14.56–16.12 | 16.26–17.81 | 17.05–18.61 |
| Physical emphasis | 15.33–17.44 | 20.07–22.18 | 22.30–24.41 |
| Existing-use emphasis | 9.87–12.06 | 10.86–13.05 | 11.32–13.52 |
| Needs emphasis | 26.27–29.50 | 28.05–31.28 | 28.89–32.11 |
| Contribution-anchored (0.5) | 14.71–15.62 | 20.64–21.54 | 23.42–24.33 |
| Monte Carlo median (5th–95th percentile) | 14.37 (10.29–19.93) | 16.54 (11.20–22.72), both ends pooled | |
| Reference: Protocol 566 status quo | 3.30 | – | – |

Two factors pull Afghanistan's share down hardest: existing use (3.30% at full weight) and the availability of water outside the basin (6.96%). Basin population pulls it up (32.91%). That sensitivity is not a flaw of the method; it is the substance of the disagreement over equitable use. Weighting existing use heavily rewards the present distribution. Gari et al. (2023) likewise report ranges rather than single values for the Nile.

### 4.6 Qosh Tepa: what the imagery shows and what could offset it
Canal-like signatures along the traced centreline grew from 18.5 km in 2022 to 80 km in 2023, 134.5 km in 2024 and 190.5 km in 2025. In 2026 the figure was 188.5 km, with no further westward advance within the 228.7 km traced. Placebo lines give 0–2.75 km per year of false positives. Crosslin (2025) reports about 206 km of excavation by December 2024 and about 230 km by March 2025. The difference probably reflects definition: an excavated trench versus a signature detectable at 10 m.

Water-like pixels in the canal appeared in the third quarter of 2022. That was before the reported removal of the intake barrier in October 2023, which suggests some groundwater inflow to the trench. Water has stayed confined to the first 70 km in every quarter since, with a maximum of 68 km in early 2024 and 14 km in the third quarter of 2026. That pattern is consistent with the statement by Faizee et al. (2026) that no water had been delivered to the command area by February 2026, although it does not prove it.

New summer-green land in a 5,304 km² proxy for the command area, net of a control strip, was about 162 km² in 2025 (range 122–178) and 191 km² in 2026. The new patches are not concentrated near the canal, and we do not attribute them to it. At published crop requirements they would imply 0.09–0.55 km³/yr. That is a small fraction of the 6.37–13.02 km³/yr range of design estimates (Kuchins et al., 2024; Faizee et al., 2026).

On offsets, lining the canal would save 1.56–3.19 km³/yr at constant delivery. The saving rises with the size of diversion assumed. Table 8 combines lining with downstream efficiency gains under the central assumptions: baseline overall efficiency 0.40, lined loss 5%, no return flow from Qosh Tepa. The lowest design case (6.37 km³/yr) could be offset in full with lining and an improvement of 12.9–23.0 percentage points in downstream efficiency, and the 7.1 km³/yr case with 14.9–27.5 points, depending on how much of the saving reaches the river. The full-development case of 13.02 km³/yr could not be offset at f ≤ 0.4 even with efficiency at 100%, and needs about 40 points at f = ½. Across 324 scenario combinations per case, full offset occurs in 55 for the 6.37 km³/yr case, 35 for 7.1, 1 for 10 and none for 13.02.

**Table 8.** Qosh Tepa offset under central assumptions (efficiency baseline 0.40, lined loss 0.05, no return flow).

| Diversion case (km³/yr) | Lining saving | Offset ratio at +10 points (f = ⅓–½) | Gain needed for full offset, f = ⅓ / 0.4 / ½ (points) |
|---|---|---|---|
| 6.37 (low; Kuchins et al., 2024) | 1.56 | 0.66–0.87 | 23.0 / 17.5 / 12.9 |
| 7.1 (Faizee et al., 2026; excludes canal losses) | 1.74 | 0.62–0.80 | 27.5 / 20.6 / 14.9 |
| 10 (news and policy reports; primary source not identified) | 2.45 | 0.51–0.64 | 53.8 / 36.6 / 24.8 |
| 13.02 (full development) | 3.19 | 0.45–0.55 | not reachable / not reachable / 39.7 |

A further caution applies to all offsets: a saving in diversion becomes a gain in river flow only if the saved water is left in the river or the diversion limit is lowered.

### 4.7 Need and vulnerability
The population of the Afghan part of the Kerki catchment roughly doubled between 2000 and 2020, from 4.61 to 8.72 million. In the nine northern provinces and Bamyan, 5.22 million people (37.3%) were in IPC Phase 3 or worse in September–October 2025. A further rise to 6.38 million (45.6%) was projected for the 2025–2026 lean season, against 28% and 36% nationally (IPC, 2025). Undernourishment is 27.8% in Afghanistan and 2.5–8.0% in the other riparian states. Measured per basin resident, Afghanistan generates 1,082 m³/yr of Amu water on FAO figures, and on the Protocol 566 limits it uses 194 m³/yr. Basin residents of Turkmenistan, Uzbekistan and Tajikistan use 3,841, 1,824 and 1,390 m³/yr respectively.

Drought has become more frequent across the whole catchment, not only in Afghanistan. In the Afghan part, SPI-12 was at or below −1 in 26.3% of months during 2001–2025, against 4.6% in 1981–2000 and 25.3% in 1950–1970. The other riparian parts show 25.7–32.0% for 2001–2025. CHIRPS agrees on the recent droughts. Its 1981–2000 values are implausibly dry in the Afghan mountains, and we do not use them.

### 4.8 Long-term trends
Annual flow at Kerki fell by 11.5% per decade over the 33 complete years between 1936 and 1985 (p < 0.001; Table 9). Kerki is not a natural-flow gauge: the decline coincides with irrigation expansion upstream and with the Nurek reservoir from 1972. Near-natural headwater gauges show no significant change. The Gunt at Khorog fell 1.1% per decade over 1940–2020 (p = 0.14), and the Kafirnigan at Tartki fell 0.2% per decade over 1934–1991 (p = 0.86). The observed decline at Kerki is therefore more consistent with withdrawals than with a fall in the water generated, although proving this needs naturalised flow data. ERA5-Land shows no long-term trend in generation over 1951–2025 (−0.4% per decade, p = 0.78). Within that record it shows a rise over 1951–1990 and a significant decline over 1991–2025 (−11.4% per decade). CHIRPS precipitation does not confirm the recent decline, and its end years are drought years, so we treat it as provisional.

**Table 9.** Trends in annual flow and generation (Sen's slope; Mann–Kendall p).

| Series | Period | Mean (km³/yr) | % per decade | p |
|---|---|---|---|---|
| Kerki, observed (not naturalised) | 1936–1985 (33 yr) | 53.4 | −11.5 | <0.001 |
| Gunt, Khorog | 1940–2020 | 3.26 | −1.1 | 0.14 |
| Kafirnigan, Tartki | 1934–1991 | 5.14 | −0.2 | 0.86 |
| Vakhsh (upper) | 1937–1992 | 10.1 | −2.3 | 0.09 |
| ERA5-Land generation, Kerki | 1951–2025 | 77.9 | −0.4 | 0.78 |
| ERA5-Land generation, Kerki | 1991–2025 | 77.5 | −11.4 | 0.002 |
| ERA5-Land generation, Afghan part | 1991–2025 | 25.7 | −14.8 | <0.001 |
| CHIRPS precipitation, Kerki | 1991–2025 | 100 | −3.2 | 0.19 |

### 4.9 The "9 km³" entitlement
Several sources state that the 1946 Soviet–Afghan agreement entitled Afghanistan to up to 9 km³/yr from the Panj or the Amu: FAO (2012), Zonn et al. (2018) and Ilkhamov (2023). We read the 1946 Frontier Agreement in its English and Russian texts, including its protocol and exchanges of notes. Its only water provisions concern the Kushka and a dam on the Murghab, and it contains no quantity for the Amu Darya. The 1958 Treaty on the regime of the frontier provides for "free use of frontier waters up to the frontier line" (Art. 8). It leaves questions of water use to "special agreements" (Art. 16), and also contains no quantity. A protocol of 25 June 1958 on joint works in the frontier section is cited by Ahmad and Wasiq (2004), but we could not locate its text.

The earliest source of the figure we traced is Favre and Kamal (2004), who cite an unpublished thesis that we could not open (Votrin, 2003, as cited in Favre & Kamal, 2004). Favre and Kamal also attribute to the 1946 agreement provisions that appear in the 1958 treaty. Zonn et al. (2018) add that in 1977 the Soviet side offered 6 km³/yr and Kabul sought 9, without a source. Horsman (2008) and Ahmad and Wasiq (2004) both state that the frontier agreements did not set water quotas. Ahmad and Wasiq's own "9 bcm" is total northern Afghan water use, a different quantity, which may explain how the figure entered circulation. We therefore treat the 9 km³ entitlement as unverified and do not use it.

## 5. Discussion
The main result is a reconciliation rather than a new number. Afghanistan's share of generation above Kerki, corrected against gauges, is 26.8–32.3%. That sits inside the cluster of generation-based figures published since 1992. The lower published figures do not contradict it so much as measure something else. They are consistent with it if the Afghan bank of the Panj is counted with the Panj. Whether that is in fact how the regional tables were built is the question this study cannot close without the SIC ICWC source tables. The answer matters more than any further refinement of the gridded products. It decides whether roughly 10 km³/yr of water from Afghan territory is accounted to Afghanistan or to the border river.

The product comparison carries a methodological lesson for sparsely gauged mountain basins. A plausible-looking share can come from a product that loses most of the water. Here the high Afghan shares in TerraClimate, FLDAS and the P − ET balances arose because those products miss runoff in the Pamir and Alai, which inflates every other country's share. Correction against even old gauges removed most of that spread. The same check would have been useful in earlier studies that quote a single product's split.

For water use, our numbers sharpen an existing picture rather than overturn it. Afghan withdrawals from the Amu system have been small relative to Afghan generation for decades. The satellite estimate adds a dated and reproducible baseline against which future Qosh Tepa operation can be measured. The canal record shows rapid construction from 2022 to 2025, water confined to the first 70 km, and no irrigation signal near the canal by the end of the 2026 season. The canal's future withdrawal depends on unbuilt distribution works, soils, cropping and canal losses, none of which imagery at this resolution constrains. The offset analysis suggests that the lower design cases could in principle be balanced by lining and a sustained gain in downstream efficiency. Full development could not, under the assumptions we tested.

The allocation scenarios should be read as a map of sensitivities, not a recommendation. Using the corrected contribution instead of the FAO figure matters most under weightings that emphasise contribution. Under equal or random weights it shifts Afghanistan's share by about 2 points. The factors that dominate the range are existing use and basin population, which pull in opposite directions. This is where the legal argument lies, and no hydrological correction will settle it.

The trend analysis matters for the period over which any allocation is defined. Headwater gauges and the 75-year reanalysis show no long-term decline in water generated, while the observed decline at Kerki before 1985 is consistent with upstream use. The post-1991 decline in ERA5-Land, which is not confirmed by CHIRPS, is the item most in need of independent observation.

## 6. Limitations
The analysis is uncalibrated in the full sense. Our corrections use annual gauge ratios from the 1950s to about 1992 and assume they hold for 1991–2020. No Panj, Afghan tributary or post-1985 Kerki record was available to test that assumption. The Afghan bank of the Panj outside the Kokcha is ungauged, and its volume rests on proxy transfer. The observed Panj difference rests on five common years. No product includes glacier storage change. If part of the gauged Tajik flow comes from glacier mass loss, renewable Tajik generation is somewhat lower than the gauges imply; we have not quantified this. The gauges themselves are not naturalised.

The irrigated-area proxy has not been validated in the field or against high-resolution imagery. The allocation weights are illustrative, and the list of provinces served by the Amu is our assumption. The lined loss, return flow and recoverable fraction in the Qosh Tepa model are assumptions, and the model treats annual volumes only. ERA5-Land before 1979 and CHIRPS in high mountains are both inhomogeneous. Finally, Karim et al. (2024) remain unreconciled.

## 7. Conclusions
Open reanalysis, corrected against historical gauges, puts Afghanistan's share of Amu Darya flow generation above Kerki at 26.8–32.3%, or 19.6–22.3 km³/yr, for 1991–2020. Products that place it at 40–60% fail validation in the Tajik mountains and should not be cited as estimates. The published figure of about 15% is reproduced only if water generated on the Afghan bank of the Panj is booked to the Panj. That is a testable hypothesis, not a finding. Afghan withdrawals are 9–27% of Afghan generation. Downstream efficiency gains plus lining could in principle offset the lower Qosh Tepa design cases but not full development, and illustrative allocations range from 3% to 32% depending almost entirely on the weight given to existing use and population. The often-quoted 9 km³/yr Soviet-era entitlement does not appear in the 1946 or 1958 frontier texts.

The open questions could be settled with material that already exists. The SIC ICWC flow-formation tables would show how the Panj is booked. Post-1992 records from the Panj and the Afghan tributaries would test whether the gauge-era corrections still hold. A like-for-like run on the Karim et al. (2024) domain would explain the gap of 14.4–20.6 percentage points, and the text of the 25 June 1958 protocol would close the question of the 9 km³.

To our knowledge, in the sources searched (Scite, OpenAlex and web search, December 2026), this is the first open, code-published country attribution of runoff generation for the whole catchment above Kerki that is tested against gauges and reconciled with the published range.

## CRediT authorship contribution statement
**Sabawoon Nezami:** Conceptualization, Methodology, Software, Formal analysis, Investigation, Data curation, Writing – original draft, Writing – review & editing, Visualization. [Author to confirm roles; see the AI-use declaration below.]

## Declaration of competing interest
The author declares no competing interests.

## Declaration of generative AI and AI-assisted technologies in the research and writing process
During this work the author used an AI assistant [name and version to be added by the author] to write and run analysis code (Google Earth Engine and Python), search and summarise the literature, compile data tables, and draft the manuscript text. The author reviewed and verified the analysis, the numbers and every reference, edited the text, and takes full responsibility for the content of the publication. No AI tool is listed as an author. [Author: complete the verification before submission; see reports/drafts/reference_checklist.md.]

## Funding
[Author to confirm. If true: "This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."]

## Data availability
Code, processed tables and run logs will be deposited at Zenodo [DOI to be added on deposit]. Input datasets are public and are cited with their identifiers. Raw literature files and third-party data whose licences restrict redistribution are not included.

## Acknowledgements
[None / to be added by the author.]

## References
Abatzoglou, J. T., Dobrowski, S. Z., Parks, S. A., & Hegewisch, K. C. (2018). TerraClimate, a high-resolution global dataset of monthly climate and climatic water balance from 1958–2015. *Scientific Data*, *5*, Article 170191. https://doi.org/10.1038/sdata.2017.191

Ahmad, M., & Wasiq, M. (2004). *Water resource development in northern Afghanistan and its implications for Amu Darya basin* (World Bank Working Paper No. 36). World Bank. https://doi.org/10.1596/0-8213-5890-1

Bamgboye, T. T., Baubekova, A., Adenbayev, B., Umirzakov, G., & Haghighi, A. T. (2026). From water stress to livelihood stress: Agricultural decline and migration risks in the lower Amu Darya basin under climate change and the Qosh Tepa Canal. *Environmental Research Communications*, *8*(11), Article 115003. https://doi.org/10.1088/2515-7620/aebaf3

Beck, H. E., Vergopolan, N., Pan, M., Levizzani, V., van Dijk, A. I. J. M., Weedon, G. P., Brocca, L., Pappenberger, F., Huffman, G. J., & Wood, E. F. (2017). Global-scale evaluation of 22 precipitation datasets using gauge observations and hydrological modeling. *Hydrology and Earth System Sciences*, *21*(12), 6201–6217. https://doi.org/10.5194/hess-21-6201-2017

Bodo, B. (2000). *Monthly discharges for rivers and streams of the former Soviet Union* [Data set]. NSF National Center for Atmospheric Research. https://doi.org/10.5065/1SJK-Y197

Crosslin, E. L. (2025). *Monitoring the Qosh Tepa Canal project: A geospatial timeline of Taliban water diversion* [Honors thesis, University of South Dakota]. https://red.library.usd.edu/honors-thesis/384

Didan, K. (2021). *MODIS/Terra vegetation indices 16-day L3 global 250m SIN grid V061* [Data set]. NASA Land Processes Distributed Active Archive Center. https://doi.org/10.5067/MODIS/MOD13Q1.061

Faizee, M. H., Faqiryar, J. N., Mohamed, Y., & Sehring, J. (2026). *The Qosh Tepa Canal: Implications for Amu Darya hydrology and regional hydropolitics*. Water, Peace and Security. https://www.cawater-info.net/afghanistan/pdf/faizee-et-al.pdf

Favre, R., & Kamal, G. M. (2004). *Watershed atlas of Afghanistan* (Part III). https://www.cawater-info.net/afghanistan/pdf/afg_wat_atlas_part_3.pdf

Food and Agriculture Organization of the United Nations. (2012). *Irrigation in Central Asia in figures: AQUASTAT survey 2012* (Aral Sea transboundary river basin overview). FAO. https://openknowledge.fao.org/server/api/core/bitstreams/8531eff7-f8d7-46ce-a644-168ea15ab5a5/content

Friedl, M., & Sulla-Menashe, D. (2022). *MODIS/Terra+Aqua land cover type yearly L3 global 500m SIN grid V061* [Data set]. NASA Land Processes Distributed Active Archive Center. https://doi.org/10.5067/MODIS/MCD12Q1.061

Frontier Agreement (with protocol and exchange of notes), Afghanistan–Union of Soviet Socialist Republics, 13 June 1946. *United Nations Treaty Series*, *31*, No. 476. https://www.cawater-info.net/bk/water_law/pdf/afghanistan_ussr_1946_en.pdf

Funk, C., Peterson, P., Landsfeld, M., Pedreros, D., Verdin, J., Shukla, S., Husak, G., Rowland, J., Harrison, L., Hoell, A., & Michaelsen, J. (2015). The climate hazards infrared precipitation with stations—A new environmental record for monitoring extremes. *Scientific Data*, *2*, Article 150066. https://doi.org/10.1038/sdata.2015.66

Gari, Y., Block, P., Assefa, G., Mekonnen, M., & Tilahun, S. A. (2020). Quantifying the United Nations' Watercourse Convention indicators to inform equitable transboundary river sharing: Application to the Nile River Basin. *Water*, *12*(9), Article 2499. https://doi.org/10.3390/w12092499

Gari, Y., Block, P., Steenhuis, T. S., Mekonnen, M., Assefa, G., Ephrem, A. K., Bayissa, Y., & Tilahun, S. A. (2023). Developing an approach for equitable and reasonable utilization of international rivers: The Nile River. *Water*, *15*(24), Article 4312. https://doi.org/10.3390/w15244312

Horsman, S. (2008). Afghanistan and transboundary water management on the Amu Darya: A political history. In *Central Asian waters* (Water & Development Publications). Helsinki University of Technology. https://www.cawater-info.net/afghanistan/pdf/horsman.pdf

Ilkhamov, A. (2023, November 14). *Implications for Uzbekistan's water supply of Qosh Tepa canal construction in Afghanistan*. https://www.cawater-info.net/afghanistan/pdf/ikhamov_e.pdf

Integrated Food Security Phase Classification. (2025). *Afghanistan: Acute food insecurity analysis, September 2025 – September 2026* (published 16 December 2025). https://fscluster.org/sites/default/files/2025-12/IPC_Afghanistan_Acute_Food_Insecurity_Sept2025_Sept2026_Report.pdf

Kamil, I. (2021). Afghanistan, the Amu Darya Basin and regional treaties. *Chinese Journal of Environmental Law*, *5*(1), 37–62. https://doi.org/10.1163/24686042-12340063

Karim, F., Penton, D., Aryal, S., Wahid, S. M., Chen, Y., Taylor, P., & Cuddy, S. (2024). Large scale water yield assessment for sparsely monitored river basins: A case study for Afghanistan. *PLOS Water*, *3*(4), Article e0000165. https://doi.org/10.1371/journal.pwat.0000165

Klemm, W., & Shobair, S. S. (2010). *The Afghan part of Amu Darya Basin: Impact of irrigation in northern Afghanistan on water use in the Amu Darya Basin*. FAO Investment Centre / UNECE-SPECA. https://www.cawater-info.net/afghanistan/pdf/klemm-shobair.pdf

Kuchins, A. C., Aidarkhanova, E., Sadid, N., & Barakzai, Z. (2024). *Afghanistan's Qoshtepa Canal and water security in Central Asia*. Center for the National Interest. https://cftni.org/wp-content/uploads/2024/11/2024-11-26-CFTNI-Afghanistans-qoshtepa-canal-and-water-security-in-central-asia.pdf

Lehner, B., & Grill, G. (2013). Global river hydrography and network routing: Baseline data and new approaches to study the world's large river systems. *Hydrological Processes*, *27*(15), 2171–2186. https://doi.org/10.1002/hyp.9740

Mann, H. B. (1945). Nonparametric tests against trend. *Econometrica*, *13*(3), 245–259. https://doi.org/10.2307/1907187

Marti, B., Yakovlev, A., Karger, D. N., Ragettli, S., Zhumabaev, A., Wakil, A. W., & Siegfried, T. (2023). CA-discharge: Geo-located discharge time series for mountainous rivers in Central Asia. *Scientific Data*, *10*(1). https://doi.org/10.1038/s41597-023-02474-8

McKee, T. B., Doesken, N. J., & Kleist, J. (1993). The relationship of drought frequency and duration to time scales. In *Proceedings of the 8th Conference on Applied Climatology* (pp. 179–184). American Meteorological Society.

McNally, A., Arsenault, K., Kumar, S., Shukla, S., Peterson, P., Wang, S., Funk, C., Peters-Lidard, C. D., & Verdin, J. P. (2017). A land data assimilation system for sub-Saharan Africa food and water security applications. *Scientific Data*, *4*, Article 170012. https://doi.org/10.1038/sdata.2017.12

Mu, Q., Zhao, M., & Running, S. W. (2011). Improvements to a MODIS global terrestrial evapotranspiration algorithm. *Remote Sensing of Environment*, *115*(8), 1781–1800. https://doi.org/10.1016/j.rse.2011.02.019

Muñoz-Sabater, J., Dutra, E., Agustí-Panareda, A., Albergel, C., Arduini, G., Balsamo, G., Boussetta, S., Choulga, M., Harrigan, S., Hersbach, H., Martens, B., Miralles, D. G., Piles, M., Rodríguez-Fernández, N. J., Zsoter, E., Buontempo, C., & Thépaut, J.-N. (2021). ERA5-Land: A state-of-the-art global reanalysis dataset for land applications. *Earth System Science Data*, *13*(9), 4349–4383. https://doi.org/10.5194/essd-13-4349-2021

Nathan Associates, & Louis Berger International. (1992). *Afghanistan water constraints overview analysis: Final report*. https://doi.org/10.2458/azu_acku_pamphlet_hd1698_a3_a34_1992

Olson, S. A., & Williams-Sether, T. (2010). *Streamflow characteristics at streamgages in northern Afghanistan and selected locations* (U.S. Geological Survey Data Series 529). U.S. Geological Survey. https://doi.org/10.3133/ds529

Overland, I., Jalilov, S., & Vakulchuk, R. (2025). Afghanistan's Qosh Tepa irrigation project: Implications for transboundary water management in Central Asia. *Environmental Research: Water*, *1*(4), Article 043001. https://doi.org/10.1088/3033-4942/ae36ca

Pekel, J.-F., Cottam, A., Gorelick, N., & Belward, A. S. (2016). High-resolution mapping of global surface water and its long-term changes. *Nature*, *540*(7633), 418–422. https://doi.org/10.1038/nature20584

Rodell, M., Houser, P. R., Jambor, U., Gottschalck, J., Mitchell, K., Meng, C.-J., Arsenault, K., Cosgrove, B., Radakovich, J., Bosilovich, M., Entin, J. K., Walker, J. P., Lohmann, D., & Toll, D. (2004). The Global Land Data Assimilation System. *Bulletin of the American Meteorological Society*, *85*(3), 381–394. https://doi.org/10.1175/BAMS-85-3-381

Schiavina, M., Freire, S., & MacManus, K. (2023). *GHS-POP R2023A – GHS population grid multitemporal (1975–2030)* [Data set]. European Commission, Joint Research Centre. https://doi.org/10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE

Sen, P. K. (1968). Estimates of the regression coefficient based on Kendall's tau. *Journal of the American Statistical Association*, *63*(324), 1379–1389. https://doi.org/10.1080/01621459.1968.10480934

Sorokin, A. G. (2016). *PEER research report 2.1: ASBmm adjustment* [Report]. Scientific Information Center of the Interstate Commission for Water Coordination. https://cawater-info.net/projects/peer-amudarya/pdf/report_2-1-1_en.pdf

Teluguntla, P., Thenkabail, P., Xiong, J., Gumma, M., Giri, C., Milesi, C., Ozdogan, M., Congalton, R., Tilton, J., Sankey, T., Massey, R., Phalke, A., & Yadav, K. (2016). *NASA Making Earth System Data Records for Use in Research Environments (MEaSUREs) Global Food Security Support Analysis Data (GFSAD) crop mask 2010 global 1 km V001* [Data set]. NASA Land Processes Distributed Active Archive Center. https://doi.org/10.5067/MEaSUREs/GFSAD/GFSAD1KCM.001

Törnqvist, R., & Jarsjö, J. (2012). Water savings through improved irrigation techniques: Basin-scale quantification in semi-arid environments. *Water Resources Management*, *26*(4), 949–962. https://doi.org/10.1007/s11269-011-9819-9

Treaty (with annexes and Protocols) concerning the regime of the Soviet–Afghan state frontier, Union of Soviet Socialist Republics–Afghanistan, 18 January 1958. *United Nations Treaty Series*, No. 4655. https://www.cawater-info.net/bk/water_law/pdf/afghanistan_ussr_1958_en.pdf

U.S. Department of State, Office of the Geographer. (2017). *Large Scale International Boundaries (LSIB), simplified* [Data set]. Accessed via Google Earth Engine (USDOS/LSIB_SIMPLE/2017). https://developers.google.com/earth-engine/datasets/catalog/USDOS_LSIB_SIMPLE_2017

United Nations. (1997). *Convention on the Law of the Non-navigational Uses of International Watercourses*. https://legal.un.org/ilc/texts/instruments/english/conventions/8_3_1997.pdf

Wegerich, K. (2008). Hydro-hegemony in the Amu Darya Basin. *Water Policy*, *10*(S2), 71–88. https://doi.org/10.2166/wp.2008.208

World Bank. (2026). *World Development Indicators* (ER.H2O.INTR.K3, ER.H2O.FWST.ZS, SN.ITK.DEFC.ZS, SP.POP.TOTL; last updated 11 November 2026) [Data set]. https://api.worldbank.org/v2/

Yue, S., & Wang, C. (2004). The Mann-Kendall test modified by effective sample size to detect trend in serially correlated hydrological series. *Water Resources Management*, *18*(3), 201–218. https://doi.org/10.1023/B:WARM.0000043140.61082.60

Zhang, Y., Kong, D., Gan, R., Chiew, F. H. S., McVicar, T. R., Zhang, Q., & Yang, Y. (2019). Coupled estimation of 500 m and 8-day resolution global evapotranspiration and gross primary production in 2002–2017. *Remote Sensing of Environment*, *222*, 165–182. https://doi.org/10.1016/j.rse.2018.12.031

Zonn, I. S., Zhiltsov, S. S., Semenov, A. V., & Kostianoy, A. G. (2018). Vodnaya politika Afganistana v Tsentral'noi Azii [Water policy of Afghanistan in Central Asia]. *Vestnik Moskovskogo universiteta imeni S. Yu. Vitte*, *3*(26), 54–66. https://vestnik-muiv.ru/upload/iblock/496/496b06294b77a827197b5dd5309af951.pdf
