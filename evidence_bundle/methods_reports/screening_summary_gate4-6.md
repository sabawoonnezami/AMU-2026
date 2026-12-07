# AMU-2026 first-pass SCREENING results (uncalibrated) - 2026-12-06
Modelled runoff **generation** inside HydroBASINS level-8 catchments, split by LSIB 2017 country boundaries. Not discharge, not natural flow,
not water rights. Source tables: data/processed/national_runoff_summary_screening.csv. Method and logs: logs/gate4-6_run_log.md.

## Catchment upstream of Kerki (285,860 km2)
Mean annual km3 (share of country sum, %). TerraClimate ends 2024, so its 2016-2025 and 2021-2025 columns use 2016-2024 and 2021-2024.
Ratio = ERA5-Land / TerraClimate over common years.

| Country | ERA5-L 1991-2020 | TC 1991-2020 | ERA5-L 2008-2020 | TC 2008-2020 | ERA5-L 2016-2025 | TC 2016-2024 | ERA5-L 2021-2025 | TC 2021-2024 | ratio 1991-2020 |
|---|---|---|---|---|---|---|---|---|---|
| Tajikistan | 46.02 (58.0) | 24.35 (41.6) | 43.38 (58.2) | 23.14 (40.4) | 39.53 (58.8) | 22.17 (43.1) | 36.38 (59.1) | 23.85 (46.3) | 1.89 |
| Afghanistan | 26.50 (33.4) | 30.24 (51.7) | 24.75 (33.2) | 30.29 (52.9) | 22.03 (32.8) | 26.33 (51.2) | 20.06 (32.6) | 25.06 (48.6) | 0.88 |
| Uzbekistan | 4.33 (5.5) | 2.12 (3.6) | 4.11 (5.5) | 2.09 (3.7) | 3.64 (5.4) | 1.40 (2.7) | 3.19 (5.2) | 1.19 (2.3) | 2.05 |
| Kyrgyzstan | 2.37 (3.0) | 1.54 (2.6) | 2.15 (2.9) | 1.40 (2.5) | 1.91 (2.8) | 1.31 (2.6) | 1.79 (2.9) | 1.28 (2.5) | 1.54 |
| Turkmenistan | 0.05 (0.1) | 0.26 (0.5) | 0.04 (0.1) | 0.28 (0.5) | 0.03 (0.0) | 0.16 (0.3) | 0.02 (0.0) | 0.12 (0.2) | 0.17 |
| China | 0.09 (0.1) | 0.01 (0.0) | 0.08 (0.1) | 0.01 (0.0) | 0.07 (0.1) | 0.01 (0.0) | 0.06 (0.1) | 0.01 (0.0) | 7.75 |
| Pakistan | 0.01 (0.0) | 0.02 (0.0) | 0.01 (0.0) | 0.02 (0.0) | 0.01 (0.0) | 0.03 (0.1) | 0.01 (0.0) | 0.04 (0.1) | 0.43 |
| **Whole catchment** | **79.38** | **58.55** | **74.54** | **57.25** | **67.23** | **51.42** | **61.52** | **51.54** | **1.36** |

Of Afghanistan's Kerki total, the DEM-connected Balkhab+Khulm subtree contributes 0.99 (ERA5-L) / 1.53 (TC) km3/yr 1991-2020; those rivers
are generally described as not reaching the Amu (to be verified), so Afghanistan's Kerki figure should be read with that subtracted as a sensitivity.

## Domain A as delineated (topographic South-Aral basin, 622,520 km2)
1991-2020 mean km3 (share %): ERA5-Land: Tajikistan 56.01 (59.7), Afghanistan 28.06 (29.9), Uzbekistan 7.12 (7.6), Kyrgyzstan 2.38 (2.5),
Kazakhstan 0.12, Turkmenistan 0.10, China 0.09, Pakistan 0.01; total 93.89. TerraClimate: Afghanistan 33.22 (47.6), Tajikistan 26.96 (38.7),
Uzbekistan 6.61 (9.5), Kyrgyzstan 1.54 (2.2), Turkmenistan 0.83 (1.2), Kazakhstan 0.53 (0.8); total 69.73. Other periods in the CSV.

## Main caveats
* The two products disagree strongly on the national split (Tajikistan 58% vs 42%; Afghanistan 33% vs 52% at Kerki), so neither split is robust.
* No calibration or validation against gauges yet (gate 8/9). ERA5-Land's 1991-2020 mean (79 km3) is above the historical gauge means at Kerki
  (GRDC Kerki mean 1,696 m3/s, about 53.5 km3/yr, 1932-1989, which already includes upstream use; note of 7 December 2026: the GRDC daily data received under request 92084 start in 1936 and give 53.4 km3/yr for the 1936-1985 complete years and 51.9 km3/yr for 1936-1989, see logs/grdc_validation_run_log.md), TerraClimate's (59 km3) is closer; neither comparison is like-for-like.
* Glacier mass loss is not separated; ERA5-Land/TerraClimate runoff is not a glacier-melt model. ERA5-Land precipitation and runoff biases over
  High Mountain Asia are widely reported but not quantified here (to be sourced).
* Boundaries: LSIB vs GAUL differ by up to 843 km2 (China/Tajikistan, Pamir); effect on volumes not yet computed.
* HydroBASINS topology links terminal rivers (Balkhab/Khulm inside Kerki; Zarafshan, Kashkadarya, Sar-e-Pul/Shirin Tagab in domain A).
* No negative ERA5-Land values occurred in this basin's monthly data.
