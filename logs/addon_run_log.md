# REM-9 add-on analyses: run log
Times are Europe/London (2026-12-06/07). Environment: /workspace/gee-venv; `ee.Initialize(project='amu-2026')`. Every `getInfo` ran with a 300 s deadline and up to 3-5 retries with backoff on concurrency or timeout errors. No credentials were printed (logs scanned for key patterns before commit: none found).

## Commands (in order)
1. `python src/addon_gee.py regions`: builds the Kerki and domain A country parts and the Afghan sub-regions (Kokcha at gauge 15-0.000-1M, Kunduz at 14-0.000-1M, Balkh/Khulm, rest, Sar-e-Pul) → `data/processed/addon/addon_regions.json`. Closure: AF_kokcha + AF_kunduz + AF_balkh_khulm + AF_rest = 135,570.2 km² vs AF_kerki 135,570.0 km².
2. `python src/addon_gee.py climate` (log `addon_gee_climate_run1.txt`): ERA5-Land monthly 1950-2025 and CHIRPS pentad 1981-2025 → yearly checkpoints. Ended 23:52.
3. `python src/addon_gee.py cropland`:
   * Run 1 (`addon_gee_cropland_run1.txt`, empty): WorldCover reduction at 30 m hung for more than 15 min and was stopped.
   * Run 2 (`addon_gee_cropland_run2.txt`): WorldCover at 100 m, GFSAD1000, MCD12Q1 2001-2024/25, and MOD13Q1 Jun-Sep max NDVI 2001-2025 → checkpoints. Ended 23:49.
4. `python src/addon_gee.py population`:
   * Run 1: one reduction over all regions at 100 m → "Computation timed out".
   * Run 2: per-region calls, about 2 min each, because the geometry overlays were rebuilt every call. Stopped.
   * Added `python src/addon_gee.py export_regions`, which saves simplified geometries (500 m) to `addon_regions.geojson`. GeometryCollections were reduced to MultiPolygon after a "requires non-zero maxError" error.
   * Run 3 completed, but the GHSL negative nodata produced a -1.26e9 sum for a Turkmen "Administrative unit not available" unit.
   * Added `updateMask(img.gte(0))`. Old checkpoints moved to /tmp/rem9_pop_old. Run 4 recomputed all 44 checkpoints (epochs 2000 and 2020). Ended 00:09. AF 2000 checkpoints made with mixed geometry were deleted and recomputed. The 2025 epoch was dropped for consistency.
5. `python src/addon_trends_gauges.py`: NEESPI/UNH and CA-discharge v1.0 stations with at least 30 complete years (Kerki allowed with 33) → gauge_trends.csv, gauge_annual_series.csv, gauge_lowflow_years.csv.
6. `python src/addon_afghan_use.py` → afghan_cropland_static/series, afghan_irrigated_proxy_trend, afghan_use_vs_contribution (sources: afghan_use_sources.csv, nine_km3_claim_verification.csv).
7. `python src/addon_climate_need.py` (log `addon_climate_need_run1.txt`) → climate_annual_regions, climate_trends, spi_drought_frequency, population_basin, population_provinces, ipc_north_afghanistan, need_vulnerability.
   * SPI period bug (labels such as "1981-1970" for CHIRPS sub-periods) fixed with skip logic for periods where end < start.
8. `python src/addon_fairshare.py` (log `addon_fairshare_run1.txt`) → fairshare_inputs, fairshare_scenarios, fairshare_montecarlo_summary (Dirichlet, N = 20,000, seed 20261206), fairshare_oat_sensitivity.
9. `python src/addon_qosh_offset.py` → qosh_offset_scenarios (1,296 rows), qosh_offset_required_gain. Cases needing an efficiency above 100% are labelled "not reachable".

## Documents
Literature PDFs and text extracts are in `data/raw/addon_docs/` (gitignored, not committed: copyrighted). This covers the 1946 agreement (English and Russian), the 1958 treaty, Ahmad & Wasiq 2004, FAO 2012, CFTNI 2024, Faizee et al. 2026, Zonn et al. 2018, Watershed Atlas part III, Horsman 2008 and Ilkhamov 2023. The IPC PDF download was refused (5 KB stub), so the text was read through the web fetch tool (`ipc_afg_2025_26_webfetch.txt`). WDI indicators came from api.worldbank.org as JSON (`data/raw/addon_docs/wdi/`). DOIs were checked against the doi.org handle API (all returned 200) and the APA strings came from doi.org content negotiation.

## Not obtained
* Protocol of 25 June 1958 (USSR-Afghanistan, Amu Darya frontier works): not located.
* Votrin (2003) thesis: not opened.
* UNECE/FAO (2010) report: 403 (see XC03).
