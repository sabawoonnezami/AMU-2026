# UNCERTAINTY register
| id | item | state |
|---|---|---|
| U-01 | HydroBASINS UP_AREA at Kerki = 285,861 km2 vs GRDC/NEESPI 309,000 km2 (-7.5%) | unexplained (audit D9) |
| U-02 | Kerki gauge position: point choice changes the polygon (UP_AREA 285,861 vs 281,932 km2 for a point 1.4 km away) | open (audit D8) |
| U-03 | Karakul endorheic sink (4,460 km2) linked into the Amu by NEXT_DOWN in HydroBASINS v1c | handled in v2 draft; confirm in the GEE asset when run |
| U-04 | GEE asset equals the downloaded HydroBASINS shapefile | assumed, not verified |
| U-05 | TerraClimate `ro` unit/scale (mm, no scale) read from catalogue text only | closed (R2, Item 5): units and scales of all eight products audited against saved STAC metadata and implied Kerki depths; see `data/processed/r2/item5_units_scale_audit.csv` (PML-V2.2a scale rests on the run log, as its STAC metadata was not saved) |
| U-06 | TerraClimate 2025 coverage (catalog snapshot ends 2024-12) | re-check at run time |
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
