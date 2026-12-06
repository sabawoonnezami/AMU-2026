# PROJECT_STATE - AMU-2026
Last updated: 2026-12-06 ~23:58 (Europe/London). REM-8 cross-check added (reports/crosscheck_independent.md).

## Gates
| # | Gate | Status | Evidence / next step |
|---|---|---|---|
| 1 | Computational environment and network capabilities verified | **Complete for terminal/network** (no browser on box) | `logs/gate1_environment.md`, `logs/gate1_network_raw.txt`; claude.ai/code is behind a Cloudflare challenge (B-001) |
| 2 | Necessary accounts and platform access established | **Partly** - GitHub (private repo, pushed) and Earth Engine (project amu-2026, Python API working) done; Claude, CDS, Earthdata, Gemini/Antigravity pending | `config/platform_access.md`; GitHub (`gh`) logged in per parent agent; Claude, Earth Engine, CDS, Earthdata, Gemini/Antigravity pending (BLOCKERS B-001..B-004, B-007) |
| 3 | Scientific datasets retrieved and verified | **In progress** | CA-discharge.gpkg downloaded: 24,576,000 bytes, md5 e0ba6664aaec3e0b27138abdfd4ba263 = Zenodo API value (`DATA_MANIFEST.csv` D001, `logs/gpkg_inspection_summary.txt`). Larger archives not downloaded; ERA5-Land, TerraClimate, etc. not yet retrieved |
| 4 | Geographical catchment delineation completed | **PRELIMINARY (first pass, SCREENING)** | GEE HydroBASINS lev08: Kerki 459 polygons, 285,858.6 km2 vs UP_AREA 285,860.8; domain A (topographic South-Aral) 965 polygons, 622,520.7 km2 vs 622,506.9; terminal-river subtrees saved separately. `logs/gate4-6_run_log.md`, `data/processed/catchment_*_hybas8.geojson`. Open: agreed gauge position, finer-level/MERIT check, clean 'naturally connected' domain A |
| 5 | Original satellite raster processing completed | **IN PROGRESS (SCREENING)** | ERA5-Land 1991-01..2026-10 and TerraClimate 1991-01..2024-12 reduced on native grids per country/month; 70 checkpoints; zero negative values; volume closure <=0.12%. Other products (CHIRPS, IMERG, GLDAS, glaciers) not started. **REM-8:** FLDAS, GLDAS-2.0/2.1/2.2, CHIRPS, MOD16A2GF, PML-V2.2a, MOD10A1 reduced annually (518 jobs) over 85 regions -> `data/processed/crosscheck/` |
| 6 | Preliminary national contribution estimates independently calculated | **PRELIMINARY (SCREENING, uncalibrated)** | `data/processed/national_runoff_{monthly,annual,summary}_screening.csv`, `reports/screening_summary_gate4-6.md`. Products disagree strongly on the split; no calibration, validation or independent replication yet. **REM-8:** after gauge-based correction of 3 products the Afghan generation share at Kerki 1991-2020 (Balkh/Khulm excl.) is ~27-32 % (central ~30 %); ~24-29 % on flow-at-gauge/actively-drained definitions; ~12-14 % only if the Afghan Panj bank (non-Kokcha, ~8-14 km3) is not credited to Afghanistan (HYPOTHESIS for the published 15 %). Generation share 27-32 % matches the published generation cluster (25-30 % 1992; 27.5 % Klemm & Shobair 2010; ~30 % Afghan govt) but is 15-20 points above Karim et al. 2024 in an approximate Panj-Amu domain (U-28) |
| 7 | Glacier-aware hydrological models | Not started | - |
| 8 | Hydrological calibration | **GROUNDWORK (SCREENING)** - no calibration yet; bias ratios computed as a basis | `data/processed/validation/station_validation_metrics_screening.csv`: ERA5-Land ~0.85-1.26 vs gauges in Tajik/Kyrgyz mountains, TerraClimate 0.33-0.78; Kunduz TC 2.5-3.7x. `reports/validation_screening.md`. REM-8: Kunduz ERA5-L ratios 0.85-1.68 (headwater 1.03, upper basin 1.27, mouth 1.54) -> correction scenarios K1-K3 |
| 9 | Independent out-of-sample validation | **GROUNDWORK (SCREENING)** - 63 gauges compared (pre-1992 mostly); Kerki 1936-1985 monthly obtained from UNH/NEESPI (not naturalised). No out-of-sample design, no post-2000 main-stem data | `logs/gate7-9_run_log.md`; GRDC request drafted `config/grdc_request_draft.md` (not sent). REM-8: 8 products vs gauges (annual); no new product beats ERA5-Land; FLDAS/GLDAS-2.2 too low (0.05-0.39) |
| 10 | Statistical uncertainty quantified | Not started | register started in `UNCERTAINTY.md` |
| 11 | All countries independently investigated and compared | Not started | - |
| 12 | Historical, legal, political, economic research | Not started | - |
| 13 | Qosh Tepa engineering assessment | Not started | - |
| 14 | Equitable allocation scenarios | Not started | - |
| 15 | Independent red-team verification | Not started | needs an audit engine (config/platform_access.md) |
| 16 | Final reproducible research package | Not started | - |

## Facts established this session (all from commands/pages run today)
* CA-discharge.gpkg layers: gauges (Point, 297 rows, EPSG:4326), basins (Polygon, 295), basin_attributes (295), quality_flags (297), basin_attribute_description (135), discharge_time_series (244,632 rows, 1910-01-25 to 2021-06-25).
* Amu Darya region (basins.REGION = AMU_DARYA): 122 gauge rows (121 unique codes) and 121 basin polygons; by gauge country TAJ 75, AFG 34, UZB 11, KYG 1, unknown 1. Discharge series in that region: 56 stations (22 decadal, 35 monthly series strings; 50,160 rows). No daily series in the Amu region.
* No Kerki/Atamurat/Kelif/Termez gauge in the file.
* Zenodo 7743778 zip is 6.06 GB, not 12 GB; the 11.81 GB file is in 8147591.
* EE script review: top defects are the Karakul endorheic link in the NEXT_DOWN traversal (+4,460 km2), TerraClimate coverage ending 2024-12 versus endYear 2025 (expected crash, untested), calendar-year aggregation, duplicate country features, no closure checks. The 0.001 factor for TerraClimate `ro` is correct per the catalog (mm, no scale).

## Next actions
See `TASKS.md`. Highest value next: owner decides on the GRDC portal request and CAREWIB registration (post-1985 Kerki/Termez/Kelif); naturalised Kerki series (ICWC) for 1991+; boundary sensitivity on volumes; decide on terminal-river treatment; choose the Claude Code route for an independent replication.
