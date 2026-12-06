# PROJECT_STATE - AMU-2026
Last updated: 2026-12-06 (Europe/London). Rule: no gate is marked complete without evidence.

## Gates
| # | Gate | Status | Evidence / next step |
|---|---|---|---|
| 1 | Computational environment and network capabilities verified | **Complete for terminal/network** (no browser on box) | `logs/gate1_environment.md`, `logs/gate1_network_raw.txt`; claude.ai/code is behind a Cloudflare challenge (B-001) |
| 2 | Necessary accounts and platform access established | **Not complete** - research done, no sign-ins yet | `config/platform_access.md`; GitHub (`gh`) logged in per parent agent; Claude, Earth Engine, CDS, Earthdata, Gemini/Antigravity pending (BLOCKERS B-001..B-004, B-007) |
| 3 | Scientific datasets retrieved and verified | **In progress** | CA-discharge.gpkg downloaded: 24,576,000 bytes, md5 e0ba6664aaec3e0b27138abdfd4ba263 = Zenodo API value (`DATA_MANIFEST.csv` D001, `logs/gpkg_inspection_summary.txt`). Larger archives not downloaded; ERA5-Land, TerraClimate, etc. not yet retrieved |
| 4 | Geographical catchment delineation completed | **Not started** (pre-work only) | Offline check of Kerki polygon in HydroBASINS v1c (459 polygons, 285,858.6 km2 after removing the Karakul sink link) in `audit/review_amu_runoff_screening.md`; not a delineation deliverable and the GEE asset has not been queried |
| 5 | Original satellite raster processing completed | Not started | - |
| 6 | Preliminary national contribution estimates independently calculated | Not started | v2 EE script drafted, **not run** (`gee/amu_runoff_screening_v2.js`) |
| 7 | Glacier-aware hydrological models | Not started | - |
| 8 | Hydrological calibration | Not started | - |
| 9 | Independent out-of-sample validation | Not started | Kerki series not in CA-discharge (B-005) |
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
See `TASKS.md`. Highest value next: user completes the Earth Engine registration so v2 can be run and checked; user chooses the Claude Code route.
