# Methods and reproduction

Status: author-review version, 30 December 2026, not peer reviewed. All modelled figures are screening-grade: they are modelled runoff generation, corrected against historical gauges, and not calibrated or naturalised discharge. Built from repository commit 2eb2de8 (26 December 2026); working copy had uncommitted changes to the inputs.

## 1. Purpose and scope

This document lets a reader repeat each headline number of the research paper and the position paper from the files in the bundle. Section 5 gives the commands, section 6 the independent re-run record, and section 7 what cannot be repeated without outside access. Reading order for a quick check: `EVIDENCE_REGISTER.pdf`, then section 5 below.

## 2. Environment

- Operating system: Linux; Python 3.13.5; times in this project are Europe/London (UTC in December).
- Analysis environment (`.venv`, created with `uv`): see `code/requirements_repo_venv.txt`. Earth Engine environment (`gee-venv`): see `code/requirements_earth_engine_venv.txt`. Key versions:

| Package | Analysis environment | Earth Engine environment |
|---|---|---|
| earthengine-api | — | 1.7.55 |
| fiona | 1.10.1 | — |
| geopandas | 1.2.1 | — |
| matplotlib | — | 3.11.2 |
| numpy | 2.5.5 | 2.5.5 |
| pandas | 3.1.2 | 3.1.2 |
| pillow | — | 13.0.0 |
| pyogrio | 0.13.0 | — |
| pyproj | 3.8.0 | — |
| requests | 2.34.2 | 2.34.2 |
| scikit-image | — | 0.26.0 |
| scipy | — | 1.18.1 |
| shapely | 2.2.0 | — |
| xarray | 2026.12.0 | — |

- **Google Earth Engine project:** `amu-2026` (Google Cloud project; non-commercial research use). Earth Engine access is personal: a reader repeating the online steps needs their own Earth Engine account and project, and should change `ee.Initialize(project='amu-2026')` in the scripts accordingly. No credentials are stored in the repository or in this bundle.
- Set-up of the analysis environment: `python3 -m venv .venv && .venv/bin/pip install -r code/requirements_repo_venv.txt`. Set-up of the Earth Engine environment: `python3 -m venv gee-venv && gee-venv/bin/pip install earthengine-api numpy pandas scipy matplotlib pillow scikit-image`, then `gee-venv/bin/earthengine authenticate` (an interactive step performed by the user).
- Layout assumed by the scripts: run from the repository root; scripts read `data/processed/` and write there. Copy `code/src/*` to `src/` and `data_derived/*` to `data/processed/` to reproduce the layout.

## 3. Data sources, licences and access dates

Dates are in UTC as recorded when the data were retrieved. “Not redistributed” means the source file is not part of this bundle and must be obtained from the source named (see `LICENCE_CHECK.md`).

| ID | File or dataset | Source | Retrieved | Licence | Handling |
|---|---|---|---|---|---|
| D001 | CA-discharge.gpkg | https://zenodo.org/api/records/8147591/files/CA-discharge.gpkg/content | 2026-12-06T21:26Z | CC-BY-4.0 | downloaded to data/raw/ (gitignored) |
| D002 | hybas_as_lev08_v1c.zip | https://data.hydrosheds.org/file/HydroBASINS/standard/hybas_as_lev08_v1c.zip | 2026-12-06T21:28Z | HydroSHEDS licence (free for commercial and non-commercial use per EE catalog page) | downloaded to data/raw/ (gitignored); extracted to data/raw/hybas_as_l |
| D003 | CA-data-paper-scripts.zip | https://zenodo.org/api/records/8147591/files/CA-data-paper-scripts.zip/content |  | CC-BY-4.0 | NOT downloaded (candidate next: R scripts |
| D004 | CA-data-paper-raw-data.zip | https://zenodo.org/api/records/8147591/files/CA-data-paper-raw-data.zip/content |  | CC-BY-4.0 | NOT downloaded (11.8 GB; mostly CHELSA climatology 5.4 GB + DEM deriva |
| D005 | CA-discharge.gpkg (record 7743778) | https://zenodo.org/api/records/7743778/files/CA-discharge.gpkg/content |  | CC-BY-4.0 | NOT downloaded |
| D006 | CA-data-paper-zenodo.zip (record 7743778) | https://zenodo.org/api/records/7743778/files/CA-data-paper-zenodo.zip/content |  | CC-BY-4.0 | NOT downloaded (6.06 GB; not 12 GB) |
| D007 | data/processed/catchment_*_hybas8.geojson + delineation_summary.json + domain_ids.json | derived: WWF/HydroSHEDS/v1/Basins/hybas_8 via Earth Engine (project amu-2026) | 2026-12-06T22:02Z | HydroSHEDS licence | derived (in git) |
| D008 | data/processed/country_areas.json + country_parts_*_LSIB2017.geojson + boundary_compari… | derived: USDOS/LSIB_SIMPLE/2017 and FAO/GAUL/2015/level0 via Earth Engine | 2026-12-06T22:05Z | LSIB public domain; GAUL per FAO terms (check before redistribution) | derived (in git) |
| D009 | data/processed/checkpoints/*.json and national_runoff_*_screening.csv | derived: ECMWF/ERA5_LAND/MONTHLY_AGGR runoff_sum (1991-01..2026-10) and IDAHO_EP | 2026-12-06T22:06Z..22:31Z | ERA5-Land: Copernicus licence; TerraClimate CC0 | derived (in git) |
| EFF01 | report_2-1-1_en.pdf | https://cawater-info.net/projects/peer-amudarya/pdf/report_2-1-1_en.pdf | 2026-12-06 | publisher terms (not redistributed) | downloaded to /workspace/amu_eff/ (not committed); text read for repor |
| EFF02 | wb_p504600.pdf | https://documents1.worldbank.org/curated/en/099042825213520583/pdf/BOSIB-8068c24 | 2026-12-06 | publisher terms (not redistributed) | downloaded to /workspace/amu_eff/ (not committed); text read for repor |
| EFF03 | wb_uz_irrig_2023.pdf | https://documents1.worldbank.org/curated/en/099022824155511451/pdf/P173250-ad71e | 2026-12-06 | publisher terms (not redistributed) | downloaded to /workspace/amu_eff/ (not committed); text read for repor |
| EFF04 | sic_pb14_2026.pdf | https://www.cawater-info.net/library/eng/sic-icwc-policy-brief-14-2026_e.pdf | 2026-12-06 | publisher terms (not redistributed) | downloaded to /workspace/amu_eff/ (not committed); text read for repor |
| EFF05 | 44458-012-tacr-01a.pdf | https://www.adb.org/sites/default/files/project-documents/44458-012-tacr-01a.pdf | 2026-12-06 | publisher terms (not redistributed) | downloaded to /workspace/amu_eff/ (not committed); text read for repor |
| EFF06 | adb_rrp.pdf | https://www.adb.org/sites/default/files/project-documents/44458-013-uzb-rrp.pdf | 2026-12-06 | publisher terms (not redistributed) | downloaded to /workspace/amu_eff/ (not committed); text read for repor |
| EFF07 | awan.pdf | https://cawater-info.net/amudarya-knowledge-base/papers/awan-et-al.pdf | 2026-12-06 | publisher terms (not redistributed) | downloaded to /workspace/amu_eff/ (not committed); text read for repor |
| EFF08 | d231-amudarya-newater-en.pdf | https://www.cawater-info.net/amudarya-knowledge-base/papers/d231-amudarya-newate | 2026-12-06 | publisher terms (not redistributed) | downloaded to /workspace/amu_eff/ (not committed); text read for repor |
| EFF09 | fao_uzb.pdf | https://openknowledge.fao.org/server/api/core/bitstreams/04340419-518f-4d46-b6f1 | 2026-12-06 | publisher terms (not redistributed) | downloaded to /workspace/amu_eff/ (not committed); text read for repor |
| EFF10 | 2024-11-26-CFTNI-Afghanistans-qoshtepa-canal-and-water-security-in-central-asia.pdf | https://cftni.org/wp-content/uploads/2024/11/2024-11-26-CFTNI-Afghanistans-qosht | 2026-12-06 | publisher terms (not redistributed) | downloaded to /workspace/amu_eff/ (not committed); text read for repor |
| EFF11 | faizee.pdf | https://www.cawater-info.net/afghanistan/pdf/faizee-et-al.pdf | 2026-12-06 | publisher terms (not redistributed) | downloaded to /workspace/amu_eff/ (not committed); text read for repor |
| EFF12 | govuz.pdf | https://api-portal.gov.uz/uploads/25/2025/12/02/dcdee042-06d2-a2e3-2d01-c8edccde | 2026-12-06 | publisher terms (not redistributed) | downloaded to /workspace/amu_eff/ (not committed); text read for repor |
| EFF13 | data/processed/efficiency/efficiency_figures.csv + efficiency_scenarios*.csv + qosh_tep… | derived: see source_url column per row in efficiency_figures.csv | 2026-12-06 | project-derived | committed |
| GLA01 | data/raw/glacier/rgi62_stats.csv | https://cluster.klima.uni-bremen.de/~oggm/rgi/rgi62_stats.csv | 2026-12-06T22:52Z | RGI 6.0 is CC-BY-4.0 (RGI Consortium 2017; not re-verified this session) | downloaded to data/raw/glacier/ (gitignored) |
| GLA02 | data/raw/glacier/hugonnet_2021_ds_rgi60_pergla_rates_10_20_worldwide.csv | https://cluster.klima.uni-bremen.de/~oggm/geodetic_ref_mb/hugonnet_2021_ds_rgi60 | 2026-12-06T22:52Z | NOT VERIFIED (original dataset doi:10.6096/13 on Theia/Sedoo; repository code is MIT) | downloaded to data/raw/glacier/ (gitignored) |
| GLA03 | data/raw/glacier/hugonnet_2021_regional_avg.csv | https://cluster.klima.uni-bremen.de/~oggm/geodetic_ref_mb/hugonnet_2021_regional | 2026-12-06T22:50Z | NOT VERIFIED (see GLA02) | downloaded to data/raw/glacier/ (gitignored) |
| GLA04 | (Earth Engine asset, not downloaded) | projects/sat-io/open-datasets/RGI/RGI_VECTOR_MERGED_V7 | 2026-12-06T22:53Z | RGI 7.0 CC-BY-4.0 (not re-verified) | queried via ee.Initialize(project=amu-2026) |
| D010 | data/raw/CA-data-paper-scripts.zip (only data/afg_discharge_data + README extracted to … | https://zenodo.org/api/records/8147591/files/CA-data-paper-scripts.zip/content | 2026-12-06T22:49Z | CC-BY-4.0 (contains USGS DS 529 PDF: public domain) | downloaded to data/raw/ (gitignored) |
| D011 | data/raw/neespi/neespi_<id>_monthly.csv (16 stations incl. Kerki 17011 1936-1985) | https://neespi.sr.unh.edu/cgi-bin/station/h_station_graph.pl?id=<id>&frmt=csv&ts | 2026-12-06T22:44Z | NOT STATED on page (related compilation Bodo 2000 doi:10.5065/1SJK-Y197 is CC-BY-4.0) | raw gitignored; metadata in data/processed/validation/neespi_station_m |
| D012 | data/processed/validation/* (station catchments GeoJSON; checkpoints; metrics; inventor… | derived: HydroBASINS lev12 + ERA5-Land + TerraClimate via Earth Engine; observed | 2026-12-06T22:43Z..23:00Z | derived (long-term statistics only for D011) | derived (in git) |
| QT01 | data/processed/qosh_tepa/osm_qosh_tepa_canal_ODbL.geojson | https://overpass-api.de/api/interpreter (OSM ways named "Qosh Tepa Canal") | 2026-12-06T22:53Z | ODbL 1.0 (c) OpenStreetMap contributors - attribution and share-alike apply | retrieved; committed |
| QT02 | data/processed/qosh_tepa/* (route, stations, quarterly indices, flags, greening, Landsa… | derived: COPERNICUS/S2_SR_HARMONIZED, COPERNICUS/S2_CLOUD_PROBABILITY (not used  | 2026-12-06 | Sentinel-2 and Landsat open (Copernicus/USGS); WorldCover CC-BY 4.0 | derived, committed |
| XC01 | data/processed/crosscheck/* (region areas, 518 annual checkpoints, annual region values… | derived via Earth Engine: NASA/FLDAS/NOAH01/C/GL/M/V001; NASA/GLDAS/V20/NOAH/G02 | 2026-12-06T23:20Z..23:51Z | NASA EOSDIS open data; CHIRPS public domain (CHG); Copernicus licence (ERA5-Land); CC0 (Te | committed (derived statistics only, no rasters) |
| XC02 | data/raw/docs/aquastat_aral_2012.pdf | https://openknowledge.fao.org/server/api/core/bitstreams/8531eff7-f8d7-46ce-a644 | 2026-12-06T23:18Z | FAO copyright (CC BY-NC-SA 3.0 IGO per FAO open knowledge; not redistributed) | downloaded to data/raw/docs (gitignored) |
| XC03 | UNECE/FAO (2010) FAO_report_e.pdf | https://unece.org/fileadmin/DAM/SPECA/documents/ecf/2010/FAO_report_e.pdf | 2026-12-06T23:18Z | unknown | NOT obtained: HTTP 403 Cloudflare challenge |
| AD01 | data/processed/addon/* (regions, climate annual/trends, SPI, cropland/NDVI proxy, popul… | derived via Earth Engine: ECMWF/ERA5_LAND/MONTHLY_AGGR; UCSB-CHG/CHIRPS/PENTAD;  | 2026-12-06T23:30Z..2026-12-07T00:10Z | Copernicus licence (ERA5-Land); CHIRPS public domain; NASA EOSDIS open (MODIS/GFSAD/SRTM); | committed (derived statistics and simplified region polygons only, no  |
| AD02 | NEESPI/UNH and CA-discharge annual series (gauge_annual_series.csv) | derived from D001 (CA-discharge v1.0) and UNH/NEESPI station pages (Bodo 2000, d | 2026-12-06 | CC-BY-4.0 (CA-discharge); NCAR/UCAR terms (R-ArcticNET-derived) | committed (annual means only) |
| AD03 | data/raw/addon_docs/wdi/*.json | https://api.worldbank.org/v2/country/AFG;KGZ;TJK;TKM;UZB/indicator/{ER.H2O.INTR. | 2026-12-06 | CC-BY 4.0 (World Bank) | downloaded to data/raw (gitignored); values used are in fairshare_inpu |
| AD04 | IPC Afghanistan AFI analysis Sep 2025-Sep 2026 | https://fscluster.org/sites/default/files/2025-12/IPC_Afghanistan_Acute_Food_Ins | 2026-12-06 | IPC/FSC terms (not redistributed) | PDF download refused (5 KB stub); text via web fetch tool; province fi |
| AD05 | data/raw/addon_docs/*.pdf (1946 Agreement EN/RU, 1958 Treaty, Ahmad & Wasiq 2004, FAO 2… | see reports/addon_use_fairshare_need_trends.md section 8 for URLs | 2026-12-06 | various copyrights (not redistributed) | downloaded to data/raw (gitignored) |
| AD06 | UNECE/FAO (2010) report (second attempt) | https://unece.org/fileadmin/DAM/SPECA/documents/ecf/2010/FAO_report_e.pdf | 2026-12-06T23:23Z | unknown | NOT obtained: HTML challenge page saved instead of PDF |
| AD07 | data/processed/addon/fairshare_t33_*.csv | derived: data/processed/crosscheck/reconciliation_screening.csv (REM-8 S1) + dat | 2026-12-07 | as AD01/XC01 | committed |
| G001 | grdc_92084.zip (52 *_Q_Day.Cmd.txt + stationbasins.geojson) | GRDC Data Portal https://grdc.bafg.de/ (request 92084; download link e-mailed to | 2026-12-07T01:10Z | GRDC Terms of Use: research only; no redistribution of original data; derived statistics p | downloaded to data/raw/grdc/ (gitignored; NEVER commit or redistribute |

### 3.1 Google Earth Engine collections read by the scripts

Earth Engine collections were queried on 6–7 December 2026. The aggregated results (not rasters) are in `data_derived/checkpoints/`, `data_derived/crosscheck/checkpoints/`, `data_derived/validation/checkpoints/` and `data_derived/addon/checkpoints/`.

| Earth Engine identifier | Dataset | Licence | Read by |
|---|---|---|---|
| `COPERNICUS/S2` | Sentinel-2 (ESA/Copernicus) | Copernicus open licence | build_evidence_bundle.py |
| `COPERNICUS/S2_CLOUD_PROBABILITY` | Sentinel-2 (ESA/Copernicus) | Copernicus open licence | qosh_tepa_common.py |
| `COPERNICUS/S2_SR_HARMONIZED` | Sentinel-2 (ESA/Copernicus) | Copernicus open licence | qosh_tepa_common.py |
| `ECMWF/ERA5_LAND/MONTHLY_AGGR` | ERA5-Land hourly/monthly reanalysis (ECMWF) | Copernicus licence; attribution required | addon_gee.py, crosscheck_gee.py, gee_runoff_screening.py, gee_station_validation |
| `ESA/WorldCover` | ESA WorldCover | CC BY 4.0 | build_evidence_bundle.py |
| `ESA/WorldCover/v100` | ESA WorldCover | CC BY 4.0 | addon_gee.py |
| `ESA/WorldCover/v100/2020` | ESA WorldCover | CC BY 4.0 | qosh_tepa_cropland.py |
| `ESA/WorldCover/v200` | ESA WorldCover | CC BY 4.0 | addon_gee.py |
| `ESA/WorldCover/v200/2021` | ESA WorldCover | CC BY 4.0 | qosh_tepa_cropland.py |
| `FAO/GAUL` | FAO GAUL 2015 boundaries | FAO terms (to be confirmed) | build_evidence_bundle.py |
| `FAO/GAUL/2015/level0` | FAO GAUL 2015 boundaries | FAO terms (to be confirmed) | gee_runoff_screening.py |
| `FAO/GAUL/2015/level1` | FAO GAUL 2015 boundaries | FAO terms (to be confirmed) | addon_gee.py |
| `IDAHO_EPSCOR/TERRACLIMATE` | TerraClimate (University of Idaho) | CC0 / public domain as recorded in DATA_MANIFEST D009 | crosscheck_gee.py, gee_runoff_screening.py, gee_station_validation.py, r2_produc |
| `JRC/GHSL` | GHSL population grid (EU JRC) | CC BY 4.0 | build_evidence_bundle.py |
| `JRC/GHSL/P2023A/GHS_POP` | GHSL population grid (EU JRC) | CC BY 4.0 | addon_gee.py |
| `JRC/GSW` | Global Surface Water (EU JRC) | Copernicus open licence | build_evidence_bundle.py |
| `JRC/GSW1_4/GlobalSurfaceWater` | Global Surface Water (EU JRC) | Copernicus open licence | addon_gee.py |
| `LANDSAT/LC08/C02/T1_L2` | Landsat 8/9 Collection 2 (USGS) | USGS open data | qosh_tepa_landsat.py |
| `LANDSAT/LC09/C02/T1_L2` | Landsat 8/9 Collection 2 (USGS) | USGS open data | qosh_tepa_landsat.py |
| `MODIS/061/MCD12Q1` | MODIS products (NASA) | NASA open data | addon_gee.py |
| `MODIS/061/MOD10A1` | MODIS products (NASA) | NASA open data | crosscheck_gee.py |
| `MODIS/061/MOD13Q1` | MODIS products (NASA) | NASA open data | addon_gee.py |
| `MODIS/061/MOD16A2GF` | MODIS products (NASA) | NASA open data | crosscheck_gee.py, r2_products_calibration_uncertainty.py |
| `NASA/FLDAS` | FLDAS (NASA) | NASA open data | build_evidence_bundle.py |
| `NASA/FLDAS/NOAH01/C/GL/M/V001` | FLDAS (NASA) | NASA open data | crosscheck_gee.py, r2_products_calibration_uncertainty.py |
| `NASA/GLDAS` | GLDAS land-surface models (NASA) | NASA open data | build_evidence_bundle.py |
| `NASA/GLDAS/V021/NOAH/G025/T3H` | GLDAS land-surface models (NASA) | NASA open data | crosscheck_gee.py, r2_products_calibration_uncertainty.py |
| `NASA/GLDAS/V022/CLSM/G025/DA1D` | GLDAS land-surface models (NASA) | NASA open data | crosscheck_gee.py, r2_products_calibration_uncertainty.py |
| `NASA/GLDAS/V20/NOAH/G025/T3H` | GLDAS land-surface models (NASA) | NASA open data | crosscheck_gee.py, r2_products_calibration_uncertainty.py |
| `UCSB-CHG/CHIRPS/PENTAD` | CHIRPS precipitation (Climate Hazards Group) | public domain | addon_gee.py, crosscheck_gee.py, r2_products_calibration_uncertainty.py |
| `USDOS/LSIB` | LSIB 2017 boundaries (US Department of State) | public domain | build_evidence_bundle.py |
| `USDOS/LSIB_SIMPLE/2017` | LSIB 2017 boundaries (US Department of State) | public domain | gee_runoff_screening.py |
| `USGS/GFSAD` | GFSAD1000 cropland (USGS) | public domain | build_evidence_bundle.py |
| `USGS/GFSAD1000_V1` | GFSAD1000 cropland (USGS) | public domain | addon_gee.py |
| `USGS/GMTED2010_FULL` |  | see DATA_MANIFEST | r3_glacier_degree_day_gee.py |
| `USGS/SRTM` | SRTM elevation (USGS) | public domain | build_evidence_bundle.py |
| `USGS/SRTMGL1_003` | SRTM elevation (USGS) | public domain | addon_gee.py |
| `WWF/HydroSHEDS` | HydroBASINS catchments (WWF/HydroSHEDS) | HydroSHEDS licence | build_evidence_bundle.py |
| `WWF/HydroSHEDS/v1/Basins/hybas_12` | HydroBASINS catchments (WWF/HydroSHEDS) | HydroSHEDS licence | crosscheck_gee.py, gee_station_validation.py |
| `WWF/HydroSHEDS/v1/Basins/hybas_8` | HydroBASINS catchments (WWF/HydroSHEDS) | HydroSHEDS licence | gee_runoff_screening.py |
| `projects/pml` | PML-V2 evapotranspiration | to be confirmed (see DATA_MANIFEST) | build_evidence_bundle.py |
| `projects/pml_evapotranspiration/PML/OUTPUT/PML_V22a` | PML-V2 evapotranspiration | to be confirmed (see DATA_MANIFEST) | crosscheck_gee.py, r2_products_calibration_uncertainty.py |
| `projects/sat-io` | RGI 7.0 glacier outlines (community asset) | CC BY 4.0 (not re-verified) | build_evidence_bundle.py |
| `projects/sat-io/open-datasets/RGI/RGI_VECTOR_MERGED_V7` | RGI 7.0 glacier outlines (community asset) | CC BY 4.0 (not re-verified) | glacier_by_country.py |

### 3.2 Gauge records

- **CA-discharge v1.0** (Marti et al., 2023; Zenodo 10.5281/zenodo.8147591; CC BY 4.0): 56 Amu-region gauges with series, including 34 Afghan gauges (1960–1978, from USGS Data Series 529).
- **UNH/NEESPI station pages**: monthly series for Kerki (1936–1985) and 15 other stations; terms not stated, therefore not redistributed.
- **Global Runoff Data Centre (GRDC):** observed daily gauge records, obtained by request 92084 on 7 December 2026 under the GRDC terms of use. The raw files are not redistributed; derived summary tables (`data_derived/grdc/`, `logs/grdc_validation_run_log.md`, Table A5 of the research paper) are included. Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany. The GRDC check is step 9 of the pipeline and section 5.9.
## 4. Pipeline in brief

1. **Delineation** (`gee_runoff_screening.py delineate`): the Kerki catchment and the wider Amu domain from HydroBASINS level 8; country parts from LSIB 2017.
2. **Runoff generation** (`gee_runoff_screening.py runoff`, `crosscheck_gee.py`): monthly runoff from ERA5-Land, TerraClimate, GLDAS, FLDAS and others summed over catchments and country parts, 1991–2025.
3. **Aggregation** (`aggregate_screening.py`, `crosscheck_analyze.py`): annual and mean volumes by country and product.
4. **Gauge correction** (`gee_station_validation.py`, `validation_compare.py`, `crosscheck_analyze.py`): model-to-observed ratios at gauges; steps S0–S5 (below).
5. **Use, need, trends** (`addon_*.py`): irrigated-area proxy, population and drought indicators, gauge trends.
6. **Allocation scenarios and uncertainty** (`fairshare_t33.py`): seven Article 6 factors; scenarios S0–S5 and Ref; 20,000 Dirichlet draws; one-at-a-time tests.
7. **Qosh Tepa satellite watch** (`qosh_tepa_*.py`): canal route, excavation and water signatures, greening, implied use, spill-site open water.
8. **Offsets** (`addon_qosh_offset.py`, `scenario_calc.py`): lining and downstream-efficiency scenarios.
9. **GRDC observed check** (`grdc_validation.py`): annual and monthly summaries of GRDC daily records, Kerki mean and trend, and the observed Afghan budget.

Reconciliation steps (`data_derived/crosscheck/afghan_share_ranges_screening.csv`): S0 raw model generation (Balkh–Khulm excluded); S1 gauge-based bias correction (26.77–32.34%); S2 actively drained area only; S3 Kunduz as observed flow at the mouth; S4 hypothesis, Afghan Panj bank credited to the Panj (12.40–13.61%); S5 residual against the published 11.7 of 78.46 km³ (14.91%).
Allocation scenarios (`data_derived/addon/fairshare_t33_scenarios.csv`): S0 pure contribution; S1 equal weights, seven factors; S2 physical-geography emphasis; S3 existing-use emphasis; S4 needs emphasis; S5 contribution-anchored; Ref status quo (Protocol 566 limits, 3.30%).

## 5. How to reproduce each headline number

Commands are run from the repository root. “Online” steps need Earth Engine access and take minutes to hours; “offline” steps use only files in the bundle (plus the gauge files named). Offline steps marked ✔ were re-run from committed inputs on 7 December 2026 with byte-identical outputs (section 6).

### 5.1 Afghan contribution 26.77–32.34% (and steps S0–S5)

Expected: `reconciliation_screening.csv` step S1 gives 26.77% (GLDAS-2.0, variant A) to 32.34% (ERA5-Land, variant A); 19.62–22.31 km³ of 68.98–78.73 km³.

```
# online (once): regions and runoff checkpoints
cd src && ../gee-venv/bin/python crosscheck_gee.py areas && ../gee-venv/bin/python crosscheck_gee.py run --workers 8 && cd ..
# offline ✔ (needs the gauge files, see 7): station comparison, then reconciliation
.venv/bin/python src/validation_compare.py
.venv/bin/python src/crosscheck_analyze.py
```

Outputs: `data/processed/crosscheck/reconciliation_screening.csv`, `afghan_share_ranges_screening.csv`. The first-stage Kerki catchment and country parts come from `gee_runoff_screening.py delineate|countries|runoff` followed by `aggregate_screening.py` ✔ (offline).

### 5.2 Qosh Tepa: excavation to km 190.5 of 229 km; water only to km 70; implied use 0.09–0.55 km³ = 0.17–1.03% of Kerki flow

```
# online: route, stations, quarterly indices (Sentinel-2/Landsat via Earth Engine)
python src/qosh_tepa_route.py
NARROW=1 python src/qosh_tepa_stations.py && python src/qosh_tepa_stations.py
NARROW=1 python src/qosh_tepa_progress.py && python src/qosh_tepa_progress.py
python src/qosh_tepa_analyze_progress.py && NARROW=1 python src/qosh_tepa_analyze_progress.py
python src/qosh_tepa_progress_summary.py && python src/qosh_tepa_firstdetect.py
python src/qosh_tepa_cropland.py && python src/qosh_tepa_landsat.py
python src/qosh_tepa_spill_site.py && python src/qosh_tepa_seepage.py
# offline ✔: implied use and the percentage check
.venv/bin/python src/qosh_tepa_cropland_summary.py   # needs matplotlib and ee importable (use gee-venv)
python3 src/bundle_arithmetic_checks.py
```

Expected: `progress_by_year_narrow_screening.csv` (2025: 190.5 km); `wateruse_screening.csv` (central 2025 cases 0.09–0.55 km³; all 54 cases 0.05–1.03 km³); `arithmetic_checks.csv` rows A1–A4. See `methods_reports/qosh_tepa_satellite_watch.md` for the detector design and the false-positive (placebo) test. The 53.4 km³ denominator is explained in `OPEN_ITEMS.md`.

### 5.3 Fair-share scenarios S0–S5 and Monte Carlo

```
python src/fairshare_t33.py      # offline ✔; reads crosscheck/reconciliation_screening.csv and addon/fairshare_inputs.csv
python src/addon_fairshare.py    # offline ✔; earlier FAO-basis version, kept for provenance
```

Expected: Afghan median share 14.37% (FAO basis) and 16.54% (gauge-corrected basis; 5–95% range 11.20–22.72%) in `fairshare_t33_montecarlo_summary.csv`; status quo 3.30% in `fairshare_t33_scenarios.csv`. Random draws use fixed seeds, so the outputs are exactly repeatable.

### 5.4 Afghan use 2.1–5.3 km³

```
cd src && ../gee-venv/bin/python addon_gee.py regions && ../gee-venv/bin/python addon_gee.py cropland && cd ..   # online
../gee-venv/bin/python src/addon_afghan_use.py   # offline ✔
```

Expected: `afghan_use_vs_contribution.csv` (5.26 km³ from 405,000 ha at 13,000 m³/ha; 2.11 km³ at 5,200 m³/ha; Protocol 566 assumption 2.1 km³); `afghan_irrigated_proxy_trend.csv` (2,921–5,218 km² across thresholds).

### 5.5 Need, drought and population

```
cd src && ../gee-venv/bin/python addon_gee.py climate && ../gee-venv/bin/python addon_gee.py population && cd ..   # online
../gee-venv/bin/python src/addon_climate_need.py   # offline ✔
```

### 5.6 Gauge trends

```
../gee-venv/bin/python src/addon_trends_gauges.py   # offline ✔, needs the gauge files (7)
```

### 5.7 Offsets, canal losses and glaciers

```
.venv/bin/python src/addon_qosh_offset.py   # offline ✔
python3 data/processed/efficiency/scenario_calc.py
.venv/bin/python src/glacier_by_country.py data/raw/glacier && .venv/bin/python src/glacier_compare_runoff.py   # glacier tables need RGI 6.0 and Hugonnet et al. (2021) downloads (see 7); log: logs/glacier_run_log.md
python3 src/bundle_arithmetic_checks.py   # canal-loss sum, per-resident figures, use percentages, ratios and offset subset
```

### 5.8 GRDC observed check (Table A5): Kerki 53.4 km³ a year (1936–1985); Afghan share 27.8–37.1% (1965–1977, unrounded Panj-bank proxies)

The raw GRDC files are not part of the bundle. Request the stations from the GRDC (https://grdc.bafg.de; the request used here is 92084), unzip to `data/raw/grdc/grdc_92084/`, then:

```
../gee-venv/bin/python src/grdc_validation.py   # offline; needs the GRDC files and the validation checkpoints; about 4 s
```
Expected: `data_derived/grdc/grdc_kerki_check.csv` (Kerki 1936–1985: 53.44 km³ a year; GRDC against NEESPI 0.04% mean difference) and `grdc_afghan_contribution.csv`. The derived tables in the bundle can be inspected without the raw files.

### 5.9 Rebuilding this bundle

```
python3 src/build_evidence_bundle.py
```
The script reads the registers, regenerates every document in the bundle, scans for secrets, writes `MANIFEST_SHA256.txt` and builds the zip archives. It is idempotent.

## 6. Independent re-run record

On 7 December 2026 the repository was exported at the last commit touching the analysis inputs (repository commit 2eb2de8 (26 December 2026); working copy had uncommitted changes to the inputs) into an empty directory, and the following scripts were re-run: `aggregate_screening.py`, `validation_compare.py`, `crosscheck_analyze.py`, `fairshare_t33.py`, `addon_fairshare.py`, `addon_qosh_offset.py`, `addon_afghan_use.py`, `addon_climate_need.py`, `addon_trends_gauges.py` and `qosh_tepa_cropland_summary.py`. The observed-gauge files that these scripts require (`data/raw`, not redistributed) were supplied from the original download. A recursive comparison of `data/processed` with the committed copy showed no differences: the outputs were byte-identical. Steps that need Earth Engine were not repeated; their checkpoints are the committed record.

## 7. What cannot be repeated from the bundle alone

- **Earth Engine steps** need the reader's own Earth Engine account (section 2); the aggregated checkpoint files are included so that the offline steps can start from them.
- **Gauge files** required by `validation_compare.py`, `crosscheck_analyze.py` and `addon_trends_gauges.py`: obtain CA-discharge v1.0 from Zenodo (10.5281/zenodo.8147591, CC BY 4.0) and run `src/export_station_candidates.py`; obtain the UNH/NEESPI station CSVs with `src/fetch_neespi.py` (public pages). GRDC records, when received, must not be shared.
- **Glacier tables**: RGI 6.2 (`rgi62_stats.csv`) and the Hugonnet et al. (2021) per-glacier rates are public downloads named at the top of `glacier_by_country.py`.
- **Published documents** (treaties, reports, articles) are cited, not included; the evidence register and `EXTERNAL_SOURCE_STATUS.md` state what was read.

## 8. Limits

See `VALIDATION_AND_UNCERTAINTY.md` for the uncertainty log and `OPEN_ITEMS.md` for what remains to be completed. This bundle documents a draft; it does not claim peer review.

