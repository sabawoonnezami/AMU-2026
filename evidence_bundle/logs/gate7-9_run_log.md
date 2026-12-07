# Gates 7-9 groundwork - run log (SCREENING, uncalibrated)

All times Europe/London (= UTC). Executed on the box on 2026-12-06. Earth Engine project `amu-2026`, earthengine-api 1.7.55 (gee-venv,
Python 3.13.5); analysis in repo `.venv` (pandas 3.1.2, geopandas). Results: `reports/validation_screening.md`.

## Code (sha256 at final run)
| file | sha256 | role |
|---|---|---|
| src/export_station_candidates.py | 5032e9318fa0762166b35852cba0dd613f1f10c6a9c5b900d32399c010515eaf | gpkg -> 56 station candidates + monthly observed series (data/raw) |
| src/fetch_neespi.py | d6b00d5968e18833b480931d48f86eff9ad40a6fde93f2e9955bfcf214d8bd10 | UNH/NEESPI metadata + monthly CSVs (16 stations) |
| src/gee_station_validation.py | 383166496150e787ce185f292bd9b734d5ea2cf1a9d7b2e6b4f1165fec01f37c | HydroBASINS-12 delineation + EE runoff per station |
| src/validation_compare.py | 424cc2781233424f72e7d38354369d8f276a85380a0452f52ce38c9acaa77149 | ratios, NSE, KGE, Kerki sub-periods |
| src/station_inventory.py | a0837f8317a275d18bbc9b57da7ae806f144268137c852702a978f5fcd06c4a3 | inventory |
| src/sensitivity_blind_rivers.py | bba1ec93c03f1637fe4795fb414398ab61da9be0c61684e4c33aec20b94d19a9 | AFG Kerki without Balkh/Khulm |
(Values verified unchanged immediately before the commit.)

## Timeline
| time | step | result |
|---|---|---|
| 22:41 | export_station_candidates | 56 stations, 19,666 complete station-months (decadal series need all 3 decades; the data paper accepts 2 of 3) |
| 22:42-22:43 | delineate (gpkg set) | 57 catchments (56 + Kerki point); level-12 MAIN_BAS 4120050220 with 4,917 polygons; log logs/gee_station_delineate_run1.txt |
| 22:43 | export | station_catchments_hybas12.geojson |
| 22:43-22:54 | runoff (gpkg set, 6 workers) | 136 year-jobs (ERA5-Land 1950-2021, TerraClimate 1958-2021), 0 failed; 4 transient "Too many concurrent aggregations" retries |
| 22:44-22:45 | fetch_neespi | 16 station pages + CSVs (-9999 = missing) |
| 22:46 | delineate + export (NEESPI set) | 8 catchments |
| 22:46-22:58 | runoff (NEESPI set, 3 workers) | 136 year-jobs, 0 failed; 12 transient retries |
| 22:48-22:49 | CA-data-paper-scripts.zip download | 228,239,992 bytes, md5 d8e23140c274126db6bbc43d4208222b = Zenodo published md5; sha256 d7c5ccc73d5eb92d14baebcf348063430dd28d1a710099952c4cec4c3990a843; only data/afg_discharge_data and README extracted (data/raw/ca_scripts) |
| ~23:00 | validation_compare, station_inventory, sensitivity_blind_rivers | CSVs in data/processed/validation |

## Errors / issues
* "Too many concurrent aggregations" (EE concurrency limit when two runs used 9 workers): all retried successfully.
* Kirk (16223, Zarafshan) snapped to a level-12 polygon outside the Amu MAIN_BAS -> excluded (area 0).
* Earlier partial run of validation_compare (while runs were still going) is superseded by logs/validation_compare_run2.txt.
* GDEX (NCAR Bodo dataset) data access redirects to a login -> not downloaded (new account would be needed).
* UNECE PDF fetch returned HTML -> figure taken from it is marked unverified.

## Sources opened this run (accessed 2026-12-06)
USGS DS 529 page https://pubs.usgs.gov/publication/ds529 and the PDF in the Zenodo scripts zip; Marti et al. 2023
https://www.nature.com/articles/s41597-023-02474-8; NEESPI station pages https://neespi.sr.unh.edu/cgi-bin/station/hydro_station.pl?id=17011
(and ids listed in neespi_station_meta.json); NCAR GDEX https://data.ucar.edu/en/dataset/monthly-discharges-for-rivers-and-streams-of-the-former-soviet-union
(metadata); GRDC portal/guide/FAQ/policy https://grdc.bafg.de/data/data_portal/ , https://grdc.bafg.de/downloads/policy_guidelines.pdf;
FAO AQUASTAT Aral Sea overview 2012 (PDF) https://openknowledge.fao.org/server/api/core/bitstreams/8531eff7-f8d7-46ce-a644-168ea15ab5a5/content;
World Bank / Ahmad & Wasiq 2004 PDF https://documents1.worldbank.org/curated/en/434761468767735080/pdf/297030PAPER0Water0resource0Amu0Darya.pdf;
CAWater-info Afghanistan https://www.cawater-info.net/afghanistan/water_e.htm; SIC ICWC PEER report 2.1 https://cawater-info.net/projects/peer-amudarya/pdf/report_2-1_en.pdf
and BWO Amudarya http://www.cawater-info.net/library/eng/bvo_amudarya.pdf (search-result excerpts); CAREWIB https://www.cawater-info.net/carewib/index_e.htm (search excerpt).
