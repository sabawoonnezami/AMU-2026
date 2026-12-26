# AMU-2026 Revision Stream R2: Products, Calibration and Uncertainty (Review Items 5, 6 and 7)

**Date:** 26 December 2026
**Scope:** External review Item 5 (units and scale audit across the eight hydrological products), Item 6 (modern calibration, out-of-sample tests and post-1992 gauges) and Item 7 (propagation of uncertainty into statistical intervals). It also covers two findings of the committed numerical audit (\`reports/revisions/R0_audit_legal_fao.md\`, \`reports/audit/audit_numbers_checked.csv\`): the GLDAS-2.0 period label (\`T4-period\`) and the cross-border proxy transfer claim (\`RP4.2-transfer\`).
**Status:** Revision memo. Neither \`reports/drafts/research_paper_draft.md\` nor \`reports/drafts/position_paper_draft.md\` has been edited. The changes proposed below are for the single final integration pass. Nothing here is peer reviewed, and nothing here makes the papers publication-ready.
**Script:** \`src/r2_products_calibration_uncertainty.py\` (run from the repo root with \`/workspace/gee-venv/bin/python\`; final run log \`logs/r2/r2_run4.txt\`). It uses only saved inputs: the Earth Engine STAC metadata in \`data/raw/stac_r2/\` (saved 19 December 2026), the annual regional volumes in \`data/processed/crosscheck/checkpoints/\`, and the observed discharge series already held locally. No new download and no Earth Engine call were made. Earth Engine credentials on the box no longer authorise (\`ee.Initialize\` asks for re-authentication), so no new reduction was possible or needed.
**Outputs:** \`data/processed/r2/\`. Only derived statistics are written; no raw gauge values.

The reconciliation engine was re-implemented in the R2 script and reproduces the published S1 values to within 0.00005 percentage points (maximum absolute difference against \`reconciliation_screening.csv\`).

---

## 1. Item 5: Units and scale audit across the eight products

Sources: STAC band metadata (\`gee:units\`, \`gee:scale\`, cadence, temporal extent), the conversions in \`src/crosscheck_gee.py\`, image counts per year in \`checkpoint_inventory_crosscheck.csv\`, and the implied mean depth over the Kerki catchment. Output: \`data/processed/r2/item5_units_scale_audit.csv\`.

| Product | Bands | STAC units | STAC scale | Conversion applied in code | Images per year | Kerki mean depth (mm/yr, all reduced years) | Verdict |
|---|---|---|---|---|---|---|---|
| ERA5-Land | runoff_sum | m | none | used as is (monthly sum) | 12 | 270.4 | Correct. The STAC text confirms MONTHLY_AGGR "_sum" bands are monthly sums, unlike the CDS monthly means |
| TerraClimate | ro | mm | none (aet has 0.1; ro has none) | mm / 1000 | 12 | 198.6 | Correct. Applying 0.1 would have given about 20 mm, which is not the case |
| FLDAS Noah | Qs_tavg + Qsb_tavg | kg m-2 s-1 | none | × seconds in month / 1000 | 12 | 67.8 | Conversion correct; product itself far below gauges (0.17–0.39) |
| GLDAS-2.0 Noah | Qs_acc + Qsb_acc | kg m-2 | none | / 1000, summed | 2,920–2,928 | 180.6 | Correct. Provider note: "_acc" = accumulated over the past 3 hours; 8 steps per day |
| GLDAS-2.1 Noah | Qs_acc + Qsb_acc | kg m-2 | none | / 1000, summed | 2,920–2,928 (2000: 2,927, dropped) | 141.5 | Correct |
| GLDAS-2.2 CLSM GRACE-DA | Qs_tavg + Qsb_tavg | kg m-2 s-1 | none | × 86,400 / 1000 | 365–366 | 16.9 | Conversion consistent with a daily product (daily cadence, one image per day). See caveat below |
| CHIRPS (precipitation) | precipitation | mm/pentad | none | / 1000, 72 pentads | 72 | 342.8 | Correct |
| MOD16A2GF (ET) | ET | kg m-2/8day | 0.1 | × 0.1 / 1000; fill ≥ 32,700 masked | 46 | 219.1 | Correct |
| PML-V2.2a (ET) | ET | not in the saved STAC set | 0.01 (EE catalogue, per run log) | × 0.01 × days in composite / 1000 | 46 | 249.5 | Consistent with the run log, which records that the first 2010 test was 100× too large and the 0.01 scale was added before the full run |

Checks that support these verdicts:
- **No negative volumes.** No region-year volume is negative in any product.
- **Plausible depths.** All implied depths are physically plausible for their quantity. A units slip of 1,000 (mm vs m) or of 8 (3-hourly vs daily) would put a depth outside this range.
- **Image counts.** They match the cadence: 8 × 365 or 366 for the 3-hourly GLDAS products, 365 or 366 for daily GLDAS-2.2, 72 pentads, 46 eight-day composites.
- **Low products.** FLDAS and GLDAS-2.2 are low, but their conversions follow the documented units. The earlier point check (REM-8, 71.5E 37.5N, 2010) found GLDAS-2.2 Qs = 52 mm against 278 mm for GLDAS-2.1 Qs + Qsb, so the low values are in the product as served.

Caveats:
1. **GLDAS-2.2 provider note.** The GLDAS-2.2 STAC description repeats the generic GLDAS note that "_tavg" variables are "averaged over the past 3-hours", although the asset is daily (cadence 1 day; 365–366 images a year). The daily interpretation is the consistent one, and GLDAS-2.2 is not used for volumes in either paper. It should still be confirmed against the GLDAS-2.2 README if Earth Engine or the GES DISC documentation can be consulted.
2. **PML-V2.2a metadata.** It was not saved in \`data/raw/stac_r2/\`. Its scale rests on the run log, not on saved metadata.
3. **ET masking.** MOD16 masks 27.1% of the Kerki catchment on average over 2001–2020 (41.0% of the Tajik part, 21.4% of the Afghan part). PML masks 3.8% (6.7% Tajik, 2.1% Afghan). Masked pixels count as ET = 0, so P − ET is an upper bound there (\`item5_water_balance_and_masks.csv\`).
4. **Earth Engine not re-run.** Because Earth Engine could not be re-authorised, the audit relies on saved metadata and saved reductions, not on a fresh read of the assets.

### 1.1 Period coverage (audit \`T4-period\`)

| Product | Years available | Years inside a nominal 1991–2020 window | Window actually used |
|---|---|---|---|
| ERA5-Land | 1951–2025 | 30 | 1991–2020 |
| TerraClimate | 1958–2024 | 30 | 1991–2020 |
| FLDAS | 1982–2025 | 30 | 1991–2020 |
| GLDAS-2.0 | 1950–2014 (STAC end 2014-12-31) | 24 | **1991–2014** |
| GLDAS-2.1 | 2001–2025 | 20 | 2001–2020 |
| GLDAS-2.2 CLSM-DA | 2004–2025 | 17 | 2004–2020 |
| CHIRPS − MOD16 | 2001–2025 | 20 | 2001–2020 |
| CHIRPS − PML22 | 2001–2024 | 20 | 2001–2020 |

The audit is confirmed. GLDAS-2.0 ends in 2014, and the slice \`.loc[1991:2020]\` silently truncates, so the GLDAS-2.0 S1 values (including the 26.77% lower bound) are 1991–2014 means.

**Common-period recomputation** (\`s1_reproduction_and_common_period.csv\`):

| Period | S1 share range (six estimates) | Afghan km³/yr | Kerki total km³/yr |
|---|---|---|---|
| As published (nominal 1991–2020; GLDAS-2.0 1991–2014) | 26.77–32.34% | 19.62–22.31 | 68.98–78.73 |
| Common 1991–2014, all three products | 26.77–32.36% | 19.62–22.63 | 69.93–80.17 |
| Common 2001–2014, all three products | 25.18–31.54% | 18.14–21.77 | 65.16–80.07 |

On the common 1991–2014 period the range barely changes (26.77–32.36%). The shorter 2001–2014 window lowers both ends by about 0.8–1.6 points. The defect is therefore one of labelling, not of the headline value.

**Proposed correction (integration pass).** In RP Table 4 caption, RP Sections 4.2 and 7, PP Section 2 (line 62) and the brief, state the period as "1991–2020 (GLDAS-2.0: 1991–2014)". Optionally add: "Recomputed on the common period 1991–2014, the six corrected estimates span 26.77–32.36%." In Table 2 the GLDAS-2.0 row is already labelled 1991–2014, so it needs no change.

---

## 2. Item 6: Modern calibration, out-of-sample tests and post-1992 gauges

The study does not calibrate model parameters. Its "correction" is a multiplicative annual volume ratio (model / observed) estimated at historical gauges. Item 6 is therefore answered by testing (a) whether post-1992 gauge records exist, (b) whether the ratios are stable between the gauge era and later years, and (c) whether a ratio estimated in one period predicts corrected volumes in another period.

### 2.1 Post-1992 gauges in the saved data (\`item6_post1992_gauge_inventory.csv\`)

Twenty series have complete calendar years from 1993 onwards. The relevant ones are:
- **Gunt at Khorog (17050, Tajikistan, a Panj tributary):** 25 complete years in 1993–2020.
- **Vakhsh at Tutkaul (17089, Tajikistan; used to correct the Vakhsh):** 20 complete years in 1993–2015.
- **Surkhandarya at Shurchi (NEESPI 17189):** 14 complete years in 1993–2006.
- **Tupalang at Zarchob (17194, Uzbekistan):** 23 complete years in 1993–2015.
- **Sangardak (17211) and other Uzbek tributaries, plus Kyzylsuu West (17462, Kyrgyzstan, 2002–2017).** Several of the Uzbek series lie outside the Kerki catchment (Kashkadarya, Zeravshan).

There is still **no post-1992 record for the Panj main stem** (Nizhniy Pyandzh ends in February 1992, Khirmandzho in 1993), **none for any Afghan gauge** (all end in 1978), and **none for the Kafirnigan at Tartki** after 1991 (later months are incomplete). GRDC request 92084 adds no later Panj or Afghan series; its Kerki record ends in 1989.

So the statement that no Panj or Afghan record after 1992 was available is correct. The broader statement that no later records exist is not: post-1992 records exist for the Gunt, the Vakhsh and several Uzbek tributaries, and they can test stationarity on the northern side of the basin.

### 2.2 Stationarity of the ratios (\`item6_ratio_stationarity.csv\`)

Change in the model/observed ratio from years up to 1992 to years from 1993 (bootstrap 95% interval):

| Gauge | ERA5-Land | GLDAS-2.0 | TerraClimate |
|---|---|---|---|
| Gunt, Khorog | 1.156 → 1.133: −1.9% (−10.0 to +6.6) | 1.377 → 1.339: −2.8% (−13.3 to +8.7) | 0.685 → 0.688: +0.4% (−11.3 to +14.7) |
| Vakhsh, Tutkaul | 1.061 → 0.972: −8.4% (−14.4 to −1.9) | 0.459 → 0.455: −0.9% (−13.8 to +14.3) | 0.488 → 0.510: +4.5% (−9.7 to +19.8) |
| Surkhandarya, Shurchi | +5.8% (−8.2 to +24.6) | +48.6% (+24.7 to +81.6) | +36.4% (+17.7 to +61.5) |
| Sherabad, Maidan | +41.2% (+23.1 to +64.8) | +88.2% (+54.7 to +130.0) | +51.7% (+29.3 to +76.0) |

At the two high-mountain Tajik gauges that bear on the correction (Gunt, Vakhsh), the ratios of the three anchor products change by −8.4% to +4.5%. Only the ERA5-Land change at Tutkaul has an interval that excludes zero. At some lower Uzbek tributaries the ratios change by 30–90%, so stability cannot be assumed everywhere. FLDAS ratios also shift strongly (Gunt +66.6%, Tutkaul −26.1%), which is one more reason not to use FLDAS for volumes.

### 2.3 Out-of-sample tests (\`item6_out_of_sample_tests.csv\`, \`item6_out_of_sample_summary.csv\`)

- **T1:** the ratio is estimated on the first half of each station record and applied to the second half.
- **T1b:** the reverse.
- **T2:** the ratio is estimated on years up to 1992 and applied to years from 1993.

The metric is the bias of the corrected mean volume in the test years.

| Design | Product | Stations | Median absolute corrected bias | Maximum absolute corrected bias | Median absolute uncorrected bias |
|---|---|---|---|---|---|
| T1 | ERA5-Land | 56 | 10.6% | 60.4% | 37.5% |
| T1 | GLDAS-2.0 | 56 | 12.1% | 76.6% | 53.9% |
| T1 | TerraClimate | 56 | 12.2% | 56.1% | 58.1% |
| T2 | ERA5-Land | 13 | 7.4% | 41.2% | 78.7% |
| T2 | GLDAS-2.0 | 13 | 28.4% | 88.2% | 54.5% |
| T2 | TerraClimate | 13 | 16.4% | 51.7% | 48.6% |

At the gauges used in the correction, the split-half corrected bias (T1 / T1b) is:

| Gauge | ERA5-Land | GLDAS-2.0 | TerraClimate |
|---|---|---|---|
| Nizhniy Pyandzh | +7.4 / −6.8% | −7.2 / +7.8% | +2.6 / −2.5% |
| Khirmandzho | +11.0 / −9.9% | −11.1 / +12.5% | −6.3 / +6.8% |
| Kokcha, Khojaghar | **−21.2 / +26.9%** | +0.7 / −0.7% | −1.3 / +1.3% |
| Kunduz, Kulukh Tepa | +1.9 / −1.9% | +45.3 / −31.2% | +35.3 / −26.1% |
| Vakhsh, Tutkaul | −5.4 / +5.7% | −0.2 / +0.2% | +4.2 / −4.1% |
| Kafirnigan, Tartki | +16.0 / −13.8% | −5.2 / +5.4% | −1.1 / +1.1% |

In T2, a ratio from 1992 or earlier predicts post-1992 volumes at Gunt within 2.8% for all three products. At Tutkaul the bias is −8.4% (ERA5-Land), −0.9% (GLDAS-2.0) and +4.5% (TerraClimate).

Reading:
- The multiplicative correction reduces out-of-sample bias relative to the uncorrected products in most designs, but it is not uniformly accurate. Single-gauge ratios can miss by 20–45% in a held-out period, notably ERA5-Land at the Kokcha and GLDAS-2.0 and TerraClimate at the Kunduz mouth.
- The Kunduz mouth result fits the known effect of irrigation withdrawals, which vary between periods.
- These are tests of annual volume ratios, not of a calibrated hydrological model. Monthly skill remains low, as the papers already state.

### 2.4 Effect on the S1 share (\`item6_s1_sensitivity_post1992_vakhsh.csv\`)

Replacing the Vakhsh (Tutkaul) ratio by its post-1992 value changes S1 only slightly:

| Product | Variant A: base → post-1992 Vakhsh ratio | Variant B: base → post-1992 Vakhsh ratio |
|---|---|---|
| ERA5-Land | 32.34 → 31.87% | 31.59 → 31.13% |
| GLDAS-2.0 | 26.77 → 26.73% | 27.34 → 27.30% |
| TerraClimate | 28.45 → 28.65% | 28.25 → 28.44% |

The largest change is −0.47 points. The Panj and Afghan ratios cannot be updated, because no later records exist.

**Proposed wording (integration pass), RP Section 3.2 or 6:**
> "The correction is a multiplicative annual-volume adjustment, not a calibration of model parameters. Records after 1992 exist for the Gunt at Khorog (1993–2020), the Vakhsh at Tutkaul (1993–2015) and several Uzbek tributaries, but not for the Panj main stem, the Kafirnigan or any Afghan gauge. At the Gunt and Tutkaul, the model-to-observed ratios of ERA5-Land, GLDAS-2.0 and TerraClimate changed by −8.4% to +4.5% between the years up to 1992 and those from 1993. Ratios estimated up to 1992 predicted post-1992 corrected volumes at the Gunt within 2.8% and at Tutkaul within 8.4%. In split-half tests the corrected bias at the correction gauges ranged from under 1% to 45%, the largest values being ERA5-Land at the Kokcha (−21% / +27%) and GLDAS-2.0 and TerraClimate at the Kunduz mouth. Using the post-1992 Vakhsh ratio moves the corrected Afghan share by at most 0.47 percentage points."

Also replace, in RP Section 6 and Table A3, "no later Panj or Afghan records available" with "no later Panj, Kafirnigan or Afghan records available; later records for the Gunt, Vakhsh and Uzbek tributaries were used to test stationarity on the northern side".

---

## 3. Item 7: Uncertainty propagation into statistical intervals

Method (\`item7_s1_bootstrap_intervals.csv\`, \`item7_gauge_ratio_bootstrap.csv\`): a non-parametric bootstrap with 10,000 replicates (seed 20261226). In each replicate the complete common years of each correction gauge are resampled with replacement, and the ratio of mean model to mean observed volume is recomputed. The five common years of the Nizhniy Pyandzh minus Kokcha difference (1965, 1966, 1967, 1971, 1978; 22.60–30.11 km³/yr) are resampled for variant B. The S1 share is recomputed for each of the six estimates. This propagates the sampling uncertainty of the gauge ratios and of the observed Panj difference. It does **not** include the choice of product or variant, proxy transfer error, non-stationarity on the Panj and Afghan side, gauge error or glacier storage.

| Estimate | Period | S1 share | Bootstrap median | 95% interval | Afghan km³/yr, 95% interval |
|---|---|---|---|---|---|
| ERA5-Land A | 1991–2020 | 32.34% | 32.36% | 31.40–33.38% | 21.27–23.48 |
| ERA5-Land B | 1991–2020 | 31.59% | 31.60% | 30.74–32.49% | 20.72–23.12 |
| GLDAS-2.0 A | 1991–2014 | 26.77% | 26.87% | 25.21–29.42% | 18.02–22.49 |
| GLDAS-2.0 B | 1991–2014 | 27.34% | 27.35% | 26.10–28.75% | 18.82–21.48 |
| TerraClimate A | 1991–2020 | 28.45% | 28.47% | 26.94–30.60% | 19.44–23.32 |
| TerraClimate B | 1991–2020 | 28.25% | 28.25% | 27.25–29.25% | 21.15–23.40 |
| Six estimates pooled, equal weight | mixed | – | 28.44% | 25.89–32.90% | – |

The envelope of the six individual intervals is 25.21–33.38%.

Sampling uncertainty of the individual ratios (95%): for example, ERA5-Land at Nizhniy Pyandzh 1.264 (1.182–1.353, 14 years), at the Kokcha 1.078 (0.960–1.213, 14 years), and the GLDAS-2.0 Kunduz K1 ratio 1.668 (1.024–2.336). The intervals are widest where the records are short.

**Proxy choice for the Afghan Panj bank** (\`item7_proxy_fraction_propagation.csv\`). Variant B uses each product's own bank fraction. If that fraction is replaced by each of the 12 proxies (0.2948–0.5141), the variant-B-type S1 share ranges over:
- ERA5-Land: 28.25–36.84%
- GLDAS-2.0: 27.34–34.88%
- TerraClimate: 27.72–35.72%

This structural spread is wider than the bootstrap intervals, and it extends above the published 32.34% upper bound.

**Stationarity sensitivity** (\`item7_stationarity_sensitivity.csv\`). If the Panj ratio in variant A changed between eras by the same relative amount as observed at each gauge with both periods, the variant-A share would move to 31.64–32.95% (ERA5-Land), 26.24–26.80% (GLDAS-2.0) and 28.15–28.45% (TerraClimate). Variant B does not use the Panj ratio. This is a sensitivity test, not a confidence interval, because the Panj itself has no later record.

**Proposed wording (integration pass), RP Section 4.2 and PP line 62:**
> "These are not confidence intervals; they are the spread across three corrected products and two correction variants. Propagating the sampling uncertainty of the gauge ratios and of the five-year Panj difference by bootstrap gives 95% intervals of 31.40–33.38% (ERA5-Land A), 30.74–32.49% (ERA5-Land B), 25.21–29.42% (GLDAS-2.0 A, 1991–2014), 26.10–28.75% (GLDAS-2.0 B), 26.94–30.60% (TerraClimate A) and 27.25–29.25% (TerraClimate B). Pooled with equal weight, the six estimates give 25.89–32.90%. These intervals do not include the choice of proxy for the ungauged Afghan bank of the Panj: substituting each of the twelve proxies widens the variant-B-type share to 27.3–36.8%."

The last sentence should be checked against the integration decision on proxy weighting. The pooled interval treats the six estimates as equally plausible, which is a presentational choice, not a statistical model.

---

## 4. Cross-border proxy transfer claim (audit \`RP4.2-transfer\`)

RP Section 4.2 says: "The proxies transfer across the border within about 15% at single-country gauges. The exception is snow-cover area, which under-weights the Afghan bank." The check compares observed flow per unit of proxy at the three Afghan-only gauges (Kokcha at Khojaghar and Jurm, Warduj at Baharak) with the Gunt at Khorog (Tajikistan). Output: \`data/processed/r2/proxy_transfer_across_border.csv\`.

| Proxy | Afghan fraction of NP non-Kokcha | Largest absolute deviation from Gunt | Within 15%? |
|---|---|---|---|
| Runoff ERA5-Land | 0.380 | 13.9% | yes |
| Precipitation ERA5-Land | 0.359 | 13.5% | yes |
| Snowmelt ERA5-Land | 0.364 | 14.8% | yes |
| Runoff CHIRPS − PML22 | 0.514 | 18.2% | no |
| Precipitation CHIRPS | 0.383 | 27.7% | no |
| Runoff GLDAS-2.2 CLSM-DA | 0.301 | 28.8% | no |
| Runoff CHIRPS − MOD16 | 0.363 | 33.9% | no |
| Runoff FLDAS | 0.444 | 41.8% | no |
| Runoff GLDAS-2.0 | 0.295 | 47.9% | no |
| Runoff GLDAS-2.1 | 0.338 | 53.7% | no |
| Runoff TerraClimate | 0.309 | 59.2% | no |
| Snow-cover area MOD10A1 | 0.343 | 86.4% | no |

Only 3 of the 12 proxies are within 15%, and all three are ERA5-Land variables. The blanket claim is false. The deviations also differ in sign. Taking the median of the three Afghan gauges, TerraClimate, FLDAS, GLDAS-2.2, CHIRPS − PML22, CHIRPS precipitation and ERA5-Land precipitation give lower observed flow per unit proxy than the Gunt, while the others give higher values. GLDAS-2.2 is mixed across the three gauges (ratios 0.71–1.15).

**Proposed replacement (RP Section 4.2):**
> "Transfer across the border was checked at single-country gauges (the Gunt at Khorog in Tajikistan; the Kokcha at Khojaghar and Jurm and the Warduj at Baharak in Afghanistan). Only the three ERA5-Land proxies (runoff, precipitation and snowmelt) give Afghan-gauge yields per unit proxy within 15% of the Gunt (maximum deviations 13.9%, 13.5% and 14.8%). The other nine proxies differ by 18% to 86%, in both directions, so the proxy-based Afghan fraction of the Panj difference (0.29–0.51) should be read as a spread across proxies of unequal transferability, not as a validated transfer."

The same correction applies to \`UNCERTAINTY.md\` U-23 ("proxies transfer within ~15 %"), which is a project register rather than a paper. It is left for the integration pass.

---

## 5. Summary of proposed changes for the integration pass

| # | Location | Issue | Proposed change |
|---|---|---|---|
| 1 | RP Table 4 caption, RP 4.2, RP 7, PP line 62, brief | GLDAS-2.0 labelled 1991–2020 but ends 2014 | "1991–2020 (GLDAS-2.0: 1991–2014)"; optional common-period range 26.77–32.36% |
| 2 | RP 4.2 (and U-23) | "within about 15%" false for 9 of 12 proxies | Per-proxy wording in Section 4 above |
| 3 | RP 4.2, A3; PP line 62 | Spread presented without statistical intervals | Add bootstrap intervals (Section 3) and the proxy-choice spread |
| 4 | RP 3.2, RP 6, A3 | "No later records" too broad; no out-of-sample test reported | Add post-1992 Gunt, Vakhsh and Uzbek tests (Section 2) |
| 5 | RP Table 1 / methods | Units and scale | No numerical change needed; optionally state conversions and the GLDAS-2.2 and PML caveats |

## 6. Unresolved

- Earth Engine could not be re-authorised, so the units audit rests on saved STAC metadata and saved reductions. PML-V2.2a has no saved STAC file.
- The GLDAS-2.2 "_tavg" note (3-hourly) conflicts with the daily cadence. The daily reading is used, as before, and GLDAS-2.2 is not used for volumes.
- No post-1992 record exists for the Panj main stem or any Afghan gauge, so stationarity of the Panj and Kokcha ratios remains untested directly.
- The bootstrap intervals exclude proxy transfer error, gauge measurement error and glacier storage. The pooled interval depends on equal weighting of the six estimates.
- Review item 13 was ignored, as instructed.
