# UNCERTAINTY register
| id | item | state |
|---|---|---|
| U-01 | HydroBASINS UP_AREA at Kerki = 285,861 km2 vs GRDC/NEESPI 309,000 km2 (-7.5%) | unexplained (audit D9) |
| U-02 | Kerki gauge position: point choice changes the polygon (UP_AREA 285,861 vs 281,932 km2 for a point 1.4 km away) | open (audit D8) |
| U-03 | Karakul endorheic sink (4,460 km2) linked into the Amu by NEXT_DOWN in HydroBASINS v1c | handled in v2 draft; confirm in the GEE asset when run |
| U-04 | GEE asset equals the downloaded HydroBASINS shapefile | assumed, not verified |
| U-05 | TerraClimate `ro` unit/scale (mm, no scale) read from catalog text only | to confirm with the v2 pilot-year print |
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
