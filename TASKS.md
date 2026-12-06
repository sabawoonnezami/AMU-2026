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
- [!] T10 Run v2 in Earth Engine after the EE registration (human) and check printed polygon/area closure first
- [ ] T11 Download CA-data-paper-scripts.zip (228 MB) for README, R workflows, afg_discharge_data; skip the 11.8 GB raw zip unless DEM/RGI derivatives are needed
- [ ] T12 Decide the agreed outlet gauge; compare candidate Kerki polygon (D8 in review)
- [ ] T13 Obtain independent Kerki/Kelif gauge series (not in CA-discharge); GRDC request or published ICWC data
- [ ] T14 Second boundary set for sensitivity (geoBoundaries/GADM) vs LSIB; check Pamir/Wakhan alignments
- [ ] T15 Post-process EE export in Python: 12-month completeness, negatives, water-year aggregation, area closure
- [ ] T16 Resolve Panj/Kokcha/Kunduz attribution discrepancy (brief section 9) using CA-discharge Afghan series
- [!] T17 Pick and fund a Claude Code route (config/platform_access.md section 1d); user approval needed
- [ ] T18 Independent red-team assignment once an audit engine is available
