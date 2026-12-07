# AMU-2026 add-on analyses (REM-9): Afghan use, fair-share scenarios, Qosh Tepa offset, need and vulnerability, long-term trends

Status: **SCREENING. Not peer reviewed.** Prepared 2026-12-06/07 (Europe/London). The work is neutral: numbers are reported as found, including those that do not help any party's position.
Code: `src/addon_gee.py` (Earth Engine extraction), `src/addon_afghan_use.py`, `src/addon_fairshare.py`, `src/addon_qosh_offset.py`, `src/addon_climate_need.py`, `src/addon_trends_gauges.py`, `src/addon_stats.py`. Outputs: `data/processed/addon/` (CSVs; raw EE checkpoints in `checkpoints/`). Run log: `logs/addon_run_log.md`.
AI-assistance disclosure: searches, extraction, code and drafting were done with an AI assistant. Every figure below comes from a file in this commit or from a document opened during this run; figures marked *assumption* have no source.

## 0. Headline results

| # | Analysis | Headline (screening) |
|---|---|---|
| 1 | Afghan current use | Published Afghan withdrawals from Amu-feeding rivers: **2.1-2.5 km³/yr** (Protocol 566 assumption; CFTNI 2024), **5 km³/yr** in the 1980s (Ahmad & Wasiq 2004). Satellite proxy of summer-irrigated land in the Afghan Kerki catchment, excluding Balkh/Khulm: **about 405,000 ha in dry years 2021-25** (threshold range 292,100-521,800 ha; corrected 2026-12-07, see section 1.2), close to the World Bank's 385,000 ha. With published water duties this implies **about 2.1-5.3 km³/yr**. That is **8-21% of Afghanistan's generated runoff on the project's ERA5-Land estimate (25.5 km³/yr)** and **18-45% of FAO's 11.7 km³/yr**. No significant trend in the irrigated proxy at the 0.4 threshold (+6.9%/decade, p = 0.12); denser green area (NDVI ≥ 0.5) rose +15%/decade (p = 0.002). |
| 1b | "9 km³" Soviet-era entitlement | **Unverified.** Not in the 1946 Frontier Agreement (UNTS No. 476, English and Russian texts read in full), and not in the water articles of the 1958 Frontier Regime Treaty (UNTS No. 4655). The earliest traced source is Votrin (2003), via Favre & Kamal (2004). It was then repeated by FAO (2012), Zonn et al. (2018) and Ilkhamov (2023). The 25 June 1958 Amu Darya protocol was not located. |
| 2 | Fair-share scenarios (share of 78.46 km³; **see 2.1 for the T33 update on the REM-8 range**) | Pure contribution: **14.9% (FAO), 33.4% (ERA5-Land), 51.7% (TerraClimate)**. Multi-factor weightings: **9.9-29.5%**. Monte Carlo over random weights (20,000 draws): Afghan median **16.7%** (5-95%: 11.0-26.2%), about **13 km³/yr**. Contribution-anchored (50% weight, ERA5-Land): **24-25%** (about 19-20 km³). Status quo (Protocol 566): **3.3%**. Existing use and "alternative sources" pull Afghanistan's share down; contribution, basin population and need push it up. |
| 3 | Qosh Tepa offset | Lining Qosh Tepa (unlined loss 28% → lined 5%) would save **1.6-3.2 km³/yr** at constant delivery. With downstream efficiency +10 pp (central 0.40 baseline) and the basin-scale factor ⅓-½, total offset is **66-87% of the low Qosh Tepa case (6.37)** and **45-55% of full development (13.02)**. A **full offset needs about +13-23 pp** (low case) or **+40 pp at f = ½** (full development; not reachable at f ≤ 0.4). Full offset is achievable on paper only for the low-to-medium cases, with large, sustained, enforced efficiency gains. |
| 4 | Need and vulnerability | Basin population (GHSL 2020, topographic domain A): AFG **11.0 M**, UZB 13.8 M, TJK 7.3 M, TKM 1.4 M (5.7 M with Karakum-served provinces), KGZ 0.03 M. Population of the Afghan Kerki catchment roughly doubled 2000→2020 (4.6 → 8.7 M). Northern Afghan IPC Phase 3+: **5.2 M (37%) in Sep-Oct 2025, 6.4 M (46%) projected for Nov 2025-Mar 2026**, against 28%/36% nationally. Undernourishment 27.8% (AFG) vs 2.5-8% elsewhere. ERA5-Land SPI-12 drought months in the Afghan Kerki part: **26% in 2001-25 vs 4.6% in 1981-2000**. |
| 5 | Long-term trends | Observed Kerki annual flow 1936-85 (33 complete years): **-11.5%/decade (p < 0.001)**, but the gauge is not naturalised. Near-natural headwater gauges show no significant trend: Gunt-Khorog 1940-2020, -1.1%/decade (p = 0.14); Kofarnihon 1934-91 (p = 0.86). ERA5-Land runoff over the Kerki catchment, 1951-2025: **no trend (-0.4%/decade, p = 0.78)**; +6.8%/decade over 1951-90 and **-11.4%/decade over 1991-2025 (p = 0.002)**. CHIRPS precipitation does not confirm the post-1991 decline (-3.2%/decade, p = 0.19). |

## 1. Afghanistan's current use compared with its contribution

### 1.1 Published withdrawal estimates (`afghan_use_sources.csv`)

| Source | Quantity | km³/yr |
|---|---|---|
| Ahmad & Wasiq (2004), World Bank WP 36 | Diversion from tributaries with permanent flow to the Amu, 1965 | 2.5 |
| same | Same, 1980s (385,000 ha × 13,000 m³/ha gross; "net diversion may have been less", "present ... much lower") | 5.0 |
| same | After a technically feasible 15-20% expansion (443,000 ha) | 5.8-6.0 |
| same | **All** northern Afghanistan, incl. blind rivers (2.1) and Murghab/Harirud (1.7). Not Amu-only | 9.0 |
| Protocol 566 (1987), per Kuchins et al. (2024) Table 3 | Afghan withdrawal assumed inside the 61.5 km³ limit | 2.1 |
| Kuchins et al. (2024, CFTNI) | "currently withdraws approximately 2.5 bcm" | 2.5 |
| FAO (2012) citing Favre & Kamal (2004) | "has used only about 2 km³" | ~2 |
| Ilkhamov (2023) citing Zonn et al. (2018) | Riparian-strip intake "not exceeding 2 km³" | ≤2 |

Irrigated area: FAO (2012) gives 1.30 Mha equipped and 0.77 Mha actually irrigated for "northern Afghanistan". Ahmad & Wasiq give 1.155 Mha active for the whole Afghan Amu basin, but only about **385,000 ha on rivers that actually reach the Amu**.

### 1.2 Satellite mapping (`afghan_cropland_static.csv`, `afghan_cropland_series.csv`, `afghan_irrigated_proxy_trend.csv`)
Regions: the Afghan part of the HydroBASINS Kerki catchment (135,570 km²) split into the Kokcha (gauge catchment at Khojaghar, 20,920 km²), the Kunduz (at Kulukh Tepa, 37,759 km²), Balkh/Khulm (14,547 km², reported separately) and the remainder (62,345 km²: Afghan Panj tributaries and the Amu riparian strip). Sar-e-Pul/Shirin Tagab (terminal, below Kerki) is reported separately. Closure: 135,570.2 km² vs 135,570.0 km².

**Irrigated proxy.** The proxy counts land where the June-September maximum MODIS NDVI (MOD13Q1, 250 m) is at least the threshold, inside an agricultural mask: MCD12Q1 cropland or mosaic in any year, or GFSAD1000 crop classes. Land at 2,500 m or above and permanent water are excluded. In the arid lowlands rainfed wheat has senesced by June, so summer greenness mostly indicates irrigation. In wet years some highland rainfed crops and pasture stay green, so dry-year values (2021, 2022, 2023, 2025) are preferred.

| Region | WorldCover 2021 cropland, km² | GFSAD ~2010 irrigated, km² | Summer-green, NDVI ≥ 0.4, dry-year mean, km² | Thresholds 0.3 / 0.5, km² | Trend 2001-25 (0.4), %/decade (p) |
|---|---|---|---|---|---|
| Afghan Kerki (total) | 11,563 | 3,326 | **4,329** | 5,790 / 3,017 | +6.9 (0.12) |
| Kokcha | 917 | 321 | 376 | 521 / 229 | -1.3 (0.91) |
| Kunduz | 4,090 | 1,432 | 1,704 | 2,075 / 1,204 | +2.9 (0.47) |
| Rest (Panj tributaries + riparian strip) | 5,024 | 1,247 | 1,969 | 2,623 / 1,488 | +8.1 (0.03) |
| Balkh/Khulm (separate) | 1,532 | 326 | 279 | | +27.7 (<0.001) |
| Sar-e-Pul/Shirin Tagab (terminal) | 2,393 | 956 | 207 | | +13.0 (0.32) |

The Afghan Kerki catchment excluding Balkh/Khulm has **about 4,050 km² (405,000 ha)** of summer-green agricultural land in dry years, and 2,921-5,218 km² across the thresholds (0.5 and 0.3). *Correction (2026-12-07): an earlier version gave about 2,740-5,510 km², because it subtracted the Balkh/Khulm area at the 0.4 threshold for every threshold; the threshold-specific subtraction gives 5,789.9 − 571.9 = 5,218.0 km² at 0.3 and 3,016.6 − 95.6 = 2,921.0 km² at 0.5. The 0.4 headline (about 4,050 km²) is unchanged.* This agrees with Ahmad & Wasiq's 385,000 ha on Amu-feeding rivers. WorldCover's 11,563 km² "cropland" includes rainfed land. MODIS MCD12Q1 cropland shows a steep decline (-28%/decade, and -77% in Sar-e-Pul). That series is **not used**: it is unstable for rainfed classes in this region and contradicts the summer-NDVI series.

### 1.3 Use compared with contribution (`afghan_use_vs_contribution.csv`)

| Use estimate (km³/yr) | % of FAO 11.70 | % of ERA5-Land 25.51 (excl. Balkh/Khulm) | % of TerraClimate 28.71 |
|---|---|---|---|
| 2.1 (Protocol 566 assumption) | 17.9 | 8.2 | 7.3 |
| 2.5 (CFTNI 2024) | 21.4 | 9.8 | 8.7 |
| 5.0 (1980s, Ahmad & Wasiq) | 42.7 | 19.6 | 17.4 |
| 2.1 (405 kha × 5,200 m³/ha field application) | 18.0 | 8.3 | 7.3 |
| 4.1 (405 kha × 10,000 m³/ha, *assumption*) | 34.6 | 15.9 | 14.1 |
| 5.3 (405 kha × 13,000 m³/ha gross, WB duty) | 45.0 | 20.6 | 18.3 |

On every combination Afghanistan withdraws well under half of what it generates, and on the project's own estimates under about a fifth. The satellite proxy does not distinguish water taken from the Amu main stem from water taken from tributaries. All of it is water generated in Afghanistan that would otherwise reach the Amu.

### 1.4 The "~9 km³/yr" Soviet-Afghan entitlement (`nine_km3_claim_verification.csv`)
* **1946 Frontier Agreement** (Moscow, 13 June 1946; UNTS No. 476): the English translation and the Russian text were read in full, including the protocol and four exchanges of notes. There is **no quantity of water**. The only water provisions concern the Kushka (Afghan withdrawals frozen at the status quo) and a Murghab dam.
* **1958 Treaty on the regime of the frontier** (18 January 1958; UNTS No. 4655): Arts 7-9 and 16-18 were read. There is **no quantity**. Art. 8 allows "free use of frontier waters up to the frontier line". Art. 16 leaves questions of water use to "special agreements".
* **Protocol of 25 June 1958** on joint works for integrated use of Amu Darya water in the frontier section: cited by Ahmad & Wasiq (2004, n. 36) and by Favre & Kamal (2004). **Text not located.**
* **Chain of the claim.** Favre & Kamal (2004, Watershed Atlas, citing Votrin 2003) → FAO (2012) → Zonn et al. (2018, p. 62; adds that in 1977 Moscow offered 6 km³ and Kabul wanted 9, with no source given) → Ilkhamov (2023). Favre & Kamal attribute to the 1946 agreement provisions (a joint commission, special agreements) that are in the 1958 treaty instead. Horsman (2008) and Ahmad & Wasiq (2004) state that water quotas were not addressed in these agreements. Ahmad & Wasiq's "9 bcm" is total northern-Afghan water use, a different quantity, and a possible source of conflation.
* **Verdict: UNVERIFIED.** It must not be described as a treaty entitlement. It could at most be reported as "secondary sources state ...". The 1977 6-vs-9 km³ negotiation is likewise unverified.

## 2. Fair-share scenarios (UNWC Art. 6 factors)
Method (`src/addon_fairshare.py`): share_i = Σ_k w_k · x_ik / Σ_j x_jk, with the inverse used for "alternatives". This is an **illustrative accounting device, not a legal method**. Art. 6(3) of the 1997 Convention assigns no weights; the result must come from all factors together. Inputs and sources are in `fairshare_inputs.csv`:

| Factor | AFG | KGZ | TJK | TKM | UZB | Source |
|---|---|---|---|---|---|---|
| Contribution, FAO (km³) | 11.70 | 1.93 | 59.45 | 0.68 | 4.70 | FAO 2012 Table 3 |
| Contribution, ERA5-Land Kerki (km³) | 26.50 | 2.37 | 46.02 | 0.05 | 4.33 | this project (screening) |
| Contribution, TerraClimate Kerki (km³) | 30.24 | 1.54 | 24.35 | 0.26 | 2.12 | this project (screening; biased, U-20) |
| Basin area (km²) | 166,000 | 7,800 | 125,450 | 359,730 | 364,630 | FAO 2012 Table 1 |
| Basin population 2020, topographic | 11.02 M | 0.03 M | 7.28 M | 1.38 M | 13.78 M | GHSL (this project) |
| Basin population, Amu-served provinces (*assumed list*) | 10.82 M | 0.03 M | 6.83 M | 5.73 M | 16.23 M | GHSL × GAUL-1 |
| Existing use (km³), Protocol 566 | 2.1 | 0.4 | 9.5 | 22.0 | 29.6 | Kuchins et al. 2024 Table 3 |
| Existing use (km³), alternative | 5.0 | 0.4 | 9.8 | 22.0 | 23.6 | Ahmad & Wasiq 2004; ICWC 2022-23 limits via Ilkhamov 2023 |
| Renewable water outside the Amu (m³/person) | 809 | 6,401 | 372 | 95 | 314 | WDI ER.H2O.INTR.K3 − FAO Amu IRSWR, ÷ WDI population |
| Irrigated area in basin (Mha) | 1.30 (alt 0.385) | 0.1 | 0.5 | 1.8 | 2.3 | FAO 2012; Ahmad & Wasiq 2004 |
| Basin share of national population (topographic / province-based) | 0.28 / 0.28 | 0.005 / 0.005 | 0.76 / 0.72 | 0.22 / 0.92 | 0.41 / 0.48 | GHSL (factor `pop_dependence`) |
| Need: undernourished people in basin (S4 only) | 3.06 M | 0.002 M | 0.58 M | 0.06 M | 0.34 M | WDI SN.ITK.DEFC.ZS × GHSL |

Afghanistan's share (`fairshare_scenarios.csv`; km³ = share × 78.46):

| Scenario | AFG % (variants) | AFG km³ |
|---|---|---|
| S0 pure contribution, FAO / ERA5-Land / TerraClimate | 14.9 / 33.4 / 51.7 | 11.7 / 26.2 / 40.6 |
| S1 equal weights, 7 factors (FAO / ERA5-Land contribution) | 14.6-16.1 / 17.2-18.8 | 11.5-14.8 |
| S2 physical emphasis | 15.3-17.4 | 12.0-13.7 |
| S3 existing-use emphasis | 9.9-12.1 | 7.8-9.5 |
| S4 needs emphasis | 26.3-29.5 | 20.6-23.2 |
| S5 contribution-anchored, 0.5 (FAO / ERA5-Land) | 14.7-15.6 / 24.0-24.9 | 11.5-12.2 / 18.8-19.5 |
| Reference: Protocol 566 status quo | 3.3 | 2.6 |
| Monte Carlo (Dirichlet weights, all variants) | median 16.7; 5-95% 11.0-26.2 | median 13.1 |

One-at-a-time sensitivity (`fairshare_oat_sensitivity.csv`): raising the weight on existing use or alternatives lowers Afghanistan's share, down to 3.3% and 7.0% at full weight. Raising the weight on contribution (ERA5-Land), basin population or irrigated area raises it, up to 33.4%, 32.9% and 21.7%. **A contribution-only allocation is the single most favourable rule for Afghanistan only if the project's contribution estimate (about 33%) is accepted. On FAO's 15% it is no better than equal weights.** The result therefore depends first on resolving the 15%-vs-33% contribution question (REM-8 cross-checks).

### 2.1 Update T33 (2026-12-07): re-run on the REM-8 gauge-corrected contribution range
Script `src/fairshare_t33.py`; outputs `data/processed/addon/fairshare_t33_*.csv`; log `logs/fairshare_t33_run1.txt`. These **supersede the ERA5-Land and TerraClimate raw-contribution rows above** for reporting. The REM-9 files are kept for provenance.

**Contribution input.** The six REM-8 S1 estimates (gauge-corrected generation; three products × two correction variants; `data/processed/crosscheck/reconciliation_screening.csv`) give an Afghan share of **26.77-32.34%**, that is **19.62-22.31 km³** of Kerki totals of **68.98-78.73 km³**. The low end is GLDAS-2.0 variant A; the high end is ERA5-Land variant A. FAO 2012 (11.7 of 78.46 km³, 14.91%) is kept as the comparison. *Assumption:* REM-8 corrects Afghan versus non-Afghan generation only, so the non-Afghan total is split among TJK/KGZ/UZB/TKM by the raw ERA5-Land country ratios. This does not affect Afghanistan's contribution share.

Afghanistan's share. The variants are use/irrigated × population basis, as in section 2. km³ = share × 78.46.

| Scenario | FAO 2012 (comparison) | REM-8 low (26.77%) | REM-8 high (32.34%) |
|---|---|---|---|
| S0 pure contribution | 14.91% (11.70 km³) | 26.77% (21.00 km³; 19.62 of its own Kerki total) | 32.34% (25.37 km³; 22.31 of its own Kerki total) |
| S1 equal weights, 7 factors | 14.56-16.12% (11.43-12.65) | 16.26-17.81% (12.76-13.97) | 17.05-18.61% (13.38-14.60) |
| S2 physical-geography emphasis | 15.33-17.44% (12.02-13.68) | 20.07-22.18% (15.75-17.40) | 22.30-24.41% (17.49-19.15) |
| S3 existing-use emphasis | 9.87-12.06% (7.74-9.47) | 10.86-13.05% (8.52-10.24) | 11.32-13.52% (8.88-10.60) |
| S4 needs emphasis | 26.27-29.50% (20.61-23.15) | 28.05-31.28% (22.01-24.54) | 28.89-32.11% (22.66-25.20) |
| S5 contribution-anchored (0.5) | 14.71-15.62% (11.54-12.25) | 20.64-21.54% (16.19-16.90) | 23.42-24.33% (18.38-19.09) |
| Ref. status quo (Protocol 566) | 3.30% (2.59) | n/a | n/a |

**Monte Carlo** (Dirichlet(1) weights over 7 factors, N = 20,000, seed 20261207):

| Contribution set | Median | 5-95% | Median km³ |
|---|---|---|---|
| REM-8 corrected (6 estimates) | 16.54% | 11.20-22.72% | 12.97 |
| FAO 2012 | 14.37% | 10.29-19.93% | 11.27 |

**One-at-a-time:**
* With all weight on contribution, the share is 26.77-32.34% (REM-8) against 14.91% (FAO).
* With all weight on existing use, it is 3.30%; on alternatives, 6.96%; on basin population, 32.91%. These three do not depend on the contribution source.

**Reading.**
* Replacing FAO with the REM-8 range raises Afghanistan's share by about 1-2 points under equal weights, about 5-7 points under the physical-geography and contribution-anchored weightings, and about 12-17 points under pure contribution.
* Under random weights the median moves by about 2 points (14.37% → 16.54%), because contribution is one of seven factors.
* Rules that weight existing use stay low (about 11-14%) whichever contribution estimate is used.

## 3. Can Qosh Tepa be offset? (`qosh_offset_scenarios.csv`, `qosh_offset_required_gain.csv`)
Assumptions:
* Unlined loss of 22% in the first 40 km and 8% after (feasibility study as reported by Kuchins et al. 2024), read sequentially: 28.2% (additive 30% as a sensitivity).
* Lined loss of 5% or 10% (*assumption*).
* Return of Qosh Tepa water to the Amu, r = 0, 0.1 or 0.2 (*assumption*).
* Downstream gross saving W·Δ/(e₀+Δ), with W = 39.5 km³/yr and Δ = +5, +10 or +15 pp. Net saving = gross × f, with f = ⅓, 0.4 or ½.

Central case (e₀ = 0.40, lined loss 0.05, r = 0):

| Qosh Tepa intake | Lining saving | Offset ratio at +5 / +10 / +15 pp (f = ⅓ to ½) | Efficiency gain needed for full offset (f = ⅓ / 0.4 / ½) |
|---|---|---|---|
| 6.37 (low) | 1.56 | 0.47-0.59 / 0.66-0.87 / 0.81-1.09 | +23 / +17.5 / +12.9 pp |
| 7.1 (Faizee; excludes canal losses) | 1.74 | 0.45-0.55 / 0.62-0.80 / 0.75-1.00 | +27.5 / +20.6 / +14.9 pp |
| 10.0 | 2.45 | 0.39-0.46 / 0.51-0.64 / 0.60-0.78 | +54 / +37 / +25 pp |
| 13.02 (full development) | 3.19 | 0.36-0.41 / 0.45-0.55 / 0.52-0.66 | not reachable / not reachable / +40 pp |

Across all 1,296 scenario rows, a full offset occurs in 55 of 324 for the low case, 35 of 324 for the 7.1 case, 1 of 324 for the 10 km³ case, and 0 of 324 for full development.

Faizee's 7.1 excludes conveyance losses; through an unlined canal the same crop demand would need an intake of about 9.9 km³/yr.

**Conclusion.** An annual-volume offset is **plausible only for the low and medium Qosh Tepa cases**. It requires lining Qosh Tepa **and** downstream efficiency gains of roughly +13 to +23 percentage points, kept in the river rather than reallocated (WB 2023; SIC ICWC 2026 report reallocation to double cropping). Full development cannot be offset by these measures under the stated assumptions. Seasonal timing is not analysed.

## 4. Need and vulnerability (`population_basin.csv`, `population_provinces.csv`, `need_vulnerability.csv`, `ipc_north_afghanistan.csv`, `spi_drought_frequency.csv`)
* **Population (GHSL R2023A, 100 m).** Afghan part of the Kerki catchment: 4.61 M (2000) → 8.72 M (2020). Kunduz basin 3.11 M, Kokcha 1.21 M, rest 2.97 M, Balkh/Khulm 1.43 M (2020). Topographic domain A: AFG 11.02 M, UZB 13.78 M, TJK 7.28 M, TKM 1.38 M, KAZ 0.05 M, KGZ 0.03 M. Province-based Amu-served populations (*assumed list*): TKM 5.73 M and UZB 16.23 M. The topographic basin omits the Karakum-canal provinces.
* **Water per person.**
  * Amu water generated per basin resident (FAO contribution ÷ province-based population): TJK 8,698, AFG 1,082, UZB 290, TKM 119 m³.
  * Amu water used per basin resident under the Protocol 566 limits: TKM 3,841, UZB 1,824, TJK 1,390, **AFG 194** m³.
  * National internal renewable water per person (WDI 2022): KGZ 7,015, TJK 6,232, AFG 1,162, UZB 468, TKM 194 m³.
  * Water stress (WDI): TKM 135%, UZB 123%, TJK 70%, AFG 55%, KGZ 50%.
* **Food insecurity (IPC, published 16 Dec 2025).** Nine northern provinces plus Bamyan (including urban domains): **5.22 M (37.3%) in Phase 3+ in Sep-Oct 2025; 6.38 M (45.6%) projected for Nov 2025-Mar 2026**. Nationally: 13.8 M (28%) and 17.4 M (36%). Faryab and Jawzjan reach 50% (current) and 55-60% (lean season). Undernourishment (WDI 2024): AFG 27.8%, TJK 8.0%, KGZ 4.8%, TKM 4.1%, UZB 2.5% (reporting floor).
* **Drought (SPI-12, gamma fit on 1991-2020).**
  * ERA5-Land, Afghan Kerki part: share of months with SPI-12 ≤ -1 was 25% in 1950-70, 12.5% in 1971-90, 13% in 1991-2005 and **27% in 2006-25**. Drought hydrological years: 1999/00, 2000/01, 2007/08, 2010/11, 2017/18, 2020/21, 2022/23, 2024/25.
  * CHIRPS (1981-2025) also shows recurrent droughts in the 2000s-2020s, but its 1981-2000 values (46% drought months) are not credible for these mountains. CHIRPS has sparse station input there and reads 30% lower precipitation than ERA5-Land.
  * Drought frequency rose in **all** riparian parts of the catchment in 2001-25 (26-32% of months), not only in Afghanistan.

## 5. Long-term trends (`gauge_trends.csv`, `gauge_lowflow_years.csv`, `climate_trends.csv`)

| Series | Period | Mean | Sen slope, %/decade (95% CI) | MK p |
|---|---|---|---|---|
| Kerki (NEESPI, not naturalised) | 1936-85 (33 complete years) | 53.4 km³ | -11.5 | <0.001 |
| Kerki | 1961-85 | 49.5 km³ | -9.3 | 0.027 |
| Chatly, lower Amu (abstracted) | 1938-73 | 42.1 km³ | -12.6 | 0.007 |
| Gunt-Khorog (Pamir headwater) | 1940-2020 | 3.26 km³ | -1.1 | 0.14 |
| Kofarnihon-Tartki | 1934-91 | 5.14 km³ | -0.2 | 0.86 |
| Vakhsh (upper, NEESPI 17082) | 1937-92 | 10.1 km³ | -2.3 | 0.09 |
| ERA5-Land runoff, Kerki catchment | 1951-2025 | 77.9 km³ | -0.4 (-2.7 to +2.4) | 0.78 |
| same | 1951-90 / 1991-2025 | 78.3 / 77.5 km³ | +6.8 / **-11.4** | 0.02 / 0.002 |
| ERA5-Land runoff, Afghan part | 1951-2025 / 1991-2025 | 26.1 km³ | -1.0 / -14.8 | 0.59 / <0.001 |
| ERA5-Land precipitation, Kerki | 1991-2025 | 169 km³ | -7.4 | 0.007 |
| CHIRPS precipitation, Kerki | 1991-2025 | 100 km³ | -3.2 | 0.19 |

Reading these trends:
* The observed Kerki decline coincides with irrigation expansion upstream of Kerki and with Nurek (1972-). Near-natural headwater gauges show no significant change, so the **observed decline is mainly consistent with human withdrawals, not with less water generated**. This is not proven without naturalised data.
* The reanalysis shows no long-term change in runoff generation over 75 years. It does show a wet 1960s-80s rise and a significant post-1991 decline.
* ERA5 before 1979 has less observational input, and the post-1991 decline is endpoint-sensitive (droughts in 2021, 2023 and 2025). CHIRPS does not confirm it.

## 6. Limitations
1. **Screening only.** There is no calibrated hydrological model. The contribution estimates (ERA5-Land, TerraClimate) are uncalibrated (U-13, U-20). The Kunduz overestimate is addressed by the REM-8 cross-check (`reports/crosscheck_independent.md`, committed in parallel and not re-read for this report). Fair-share scenarios should be re-run with REM-8's corrected contribution range.
2. The irrigated proxy is not validated with field or high-resolution data. The thresholds are a convention, and highland rainfed crops can be counted in wet years. Converting area to withdrawal uses published duties, not measurements.
3. The fair-share model is a transparent sensitivity device. The legal weight of factors is not quantifiable, and the choice of the 78.46 km³ pool, the inclusion of Zarafshan and the exclusion of groundwater are conventions. "Alternatives" uses national internal renewable water, which counts Afghan rivers that are themselves shared (Kabul, Helmand, Harirud).
4. Qosh Tepa: annual volumes only. Seepage return, lined loss and the recoverable fraction are assumptions. Construction and lining status are not checked here (see REM-2).
5. Population: GHSL is modelled. The province lists are an assumption. Afghan census data are old.
6. IPC figures cover all residents of the provinces, not only the Amu basin. Balkh, Jawzjan, Faryab and Sar-e-Pul are partly outside the Kerki catchment.
7. Gauges: NEESPI/CA-discharge records end in 1985-2020, and only complete calendar years are used. Kerki has 33 complete years, none complete in 1936-60. There is no naturalised series.
8. ERA5-Land before 1979 and CHIRPS in high mountains are inhomogeneous. The trends should be read together with the gauges.

## 7. Blockers and next steps
* Full text of the **25 June 1958 Soviet-Afghan protocol** and **Votrin (2003)**: needed to close the 9 km³ question. Possible routes: UNTS search, MFA archives, Votrin thesis via Oregon State TFDD.
* Naturalised Kerki series (ICWC/BWO Amudarya, CAREWIB) and GRDC post-1985 data (REM-1) to test the "decline = withdrawals" reading.
* Validate the irrigated proxy with Sentinel-2/Landsat for sample districts. Obtain FAO/MAIL Afghan irrigated-area statistics.
* Reconcile the contribution share with REM-8 before any allocation number is published.

## 8. References (APA 7; accessed 2026-12-06/07)
* Ahmad, M., & Wasiq, M. (2004). *Water resource development in Northern Afghanistan and its implications for Amu Darya Basin* (World Bank Working Paper No. 36). World Bank. https://documents1.worldbank.org/curated/en/434761468767735080/pdf/297030PAPER0Water0resource0Amu0Darya.pdf
* Didan, K. (2021). *MODIS/Terra Vegetation Indices 16-Day L3 Global 250m SIN Grid V061* [Data set]. NASA LP DAAC. https://doi.org/10.5067/MODIS/MOD13Q1.061
* Farr, T. G., et al. (2007). The Shuttle Radar Topography Mission. *Reviews of Geophysics, 45*(2). https://doi.org/10.1029/2005RG000183
* FAO. (2012). *AQUASTAT transboundary river basin overview – Aral Sea*. https://openknowledge.fao.org/server/api/core/bitstreams/8531eff7-f8d7-46ce-a644-168ea15ab5a5/content
* Favre, R., & Kamal, G. M. (2004). *Watershed atlas of Afghanistan* (Part III). https://www.cawater-info.net/afghanistan/pdf/afg_wat_atlas_part_3.pdf (relevant lines read)
* Friedl, M., & Sulla-Menashe, D. (2022). *MODIS/Terra+Aqua Land Cover Type Yearly L3 Global 500m SIN Grid V061* [Data set]. NASA LP DAAC. https://doi.org/10.5067/MODIS/MCD12Q1.061
* Funk, C., et al. (2015). The climate hazards infrared precipitation with stations—a new environmental record for monitoring extremes. *Scientific Data, 2*, 150066. https://doi.org/10.1038/sdata.2015.66
* Horsman, S. (2008). Afghanistan and transboundary water management on the Amu Darya: A political history. In *Central Asian waters* (Water & Development Publications). Helsinki University of Technology. https://www.cawater-info.net/afghanistan/pdf/horsman.pdf
* Ilkhamov, A. (2023, November 14). *Implications for Uzbekistan's water supply of Qosh Tepa canal construction in Afghanistan* [Policy paper; publisher not stated on the PDF]. https://www.cawater-info.net/afghanistan/pdf/ikhamov_e.pdf
* IPC. (2025). *Afghanistan: Acute food insecurity analysis, September 2025 – September 2026* (published 16 December 2025). https://fscluster.org/sites/default/files/2025-12/IPC_Afghanistan_Acute_Food_Insecurity_Sept2025_Sept2026_Report.pdf
* Kuchins, A. C., Aidarkhanova, A., Sadid, N., & Barakzai, A. (2024). *Afghanistan's Qoshtepa Canal and water security in Central Asia*. Center for the National Interest. https://cftni.org/wp-content/uploads/2024/11/2024-11-26-CFTNI-Afghanistans-qoshtepa-canal-and-water-security-in-central-asia.pdf
* Faizee, M. H., Faqiryar, J. N., Mohamed, Y., & Sehring, J. (2026). *The Qosh Tepa Canal: Implications for Amu Darya hydrology and regional hydropolitics*. Water, Peace and Security. https://www.cawater-info.net/afghanistan/pdf/faizee-et-al.pdf
* Mann, H. B. (1945). Nonparametric tests against trend. *Econometrica, 13*(3), 245–259. https://doi.org/10.2307/1907187
* McKee, T. B., Doesken, N. J., & Kleist, J. (1993). The relationship of drought frequency and duration to time scales. *8th Conference on Applied Climatology*, 179–184. American Meteorological Society. (no DOI; not opened)
* Muñoz-Sabater, J., et al. (2021). ERA5-Land: A state-of-the-art global reanalysis dataset for land applications. *Earth System Science Data, 13*, 4349–4383. https://doi.org/10.5194/essd-13-4349-2021
* Pekel, J.-F., Cottam, A., Gorelick, N., & Belward, A. S. (2016). High-resolution mapping of global surface water and its long-term changes. *Nature, 540*, 418–422. https://doi.org/10.1038/nature20584
* Schiavina, M., Freire, S., & MacManus, K. (2023). *GHS-POP R2023A – GHS population grid multitemporal (1975–2030)* [Data set]. European Commission, JRC. https://doi.org/10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE
* Sen, P. K. (1968). Estimates of the regression coefficient based on Kendall's tau. *Journal of the American Statistical Association, 63*(324), 1379–1389. https://doi.org/10.1080/01621459.1968.10480934
* Teluguntla, P., et al. (2016). *GFSAD Crop Mask 2010 Global 1 km V001* [Data set]. NASA LP DAAC. https://doi.org/10.5067/MEaSUREs/GFSAD/GFSAD1KCM.001
* Törnqvist, R., & Jarsjö, J. (2012). Water savings through improved irrigation techniques: Basin-scale quantification in semi-arid environments. *Water Resources Management, 26*, 949–962. https://doi.org/10.1007/s11269-011-9819-9
* Treaty between the USSR and Afghanistan concerning the regime of the Soviet-Afghan state frontier, 18 January 1958. *United Nations Treaty Series*, No. 4655. https://www.cawater-info.net/bk/water_law/pdf/afghanistan_ussr_1958_en.pdf
* Frontier Agreement between Afghanistan and the USSR, 13 June 1946. *United Nations Treaty Series, 31*, No. 476. https://www.cawater-info.net/bk/water_law/pdf/afghanistan_ussr_1946_en.pdf ; Russian text https://www.cawater-info.net/afghanistan/pdf/afghanistan_ussr_1946_ru.pdf
* World Bank. (2026). *World Development Indicators* (ER.H2O.INTR.K3, ER.H2O.INTR.PC, ER.H2O.FWTL.K3, ER.H2O.FWST.ZS, SN.ITK.DEFC.ZS, SP.POP.TOTL; last updated 2026-11-11). https://api.worldbank.org/v2/
* Yue, S., & Wang, C. (2004). The Mann-Kendall test modified by effective sample size to detect trend in serially correlated hydrological series. *Water Resources Management, 18*(3), 201–218. https://doi.org/10.1023/B:WARM.0000043140.61082.60
* Zanaga, D., et al. (2022). *ESA WorldCover 10 m 2021 v200* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.7254221 ; v100 (2020): https://doi.org/10.5281/zenodo.5571936
* Zonn, I. S., Zhiltsov, S. S., Semenov, A. V., & Kostianoy, A. G. (2018). Vodnaya politika Afganistana v Tsentral'noi Azii [Water policy of Afghanistan in Central Asia]. *Vestnik Moskovskogo universiteta imeni S. Yu. Vitte*, 3(26), 54–66. https://vestnik-muiv.ru/upload/iblock/496/496b06294b77a827197b5dd5309af951.pdf
* Gauge data: Marti, B. et al. CA-discharge v1.0, Zenodo, https://doi.org/10.5281/zenodo.8147591 (CC-BY-4.0); Bodo, B. A. (2000), *Monthly discharges for rivers and streams of the former Soviet Union*, NCAR, https://doi.org/10.5065/1SJK-Y197, accessed through UNH/NEESPI station pages.
* Not opened: Votrin, V. (2003), thesis cited by Favre & Kamal (2004); 25 June 1958 protocol.
