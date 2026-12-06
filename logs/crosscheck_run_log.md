# REM-8 cross-check run log - 2026-12-06 (times Europe/London = UTC+0)
Environment: Earth Engine venv /workspace/gee-venv (earthengine-api as in logs/requirements_freeze.txt), ee.Initialize(project='amu-2026'),
ee.data.setDeadline(300000). Analysis with /usr/bin/python3 (.venv), pandas 3.0.6. No credentials printed or stored.

| Time | Command | Result |
|---|---|---|
| 23:11 | probe script (asset availability: size, first/last date, bands, native projection) | all 10 assets found; FLDAS 1982-01..2026-10; GLDAS-2.0 1948..2014; GLDAS-2.1 2000..2026-11; GLDAS-2.2 2003-02..2026-09; CHIRPS pentad 1981..2026-09; MOD16A2GF 2000..2025-12; PML v018 deprecated -> PML_V22a used (2000-03..2024-12); MOD10A1 2000-02..2026-11 (22 s) |
| 23:12 | asset root listing | `projects/amu-2026/assets` does not exist -> no asset export; regions built server-side per request |
| 23:14 | `cd src && /workspace/gee-venv/bin/python crosscheck_gee.py areas` | 85 regions, 18.3 s -> data/processed/crosscheck/region_areas.json |
| 23:15 | single-year test (2010) FLDAS, GLDAS21, PML22_ET, MOD16_ET, CHIRPS_P, MOD10A1_SCF | 20-34 s per job; PML values were x100 too large -> scale 0.01 (EE catalog page, publisher table) added before the full run |
| 23:18 | `crosscheck_gee.py run --workers 4 --datasets ...` (logs/crosscheck_gee_run1.txt) | 23 jobs written, then stopped by me to raise concurrency |
| 23:20:55-23:50:40 | `crosscheck_gee.py run --workers 8 --datasets ERA5L_RO GLDAS20 FLDAS TC_RO GLDAS21 GLDAS22 CHIRPS_P MOD16_ET PML22_ET ERA5L_P ERA5L_SM MOD10A1_SCF` (logs/crosscheck_gee_run2.txt) | 495 jobs, 0 failures, 0 retries; 518 checkpoints total (~13 MB) |
| 23:52 | GLDAS-2.2 point check (71.5E 37.5N, 2010) | CLSM Qs 52 mm, Qsb 0, Evap 616 mm vs GLDAS-2.1 Qs+Qsb 278 mm: low values are in the product |
| 23:53 | `python3 src/crosscheck_analyze.py` (logs/crosscheck_analyze_run1.txt) | 1.4 s; CSVs in data/processed/crosscheck/; incomplete years dropped: GLDAS21 2000 (2927/2928 images), MOD10A1 2001 (348 days) |
| 23:18 | curl AQUASTAT 2012 Aral Sea overview PDF (FAO openknowledge) | 1,509,221 bytes, 24 pages; text lines 239-266 and Table 3 re-read (kept in gitignored data/raw/docs/) |
| 23:18 | curl UNECE/FAO 2010 PDF | HTTP 403 Cloudflare challenge -> not retried, still unverified |
| 23:16 | DOI resolution (doi.org, APA style) for 12 dataset/paper DOIs | all resolved (BIBLIOGRAPHY.md REM-8 block) |
| 00:05 (07 Dec) | `python3 src/crosscheck_analyze.py` again after REM-11 input (logs/crosscheck_analyze_run2.txt) | added a Karim et al. 2024-like Panj-Amu domain share (`panj_amu_domain_share_screening.csv`) and the literature comparison (report section 7b); earlier outputs unchanged |

Reproduce: `cd src && /workspace/gee-venv/bin/python crosscheck_gee.py areas && /workspace/gee-venv/bin/python crosscheck_gee.py run --workers 8`
(skips existing checkpoints), then from the repo root `python3 src/crosscheck_analyze.py`.
