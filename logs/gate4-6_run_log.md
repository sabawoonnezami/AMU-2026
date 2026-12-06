# Gates 4-6 first pass - run log (SCREENING, uncalibrated)

All times Europe/London (= UTC in December). Everything below was executed on the box on 2026-12-06 against live Earth Engine
(project `amu-2026`, earthengine-api 1.7.55, Python 3.13.5 in /workspace/gee-venv). Aggregation: repo `.venv`, pandas 3.1.2.
**Every number is SCREENING: modelled runoff generation from two gridded products, not calibrated or naturalised discharge.**

## Code versions (sha256 at the time of the final run)
| file | sha256 |
|---|---|
| src/gee_runoff_screening.py | bb944e392accab30ff937851c28dfd06a8b9d3214f92bd131d76c094e549805d |
| src/aggregate_screening.py | 500b66d376708c9bcc71e4492d9a972bd911cd4fcf4470480d93fe4b5c002b22 |
| gee/amu_runoff_screening_v2.js (synced, still not run) | 6692d534eb868afb896ae902f38d09e2deaa8c108f5944c476c0064562478988 |
| src/check_domainA_tributaries.py (offline) | cccc6f33a35aae2d3792d4ec94d1923312ee20fa2e3786f8fc0bad84aba0b653 |
| src/check_kerki_terminal_tribs.py (offline) | 09b1d82b9019a3b1eb43c7f4c88f0b6ac3ba825cdc657927cac052f1b0be1cb2 |
Earlier steps ran with earlier revisions of `gee_runoff_screening.py` (same method; later edits only added the runoff step, a
per-request deadline and the Projection fix). Git history holds each revision.

## Timeline
| time | step | result | raw log |
|---|---|---|---|
| 22:01 | `delineate` run 1 | Kerki + domain A | logs/gee_delineate_run1.txt |
| 22:02 | `delineate` run 2 (adds tributary subtrees) | final geometries | logs/gee_delineate_run2.txt |
| 22:02-22:05 | `countries` (LSIB 2017 and GAUL 2015 for 6 domains) | areas + closure | logs/gee_countries_run1.txt |
| 22:06 | `runoff` attempt 0 | **failed**: TerraClimate projection has WKT, no 'crs' key (KeyError); fixed by passing the ee.Projection object | logs/gee_runoff_run1.txt (overwritten by next run) |
| 22:06-22:23 | `runoff` run 1, 4 workers | 67 of 70 year-jobs done; 3 TerraClimate jobs (2022-2024) hung with no error for >7 min; process killed | logs/gee_runoff_run1.txt |
| 22:30-22:31 | `runoff` run 2 (resume from checkpoints; 5-min request deadline added) | remaining 3 jobs done | logs/gee_runoff_run2_resume.txt |
| ~22:33 | `aggregate_screening.py` | CSVs + summary | logs/aggregate_run1.txt |

Data coverage seen by the run: ERA5-Land last image 2026-10-01; TerraClimate last image 2024-12-01 (matches the owner's check).
Native grids used (Projection objects from the first image): ERA5-Land EPSG:4326 0.1 deg [0.1,0,-180.05,0,-0.1,90.05];
TerraClimate WGS84 1/24 deg [0.041667,0,-180,0,-0.041667,90] (nominal 4,638.3 m). `reduceRegions(reducer=sum)` uses
fractional pixel weighting; volume = depth(m) x pixelArea(m2) / 1e9.

## Gate 4 - delineation (HydroBASINS level 8, `WWF/HydroSHEDS/v1/Basins/hybas_8`)
* Kerki outlet point (65.22, 37.84) -> polygon 4080517910 (ORDER 1, UP_AREA 285,860.8 km2, MAIN_BAS 4080050220).
* Naive NEXT_DOWN traversal: 467 polygons, 290,318.7 km2. Excluding polygons whose NEXT_SINK differs (8 polygons, 4,460 km2,
  the Karakul endorheic sink in the Pamir): **459 polygons, SUB_AREA sum 285,858.6 km2 vs UP_AREA 285,860.8 (ratio 0.999992)**;
  dissolved geodesic area 285,859.7 km2. Identical to the offline shapefile result.
* **Domain A**: in HydroBASINS the Amu (South Aral, MAIN_BAS 4080050220) and the Syr Darya (MAIN_BAS 4080050240) are separate
  endorheic basins, so "Amu down to the Aral" = all polygons of MAIN_BAS 4080050220 with NEXT_SINK = 4080050220:
  **965 polygons, 622,520.7 km2 vs sink UP_AREA 622,506.9 (ratio 1.00002)**, geodesic 622,522.9 km2.
  Why this is not a clean "naturally connected" domain A: the DEM routing also links rivers that are terminal or consumed by
  irrigation today: Zarafshan (68,070 km2), Kashkadarya (6,015), Sar-e-Pul + Shirin Tagab (38,327; joins below Kerki), and
  Balkhab + Khulm (14,547 km2, joins the main stem near 66.6E 37.4N, i.e. **inside the Kerki catchment**). Murghab and Hari Rud/Tejen
  are not included (they belong to MAIN_BAS 2080085500). It also includes 78,248 km2 in Kazakhstan (Aral sea bed/shore).
  Treat it as the topographic South-Aral basin (closer to brief domain B than A). The subtrees are saved separately for sensitivity.
* Files: data/processed/catchment_{kerki,domain_A,balkh_khulm,sarepul_shirintagab,kashkadarya,zarafshan}_hybas8.geojson,
  delineation_summary.json, domain_ids.json.

## Gate 4/6 - country parts and closure
LSIB_SIMPLE/2017 dissolved by `country_na`; FAO/GAUL/2015/level0 by `ADM0_NAME`; maxError 100 m; parts < 1 km2 dropped (only a 0.01 km2 Uzbek
sliver in balkh_khulm). Area closure (sum of parts - domain area) <= 0.02 km2 in every domain
(<0.0001%). Kerki, LSIB: Afghanistan 135,570.0; Tajikistan 110,614.0; Uzbekistan 21,110.0; Turkmenistan 9,768.1; Kyrgyzstan 7,720.1;
China 1,028.1; Pakistan 49.3 km2. GAUL minus LSIB: China -843.2 (-82%), Tajikistan +633.4, Uzbekistan +88.8, Kyrgyzstan +73.8,
Turkmenistan +64.7, Afghanistan -18.1, Pakistan -8.8, plus 9.5 km2 "Jammu and Kashmir" in GAUL. Domain A: Kazakhstan +2,100, Uzbekistan
-1,885. File: data/processed/boundary_comparison_LSIB_vs_GAUL_screening.csv. Volumes were computed with LSIB only.

## Gate 5/6 - runoff
* 70 year-jobs (ERA5-Land 1991-2026 [2026 = Jan-Oct], TerraClimate 1991-2024), 12 images x 30 regions per job; checkpoints
  data/processed/checkpoints/<dataset>_<year>.json (resume-safe).
* **Negative runoff audit**: zero negative pixel values in every month, domain and dataset (sum of negative parts = 0; file
  negative_runoff_audit_screening.csv). The negative-accumulation issue described in the catalog did not appear in this basin's
  monthly aggregates.
* **Volume closure** (sum of country rows vs whole-domain row, monthly): max abs difference 0.04% (ERA5-Land) / 0.12% (TerraClimate,
  Zarafshan); valid-pixel area exceeds polygon area by ~0.04% (pixel-area vs geodesic polygon area), file volume_closure_screening.csv.
* Kerki whole-domain calendar-year totals: ERA5-Land 1991-2025 mean 76.83, min 52.35 (2008), max 115.49 (1992) km3;
  TerraClimate 1991-2024 mean 57.73, min 25.67 (2001), max 96.87 (1998).
* Context (not validation), brief section 20 "2025" figures: Kerki 64.42 km3 vs ERA5-Land Kerki 2025 calendar 56.00, WY2025 57.43;
  wider basin 75.06 km3 vs ERA5-Land domain A 2025 calendar 65.53, WY2025 67.51. TerraClimate has no 2025. Definitions differ
  (reported "natural runoff" vs modelled generation; domain A includes terminal rivers and excludes Murghab/Hari Rud), so no conclusion.
* Outputs: national_runoff_monthly_screening.csv, national_runoff_annual_screening.csv (calendar + Oct-Sep water year with n_months
  and complete flag; WY1991 incomplete because the run starts 1991-01; ERA5-Land WY2026 complete), national_runoff_summary_screening.csv,
  context_2024_2025_screening.csv, checkpoint_inventory.csv.

## Errors and fixes
1. KeyError 'crs' for TerraClimate projection -> pass ee.Projection object as `crs` (also changed in JS v2).
2. Three hung getInfo calls (no exception) -> killed, added `ee.data.setDeadline(300000)`, resumed from checkpoints; no data lost.
