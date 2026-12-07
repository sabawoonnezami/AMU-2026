# Glacier analysis run log (7 December 2026)

**Input.** Local copies of the Randolph Glacier Inventory 6.2 attribute table (`data/raw/glacier/rgi62_stats.csv`) and the Hugonnet et al. (2021) per-glacier geodetic rates (`data/raw/glacier/hugonnet_2021_ds_rgi60_pergla_rates_10_20_worldwide.csv`), as named at the top of `src/glacier_by_country.py`. Catchment and country parts: `data/processed/catchment_kerki_hybas8.geojson`, `data/processed/country_parts_kerki_LSIB2017.geojson`. The raw inventory and rate tables are not redistributed (licence not verified for the per-glacier table).

**Commands.**

```
# RGI 6.0 + Hugonnet route (offline)
SKIP_RGI7=1 .venv/bin/python src/glacier_by_country.py data/raw/glacier

# Full run, including the RGI 7.0 area cross-check in Earth Engine
PYTHONPATH=.venv/lib/python3.13/site-packages /workspace/gee-venv/bin/python src/glacier_by_country.py data/raw/glacier

.venv/bin/python src/glacier_compare_runoff.py
```

Environment: Python 3.13, pandas and shapely from the repository `.venv`; `ee.Initialize(project='amu-2026')` for the RGI 7.0 step only. Runtime: a few seconds for the RGI 6.0 route; about two minutes for the RGI 7.0 query.

**Result (7 December 2026).** Every written table is byte-identical to the committed version:

- `data/processed/glacier/glacier_kerki_country_summary.csv`
- `data/processed/glacier/glacier_kerki_rgi6_hugonnet_per_glacier.csv`
- `data/processed/glacier/glacier_kerki_o2region_country.csv`
- `data/processed/glacier/glacier_kerki_rgi7_area_per_glacier.csv`
- `data/processed/glacier/glacier_imbalance_vs_screening_runoff.csv`

Console (abridged): 11,671 RGI 6.0 glaciers in the catchment; area 9,736.548 km²; no unassigned centroids. Country totals match Table 11 (Afghanistan 3,612 glaciers, 2,388.9 km², loss 0.382 km³/yr; Tajikistan 7,431, 6,753.9 km², 0.778 km³/yr; catchment total loss 1.232 km³/yr). RGI 7.0 area cross-check: 18,042 glaciers, 10,124 km². Imbalance against uncorrected screening runoff: 1.55% (ERA5-Land) and 2.10% (TerraClimate).

**Method notes.** Each glacier is assigned to the catchment and to a country by its centroid; outlines are not clipped. Units: Hugonnet `dmdt` in Gt/yr equals km³ water-equivalent per year. Unmeasured glaciers are filled with the area-weighted mean specific balance of measured glaciers in the same RGI O2 region, as in the script.
