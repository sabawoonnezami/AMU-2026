# Validation and uncertainty

Status: author-review version, 30 December 2026, not peer reviewed; every modelled figure is screening-grade. Built from repository commit e4abdca (30 December 2026); working copy had uncommitted changes to the inputs.

## 1. Approach

Modelled runoff generation (ERA5-Land, TerraClimate and further products, aggregated over HydroBASINS catchments) is compared with observed discharge at historical gauges. Observed flows are not naturalised, so abstraction and regulation affect the comparison, and gauge records end in 1978 for Afghanistan and mostly in 1992 elsewhere (UNCERTAINTY items U-18 and U-19). The ratios are used to correct the Afghan and non-Afghan generation separately (`code/src/crosscheck_analyze.py`). Observed series come from CA-discharge v1.0 (CC BY 4.0) and UNH/NEESPI; the Global Runoff Data Centre (GRDC) daily records (request 92084, 7 December 2026) provide a further check; only derived summary statistics are included, with credit to the GRDC. Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany.

## 2. Gauge validation tables

### 2.1 Summary of monthly skill

Across 128 station–product comparisons, the monthly Nash–Sutcliffe efficiency (NSE) is below zero in 113, so monthly timing is not reproduced well (UNCERTAINTY U-21); the annual correlation and the volume ratio are the more informative measures and are shown below. Full table: `data_derived/validation/station_validation_metrics_screening.csv`.

### 2.2 Key gauges (volumes in km³ a year over the shared complete years)

| Gauge | Product | Years | Observed | Model | Model/observed | Annual r | Monthly NSE | Monthly KGE |
|---|---|---|---|---|---|---|---|---|
| Kunduz at Kulukh Tepa (river mouth) | ERA5-Land | 1966-1978 | 3.35 | 5.15 | 1.54 | 0.92 | -4.05 | -0.59 |
| Kunduz at Kulukh Tepa (river mouth) | TerraClimate | 1966-1978 | 3.35 | 12.36 | 3.69 | 0.76 | -41.85 | -4.81 |
| Kokcha at Khojaghar | ERA5-Land | 1965-1978 | 6.23 | 6.72 | 1.08 | 0.53 | -1.95 | -0.16 |
| Kokcha at Khojaghar | TerraClimate | 1965-1978 | 6.23 | 7.84 | 1.26 | 0.68 | -1.28 | -0.07 |

### 2.3 Kerki gauge by sub-period

| Period | Product | Years | Observed | Model | Model/observed |
|---|---|---|---|---|---|
| 1952-1960 | ERA5-Land | 6 | 67.3 | 73.6 | 1.094 |
| 1952-1960 | TerraClimate | 2 | 62.8 | 59.5 | 0.948 |
| 1961-1972 | ERA5-Land | 12 | 54.6 | 78.1 | 1.429 |
| 1961-1972 | TerraClimate | 12 | 54.6 | 56.0 | 1.025 |
| 1973-1985 | ERA5-Land | 13 | 45.2 | 78.2 | 1.731 |
| 1973-1985 | TerraClimate | 13 | 45.2 | 53.8 | 1.191 |
| 1959-1985 | ERA5-Land | 27 | 50.7 | 78.2 | 1.543 |
| 1959-1985 | TerraClimate | 27 | 50.7 | 55.2 | 1.089 |
| 1936-1951 | observed only | 2 | 61.1 |  |  |
| 1952-1960 | observed only | 6 | 67.3 |  |  |
| 1961-1972 | observed only | 12 | 54.6 |  |  |
| 1973-1985 | observed only | 13 | 45.2 |  |  |
| 1936-1985 | observed only | 33 | 53.4 |  |  |

The rising model-to-observed ratio for ERA5-Land after 1960 (1.094 in 1952–1960, 1.429 in 1961–1972 and 1.731 in 1973–1985) reflects the decline in observed Kerki flow while modelled generation stayed near 74–78 km³ a year; it is consistent with growing upstream withdrawals (not proven; U-35).


Note on the 1936–1985 observed mean. It is printed as 53.4 km³ a year, the figure used in both papers (Table 10 of the research paper). That figure is the mean discharge over the 33 complete years (1,691.57 m³/s) converted with 365.25 days, which gives 53.38 km³ a year (`data_derived/addon/gauge_trends.csv`). The source file `data_derived/validation/kerki_subperiods_screening.csv` stores 53.59 km³ a year for the same 33 years, because it sums the monthly volumes (each monthly mean discharge multiplied by the days in that month); an earlier version of this table printed that value as 53.6. Section 2.8 gives 53.44 km³ a year over the 32 years complete in both the GRDC and NEESPI records.

### 2.4 Kunduz gauges used for the correction

| Product | Gauge | Years | Observed | Model | Model/observed | Annual r |
|---|---|---|---|---|---|---|
| ERA5-Land | Kunduz River at Kulukh Tepa | 1966-1978 | 3.35 | 5.15 | 1.538 | 0.92 |
| ERA5-Land | Kunduz River at Char Dara | 1965-1978 | 1.68 | 2.83 | 1.680 | 0.87 |
| ERA5-Land | Kunduz River at Gerdab | 1965-1978 | 2.07 | 2.82 | 1.363 | 0.90 |
| ERA5-Land | Kunduz River at Baghlan | 1969-1978 | 1.74 | 2.37 | 1.367 | 0.90 |
| ERA5-Land | Kunduz River at Pul-i-Khumri | 1960-1967 | 2.01 | 2.54 | 1.265 | 0.26 |
| ERA5-Land | Kunduz River at Pul-i-Konda Sang | 1968-1978 | 1.01 | 1.23 | 1.219 | 0.76 |
| ERA5-Land | Kunduz River at Dash-i-Safed | 1969-1978 | 0.33 | 0.34 | 1.035 | 0.54 |
| ERA5-Land | Bangi Bridge | 1965-1978 | 0.77 | 0.86 | 1.116 | 0.81 |
| ERA5-Land | Taloqan River at Pul-i-Chugha | 1965-1978 | 2.06 | 2.41 | 1.171 | 0.70 |
| ERA5-Land | Farkhar River Near Taloqan | 1968-1978 | 1.36 | 1.33 | 0.975 | 0.77 |
| ERA5-Land | Andarab River at Doshi | 1965-1978 | 1.07 | 0.92 | 0.854 | 0.86 |
| TerraClimate | Kunduz River at Kulukh Tepa | 1966-1978 | 3.35 | 12.36 | 3.689 | 0.76 |
| TerraClimate | Kunduz River at Char Dara | 1965-1978 | 1.68 | 7.21 | 4.283 | 0.64 |
| TerraClimate | Kunduz River at Gerdab | 1965-1978 | 2.07 | 7.14 | 3.454 | 0.67 |
| TerraClimate | Kunduz River at Baghlan | 1969-1978 | 1.74 | 6.23 | 3.593 | 0.86 |
| TerraClimate | Kunduz River at Pul-i-Khumri | 1960-1967 | 2.01 | 7.43 | 3.700 | 0.21 |
| TerraClimate | Kunduz River at Pul-i-Konda Sang | 1968-1978 | 1.01 | 3.67 | 3.639 | 0.68 |
| TerraClimate | Kunduz River at Dash-i-Safed | 1969-1978 | 0.33 | 0.90 | 2.720 | 0.73 |
| TerraClimate | Bangi Bridge | 1965-1978 | 0.77 | 2.26 | 2.925 | 0.66 |
| TerraClimate | Taloqan River at Pul-i-Chugha | 1965-1978 | 2.06 | 5.20 | 2.529 | 0.70 |
| TerraClimate | Farkhar River Near Taloqan | 1968-1978 | 1.36 | 2.53 | 1.859 | 0.71 |
| TerraClimate | Andarab River at Doshi | 1965-1978 | 1.07 | 2.26 | 2.105 | 0.70 |
| GLDAS-2.0 | Kunduz River at Kulukh Tepa | 1966-1978 | 3.35 | 6.09 | 1.816 | 0.71 |
| GLDAS-2.0 | Kunduz River at Char Dara | 1965-1978 | 1.68 | 3.57 | 2.120 | 0.58 |
| GLDAS-2.0 | Kunduz River at Gerdab | 1965-1978 | 2.07 | 3.51 | 1.699 | 0.60 |
| GLDAS-2.0 | Kunduz River at Baghlan | 1969-1978 | 1.74 | 3.14 | 1.811 | 0.86 |
| GLDAS-2.0 | Kunduz River at Pul-i-Khumri | 1960-1967 | 2.01 | 3.48 | 1.733 | 0.14 |
| GLDAS-2.0 | Kunduz River at Pul-i-Konda Sang | 1968-1978 | 1.01 | 2.09 | 2.068 | 0.56 |
| GLDAS-2.0 | Kunduz River at Dash-i-Safed | 1969-1978 | 0.33 | 0.55 | 1.668 | 0.81 |
| GLDAS-2.0 | Bangi Bridge | 1965-1978 | 0.77 | 0.90 | 1.172 | 0.51 |
| GLDAS-2.0 | Taloqan River at Pul-i-Chugha | 1965-1978 | 2.06 | 2.41 | 1.174 | 0.45 |
| GLDAS-2.0 | Farkhar River Near Taloqan | 1968-1978 | 1.36 | 1.26 | 0.926 | 0.44 |
| GLDAS-2.0 | Andarab River at Doshi | 1965-1978 | 1.07 | 0.78 | 0.724 | 0.70 |

### 2.5 Kunduz correction scenarios (the overestimate that was corrected)

| Product | Scenario | Model/observed | Correction factor | Model 1991–2020 | Corrected |
|---|---|---|---|---|---|
| ERA5-Land | K1 headwater-gauge bias (median of Dash-i-Safed, Pul-i-Konda Sang, Doshi) | 1.035 | 0.967 | 4.92 | 4.75 |
| ERA5-Land | K2 upper-basin bias (Gerdab + Pul-i-Chugha combined) | 1.267 | 0.789 | 4.92 | 3.88 |
| ERA5-Land | K3 flow at mouth (Kulukh Tepa; includes consumption) | 1.538 | 0.650 | 4.92 | 3.20 |
| TerraClimate | K1 headwater-gauge bias (median of Dash-i-Safed, Pul-i-Konda Sang, Doshi) | 2.720 | 0.368 | 12.38 | 4.55 |
| TerraClimate | K2 upper-basin bias (Gerdab + Pul-i-Chugha combined) | 2.993 | 0.334 | 12.38 | 4.14 |
| TerraClimate | K3 flow at mouth (Kulukh Tepa; includes consumption) | 3.689 | 0.271 | 12.38 | 3.35 |
| GLDAS-2.0 | K1 headwater-gauge bias (median of Dash-i-Safed, Pul-i-Konda Sang, Doshi) | 1.668 | 0.600 | 6.15 | 3.69 |
| GLDAS-2.0 | K2 upper-basin bias (Gerdab + Pul-i-Chugha combined) | 1.437 | 0.696 | 6.15 | 4.28 |
| GLDAS-2.0 | K3 flow at mouth (Kulukh Tepa; includes consumption) | 1.816 | 0.551 | 6.15 | 3.39 |

### 2.6 Afghan bank of the Panj: proxy transfer

The Afghan bank of the Panj (outside the Kokcha) is ungauged. The table gives the Afghan share of the Nizhniy Pyandzh flow by proxy; observed Nizhniy Pyandzh minus Kokcha = 26.83 km³ a year (five common years, 1965–1978). Hypothesis only (U-23, U-24).

| Proxy | Years | Afghan non-Kokcha | Tajik Panj | Nizhniy Pyandzh total | Afghan share of total |
|---|---|---|---|---|---|
| runoff ERA5-Land | 1991-2020 (n=30) | 12.45 | 20.20 | 38.91 | 0.478 |
| runoff TerraClimate | 1991-2020 (n=30) | 5.60 | 12.46 | 25.52 | 0.510 |
| runoff FLDAS | 1991-2020 (n=30) | 3.25 | 4.06 | 10.45 | 0.610 |
| runoff GLDAS-2.0 | 1991-2014 (n=24) | 6.88 | 16.30 | 29.08 | 0.434 |
| runoff GLDAS-2.1 | 2001-2020 (n=20) | 6.47 | 12.55 | 23.41 | 0.460 |
| runoff GLDAS-2.2 CLSM-DA | 2004-2020 (n=17) | 0.56 | 1.30 | 2.41 | 0.458 |
| runoff CHIRPS-MOD16 | 2001-2020 (n=20) | 5.28 | 9.16 | 18.41 | 0.496 |
| runoff CHIRPS-PML22 | 2001-2020 (n=20) | 5.21 | 4.93 | 14.21 | 0.654 |
| precip CHIRPS | 1991-2020 (n=30) | 11.95 | 19.06 | 41.15 | 0.533 |
| precip ERA5-Land | 1991-2020 (n=30) | 21.52 | 37.92 | 73.07 | 0.475 |
| snowmelt ERA5-Land | 1991-2020 (n=30) | 13.21 | 22.87 | 44.01 | 0.475 |
| snow-cover area MOD10A1 (km2) | 2002-2020 (n=19) | 7978.54 | 15120.89 | 27332.01 | 0.440 |

### 2.7 Remote-sensing checks

The Qosh Tepa results have no gauge to validate against. False-positive rates are bounded with placebo lines (empty ground 3 km either side; 0–2.75 km flagged a year, about 1% of the length), results are cross-checked with Landsat 8/9, and published reports are compared in `methods_reports/qosh_tepa_satellite_watch.md`. Detector revisions made during the run are disclosed there, and thresholds were set from the placebo lines alone.

### 2.8 GRDC observed records (added 7 December 2026)

GRDC daily records (request 92084) were summarised by `code/src/grdc_validation.py` (run log: `logs/grdc_validation_run_log.md`; Table A5 of the research paper). Only derived summaries are included (`data_derived/grdc/`). Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany.

**Kerki, observed.**

| Item | Years | Value | Unit |
|---|---|---|---|
| GRDC vs NEESPI annual mean, common complete years | 1936-1985 | 0.04 | % mean difference (GRDC minus NEESPI) |
| GRDC vs NEESPI monthly mean, common months |  | 0.08 | % median absolute difference |
| Kerki mean annual flow, paper period, NEESPI years (1936-1985) | 1936-1985 | 53.44 | km3/yr |
| Kerki trend (Sen, % of mean per decade), paper period, NEESPI years (1936-1985) | 1936-1985 | -12.90 | % per decade |
| Kerki mean annual flow, GRDC 1936-1985 | 1936-1985 | 53.44 | km3/yr |
| Kerki trend (Sen, % of mean per decade), GRDC 1936-1985 | 1936-1985 | -12.90 | % per decade |
| Kerki mean annual flow, GRDC full record | 1936-1989 | 51.91 | km3/yr |
| Kerki trend (Sen, % of mean per decade), GRDC full record | 1936-1989 | -13.40 | % per decade |
| Kerki mean annual flow, GRDC 1936-1960 | 1936-1960 | 66.75 | km3/yr |
| Kerki mean annual flow, GRDC 1961-1989 | 1961-1989 | 48.32 | km3/yr |
| Kerki trend (Sen, % of mean per decade), GRDC 1961-1989 | 1961-1989 | -11.21 | % per decade |
| Kerki mean annual flow, GRDC 1965-1978 (Afghan gauge era) | 1965-1978 | 52.71 | km3/yr |
| Kerki trend (Sen, % of mean per decade), GRDC 1965-1978 (Afghan gauge era) | 1965-1978 | -15.85 | % per decade |
| Kerki mean annual flow, GRDC 1986-1989 (new years) | 1986-1989 | 39.63 | km3/yr |
| Kerki trend (Sen, % per decade), NEESPI, all its complete years 1936-1985 (paper set) | 1936-1985 | -11.40 | % per decade |
| Kerki trend (Sen, % per decade), NEESPI, same years as GRDC 1936-1985 | 1936-1985 | -13.06 | % per decade |

**Observed Afghan contribution (non-concurrent period means; gauged tributaries only unless stated).**

| Measure | Years | Numerator (km³) | Denominator (km³) | Share of means (%) | Annual range (%) |
|---|---|---|---|---|---|
| Kokcha (Khojagar) + Kunduz (Kulukh Tepa) / Kerki | 12 | 9.55 | 53.10 | 18.0 | 14.7–22.8 |
| Kokcha + Kunduz above main use (Char Dara + Pul-i-Chugha) / Kerki | 13 | 9.88 | 52.55 | 18.8 | 15.2–23.8 |
| Kokcha + Kunduz (mouth) / gauged inflow (Nizhniy Pyandzh + Tutkaul + Tartki + Kulukh Tepa + Shurchi) | 1 | 7.24 | 56.18 | 12.9 | 12.9–12.9 |
| Afghan total with Panj-bank fraction 0.3 / gauged inflow | 1 | 14.66 | 56.18 | 26.1 | 26.1–26.1 |
| Afghan total with Panj-bank fraction 0.3 / Kerki | 3 | 17.35 | 53.38 | 32.5 | 30.0–35.2 |
| Afghan total with Panj-bank fraction 0.36 / gauged inflow | 1 | 16.15 | 56.18 | 28.7 | 28.7–28.7 |
| Afghan total with Panj-bank fraction 0.36 / Kerki | 3 | 18.98 | 53.38 | 35.6 | 32.8–38.8 |
| Afghan total with Panj-bank fraction 0.51 / gauged inflow | 1 | 19.86 | 56.18 | 35.4 | 35.4–35.4 |
| Afghan total with Panj-bank fraction 0.51 / Kerki | 3 | 23.08 | 53.38 | 43.2 | 40.0–47.7 |
| PERIOD-MEAN 1965-1977, Kokcha + Kunduz (mouth) / gauged inflow |  | 9.48 | 61.75 | 15.3 | – |
| PERIOD-MEAN 1965-1977, Afghan total (Panj-bank fraction 0.2948) / gauged inflow |  | 17.17 | 61.75 | 27.8 | – |
| PERIOD-MEAN 1965-1977, Afghan total (Panj-bank fraction 0.3610) / gauged inflow |  | 18.90 | 61.75 | 30.6 | – |
| PERIOD-MEAN 1965-1977, Afghan total (Panj-bank fraction 0.5141) / gauged inflow |  | 22.90 | 61.75 | 37.1 | – |

The three PERIOD-MEAN rows for the Afghan total use the unrounded Panj-bank proxy fractions 0.2948, 0.3610 and 0.5141, as in Table A5(d) of the research paper, and give 27.8–37.1% (median proxy 30.6%). The rows above them for single concurrent years keep the fractions rounded to two decimals (0.30, 0.36, 0.51), as in the 1971 figures 26.1%, 28.7% and 35.4% reported in the research paper.


The check is consistent with the 26.77–32.34% range and does not narrow it. GRDC adds no Panj, Vakhsh-Tutkaul or Kafirnigan series and its Afghan series repeat CA-discharge (mean differences −0.79% to +1.52%), so the corrected shares were not recomputed. Not compared with gridded runoff: four small Tajik gauges and Chatly.

**GRDC compared with CA-discharge (common months).**

| Station | Common months | Mean difference (%) | Median absolute monthly difference (%) |
|---|---|---|---|
| Kulukh Tepa | 153 | 0.03 | 0.07 |
| Char Dara | 166 | 0.28 | 0.10 |
| Baghlan | 122 | -0.47 | 0.10 |
| Pul-I-Konda Sang | 129 | -0.74 | 0.13 |
| Dasht-I-Safed | 97 | -0.07 | 0.16 |
| Doab | 117 | -0.63 | 0.08 |
| Doshi | 165 | 0.27 | 0.11 |
| Pul-I-Chugha | 172 | 0.10 | 0.09 |
| Khojagar | 170 | -0.14 | 0.07 |
| Near Jurm | 93 | -0.19 | 0.10 |
| Shashpul | 93 | -0.21 | 0.13 |
| Pata Baba | 169 | 0.50 | 0.19 |
| Khisht Pul | 150 | -0.34 | 0.09 |
| Near Pata Baba | 55 | -0.15 | 0.69 |
| Rabat-I-Bala | 171 | -0.49 | 0.09 |
| Near Kishandeh | 113 | -0.79 | 0.22 |
| Sayad | 169 | 1.52 | 0.19 |
| Asiabad | 165 | -0.02 | 0.07 |

Figures: `figures/grdc_kerki_annual_flow.png`, `figures/grdc_afghan_share_by_year.png`, `figures/grdc_model_vs_observed.png`.

## 3. Uncertainty log

Reproduced unchanged from `UNCERTAINTY.md` in the repository. “Open” means not yet resolved; “quantified” means a range is reported.

| id | item | state |
|---|---|---|
| U-01 | HydroBASINS UP_AREA at Kerki = 285,861 km2 vs GRDC/NEESPI 309,000 km2 (-7.5%) | unexplained (audit D9) |
| U-02 | Kerki gauge position: point choice changes the polygon (UP_AREA 285,861 vs 281,932 km2 for a point 1.4 km away) | open (audit D8) |
| U-03 | Karakul endorheic sink (4,460 km2) linked into the Amu by NEXT_DOWN in HydroBASINS v1c | handled in v2 draft; confirm in the GEE asset when run |
| U-04 | GEE asset equals the downloaded HydroBASINS shapefile | assumed, not verified |
| U-05 | TerraClimate `ro` unit/scale (mm, no scale) read from catalogue text only | closed (R2, Item 5): units and scales of all eight products audited against saved STAC metadata and implied Kerki depths; see `data/processed/r2/item5_units_scale_audit.csv` (PML-V2.2a scale rests on the run log, as its STAC metadata was not saved) |
| U-06 | TerraClimate 2025 coverage (catalogue snapshot ends 2024-12) | re-check at run time |
| U-07 | ERA5-Land negative accumulations and glacier treatment | negatives audited by v2 export; glacier handling not verified |
| U-08 | CA-discharge glacier thinning attributes gl_dmdt_km3a, gl_dmdtda_mma: authors say do NOT use (ice density not applied) | do not use |
| U-09 | Two Zenodo records carry different md5 for same-size gpkg | content difference unexamined |
| U-10 | CA-discharge: 297 gauge rows / 295 unique codes; 136 rows flagged has_ts but 134 unique station codes with series (16070 and 17050 appear twice, with d/m suffixed series) vs "135" in record text | recorded as observed |
| U-11 | LSIB 2017 boundary positions in the Pamir/Wakhan/Chitral area; post-2010 China-Tajikistan alignment not checked | open |
| U-12 | Claude GBP prices; Gemini free-tier numbers | unverified (config/platform_access.md) |
| U-13 | ERA5-Land vs TerraClimate national split at Kerki differs by ~16-19 percentage points (Tajikistan/Afghanistan) | open - needs gauges |
| U-14 | Balkhab+Khulm (14,547 km2, Afghanistan) DEM-routed into the Amu above Kerki; 0.99-1.53 km3/yr screening runoff | sensitivity; connection to verify from literature |
| U-15 | Domain A includes Zarafshan, Kashkadarya, Sar-e-Pul/Shirin Tagab and 78,248 km2 in Kazakhstan | domain definition open |
| U-16 | LSIB vs GAUL: China -843 km2 / Tajikistan +633 km2 (Pamir) at Kerki | volume effect not computed |
| U-17 | Glacier mass loss not separated; ERA5-Land high-mountain biases not quantified | open |
| U-18 | Observed flows used for validation are not naturalised (Kerki after ~1960, lower Kunduz, Surkhandarya, Vakhsh below Nurek) | partly addressed by using upstream gauges; T25 |
| U-19 | Gauge records end 1978 (Afghanistan) / mostly 1992 (Panj, Vakhsh main stem): no overlap with 2016-2025 | open; needs GRDC/CAREWIB/hydromet data |
| U-20 | TerraClimate underestimates Pamir/Vakhsh runoff (ratio 0.33-0.78) and overestimates Hindu Kush (Kunduz 2.5-3.7x); ERA5-Land 0.85-1.26 in mountains but +54 % at lower Kunduz | quantified (screening) |
| U-21 | Monthly timing: model peaks ~1 month early; monthly NSE < 0 at most gauges | open; T26 |
| U-22 | Afghan area in HydroBASINS Kerki catchment (~121,000 km2 excl. Balkh/Khulm) vs ~90,700 km2 actively drained (unverified figure) | open; T27 |
| U-23 | Afghan bank of the Panj outside the Kokcha (29,419 km2) is ungauged; 12 proxies give 0.2948-0.5141 (7.91-13.79 km3/yr, median 9.69); only the 3 ERA5-Land proxies transfer within 15% between Gunt and Afghan gauges (13.5-14.8%), while the other 9 differ by 18.2-86.4%; alternative methods span 0.21-0.50 (Kerki share 23.7-37.4%); Sokolov (2000) summary table located on CAWater-Info (credits 3.200 km3/yr) | quantified (screening), REM-8 & R1/R2; needs an Afghan Panj gauge or original 2000 paper |
| U-24 | How AQUASTAT/SIC-ICWC attribute Panj flow by bank is unknown; crediting the Afghan Panj bank to the Panj reproduces 12-14 % vs published 14.9 % (numerical consistency only) | open, HYPOTHESIS (REM-8); read SIC-ICWC flow-formation source |
| U-25 | Gauge-ratio corrections assume 1950s-1992 model/obs ratios hold for 1991-2020; single-gauge ratios applied to large regions (Kafirnigan for "other non-AFG") | open (REM-8) |
| U-26 | FLDAS (0.17-0.39) and GLDAS-2.2 CLSM-DA (0.05-0.09) far below observed; CHIRPS-ET 0.05-0.19 in Vakhsh; only ERA5-Land, GLDAS-2.0, TerraClimate anchor the corrected range | quantified (REM-8) |
| U-27 | MOD16A2GF masks ~41 % of the Tajik and ~21 % of the Afghan Kerki area (barren/snow/ice); P-ET treated as upper bound there | quantified (REM-8) |
| U-22 update | HydroBASINS NP x AFG (50,349) + Kunduz (37,759) = 88,108 km2 is within 3 % of the (still unverified, Cloudflare-blocked) 90,693 km2; residual 32,915 km2 generates ~2.0-3.3 km3 (~2 share points) | partly resolved (REM-8) |
| U-28 | Our Afghan share in an approximate Karim et al. (2024) Panj-Amu domain is 52-58 % (gauge-corrected) vs their calibrated 37.5 %; Afghan part 4-6 km3 higher; domain match unverified | open (REM-8); match their sub-catchments |
| U-29 | "Afghanistan entitled to ~9 km3/yr under the 1946 (or 1958) USSR-Afghan agreements" is UNVERIFIED: no quantity in the 1946 Agreement (EN+RU read in full) or in the 1958 Treaty's water articles; 25 June 1958 protocol and Votrin (2003) not obtained; secondary chain Favre & Kamal 2004 -> FAO 2012 -> Zonn et al. 2018 -> Ilkhamov 2023 | open (REM-9); do not cite as an entitlement |
| U-30 | Satellite irrigated proxy (Jun-Sep max NDVI >= 0.3/0.4/0.5 within crop mask) not validated in the field or against high-resolution imagery; 2,921-5,218 km2 range by threshold (corrected 2026-12-07 from an approximate 2,740-5,510); rainfed highland crops may be included in wet years | open (REM-9) |
| U-31 | MODIS MCD12Q1 cropland trend (-28 %/decade Afghan Kerki) contradicts summer-NDVI series; treated as a classification artefact and not used | flagged (REM-9) |
| U-32 | Converting irrigated area to withdrawal uses published duties (5,200-13,000 m3/ha); 2.1-5.3 km3/yr range | open (REM-9) |
| U-33 | Fair-share weights are illustrative; UNWC Art. 6 gives no weights; Amu-served province list (Karakum/Karshi/Amu-Bukhara commands) is an assumption; results hinge on the 15 % vs 33 % contribution question | open (REM-9) |
| U-34 | Qosh Tepa offset: lined-canal loss (5-10 %), return fraction (0-20 %) and basin recoverable factor (1/3-1/2) are assumptions; annual volumes only, no seasonality | open (REM-9) |
| U-35 | Long-term trends: Kerki gauge not naturalised; ERA5-Land pre-1979 inhomogeneity risk; ERA5-Land post-1991 precipitation decline (-7.4 %/decade) not confirmed by CHIRPS (-3.2 %, n.s.); CHIRPS 1981-2000 implausibly dry in Afghan mountains | open (REM-9) |
| U-36 | GHSL population is modelled; IPC figures cover whole provinces (partly outside the Amu basin) | flagged (REM-9) |
| U-37 | T33: the non-Afghan REM-8 corrected total is split among TJK/KGZ/UZB/TKM by raw ERA5-Land ratios (REM-8 corrects only AFG vs non-AFG); affects other riparians' scenario shares, not Afghanistan's contribution share | flagged (T33) |


## 4. Corrections made along the way

In keeping with the project's standard that weaknesses are corrected openly, the following changes were made after checking. Each is documented in the file named.

| Item | Before | After | Where recorded |
|---|---|---|---|
| Qosh Tepa share of Kerki mean flow | 0.2–2% | 0.17–1.03% (0.09 and 0.55 km³ over 53.4 km³; up to 1.9% over all 54 cases) | reports/drafts/position_paper_evidence.md (section B); `data_derived/addon/arithmetic_checks.csv` |
| Downstream canal losses against Afghan use | Losses exceed all Afghan use | Losses are about twice Afghanistan's published use (2.1–2.5 km³) | position-paper evidence file, section C |
| Kunduz generation | Raw model value (ratio 1.54 at the river mouth) | Gauge-corrected through scenarios K1–K3 (ratios 1.03, 1.27, 1.54) | `data_derived/crosscheck/kunduz_correction_scenarios_screening.csv` |
| Afghan contribution | Provisional 33% | 26.77–32.34% after gauge correction | `data_derived/crosscheck/reconciliation_screening.csv` |
| Irrigated-area proxy range | 2,740–5,510 km² | 2,921–5,218 km² | UNCERTAINTY U-30 |
| PML evapotranspiration scale | Values 100 times too large | Scale factor 0.01 applied before the full run | logs/crosscheck_run_log.md |
| GHSL population nodata | Negative nodata gave a −1.26e9 sum | Negative pixels masked; all 44 checkpoints recomputed | logs/addon_run_log.md |
| SPI period labels | Impossible labels such as “1981-1970” | Skip logic for periods with end before start | logs/addon_run_log.md |
| Qosh Tepa detector | Placebo 99th percentile per station (too high); wide rectangles | Seven-station rolling median; narrow rectangles as primary; thresholds from placebo lines only | logs/qosh_tepa_run_log.md |
| TerraClimate projection and hung requests | KeyError; three requests hung | Projection object passed; five-minute deadline and resume from checkpoints | logs/gate4-6_run_log.md |
| “9 km³ Soviet entitlement” | Cited in secondary sources | Unverified; not used as a legal claim | UNCERTAINTY U-29; `data_derived/addon/nine_km3_claim_verification.csv` |
| Unconfirmed claims in the position paper | Several statements without a verified source | Removed, corrected or softened in the citation sweep | position-paper evidence file, section C |
