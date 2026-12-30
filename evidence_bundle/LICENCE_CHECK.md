# Licence and redistribution check

Status: v0.1. This check records what the bundle includes, what it leaves out and why. It is a working record, not legal advice; licence choices for the author's own material await his approval.

## 1. Not included, and where to obtain it

| Material | Reason | How to obtain |
|---|---|---|
| GRDC observed gauge records (raw daily files, `data/raw/grdc/`) | GRDC terms forbid redistribution; only derived summary statistics are included | Global Runoff Data Centre, Koblenz (https://grdc.bafg.de) through its data request portal; credit the GRDC when used |
| `data/raw/` (all raw downloads) | Size, and third-party licences | Sources and checksums in `DATA_MANIFEST.csv` (CA-discharge, HydroBASINS, RGI, treaty and report PDFs) |
| UNH/NEESPI row-level observed series (Kerki 1936–1985 and others) | Terms not stated on the source pages | Public station pages at neespi.sr.unh.edu; `src/fetch_neespi.py`. Derived statistics are included; the annual series rows are removed from `data_derived/addon/gauge_annual_series.csv` |
| Hugonnet et al. (2021) per-glacier table (`glacier_kerki_rgi6_hugonnet_per_glacier.csv`) | Redistribution licence not verified | Theia/Sedoo doi:10.6096/13 or the OGGM mirror named in `glacier_by_country.py` |
| Literature PDFs (treaties, FAO, World Bank, CFTNI, journal articles) | Publisher copyright | Citations in the papers; DOIs and URLs in `BIBLIOGRAPHY.md` of the repository |
| IPC Afghanistan report (2025) | IPC terms | IPC website; only transcribed province figures are included |
| Author's private notes (`notes/`) and working files (`config/`, task and decision logs) | Private | Not part of the bundle |
| Credentials, tokens and keys | None exist in the repository; a scan is run on every build | — |

## 2. Included data, with licence notes

Derived aggregates only (no rasters). Files marked “email zip” are in the zip intended for e-mail; files marked “full zip only” are in the larger archive and in the repository.

| File | Licence or handling | Where |
|---|---|---|
| boundary_comparison_LSIB_vs_GAUL_screening.csv | Area statistics only; GAUL terms (FAO) to be confirmed; no GAUL geometries included | email zip |
| catchment_balkh_khulm_hybas8.geojson | HydroSHEDS licence (derived polygons); confirm terms before a public archive | email zip |
| catchment_kashkadarya_hybas8.geojson | HydroSHEDS licence (derived polygons); confirm terms before a public archive | email zip |
| catchment_kerki_hybas8.geojson | HydroSHEDS licence (derived polygons); confirm terms before a public archive | email zip |
| catchment_sarepul_shirintagab_hybas8.geojson | HydroSHEDS licence (derived polygons); confirm terms before a public archive | email zip |
| catchment_zarafshan_hybas8.geojson | HydroSHEDS licence (derived polygons); confirm terms before a public archive | email zip |
| checkpoint_inventory.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| context_2024_2025_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| country_areas.json | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| country_parts_kerki_LSIB2017.geojson | LSIB 2017 (US Department of State, public domain) intersected with HydroSHEDS polygons | email zip |
| delineation_summary.json | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| domain_ids.json | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| national_runoff_annual_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| national_runoff_monthly_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| national_runoff_summary_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| negative_runoff_audit_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| negative_runoff_worst_months_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| published_estimates.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| published_estimates_decomposition.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| terminal_tributary_subtrees.json | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| volume_closure_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/addon_regions.geojson | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/addon_regions.json | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/afghan_cropland_series.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/afghan_cropland_static.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/afghan_irrigated_proxy_trend.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/afghan_use_sources.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/afghan_use_vs_contribution.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/arithmetic_checks.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/climate_annual_regions.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/climate_trends.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/fairshare_inputs.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/fairshare_montecarlo_summary.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/fairshare_oat_sensitivity.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/fairshare_scenarios.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/fairshare_t33_contributions.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/fairshare_t33_montecarlo_summary.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/fairshare_t33_oat_sensitivity.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/fairshare_t33_scenarios.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/gauge_annual_series.csv | CA-discharge v1.0 (CC BY 4.0) rows only; UNH/NEESPI-derived rows (terms not stated) are removed from the bundle copy | email zip — 1113 of 1419 rows retained (UNH/NEESPI-derived rows removed) |
| addon/gauge_lowflow_years.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/gauge_trends.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/ipc_north_afghanistan.csv | Province figures transcribed from IPC (2025); the IPC report is cited, not redistributed | email zip |
| addon/need_vulnerability.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/nine_km3_claim_verification.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/population_basin.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/population_provinces.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/qosh_offset_required_gain.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/qosh_offset_scenarios.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| addon/spi_drought_frequency.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| crosscheck/afghan_share_ranges_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| crosscheck/annual_region_values_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| crosscheck/checkpoint_inventory_crosscheck.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| crosscheck/kerki_split_by_dataset_1991_2020_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| crosscheck/kunduz_correction_scenarios_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| crosscheck/kunduz_gauge_ratios_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| crosscheck/panj_amu_domain_share_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| crosscheck/panj_bank_split_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| crosscheck/reconciliation_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| crosscheck/region_areas.json | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| crosscheck/validation_ratios_by_dataset_screening.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| efficiency/efficiency_figures.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| efficiency/efficiency_scenarios.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| efficiency/efficiency_scenarios_vs_qosh_tepa.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| efficiency/qosh_tepa_efficiency_sensitivity.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| glacier/glacier_imbalance_vs_screening_runoff.csv | RGI 6.0 CC BY 4.0 and Hugonnet et al. (2021) aggregates; summary statistics only | email zip |
| glacier/glacier_kerki_country_summary.csv | RGI 6.0 CC BY 4.0 and Hugonnet et al. (2021) aggregates; summary statistics only | email zip |
| glacier/glacier_kerki_o2region_country.csv | RGI 6.0 CC BY 4.0 and Hugonnet et al. (2021) aggregates; summary statistics only | email zip |
| qosh_tepa/canal_flank_water_vegetation_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/command_area_greenness_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/command_area_summary_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/landsat_summer_green_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/osm_qosh_tepa_canal_ODbL.geojson | ODbL 1.0, © OpenStreetMap contributors; the derivative database remains under ODbL | email zip |
| qosh_tepa/panel_scene_ids_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/progress_by_year_narrow_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/progress_by_year_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/progress_flag_fraction_by_10km_segment_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/progress_summary_by_year_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/qosh_tepa_route_snapped_screening.geojson | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/qosh_tepa_route_traced_screening.geojson | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/route_station_quarter_detail_narrow_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/segment_first_detection_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/spill_site_monthly_water_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/spill_site_scene_water_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/station_year_flags_narrow_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/station_year_flags_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/stations_narrow_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/stations_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/water_by_quarter_narrow_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/water_by_quarter_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| qosh_tepa/wateruse_screening.csv | Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0) | email zip |
| r1/boundary_areas.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/boundary_overlaps.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/boundary_rerun_meta.json | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/components_by_fao_basin.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/corrected_volumes_by_boundary_period.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/fao_panj_amu_parts.json | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/karim_volume_depth_decomposition.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/panj_bank_leave_one_out.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/panj_bank_meta.json | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/panj_bank_method_summary.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/panj_bank_methods_by_proxy.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/panj_bank_share_propagation.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/panj_bank_share_propagation_summary.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/panj_reach_increments_observed.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/panj_reach_proxy_shares.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/panj_upstream_proxy_shares.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/raw_volumes_by_boundary_period.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/tc_v11_annual_by_boundary.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/tc_v11_fao_fraction_by_component.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/tc_v11_vs_gee_tc_annual.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r1/tc_v11_vs_gee_tc_summary.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/item5_period_coverage.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/item5_units_scale_audit.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/item5_water_balance_and_masks.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/item6_out_of_sample_summary.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/item6_out_of_sample_tests.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/item6_post1992_gauge_inventory.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/item6_ratio_stationarity.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/item6_s1_sensitivity_post1992_vakhsh.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/item7_gauge_ratio_bootstrap.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/item7_proxy_fraction_propagation.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/item7_s1_bootstrap_intervals.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/item7_stationarity_sensitivity.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/karim_like_for_like_2008_2020.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/proxy_transfer_across_border.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/s1_reproduction_and_common_period.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/split_sample_skill_by_gauge.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/split_sample_skill_folds.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r2/split_sample_skill_summary.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/glacier_centroid_t2m_clim_2000_2019.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/r3_item10_degree_day_sensitivity.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/r3_item10_glacier_components_by_country.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/r3_item10_snowmelt_era5land.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/r3_item11_basin_definitions.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/r3_item11_drought_index.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/r3_item11_drought_scenarios.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/r3_item11_environmental_flow_scenarios.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/r3_item11_paired_contribution_volumes.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/r3_item11_smakhtin_ewr_kerki.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/r3_item8_peer_balance.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/r3_item8_recoverable_fraction.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| r3/r3_item8_use_components.csv | Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md | email zip |
| validation/afghanistan_kerki_excl_blind_rivers_screening.csv | Derived statistics; observed series only from CA-discharge v1.0 (CC BY 4.0) | email zip |
| validation/kerki_subperiods_screening.csv | Derived statistics; observed series only from CA-discharge v1.0 (CC BY 4.0) | email zip |
| validation/station_annual_pairs_screening.csv | Observed annual values from CA-discharge v1.0 stations only (CC BY 4.0); UNH/NEESPI and GRDC series are not included | email zip |
| validation/station_candidates.json | Derived statistics; observed series only from CA-discharge v1.0 (CC BY 4.0) | email zip |
| validation/station_delineation_hybas12.json | Derived statistics; observed series only from CA-discharge v1.0 (CC BY 4.0) | email zip |
| validation/station_delineation_hybas12_neespi.json | Derived statistics; observed series only from CA-discharge v1.0 (CC BY 4.0) | email zip |
| validation/station_inventory.csv | Derived statistics; observed series only from CA-discharge v1.0 (CC BY 4.0) | email zip |
| validation/station_validation_metrics_screening.csv | Derived statistics; observed series only from CA-discharge v1.0 (CC BY 4.0) | email zip |
| grdc/grdc_afghan_contribution.csv | Summary statistics derived from GRDC daily records (annual means, ratios, shares). No daily or monthly GRDC series. Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany | email zip |
| grdc/grdc_afghan_contribution_by_year.csv | Summary statistics derived from GRDC daily records (annual means, ratios, shares). No daily or monthly GRDC series. Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany | email zip |
| grdc/grdc_annual_means.csv | Summary statistics derived from GRDC daily records (annual means, ratios, shares). No daily or monthly GRDC series. Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany | email zip |
| grdc/grdc_kerki_check.csv | Summary statistics derived from GRDC daily records (annual means, ratios, shares). No daily or monthly GRDC series. Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany | email zip |
| grdc/grdc_model_validation.csv | Summary statistics derived from GRDC daily records (annual means, ratios, shares). No daily or monthly GRDC series. Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany | email zip |
| grdc/grdc_station_inventory.csv | Summary statistics derived from GRDC daily records (annual means, ratios, shares). No daily or monthly GRDC series. Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany | email zip |
| grdc/grdc_vs_cadischarge.csv | Summary statistics derived from GRDC daily records (annual means, ratios, shares). No daily or monthly GRDC series. Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany | email zip |
| catchment_domain_A_hybas8.geojson | HydroSHEDS licence (derived polygons); confirm terms before a public archive | full zip only |
| country_parts_domain_A_LSIB2017.geojson | LSIB 2017 (US Department of State, public domain) intersected with HydroSHEDS polygons | full zip only |
| glacier/glacier_kerki_rgi7_area_per_glacier.csv | RGI 7.0 outlines, CC BY 4.0 (not re-verified, DATA_MANIFEST GLA04) | full zip only |
| qosh_tepa/route_station_quarter_detail_screening.csv | Derived from Sentinel-2 (Copernicus open licence); wide-rectangle variant, large file | full zip only |
| qosh_tepa/station_quarter_indices_narrow_screening.csv | Derived from Sentinel-2 (Copernicus open licence); large file | full zip only |
| qosh_tepa/station_quarter_indices_screening.csv | Derived from Sentinel-2 (Copernicus open licence); large file | full zip only |
| qosh_tepa/stations_rects_narrow_screening.geojson | Station rectangles (geometry); large file | full zip only |
| qosh_tepa/stations_rects_screening.geojson | Station rectangles (geometry); large file | full zip only |
| validation/neespi_station_meta.json | Station metadata from UNH/NEESPI pages (terms not stated) | full zip only |
| validation/station_catchments_hybas12.geojson | HydroSHEDS-derived catchments for CA-discharge and UNH/NEESPI gauge locations | full zip only |
| validation/station_catchments_hybas12_neespi.geojson | HydroSHEDS-derived catchments for CA-discharge and UNH/NEESPI gauge locations | full zip only |
| glacier/glacier_kerki_rgi6_hugonnet_per_glacier.csv | Derived from Hugonnet et al. (2021) per-glacier rates; redistribution licence NOT VERIFIED (DATA_MANIFEST GLA02) | EXCLUDED |
| r1/r1_boundaries.geojson | Derived from FAO/AIMS polygon (licence unconfirmed); excluded — regenerate with src/r1_boundaries.py | EXCLUDED |

Checkpoint files (`checkpoints/`, `crosscheck/checkpoints/`, `validation/checkpoints/`, `addon/checkpoints/`): yearly Earth Engine aggregates of ERA5-Land (Copernicus licence, attribution required), TerraClimate (public domain), CHIRPS (public domain), GLDAS/FLDAS/MODIS (NASA open data), GHSL, WorldCover and GFSAD (open licences); no source rasters.

## 3. Items to confirm before a public archive

- HydroSHEDS licence terms for the derived catchment polygons.
- FAO GAUL terms (only area statistics derived from GAUL are included).
- ODbL obligations for `osm_qosh_tepa_canal_ODbL.geojson` (attribution and share-alike for the derivative database).
- Whether UNH/NEESPI and Hugonnet et al. data may be shared; if so, the excluded files can be added.

## 4. Licence suggestion for the author's own material (pending the author's approval)

- Text, figures and derived data: Creative Commons Attribution 4.0 International (CC BY 4.0).
- Code: MIT Licence.
- Third-party material keeps its own licence, as listed above.

## 5. Secret scan

Every build scans all text files in the bundle for access keys, tokens, private keys, passwords and credential files, and stops without writing the archive if anything is found. The result of the last scan is stated in `README.md`.

