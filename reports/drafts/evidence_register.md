# Evidence register: research paper draft (2026-12-07)
Status codes:
- **[R]** source read (full text or the relevant part);
- **[E]** excerpt or abstract only;
- **[S]** secondary report, original not opened;
- **[OA]** own analysis (file in this repository).

All [OA] figures are SCREENING-grade (uncalibrated).

| # | Claim in draft (section) | Source / file | Status |
|---|---|---|---|
| 1 | Kerki HydroBASINS catchment 285,860 km²; Afghan part 135,570 km²; Balkh/Khulm 14,547 km²; Afghan contributing 121,023 km²; Tajik 110,614 km² (§2) | `reports/screening_summary_gate4-6.md`; `data/processed/crosscheck/kerki_split_by_dataset_1991_2020_screening.csv`; `data/processed/addon/addon_regions.json` | [OA] |
| 2 | Volume closure ≤0.12% (§3.1) | PROJECT_STATE gate 5 | [OA] |
| 3 | Raw product totals and Afghan shares, Table 2 (§4.1) | `reports/crosscheck_independent.md` §3; `kerki_split_by_dataset_1991_2020_screening.csv` | [OA] |
| 4 | Gauge ratios, Table 3; Kunduz ratios 1.03 → 1.26 → 1.54 (§4.1) | `crosscheck_independent.md` §4–5; `validation_ratios_by_dataset_screening.csv` | [OA] |
| 5 | Monthly NSE < 0 at nearly every key gauge (§3.2) | `reports/validation_screening.md` | [OA] |
| 6 | Khulm at Tangi Tashqurghan 0.08 vs ERA5-L 0.74 km³/yr (§4.1) | `reports/validation_screening.md` | [OA] (gauge data from CA-discharge/USGS DS 529) |
| 7 | S1 26.77–32.34%, 19.62–22.31 km³, totals 68.98–78.73; components (§4.2, Table 4) | `data/processed/crosscheck/reconciliation_screening.csv`, `afghan_share_ranges_screening.csv` | [OA] |
| 8 | Nizhniy Pyandzh − Kokcha = 26.83 km³ (5 common years 1965–1978); 12 proxies 0.30–0.51, 7.9–13.8 km³ (median 9.7) (§4.2) | `crosscheck_independent.md` §6; `panj_bank_split_screening.csv` | [OA] |
| 9 | S2–S4 ranges; "about 4 of 17.6 points"; S4 12.4–13.6%, 8.9–9.4 km³ (§4.3) | `crosscheck_independent.md` §7 | [OA]; S4 is a HYPOTHESIS |
| 10 | AQUASTAT 11.7 of 78.46 km³ (14.9%); text does not state the bank split (§1, §4.3) | FAO (2012) PDF pp. 5–6, Table 3 | [R] |
| 11 | SIC ICWC 13–15% (§1, Table 5) | Faizee et al. (2026), quoting SIC ICWC | [R] for Faizee; SIC ICWC original [S] |
| 12 | Afghan government ~30% (~24 bcm) (§4.3) | Faizee et al. (2026) citing Vinokurov et al. (2023) | [S] (Vinokurov not opened) |
| 13 | Nathan Associates & Louis Berger (1992): 25–30% (§1, Table 5) | Scite excerpt (REM-11) | [E] |
| 14 | Klemm & Shobair (2010): 22 of 80 km³ = 27.5%; Afghan use ~7% of basin use (§1, §4.4) | cawater-info PDF (REM-11) | [E] (country table read) |
| 15 | Ahmad & Wasiq (2004): ~12/~17 km³, ~75 km³ mean; 2.5 (1965) and 5.0 km³ (1980s); 385,000 ha; water duty 13,000 m³/ha; frontier agreements "did not address obligations concerning water allocation"; protocol of 25 June 1958 cited (§4.3, 4.4, 4.9) | `data/raw/addon_docs/wb2004.txt` | [R] |
| 16 | Karim et al. (2024): 16.0 of 42.7 km³ (37.5%), Panj–Amu domain, 2008–2020 (§1, §4.3) | PLOS Water full text (REM-11) | [R] |
| 17 | Our share in approximate Karim domain 51.9–58.1%, totals 36.9–42.1 km³ (§4.3) | `panj_amu_domain_share_screening.csv` | [OA] |
| 18 | Protocol 566 limits and assumed Afghan 2.1 km³ (§4.4, §3.5) | Kuchins et al. (2024) Table 3 | [R] (Protocol 566 text itself not opened) |
| 19 | CFTNI: Afghanistan withdraws ~2.5 bcm (§4.4) | Kuchins et al. (2024) | [R] |
| 20 | Irrigated proxy 4,050 km² (dry years), 2,921–5,218 km² across thresholds; trends +6.9%/decade (p = 0.12), +15.0%/decade (p = 0.002) (§4.4) | `data/processed/addon/afghan_irrigated_proxy_trend.csv` | [OA] |
| 21 | Use 2.1–5.3 km³ = 9.4–26.8% of corrected generation (§4.4, Table 6) | arithmetic on rows 7 and 20 | [OA] |
| 22 | MODIS cropland −28%/decade treated as artefact (§4.4) | `afghan_cropland_series.csv` | [OA] |
| 23 | Allocation scenarios, Table 7; Monte Carlo 14.37% and 16.54%; OAT 3.30/6.96/32.91% (§4.5) | `data/processed/addon/fairshare_t33_*.csv` | [OA] |
| 24 | Factor inputs (population, WDI, Protocol 566, irrigated area) (§3.5) | `fairshare_inputs.csv` (sources per row) | [OA] from [R] sources |
| 25 | UNWC Art. 6 assigns no weights (§1, §3.5) | United Nations (1997) text | [R] (Art. 6 read in REM-9) |
| 26 | Gari et al. (2020, 2023) method and range reporting (§3.5, §4.5) | abstracts and excerpts (REM-11) | [E] |
| 27 | Qosh Tepa signatures 18.5/80/134.5/190.5/188.5 km; water to km 70; 68 km max; 14 km 2026Q3; first water 2022Q3; placebo 0–2.75 km (§4.6) | `reports/qosh_tepa_satellite_watch.md`; `data/processed/qosh_tepa/` | [OA] |
| 28 | Crosslin (2025): ~206 km Dec 2024, ~230 km Mar 2025 (§4.6) | thesis PDF (REM-11) | [R] partial |
| 29 | Barrier removal October 2023 (§4.6) | Uzbekcosmos (gov.uz) and Eurasianet via the watch report | [E] (interested-party/secondary) |
| 30 | Faizee: no delivery to command area by Feb 2026; 7.1 km³ excludes canal losses (§4.6, Table 8) | Faizee et al. (2026) | [R] |
| 31 | New green 162 km² (122–178) 2025, 191 km² 2026; 0.09–0.55 km³/yr (§4.6) | `qosh_tepa_satellite_watch.md` §1.5–1.6 | [OA] |
| 32 | Design range 6.37–13.02 km³/yr (§4.6) | Kuchins et al. (2024); Faizee et al. (2026); efficiency review Q01–Q04 | [R] (13.02 traces to an unpublished 2019 AACS study, [S]) |
| 33 | 10 km³ case: news/policy range, primary source not identified (Table 8) | efficiency review Q03 | [E] |
| 34 | Unlined loss 22% in first 40 km and 8% after, from the 2019 feasibility study (§3.6) | Kuchins et al. (2024) p. ~45 citing AACS (2019) | [R] for CFTNI; AACS [S] |
| 35 | Downstream intake 39.5 km³/yr (UZB + TKM, 2010–2015) (§3.6) | Sorokin (2016) PEER Table 1.1 via efficiency review | [R] |
| 36 | Basin-scale saving fraction f (§3.6) | Törnqvist & Jarsjö (2012), abstract; ⅓–½ band is our assumption | [E] + assumption |
| 37 | Offset results, Table 8; 55/35/1/0 of 324 (§4.6) | `data/processed/addon/qosh_offset_*.csv` | [OA] |
| 38 | Population 4.61 → 8.72 M (§4.7) | `population_basin.csv` (GHSL) | [OA] |
| 39 | IPC 5.22 M (37.3%), 6.38 M (45.6%); national 28%/36% (§4.7) | IPC (2025) via web fetch; `ipc_north_afghanistan.csv` | [R] |
| 40 | Undernourishment 27.8% AFG, 2.5–8.0% others (§4.7) | WDI SN.ITK.DEFC.ZS | [R] (API) |
| 41 | Per-resident generation and use 1,082/194; 3,841/1,824/1,390 m³ (§4.7) | `need_vulnerability.csv` | [OA] |
| 42 | SPI-12 drought months 26.3/4.6/25.3%; others 25.7–32.0% (§4.7) | `spi_drought_frequency.csv` | [OA] |
| 43 | Trends, Table 9 (§4.8) | `gauge_trends.csv`, `climate_trends.csv` | [OA] |
| 44 | Nurek from 1972 (§4.8) | gauge metadata note in `gauge_trends.csv` | [S] (date not separately sourced; add a citation) |
| 45 | 1946 Agreement: no quantity; Kushka and Murghab only (§4.9) | UNTS No. 476, EN and RU texts | [R] |
| 46 | 1958 Treaty Arts 8 and 16 wording (§4.9) | UNTS No. 4655 | [R] |
| 47 | 9 km³ chain: Favre & Kamal → FAO → Zonn → Ilkhamov; 1977 6 vs 9 (§4.9) | PDFs in `data/raw/addon_docs/` | [R]; Votrin (2003) not opened |
| 48 | Horsman (2008): quotas not addressed (§4.9) | horsman.pdf | [R] |
| 49 | Exclusion of Afghanistan from Protocol 566 institutions (§1) | Kamil (2021); Wegerich (2008) | [E] |
| 50 | CHIRPS under-catch of high-elevation snowfall (§4.1) | Beck et al. (2017) | [S] (metadata only; author to check the paper supports this exact point) |
| 51 | Pamir glacier mass loss larger on the Tajik bank (§6) | REM-8 limitation; no citation in the draft | **unsourced; add a citation or delete** |
| 52 | "To our knowledge… first open, code-published…" (§7) | REM-11 novelty search (Scite, OpenAlex partial, web) | [OA] search; not a Scopus/WoS search |
