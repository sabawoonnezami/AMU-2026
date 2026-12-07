# TASKS (status as of 2026-12-06)
Legend: [x] done with evidence, [~] partly, [ ] open, [!] blocked on a human (see BLOCKERS.md)

## Phase 1 (no logins)
- [x] T01 Scaffold repo structure, .gitignore, original EE script stored unchanged (gee/amu_runoff_screening.js)
- [x] T02 Gate 1 environment + network record (logs/gate1_environment.md)
- [x] T03 Download CA-discharge.gpkg, verify size+md5 (DATA_MANIFEST D001)
- [x] T04 Inspect GeoPackage layers/fields/counts (logs/gpkg_inspection_summary.txt)
- [x] T05 Record 7743778 and 8147591 file lists, sizes, checksums; list zip members via HTTP Range
- [x] T06 Code/science review of the EE script (audit/review_amu_runoff_screening.md) and draft v2 (not run)
- [x] T07 Platform access research (config/platform_access.md)

## Next
- [x] T10 Python port run in Earth Engine: delineation, LSIB/GAUL areas, ERA5-Land + TerraClimate monthly volumes (SCREENING)
- [ ] T11 Download CA-data-paper-scripts.zip (228 MB) for README, R workflows, afg_discharge_data; skip the 11.8 GB raw zip unless DEM/RGI derivatives are needed
- [ ] T12 Decide the agreed outlet gauge; compare candidate Kerki polygon (D8 in review)
- [ ] T13 Obtain independent Kerki/Kelif gauge series (not in CA-discharge); GRDC request or published ICWC data
- [ ] T14 Second boundary set for sensitivity (geoBoundaries/GADM) vs LSIB; check Pamir/Wakhan alignments
- [x] T15 Aggregation: completeness flags, negatives audit, water years, area/volume closure (src/aggregate_screening.py)
- [ ] T19 Volume sensitivity to GAUL vs LSIB; terminal-river exclusion variants
- [ ] T20 Add CHIRPS/IMERG/GLDAS and glacier mass-balance terms; cite ERA5-Land high-mountain bias literature
- [x] T16 Kokcha/Kunduz vs brief figures checked against USGS-era gauges (reports/validation_screening.md section 5)
- [!] T17 Pick and fund a Claude Code route (config/platform_access.md section 1d); user approval needed
- [ ] T18 Independent red-team assignment once an audit engine is available
- [x] T21 Station inventory + HydroBASINS-12 delineation of 65 gauges; ERA5-Land/TerraClimate vs observed (ratios, NSE, KGE)
- [x] T22 Balkh/Khulm 'blind river' literature check + Afghanistan Kerki sensitivity
- [!] T23 GRDC portal request (owner identity + terms acceptance needed; draft in config/grdc_request_draft.md)
- [!] T24 CAREWIB (cawater-info.net/data_ca) registration for Kerki/Termez/Kelif 1980-2000+ (new account -> owner)
- [ ] T25 Naturalised Kerki flow (Kerki + Karakum/Karshi intakes + Nurek regulation) from ICWC/SIC sources for a like-for-like check
- [ ] T26 Routing/lag or glacier-aware model before using monthly timing (gate 7)
- [ ] T27 Quantify the non-draining Afghan area (e.g. Dasht-i-Shortepa) inside the HydroBASINS Kerki catchment
- [x] T28 Qosh Tepa satellite watch (SCREENING): route trace vs OSM, construction/water timeline 2017-2026, command-area-proxy greening vs 2019-21 baseline, rough implied water use, seepage-relevant evidence (reports/qosh_tepa_satellite_watch.md, logs/qosh_tepa_run_log.md)
- [ ] T29 Qosh Tepa follow-ups: extend trace the last 10-20 km to Andkhoy; obtain very-high-resolution imagery or design documents to resolve lining; official command-area polygon; annual repeat of src/qosh_tepa_*.py; Sentinel-1 for water under cloud/winter artefacts
- [x] T30 REM-9 add-on analyses (SCREENING): Afghan use vs contribution, 9 km3 claim check (UNVERIFIED), fair-share multi-criteria scenarios + Monte Carlo/OAT, Qosh Tepa offset, need/vulnerability (GHSL, IPC, WDI, SPI), long-term trends (gauges, ERA5-Land, CHIRPS) - reports/addon_use_fairshare_need_trends.md
- [ ] T31 Locate the 25 June 1958 USSR-Afghan Amu Darya protocol and Votrin (2003) to close the 9 km3 question (U-29)
- [ ] T32 Validate the summer-NDVI irrigated proxy with Sentinel-2/Landsat samples and MAIL/FAO irrigated-area statistics (U-30)
- [x] T33 Re-run fair-share scenarios with REM-8's corrected contribution range (src/fairshare_t33.py; data/processed/addon/fairshare_t33_*.csv; report section 2.1)
- [x] T34 REM-7 research paper DRAFT for author review (EJRH format; not submitted): reports/drafts/research_paper_draft.md/.docx, evidence_register.md, reference_checklist.md, submission_notes.md
- [ ] T35 Author review of the draft: CRediT roles, AI tool name, funding, journal choice, open items in reports/drafts/reference_checklist.md
- [x] T36 REM-6 position paper DRAFT (Output B; not published): reports/drafts/position_paper_draft.md/.docx and position_paper_evidence.md
