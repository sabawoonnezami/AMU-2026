# AMU-2026 Gates 7-9 groundwork: gauge comparison (SCREENING, uncalibrated) - 2026-12-06

What is compared: modelled runoff **generation** (ERA5-Land `runoff_sum`, TerraClimate `ro`) summed over HydroBASINS level-12
catchments upstream of each gauge, against **observed** discharge (not naturalised) for the years both cover.
Ratio = model mean / observed mean over complete calendar years shared by both (TerraClimate starts 1958, ERA5-Land 1950-02).
NSE and KGE (Gupta et al. 2009) are computed on monthly volumes with no routing delay; "lag1" shifts the model one month later.
Full table: `data/processed/validation/station_validation_metrics_screening.csv` (130 station/dataset rows); inventory:
`station_inventory.csv` (72 stations); method and run details: `logs/gate7-9_run_log.md`.

## 1. Observed data obtained this run
| Source | What | Licence / handling |
|---|---|---|
| CA-discharge v1.0, Zenodo 10.5281/zenodo.8147591 (Marti et al. 2023, Scientific Data, doi:10.1038/s41597-023-02474-8) - already on disk | 56 Amu-region gauges with series: 34 Afghan (monthly, 1960-1978, from USGS DS 529), 22 Tajik/Uzbek/Kyrgyz (10-day/monthly, 1914-2021) | CC-BY-4.0; raw in gitignored data/raw; derived stats committed |
| USGS DS 529 (Olson & Williams-Sether 2010, doi:10.3133/ds529), PDF inside CA-data-paper-scripts.zip (md5 matches Zenodo) | Station descriptions and annual means for the same 34 Afghan gauges; **no Panj/Amu main-stem gauge** | US Government work (public domain) |
| UNH/NEESPI station pages (neespi.sr.unh.edu, public CSV) | Monthly series for Kerki 17011 (1936-1985, 33 complete years) and 15 other Amu/Panj/Vakhsh/Surkhandarya stations incl. Chatly 17026 (1936-1974) and Chardzhou 17014 (1976-1980) | Terms not stated on the page -> raw kept gitignored; only long-term statistics committed |

Not obtained: GRDC series (needs an identified request), CAREWIB/CAWater-info database (registration; 1980-2000 limited, post-2000 by
request), NCAR Bodo (2000) FSU monthly discharges doi:10.5065/1SJK-Y197 (CC-BY-4.0 but download behind a UCAR/GDEX login), Termez and
Kelif series (no public source found this run).

## 2. Delineation check (HydroBASINS level 12, Earth Engine)
* 57 CA-discharge points + 8 NEESPI points snapped (<= 5 km / 10 km) and traced upstream; 49 of 56 CA-discharge catchments within +/-10 %
  of the dataset's own catchment area (most within 1-2 %). Out of range: Shirin Tagab (1.12), Maimana (1.17), Band-i-Amir (1.12),
  Varganza (1.11), Qattagan (1.26), Hisarak (1.11); Kirk (16223) snapped outside the Amu basin (excluded).
* Panj at Khirmandzho and Nizhniy Pyandzh: 0.94 and 0.96 because CA-discharge includes the endorheic Karakul basin, which our method
  excludes (same rule as gate 4).
* Kerki point (65.2167E, 37.8333N): 284,748 km2 at level 12 (285,860 at level 8) vs 309,000 km2 on the NEESPI page (definition unknown).

## 3. Results at the most informative gauges
Observed and model means in km3/yr over the shared complete years.
| Gauge | Country of catchment | Years (n) | Observed | ERA5-L | ratio | TerraClimate | ratio | KGE monthly ERA5-L / TC |
|---|---|---|---|---|---|---|---|---|
| Panj - Khirmandzho (17045) | TJK+AFG | 1967-1992 (12) | 25.53 | 27.27 | 1.07 | 12.18 | 0.48 | -0.25 / 0.47 |
| Panj - Nizhniy Pyandzh (17047) | TJK+AFG | 1965-1991 (14) | 32.32 | 40.84 | 1.26 | 25.28 | 0.78 | -0.73 / 0.44 |
| Panj - Shidz (NEESPI 17043) | TJK+AFG | 1971-1985 (15) | 15.02 | 14.59 | 0.97 | 7.88 | 0.52 | -0.18 / 0.44 |
| Panj - Ishkashim (NEESPI 17391) | AFG+TJK | 1978-1985 (8) | 3.92 | 3.33 | 0.85 | 2.02 | 0.52 | 0.16 / 0.39 |
| Gunt - Khorog (17050) | TJK | 1951/58-2020 (67/60) | 3.24 | 3.72 | 1.15 | 2.23 | 0.69 | -0.70 / 0.47 |
| Vakhsh - Garm (NEESPI 17082) | TJK+KGZ | 1951/58-1992 (41/35) | 10.11 / 10.04 | 8.93 | 0.88 | 5.70 | 0.57 | 0.48 / 0.49 |
| Vakhsh - Chorsada (NEESPI 17085) | TJK+KGZ | 1964-1973 (10) | 19.85 | 19.24 | 0.97 | 9.21 | 0.46 | 0.44 / 0.37 |
| Vakhsh - Komsomolabad (NEESPI 17084) | TJK+KGZ | 1977-1985 (9) | 18.92 | 18.97 | 1.00 | 9.03 | 0.48 | 0.41 / 0.40 |
| Vakhsh - Tutkaul (17089) | TJK+KGZ | 1968-2015 (45) | 20.43 | 20.84 | 1.02 | 10.18 | 0.50 | -0.40 / 0.34 |
| Kafirnigan - Tartki (17137) | TJK | 1951/58-1991 (41/34) | 5.15 / 5.11 | 5.94 | 1.15 | 1.67 | 0.33 | 0.15 / 0.09 |
| Upper Amu - Verkhneamudarinsky (NEESPI 17001) | TJK+AFG+KGZ | 1965-1971 (4) | 49.02 | 57.25 | 1.17 | 31.11 | 0.63 | -0.47 / 0.50 |
| Kokcha - Khojaghar (15-0.000-1M) | AFG | 1965-1978 (14) | 6.23 | 6.72 | 1.08 | 7.84 | 1.26 | -0.16 / -0.07 |
| Kokcha - Keshem (15-0.000-3M) | AFG | 1971-1978 (8) | 5.08 | 5.01 | 0.99 | 5.97 | 1.18 | 0.10 / 0.09 |
| Kunduz - Gerdab (14-0.000-3M) | AFG | 1965-1978 (14) | 2.07 | 2.82 | 1.36 | 7.14 | 3.45 | -0.55 / -5.04 |
| Taloqan/Khanabad - Pul-i-Chugha (14-1.R00-2A) | AFG | 1965-1978 (14) | 2.06 | 2.41 | 1.17 | 5.20 | 2.53 | -0.08 / -2.49 |
| Kunduz - Kulukh Tepa (14-0.000-1M), near mouth | AFG | 1966-1978 (13) | 3.35 | 5.15 | 1.54 | 12.36 | 3.69 | -0.59 / -4.81 |
| Surkhandarya - Zhdanov (NEESPI 17187) | UZB+TJK | 1951/58-1985 (28/23) | 2.13 / 2.11 | 3.58 | 1.68 | 0.93 | 0.44 | -0.59 / 0.34 |
| Balkh - Rabat-i-Bala (12-0.000-1M) | AFG (blind) | 1965-1978 (14) | 1.55 | 1.77 | 1.14 | 2.73 | 1.76 | -1.63 / -5.14 |
| Khulm - Tangi Tashqurghan (13-0.000-1M) | AFG (blind) | 1970-1978 (9) | 0.08 | 0.74 | 9.70 | 1.20 | 15.79 | -16.9 / -50.8 |
| **Amu - Kerki (NEESPI 17011)** | all | 1953-1985 (31) / 1959-1985 (27) | 53.11 / 50.68 | 77.26 | 1.45 | 55.21 | 1.09 | -0.58 / 0.19 |

Where two observed values are shown, the first is the ERA5-Land overlap and the second the TerraClimate overlap.

Monthly skill is poor almost everywhere (ERA5-Land NSE < 0 at every key gauge except Vakhsh-Chorsada, 0.09): the
model peaks in June (ERA5-Land) or April-July (TerraClimate) while observed flow peaks in July (Pamir/Vakhsh/Kokcha) or June (Kunduz).
A one-month delay improves KGE only slightly (e.g. Garm ERA5-Land 0.48 -> 0.58). Raw gridded runoff without routing or glacier storage
should not be used for monthly timing; the volume ratios are the useful screening result.

**Kerki by sub-period** (observed vs model, same years): 1952-1960 obs 67.26 (n=6) vs ERA5-L 73.59 (1.09); 1961-1972 obs 54.65 vs ERA5-L
78.12 (1.43) / TC 56.02 (1.03); 1973-1985 obs 45.16 vs ERA5-L 78.17 (1.73) / TC 53.80 (1.19). The model shows no trend while observed flow
falls by about a third. That is consistent with growing withdrawals above Kerki (the Karakum Canal head and Karshi Canal intakes are
upstream of it, and ICWC adds those intakes and Nurek regulation to get "natural" Kerki flow: SIC ICWC PEER report 2.1 and BWO Amudarya
document). The comparison at Kerki is therefore not like-for-like after about 1960.

## 4. What this says about the national split
* **Tajik/Kyrgyz mountain catchments** (Panj, Gunt, Vakhsh, Kafirnigan): ERA5-Land is near unbiased (0.85-1.26, mostly 0.97-1.17);
  **TerraClimate is about half of observed (0.33-0.78)**.
* **Afghan Kokcha** (least affected Afghan tributary): ERA5-Land 0.99-1.08, TerraClimate 1.18-1.26.
* **Kunduz**: ERA5-Land 1.17-1.54, **TerraClimate 2.5-3.7 times observed**. Part of the gap is consumptive use (see 5), but not all:
  even at the upper gauges TerraClimate is 2.5-3.5x.
* So TerraClimate's large Afghan share at Kerki (about 52 %) comes from overestimating the Hindu Kush and underestimating the Pamir/Vakhsh.
  The gauges favour ERA5-Land's split (Afghanistan about 33 %, Tajikistan about 58 % of Kerki generation, 1991-2020) as the better of the
  two screening products. This is still a screening conclusion: gauges cover 1950s-1992 only, and ERA5-Land is +26 % at Nizhniy Pyandzh
  and +54 % at Kulukh Tepa.
* Context, not validation: FAO AQUASTAT (2012) gives long-term internal flow formation of Tajikistan 59.45 km3 (incl. 3.09 Zeravshan),
  Afghanistan 11.7 km3 (plus 1.9 km3 in the northern basin that mostly evaporates), Uzbekistan 4.70, Kyrgyzstan 1.93, Turkmenistan 0.68;
  basin total 78.46 km3 (Afghanistan about 15 %). The screening Afghan share (33 % with ERA5-Land) is about twice FAO's.
  Why is not resolved here: the Afghan bank of the Panj is ungauged and Kunduz is overestimated.

## 5. Afghanistan tributaries vs prior figures
| River | Brief prior figure | Observed (this run) | USGS DS 529 annual mean | ERA5-L (gauge yrs / 1991-2020) | TerraClimate (gauge yrs / 1991-2020) |
|---|---|---|---|---|---|
| Kokcha at Khojaghar (20,645 km2 per DS 529) | 6.28 km3 | 6.23 km3 (1965-1978, n=14) | 198 m3/s = 6.25 km3 (1964-1978) | 6.72 / 6.15 | 7.84 / 7.42 |
| Kunduz at Kulukh Tepa (37,100 km2 per DS 529) | 3.5 km3 | 3.35 km3 (1966-1978, n=13) | 106 m3/s = 3.35 km3 (1965-1978) | 5.15 / 4.92 | 12.36 / 12.38 |
* The brief's Kokcha 6.28 km3 matches the USGS-era gauge mean (6.23-6.25). The Kunduz 3.5 km3 is close to the gauge mean near the mouth
  (3.35).
* That Kunduz figure is depleted flow. Over the same 13 years, Gerdab (2.05) + Pul-i-Chugha (2.07) = 4.11 km3 upstream, against 3.35
  at Kulukh Tepa: at least 0.77 km3/yr (19 %) is consumed between those gauges, plus any use above them. Char Dara (1.67) is lower than
  Gerdab (2.05) upstream of it.
* FAO's AQUASTAT Afghanistan profile is quoted elsewhere as Kunduz 6 km3 and Kokcha 5.7 km3. That document was not opened this run, so
  those figures are unverified here.

**Blind rivers.** Balkhab and Khulm do not normally reach the Amu. Sources:
* World Bank/Ahmad & Wasiq (2004; PDF opened and quote checked): "at present the flows from these rivers are consumed within the respective sub-basins and do not
  reach the Amu Darya". Only in very high peaks is Balkh water released to the Kelif Uzboy, which flows away from the Amu.
* FAO AQUASTAT Aral Sea overview (2012): "most of these rivers die out on the Turkistan plains before reaching the Amu Darya".
* CAWater-info Afghanistan page: they "don't carry their water to the Amudarya ... fully diverted for irrigation and lost in sands".
* The gauges agree. Tangi Tashqurghan on the Khulm is 0.08 km3/yr against ERA5-L 0.74, and Balkh at Rabat-i-Bala is 1.55 km3/yr
  before the irrigated plain.

**Sensitivity: Afghanistan's Kerki generation without the DEM-connected Balkhab+Khulm subtree** (14,547 km2; file
`afghanistan_kerki_excl_blind_rivers_screening.csv`):
| Period | Dataset | AFG with | AFG without | AFG share with -> without | TJK share without |
|---|---|---|---|---|---|
| 1991-2020 | ERA5-Land | 26.50 | 25.51 | 33.4 % -> 32.6 % | 58.7 % |
| 1991-2020 | TerraClimate | 30.24 | 28.71 | 51.7 % -> 50.4 % | 42.7 % |
| 2008-2020 | ERA5-Land | 24.75 | 23.81 | 33.2 % -> 32.4 % | 59.0 % |
| 2008-2020 | TerraClimate | 30.29 | 28.75 | 52.9 % -> 51.6 % | 41.6 % |
| 2016-2025 (TC 2016-2024) | ERA5-Land / TC | 22.03 / 26.33 | 21.31 / 25.13 | 32.8 -> 32.0 / 51.2 -> 50.1 % | 59.5 / 44.2 % |
| 2021-2025 (TC 2021-2024) | ERA5-Land / TC | 20.06 / 25.06 | 19.56 / 23.97 | 32.6 -> 32.1 / 48.6 -> 47.5 % | 59.6 / 47.3 % |
The effect is small (about 1 km3, <1.3 points of share). A larger issue: the Afghan area in our Kerki catchment without Balkh/Khulm is
about 121,000 km2. A UNECE/FAO (2010) report is quoted as giving 90,693 km2 actively drained toward the Amu (the Panj-Amu basin). That figure comes from a search-engine excerpt only; the PDF fetch returned an HTML page, so it is unverified. The
difference is mostly low-runoff, non-draining land (e.g. Dasht-i-Shortepa), not yet quantified.

## 6. Caveats
Observed flows are not naturalised (Kerki, Kunduz, Surkhandarya, Vakhsh below Nurek). Gauge periods (1950s-1992) do not overlap the
2016-2025 reporting window. No glacier mass-balance term. Gauge-location uncertainty is described by the data authors (Marti et al. 2023).
NEESPI provenance and terms are not stated on the page. Snapping and the +/-10 % area tolerance matter most for small catchments (<1,000 km2).
All results are SCREENING.
