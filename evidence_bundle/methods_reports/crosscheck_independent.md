# AMU-2026 REM-8: independent cross-check of the Afghan share at Kerki (SCREENING, uncalibrated) - 2026-12-06

**Status: SCREENING.** All volumes are modelled or remotely sensed runoff *generation* (or P - ET balances), reduced over
HydroBASINS catchments. Nothing here is calibrated natural discharge, and nothing has been peer reviewed. The gauge data end
in 1978 (Afghanistan) or about 1992 (Panj main stem), so every "correction" assumes the 1960s-1980s model-to-gauge ratio still
applies in 1991-2020. Scripts: `src/crosscheck_gee.py` (Earth Engine), `src/crosscheck_analyze.py` (pandas). Outputs:
`data/processed/crosscheck/`. Run log: `logs/crosscheck_run_log.md`.

## 1. Question and starting point
At Kerki, 1991-2020, Balkh/Khulm excluded: ERA5-Land gives Afghanistan 25.51 km3 (32.6 %), TerraClimate 28.71 km3 (50.4 %).
FAO AQUASTAT (2012, Table 3 and text, PDF re-read this run) gives 11.7 of 78.46 km3 (14.9 %). The AQUASTAT text says the 11.7 km3
excludes "1.9 km3 of the northern basin, which mainly evaporates before reaching the Amu Darya", and that the five-state
allocations "include the flow of 11.7 km3/year, which is measured at Kerki station". The 78.46 km3 denominator is the whole
Amu basin, including 3.09 km3 of the Zeravshan and the Uzbek/Turkmen rivers below Kerki. AQUASTAT does not say how the flow of
the border river Panj is split between its banks.

## 2. Data and methods
### 2.1 Datasets (all read in Earth Engine; dataset DOIs in BIBLIOGRAPHY.md)
| Short name | EE asset | Variable used | Native grid | Years reduced | Licence / terms |
|---|---|---|---|---|---|
| ERA5-Land | ECMWF/ERA5_LAND/MONTHLY_AGGR | runoff_sum; total_precipitation_sum; snowmelt_sum | 0.1 deg | 1951-2025 (snowmelt 1991-2020) | Copernicus licence (as gates 4-9) |
| TerraClimate | IDAHO_EPSCOR/TERRACLIMATE | ro (mm) | 1/24 deg | 1958-2024 | CC0 per EE catalogue (as before) |
| FLDAS (new) | NASA/FLDAS/NOAH01/C/GL/M/V001 | Qs_tavg + Qsb_tavg (kg m-2 s-1 x seconds in month) | 0.1 deg | 1982-2025 | NASA open data |
| GLDAS-2.0 Noah (new) | NASA/GLDAS/V20/NOAH/G025/T3H | Qs_acc + Qsb_acc (kg m-2 per 3 h, summed) | 0.25 deg | 1950-2014 | NASA open data |
| GLDAS-2.1 Noah (new) | NASA/GLDAS/V021/NOAH/G025/T3H | Qs_acc + Qsb_acc | 0.25 deg | 2001-2025 (2000 incomplete) | NASA open data |
| GLDAS-2.2 CLSM GRACE-DA (new) | NASA/GLDAS/V022/CLSM/G025/DA1D | Qs_tavg + Qsb_tavg (x 86400) | 0.25 deg | 2004-2025 | NASA open data |
| CHIRPS (new) | UCSB-CHG/CHIRPS/PENTAD | precipitation | 0.05 deg | 1981-2025 | public domain per CHG / EE catalogue |
| MOD16A2GF v061 (new) | MODIS/061/MOD16A2GF | ET x 0.1 (fill >= 32700 masked) | 500 m (reduced at 1 km) | 2001-2025 | NASA open data |
| PML-V2.2a (new) | projects/pml_evapotranspiration/PML/OUTPUT/PML_V22a | ET x 0.01 mm/d x days in composite | 500 m (reduced at 1 km) | 2001-2024 | publisher dataset (Large Scale Hydrology Lab) on EE; values only, no redistribution of rasters |
| MOD10A1 v061 (new) | MODIS/061/MOD10A1 | NDSI_Snow_Cover 0-100 (flags >100 masked) / 100, annual mean of valid days | 500 m (reduced at 1 km) | 2002-2020 (2001 incomplete) | NASA open data |

Water balances: **CHIRPS-MOD16** and **CHIRPS-PML22** = CHIRPS P minus ET, annual, 2001-2020. Both ET products mask some
pixels (MOD16: barren, snow and ice, e.g. 41 % of the Tajik part and 21 % of the Afghan part in 2010; PML: 8 % and 2 %). Masked
pixels count as ET = 0, so P - ET is an upper bound there. CHIRPS is known to under-catch high-mountain snowfall.

### 2.2 Regions (85, built server-side; areas in `region_areas.json`)
LSIB-2017 country parts of the HydroBASINS-08 Kerki catchment, which are the same as in gates 4-6, plus the Balkh/Khulm subtree
(14,547 km2). We also used all HydroBASINS-12 gauge catchments from gates 7-9, and bank splits (gauge catchment x LSIB
Afghanistan/Tajikistan) for Nizhniy Pyandzh 17047, Khirmandzho 17045, Shidz, Ishkashim, Verkhneamudarinsky and Kokcha-Khojaghar.
Afghan components were derived by subtraction:
| Component | Definition | Area km2 |
|---|---|---|
| AFG excl. Balkh/Khulm | Kerki AFG part - BK subtree | 121,023 |
| AFG Kokcha | Kokcha at Khojaghar catchment | 20,920 |
| AFG Panj bank, non-Kokcha | (Nizhniy Pyandzh x AFG) - Kokcha | 29,419 |
| AFG Kunduz | Kunduz at Kulukh Tepa catchment | 37,759 |
| AFG rest | remainder (Amu-side lowland, e.g. Dasht-i-Shortepa, lower Kunduz plain) | 32,915 |
| TJK Panj bank | Nizhniy Pyandzh x TJK | 65,167 |
Nizhniy Pyandzh x AFG (50,349) + Kunduz (37,759) = 88,108 km2. That is within 3 % of the 90,693 km2 "actively drained"
figure quoted from UNECE/FAO (2010), which is still unverified: unece.org returned a Cloudflare 403 challenge to curl this run.
The HydroBASINS subtractions mix level-12 and level-8 boundaries, so the components carry small edge errors (`NP_other` is
0.0-0.15 km3).

### 2.3 Reduction
One job = one dataset x one calendar year. The annual sum image (m of water) x pixelArea is summed per region on the native grid
(fractional pixels), or at 1 km for the 500 m MODIS/PML products. That gave 518 annual jobs with 5-minute request deadlines and
up to 5 retries; none failed or needed a retry. Completeness checks: GLDAS-2.1 2000 (2,927 of 2,928 images) and MOD10A1 2001 (348
days) were dropped. Validation uses annual volumes over complete calendar years shared with the observed record (CA-discharge
Zenodo 8147591 / USGS DS 529; UNH/NEESPI), so there is no monthly skill score for the new products.

## 3. Results: Kerki split by dataset (km3/yr, Balkh/Khulm excluded)
| Dataset | Years | Total | AFG | AFG % | TJK | TJK % | Kokcha | Kunduz | AFG Panj non-Kokcha | AFG rest | Total / ERA5-L same yrs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ERA5-Land | 1991-2020 (30) | 78.38 | 25.51 | 32.5 | 46.02 | 58.7 | 6.15 | 4.92 | 12.45 | 1.99 | 1.00 |
| TerraClimate | 1991-2020 (30) | 57.01 | 28.71 | 50.4 | 24.35 | 42.7 | 7.42 | 12.38 | 5.60 | 3.31 | 0.73 |
| FLDAS | 1991-2020 (30) | 20.35 | 10.85 | 53.3 | 7.98 | 39.2 | 3.12 | 3.39 | 3.25 | 1.08 | 0.26 |
| GLDAS-2.0 | 1991-2014 (24) | 51.05 | 21.11 | 41.3 | 25.87 | 50.7 | 5.74 | 6.15 | 6.88 | 2.33 | 0.64 |
| GLDAS-2.1 | 2001-2020 (20) | 43.44 | 17.45 | 40.2 | 21.99 | 50.6 | 4.29 | 4.24 | 6.47 | 2.45 | 0.59 |
| GLDAS-2.2 CLSM-DA | 2004-2020 (17) | 5.18 | 2.12 | 40.9 | 2.64 | 50.9 | 0.54 | 0.71 | 0.56 | 0.31 | 0.07 |
| CHIRPS - MOD16 | 2001-2020 (20) | 39.81 | 22.09 | 55.5 | 14.70 | 36.9 | 3.86 | 7.60 | 5.28 | 5.36 | 0.54 |
| CHIRPS - PML22 | 2001-2020 (20) | 32.50 | 19.39 | 59.7 | 11.09 | 34.1 | 4.09 | 6.79 | 5.21 | 3.31 | 0.44 |
The ERA5-Land row reproduces gate 7-9 (25.51 km3, 32.6 %), which checks the new region set against the old one.
Raw shares range from 32.5 % to 59.7 %, but every product except ERA5-Land loses 25-93 % of the total. These raw shares are not
comparable until the gauges are used.

## 4. Validation (model / observed annual volume, complete shared years; full table `validation_ratios_by_dataset_screening.csv`)
| Gauge | Obs years | ERA5-L | GLDAS-2.0 | TerraClimate | FLDAS | GLDAS-2.1 | GLDAS-2.2 | CHIRPS-MOD16 | CHIRPS-PML22 |
|---|---|---|---|---|---|---|---|---|---|
| Panj - Khirmandzho 17045 (AFG+TJK) | 12 (FLDAS 6) | 1.07 | 0.71 | 0.48 | 0.20 | - | - | - | - |
| Panj - Nizhniy Pyandzh 17047 (AFG+TJK) | 14 (FLDAS 6) | 1.26 | 0.91 | 0.78 | 0.25 | - | - | - | - |
| Panj - Shidz (NEESPI) | 15 | 0.97 | 0.96 | 0.52 | 0.18 | - | - | - | - |
| Panj - Ishkashim (NEESPI) | 8 | 0.85 | 0.93 | 0.52 | 0.24 | - | - | - | - |
| Gunt - Khorog 17050 (TJK) | 20-67 | 1.15 | 1.37 | 0.69 | 0.33 | 1.12 | 0.09 | 0.70 | 0.57 |
| Vakhsh - Tutkaul 17089 (TJK+KGZ) | 9-45 | 1.02 | 0.46 | 0.50 | 0.17 | 0.27 | 0.05 | 0.05 | 0.19 |
| Kafirnigan - Tartki 17137 (TJK) | 10-42 | 1.15 | 0.26 | 0.33 | 0.17 | - | - | - | - |
| Kokcha - Khojaghar (AFG) | 14 | 1.08 | 0.96 | 1.26 | - | - | - | - | - |
| Kokcha - Keshem (AFG) | 8 | 0.99 | 0.93 | 1.18 | - | - | - | - | - |
| Kunduz - Gerdab (AFG) | 14 | 1.36 | 1.70 | 3.45 | - | - | - | - | - |
| Taloqan - Pul-i-Chugha (AFG) | 14 | 1.17 | 1.17 | 2.53 | - | - | - | - | - |
| Kunduz - Kulukh Tepa (AFG, near mouth) | 13 | 1.54 | 1.82 | 3.69 | - | - | - | - | - |
| Amu - Kerki (NEESPI, not naturalised) | 4-31 | 1.45 | 0.96 | 1.09 | 0.39 | - | - | - | - |
"-" means no overlap: FLDAS starts 1982, and GLDAS-2.1/2.2 and the P - ET balances start 2000-2004, after the Afghan record ends
(1978).
* **No new product validates as well as ERA5-Land.** GLDAS-2.0 is the only new product that overlaps the Afghan gauges. It is
  close at Kokcha and the upper Panj (0.91-0.96) but underestimates the Vakhsh and Kafirnigan (0.26-0.59) and overestimates
  Kunduz (1.17-1.82). That is the same pattern as TerraClimate, only milder.
* **FLDAS (0.17-0.39) and GLDAS-2.2 CLSM-DA (0.05-0.09) are far too low** for volumes here. A point check at 71.5E 37.5N, 2010,
  gave GLDAS-2.2 Qs 52 mm, Qsb 0 and Evap 616 mm, against GLDAS-2.1 Qs+Qsb 278 mm, so the low values are in the product as served,
  not a unit slip. Their bank and country *ratios* are used only as proxies.
* **CHIRPS - ET** falls apart in the Vakhsh/Alai (0.05-0.19) because CHIRPS under-catches high-altitude snowfall.
* Every product that misses the Tajik mountains gets a *higher* Afghan share. That is why the raw shares in section 3 rise as
  product quality falls.

## 5. Kunduz (goal 2): ERA5-Land and other products against the Kunduz gauges
ERA5-Land model/observed ratios: Dash-i-Safed 1.03, Andarab-Doshi 0.85, Farkhar 0.97, Pul-i-Konda Sang 1.22, Pul-i-Khumri 1.26,
Bangi Bridge 1.12, Pul-i-Chugha 1.17, Baghlan 1.37, Gerdab 1.36, Char Dara 1.68, Kulukh Tepa 1.54. The ratio grows downstream
through the irrigated valleys (Pul-i-Khumri/Baghlan/Kunduz). That pattern fits observed flow being depleted by use, not only a
generation bias. Scenarios (`kunduz_correction_scenarios_screening.csv`), using ERA5-Land Kunduz generation 1991-2020 of 4.92 km3:
| Scenario | Ratio used | ERA5-L corrected | GLDAS-2.0 corrected (6.15 raw) | TerraClimate corrected (12.38 raw) |
|---|---|---|---|---|
| K1 headwater gauges (median Dash-i-Safed / Pul-i-Konda Sang / Doshi) | 1.03 | 4.75 | 3.69 (r 1.67) | 4.55 (r 2.72) |
| K2 upper basin (Gerdab + Pul-i-Chugha, ~88 % of basin) | 1.27 | 3.88 | 4.28 (r 1.44) | 4.14 (r 2.99) |
| K3 flow at mouth (Kulukh Tepa; includes consumption) | 1.54 | 3.20 | 3.39 | 3.36 |
The three products converge after correction: Kunduz generation is about 3.7-4.8 km3/yr, and flow at the mouth about 3.2-3.4.
The ERA5-Land Kunduz overestimate is modest (3-27 % as a generation bias). The large overestimate is TerraClimate's (2.7-3.7x).
Correcting Kunduz in ERA5-Land moves the Afghan share by only about 0.2-1 point.

## 6. Panj banks (goal 3)
Observed: Nizhniy Pyandzh minus Kokcha-Khojaghar = **26.83 km3/yr** over the only 5 years both have complete data (1965-1978).
Over all years, 32.32 - 6.23 = 26.1. The AFG share of that non-Kokcha catchment (29,419 of 95,673 km2 = 31 % of the area) by
proxy, 1991-2020 means:
| Proxy | AFG share of NP non-Kokcha | AFG non-Kokcha, obs-apportioned (km3) |
|---|---|---|
| ERA5-Land runoff | 0.380 | 10.20 |
| ERA5-Land precipitation | 0.359 | 9.64 |
| ERA5-Land snowmelt | 0.364 | 9.77 |
| CHIRPS precipitation | 0.383 | 10.28 |
| MOD10A1 mean snow-cover area (2002-2020) | 0.343 | 9.20 |
| GLDAS-2.0 / 2.1 / 2.2 runoff | 0.295 / 0.338 / 0.301 | 7.91 / 9.08 / 8.07 |
| TerraClimate / FLDAS runoff | 0.309 / 0.444 | 8.30 / 11.92 |
| CHIRPS-MOD16 / CHIRPS-PML22 | 0.363 / 0.514 | 9.73 / 13.79 |
| **All 12 proxies** | **median 0.36 (0.30-0.51)** | **median 9.7 (7.9-13.8)** |
**Transferability check** (observed flow per unit proxy at gauges in one country only; `panj_bank_split_screening.csv`): ERA5-Land
runoff gives 0.89 at Gunt-Khorog (TJK) against 0.86-1.01 at Kokcha-Jurm/Khojaghar and Warduj-Baharak (AFG). ERA5-Land snowmelt
gives 0.70 against 0.71-0.81. So neither shows a bank-specific bias larger than about 15 %. Snow-cover area does show one: Afghan
gauges yield 1.2-1.5 km3 per 1,000 km2 of mean snow cover against 0.83 at Gunt, so snow cover alone probably *under*-weights the
Afghan bank.
**Assumptions:** (i) the 1965-1978 observed difference applies to 1991-2020, scaled by each product's own change; (ii) the
Kokcha gauge at Khojaghar captures the whole Kokcha; (iii) Gunt and Kokcha stand for their banks (the Wakhan, Pamir River and
Badakhshan streams are ungauged); (iv) no glacier-storage term, though the Pamir glacier share is larger on the Tajik side; (v)
gauge eras differ from the proxy era. **Result:** the Afghan Panj bank outside the Kokcha produces about **8-14 km3/yr (central
about 10)**, roughly 30-38 % of the non-Kokcha Panj above Nizhniy Pyandzh. ERA5-Land's own 12.45 km3, or 9.9 after the Nizhniy
Pyandzh ratio of 1.26, sits inside that range.

## 7. Reconciliation (goal 4; `reconciliation_screening.csv`, `afghan_share_ranges_screening.csv`)
The steps are sequential, from our raw estimate towards the published definition, for the three products with gauge overlap and
two variants. The order of steps changes how much each one contributes.
* **Variant A:** Kunduz corrected with K1; both Panj banks divided by the Nizhniy Pyandzh ratio.
* **Variant B:** Kunduz corrected with K2; Panj set to observed minus Kokcha, apportioned by bank.
* **Other components:** Kokcha divided by its own ratio, Vakhsh (Tigrovaya Balka catchment) by the Tutkaul ratio, and the other
  non-Afghan land by the Kafirnigan-Tartki ratio.

| Step | ERA5-L A | ERA5-L B | GLDAS-2.0 A/B | TerraClimate A/B | Range | Gap explained (ERA5-L, points) |
|---|---|---|---|---|---|---|
| S0 raw generation | 32.5 % | 32.5 % | 41.3 % | 50.4 % | 32.5-50.4 % | - |
| S1 gauge-based model-bias correction (generation definition) | 32.3 % | 31.6 % | 26.8 / 27.3 % | 28.5 / 28.3 % | **26.8-32.3 %** | 0.2-1.0 (model bias) |
| S2 actively drained area only (drop AFG rest, 32,915 km2) | 30.3 % | 29.6 % | 24.4 / 25.0 % | 25.1 / 25.1 % | 24.4-30.3 % | 2.0 (area) |
| S3 Kunduz as flow at the mouth | 28.7 % | 28.9 % | 24.0 / 24.0 % | 23.8 / 24.3 % | 23.8-28.9 % | 0.7-1.7 (generation vs flow) |
| S4 HYPOTHESIS: Afghan Panj bank (non-Kokcha) not credited to Afghanistan | 13.6 % | 13.4 % | 13.3 / 13.4 % | 13.4 / 12.4 % | 12.4-13.6 % | 15.1-15.5 (bank attribution) |
| Published (AQUASTAT 11.7/78.46) | 14.9 % | | | | | residual +1.3 to +2.5 |
Afghan volumes behind S1 are 19.6-22.3 km3/yr: Kokcha about 5.7-6.0, Kunduz 3.7-4.8, Panj bank non-Kokcha 7.2-10.3, rest
2.0-3.3 (uncorrected). The bias-corrected totals at Kerki are 69-79 km3/yr. That fits the about 75 km3 implied by AQUASTAT for the Kerki
domain (78.46 - 3.09 Zeravshan, minus the rivers below Kerki).

**Reading the table.**
* Gauge-based correction moves the three very different products onto a common range, so the products are no longer the main
  source of disagreement.
* The area definition (about 2 points) and the generation vs flow-at-gauge definition for the Kunduz (about 1-2 points) are
  real but small.
* **For ERA5-Land, the model-bias, area and Kunduz-consumption terms together explain only about 4 of the 17.6 points** between
  32.5 % and 14.9 %. For GLDAS-2.0 and TerraClimate, the gauge correction removes their excess, leaving 24-28 %.
* The only tested factor large enough to close the gap is how the **Afghan bank of the Panj** is counted. If that roughly
  10 km3/yr is credited to the Panj, and so effectively to Tajikistan (the Panj is gauged on the Tajik side), Afghanistan's share
  falls to 12-14 %. That matches the published 14.9 % within 1-2.5 points. Afghanistan would then be counted as Kokcha plus
  Kunduz at their gauges: 5.7 + 3.2 = 8.9-9.4 km3, against the published 11.7.
* **This is a numerical consistency, not evidence of how SIC-ICWC/AQUASTAT built the figure.** The AQUASTAT 2012 text does not
  state the bank attribution. The primary source of the 11.7 km3 (SIC-ICWC "flow formation" tables) has not been read. Until it
  is, the S4 step stays a hypothesis to test, not a finding. It is also possible that our Afghan-bank estimate is too high: that
  bank is ungauged, and the 8-14 km3 rests on transferring proxies.

**Best-estimate range for the Afghan generation share at Kerki, 1991-2020, Balkh/Khulm excluded (SCREENING):**
* Generation over the whole HydroBASINS Afghan area: **about 27-32 %, central about 30 % (19.6-22.3 km3/yr).** The lower end is
  GLDAS-2.0/TerraClimate after large corrections. The upper end is ERA5-Land, the best-validated product.
* Actively drained area only (Panj bank + Kokcha + Kunduz): about 24-30 %.
* Flow-at-gauge accounting with Kunduz consumption removed: about 24-29 %.
* With the Afghan Panj bank counted under the Panj: about 12-14 %, consistent with the published 15 %.

These are not statistical confidence intervals. They are the spread across three gauge-corrected products and two correction
variants. The 1960s-1980s gauge era, the non-naturalised gauges and the absence of glacier storage are not included in the
spread (section 8).

### 7b. Comparison with the full published range (added after REM-11, `reports/quality_benchmark_novelty.md`)
The source figures and definitions below are as summarised in the REM-11 report, with its evidence tags. REM-8 re-read only
AQUASTAT 2012. "Closest REM-8 step" means the step of section 7 whose definition matches the source's definition.

| Source (REM-11 tag) | Published Afghan share | Their definition / domain | Closest REM-8 step | REM-8 value | Agreement |
|---|---|---|---|---|---|
| SIC-ICWC via Faizee et al. 2026 [F, quoted] | 13-15 % | regional "flow formation" split | S4 hypothesis (Afghan Panj bank under the Panj) | 12.4-13.6 % (8.9-9.4 km3) | consistent, only if the bank-attribution hypothesis holds |
| FAO AQUASTAT 2012 [read this run] | 14.9 % (11.7/78.46; +1.9 northern blind rivers excluded) | internal renewable flow per country, whole Amu basin | S4 hypothesis | 12.4-13.6 % (15.5 % if AQUASTAT uses a Kerki-only denominator) | as above |
| Ahmad & Wasiq 2004 [F] | ~16-23 % (12 bcm reaching the Amu to 17 bcm all northern rivers, of ~75) | compiled ICWC/other flow tables; which rivers count varies | S3 (flow at gauges) to S1 + Balkh/Khulm | 23.8-28.9 % (S3) | our flow-based value is at or above their upper end; their 12 bcm low case is close to S4 + small rivers |
| Nathan Associates / Louis Berger 1992 [X] | 25-30 % of total runoff | runoff generation (donor report) | S1 (generation, whole HydroBASINS Afghan area) | 26.8-32.3 % | consistent |
| Klemm & Shobair 2010, FAO/UNECE-SPECA [X] | 27.5 % (22 of 80 bcm) | generated in Afghanistan; author's estimates incl. MEW Afghanistan | S1 | 26.8-32.3 % (19.6-22.3 km3; totals 69-79) | consistent in share and volume |
| Afghan government via Vinokurov et al. 2023 / Faizee 2026 [S, not opened] | ~30 % (~24 bcm) | government estimate, definition not stated | S1 | 26.8-32.3 % | consistent in share; our volume is 2-4 km3 lower |
| Karim et al. 2024, PLOS Water [F] | 37.5 % (16.0 of 42.7 bcm) | calibrated GR4J/GR4JSG water yield, Panj-Amu basin (Afghan side + Tajik Panj headwaters; Vakhsh etc. excluded), 2008-2020 | Same-domain approximation: Panj above Nizhniy Pyandzh (both banks) + Kunduz + Afghan rest, 1991-2020 (`panj_amu_domain_share_screening.csv`) | 52-58 % gauge-corrected (Afghan 19.6-22.3 of 36.9-42.1 km3); raw 56-70 % | **disagree**: similar total, but our Afghan part is 4-6 km3 higher |

How to read this:
* Our gauge-corrected **generation** share (27-32 %) sits inside the published generation-based cluster: 25-30 % (1992),
  27.5 % (2010) and ~30 % (government). It is not an outlier and not a new "discovery".
* The low cluster (13-16 %) matches our numbers only under a flow-based definition that also leaves the Afghan Panj bank out of
  Afghanistan's total. That is the S4 hypothesis, which is untested against the primary ICWC tables.
* The one clear disagreement is with Karim et al. (2024), the only other calibrated model. In a domain we can only approximate,
  their Afghan share is about 15-20 points lower than ours. Possible reasons:
  * the domains differ (we could not check theirs);
  * they use 2008-2020 and we use 1991-2020;
  * their Tajik headwaters may extend beyond our Nizhniy Pyandzh catchment;
  * our proxy-based Afghan-bank estimate (8-14 km3) may be too high.
* This is a real challenge to our Afghan-bank estimate. It should be resolved by matching their sub-catchments before either
  paper relies on the Panj-bank number.
* The TerraClimate raw 50 % and the P-ET raw 55-60 % are above every published figure. The gauges show why: those products miss
  the Tajik mountains. They should not be quoted as estimates.

## 8. Limitations
1. Gauge ratios come from 1950s-1992 data; 1991-2020 is assumed to share them. There is no post-1992 Panj or Afghan record
   (GRDC/CAREWIB not yet requested; see BLOCKERS).
2. Observed flows are not naturalised. Kunduz gauges below about Pul-i-Khumri include irrigation use. The Vakhsh below Nurek is
   regulated, which is why Tutkaul is used, not Tigrovaya Balka.
3. A single gauge ratio is applied to large regions: Kafirnigan for "other non-Afghan" land, and Nizhniy Pyandzh for both banks
   in variant A.
4. The Nizhniy Pyandzh minus Kokcha difference rests on 5 common years.
5. FLDAS and GLDAS-2.2 are unusable for volumes here, and CHIRPS - ET is unreliable in the Pamir/Alai. Only three products
   anchor the range.
6. No glacier mass-balance term. The Pamir (Tajik bank) has more glacier loss, which would lower the "renewable" Tajik
   generation, not the Afghan.
7. HydroBASINS level-8/level-12 subtraction errors are below about 0.2 km3. The LSIB 2017 boundary was used, and GAUL is not
   repeated here (gate 4-6 showed the Pamir difference is about 600-800 km2).
8. The AQUASTAT denominator includes rivers below Kerki. Our shares use the Kerki domain. Shifting the published figure to a
   Kerki-only denominator raises it by only about 0.6 points (11.7/75.37 = 15.5 %).
9. The UNECE/FAO (2010) 90,693 km2 figure is still unverified (Cloudflare challenge).

## 9. What would settle it
* The SIC-ICWC/CAREWIB flow-formation tables, to see how the Panj is split between banks.
* Post-1992 Panj (Khirmandzho, Nizhniy Pyandzh) and Kokcha/Kunduz series (GRDC request, CAREWIB registration).
* Any gauge on an Afghan Panj tributary outside the Kokcha (e.g. the Wakhan/Pamir River, or the Shiva or Ragh rivers).
* A glacier-aware model run.
* Karim et al. (2024) sub-catchment boundaries or outputs, to recompute our share in exactly their domain.
