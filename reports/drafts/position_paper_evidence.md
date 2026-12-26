# Position paper: evidence trail and reference notes (DRAFT v2, 7 December 2026)

Status codes: **[R]** source read; **[E]** excerpt or search extract only; **[S]** secondary report, original not opened; **[OA]** project analysis. "Re-checked today" means fetched again on 7 December 2026.

## A. The minister's statement: exact wording by source (re-fetched 7 December 2026)
| Source | What it says | Direct quote? |
|---|---|---|
| Kun.uz, 20 Nov 2026 | Water Resources Minister Shavkat Khamraev (Kun.uz: "Hamrayev") at a press conference on 19 Nov 2026: "Afghanistan also has the right to use water from the Amu Darya." Also "The Qosh Tepa Canal is still under construction", "will not take water before 2030", and arrangements will be formalised once construction ends | **Yes**, as an English rendering by the outlet. No transcript or official text seen |
| UzDaily, 26 Nov 2026 | Paraphrases the right. Reports Afghan preliminary figures of 6–10 km³. "Khamraev said these volumes were possible, but stressed that they would need to be agreed based on the river's actual flow" | Paraphrase and reported speech. **Only source of "possible"** |
| Jalolova, Times of Central Asia, 2026 | Reports the right in her own words; says the volumes "could be reasonable" | Journalist's paraphrase; "could be reasonable" is TCA's wording and is not attributed to the minister |
The paper uses "reportedly" or names the outlet wherever the source is a press account.

## B. New or changed claims in v2
| Claim (v2 section) | Source | Status |
|---|---|---|
| Afghanistan not listed as party to UNWC or UNECE Water Convention; Uzbekistan acceded to UNWC 4 Sep 2007 (§1) | UN Treaty Collection, ch. XXVII-12 and XXVII-5, fetched today | [R] |
| GEF project 10714 concept approved 11 Dec 2020, cancelled 14 Jun 2023; no reason stated (§1) | Global Environment Facility project page | [R] |
| ICWC subsumed into the Aral Sea Fund structure by 1997 (§1) | Horsman (2008), via participation report | [R] |
| 7.5–18.8 times; 6.1–7.0 times; 1.8–2.2 times (Exec, §2, §5) | `src/bundle_arithmetic_checks.py` (checks G1–G3); 39.5/5.3 and 39.5/2.1; equal-weight shares 16.26–18.61 over Protocol 566 3.30; 26.77–32.34 over FAO 14.91 | [OA] |
| Per-person 1,082 vs 1,814–2,062 m³; 194 and 487 m³; limits 1,824/1,390/3,841 (§3) | 1,082 = 11.7 km³ / 10,817,311 (FAO, 2012); corrected range same denominator; `data/processed/addon/fairshare_inputs.csv` | [OA] |
| 0.09–0.55 km³/yr = 0.17–1.03% of 53.4 km³ (1936–1985 Kerki mean; research paper Table 10, confirmed with GRDC daily data, Table A5) (§6) | `reports/qosh_tepa_satellite_watch.md`; `data/processed/addon/gauge_trends.csv`; `data/derived/grdc_kerki_check.csv`; arithmetic | [OA]. The report's "0.2–1.9%" mixes ranges; see compliance file |
| Canal losses 4.7 km³ (Karakum 3.47, Karshi 0.78, Amu-Bukhara 0.46), saving 2.6–4.7, lining 1.56–3.19 (§4, §10) | `reports/efficiency_downstream_review.md`; Nezami (2026b) | [OA]. Recoverable fraction ⅓–½ is the project's assumption |
| Electricity ~80% imported; Uzbek exports "after domestic demand is fully satisfied" (energy minister, after the 13 Aug 2026 presentation); Tajik 702 million kWh (§9) | Daryo (2026b); Afghanistan International (2026a) | [R] |
| CASA-1000: 1,300 MW; work resumed Dec 2024; due end-2027; idle until Afghan section is done (§9) | World Bank (2026a), re-fetched today | [R] |
| TAPI ~1,800 km, 33 bcm/yr (§9) | İLKHA (2026) | [R] |
| Trans-Afghan railway ~760 km, Termez–Mazar–Torkham–Karachi, "35 days to 3–5 days" (§9) | Daryo (2026a) | [R] |
| Indus Basin fund almost US$900 million (§10) | `reports/precedents_transboundary_review.md` [IWT]; World Bank | [R] |
| Columbia River Treaty: Canadian Entitlement, half of downstream power benefits, delivered as energy and capacity (§10) | BC Government Columbia River Treaty FAQ via precedents review | [R] |
| Lesotho Highlands: Art. 12 royalties on net benefit, 56/44; expert hydrologist "final and binding" on inflow data (§10) | Treaty text (South Africa & Lesotho, 1986) read from the box copy | [R] |
| Mekong: China a dialogue partner, not a party (§10) | Mekong River Commission (2020) | [E] search extract; softened to "dialogue partner" |
| GCF US$17.2 million UNDP rural-energy project approved 2020; OFAC GL 20 human-needs activity (§10) | Green Climate Fund (2020); U.S. Treasury (2022) | [R] |
| Helmand 1973 "normal water year" precedent, Syr Darya 1998 agreement (§10) | Precedents review | [R]/[S] as marked there |

## C. Citation sweep (instruction t88u), 7 December 2026
Method: every sentence in the boxes and §§1–12 containing a figure, date or quotation was listed by script and checked for an in-text citation that resolves to the reference list. Own results cite Nezami (2026) or Nezami (2026b). Legal articles cite the treaty. Advice (what Afghanistan should do) is not a claim and carries no citation. About 30 sentences lacked a citation of their own and were fixed.
Unsourced, removed or softened:
- Ariana News Helmand 417 million m³: text not confirmed, **removed**.
- "Afghanistan, then in civil war": **removed**; Horsman's reasons quoted instead.
- "Only Russia formally recognises the Taliban": replaced by the cited fact that Russia was first to recognise, July 2025.
- "The most direct signal yet": **removed**.
- "No other river is within reach for Qosh Tepa": now tied to Kun.uz's statement that the canal draws from the Amu.
- Vinokurov et al. (2023) "~30%": not opened; the paper cites Faizee et al. (2026) and says so.
- Myanmar in the Mekong sentence: **removed**.
- "Canal losses exceed all Afghan use": **corrected** (about twice 2.1–2.5).
- Kazakhstan or other third-party comment on the canal: none used.
- Observer category at ICWC/IFAS: not verified; the paper says it is not.
- Derouin 2025: not verifiable in Scite, **dropped**.
- Glacier figures: left out (standard C4).
Extract-level sources (flagged): UNECE 2014 and CREWS; Mekong; Afghanistan International via search; Reuters, Diplomat, TCA (Pannier), PreventionWeb, IPC and UNECE pages returned HTTP 403 on re-fetch today and were read in earlier runs.


## E. British English sweep (standard C14, 7 December 2026)
A regex sweep was run for common US forms (-ize/-yze, -or for -our, center, program as a non-computer word, defense, license as a noun, modeling, labeled, month-first dates). Running text in this file and in the paper was already in British English (analyse/organise/recognise, programme, centre, favour, modelling, cancelled, standardised, utilisation, emphasised, modernising, neighbouring, metres). No running-text spelling had to be changed.
Eighteen reference-list dates in the paper were converted from month–day order (APA US, e.g. 20 November written as November 20) to day–month order (e.g. 20 November). Quotations, proper names and official titles were left unchanged, including: Kun.uz "formalized"; Food and Agriculture Organization of the United Nations; Center for the National Interest; Scientific Information Center of the Interstate Commission for Water Coordination; the US Treasury's General License 20 and the title of its 2022 press release; the Daryo headline "prioritize"; and the Gari et al. (2023) article title "utilization". Measuring devices remain "meter" (the SI unit is written "metre"). "Practice" is used only as a noun.

## D. v1 evidence table (retained; section numbers in this table are v1's)

Status codes:
- **[R]** source read (full or relevant part);
- **[E]** excerpt or search extract only;
- **[S]** secondary report, original not opened;
- **[OA]** project analysis (see `reports/drafts/research_paper_draft.md` and the files named).

"Re-checked today" means the page was fetched again on 7 December 2026.

| # | Claim (section) | Source | Status |
|---|---|---|---|
| 1 | Contribution 26.77–32.34%; 19.62–22.31 of 68.98–78.73 km³/yr; components (Findings, Exec, §2) | `data/processed/crosscheck/reconciliation_screening.csv`; research draft §4.2 | [OA] |
| 2 | Status quo 3.30% = 2.1 / 63.6 km³ of Protocol 566 limits (Findings, §4) | `data/processed/addon/fairshare_t33_scenarios.csv`; Kuchins et al. (2024), Table 3 | [OA] from [R] |
| 3 | Protocol 566: 61.5 km³ to four republics; Afghan 2.1 km³ assumed; "does not appear that Kabul … was consulted" (Exec, §1) | Horsman (2008), quote re-checked in the PDF today | [R] |
| 4 | Afghanistan never a member of ICWC or IFAS; ICWC founded 1992 by five states (Exec, §1) | `reports/precedents_afghanistan_institutional_participation.md` rows 1–2 | [R] |
| 5 | ASBP-3 "priorities of the IFAS member states" (§1) | IFAS (2012) ASBP-3 via participation report [K6] | [R] |
| 6 | EU 2023 footnote ("political specifics") (§1) | European Commission (2023) via participation report [E3] | [R] |
| 7 | Afghan delegation in a multilateral water dialogue "for the first time", Tashkent, April 2025 (§1) | UzA (2025) | [R] |
| 8 | Deputy-minister visits, November 2026; "right to use water"; "not a single bucket"; "not before 2030"; Afghan preliminary 10/6 km³; 285 km; 550,000 ha (§1, §5, §7) | Kun.uz (2026), re-checked today | [R] |
| 9 | "said these volumes were possible, but stressed … actual flow"; 2 vs 4 km³ (March 2026); 200,000–250,000 of 500,000–600,000 ha by gravity; NDC "99%"; first 108 km Oct 2023 (§5–§7) | UzDaily (2026), re-checked today. Press account of a press conference, not a government text | [R] |
| 10 | "could be reasonable" (§7) | Jalolova (2026), Times of Central Asia, re-checked today. Journalist's paraphrase | [R] |
| 11 | Kun.uz does **not** carry the "possible" wording. It reports the volumes as preliminary Afghan estimates, not formalised | Kun.uz (2026) | [R]. Noted so that the paper does not over-attribute the wording |
| 12 | Mirziyoyev 8 Oct 2026 quotes; Uzbek IFAS chair "next year" (§7) | Gazeta.uz (2026), re-checked today; Afghanistan International (9 Oct 2026) concurs | [R] |
| 13 | 9 km³: no quantity in the 1946 agreement, 18 Jan 1958 treaty, or 25 Jun 1958 protocol (Art. 3 defers volumes); untraceable (§1) | research draft §4.11; Protocol (1958) FAOLEX LEX-FAOC054537 | [R]/[OA] |
| 14 | Published range 13–38%; FAO 11.7 of 78.46 km³; Sokolov (2000) SIC ICWC table 11.593/79.280 (14.5% printed; 3.2 km³ Afghan Panj → 28.3–37.1% re-split); Nathan/Berger 25–30%; Klemm & Shobair 27.5%; Karim 37.5% (§2) | research draft §4.3 and its evidence register | as in that register (SIC ICWC [S]; Nathan/Berger [E]) |
| 15 | 40–60% datasets fail at Tajik gauges (§2) | research draft §4.1 | [OA] |
| 16 | Panj-bank bookkeeping, presented as a hypothesis (§2) | research draft §4.2–4.3 | [OA], HYPOTHESIS |
| 17 | Use 2.1–5.3 km³; 9.4–26.8%; 405,000 ha; Kuchins 2.5; Ahmad & Wasiq 2.5/5.0 and 385,000 ha (§3) | research draft §4.4 | [OA]/[R] |
| 18 | Per-person generation 1,814–2,062 m³ = 19.62–22.31 km³ ÷ 10,817,311 (§3) | `data/processed/addon/need_vulnerability.csv` (population) | [OA] (arithmetic) |
| 19 | Allotment per basin resident: AFG 194, UZB 1,824, TJK 1,390, TKM 3,841 m³ (§3) | `need_vulnerability.csv` | [OA] |
| 20 | Upper use per person 487 m³ = 5.265 km³ ÷ 10,817,311 (490 using rounded 5.3) (§3) | arithmetic | [OA] |
| 21 | Population 4.61 → 8.72 M (§3) | `population_basin.csv` (GHSL) | [OA] |
| 22 | IPC 5.22 M (37.3%), 6.38 M (45.6%); 28%/36% nationally (§3) | IPC (2025); `ipc_north_afghanistan.csv` | [R] (curl 403 today; read earlier) |
| 23 | Undernourishment 27.8% vs 2.5–8.0% (Findings, §3) | WDI SN.ITK.DEFC.ZS; `need_vulnerability.csv` | [R] |
| 24 | SPI-12 26.3% vs 4.6%; others 25.7–32.0% (§3) | `spi_drought_frequency.csv` | [OA] |
| 25 | UNWC Arts 6, 6(3), 7, 10 wording (§4, §6) | United Nations (1997), re-checked today | [R] |
| 26 | Helsinki Art. V(2)(b) "contribution of water by each basin State" (§4) | ILA (1966), re-checked today | [R] |
| 27 | Uzbekistan is a party to the UNWC; Afghanistan is not (§4) | `reports/precedents_transboundary_review.md` §1 [L2] | [R] (REM-5) |
| 28 | Table 1 values; Monte Carlo 16.54% (11.20–22.72) (§4) | `fairshare_t33_scenarios.csv`, `fairshare_t33_montecarlo_summary.csv` | [OA] |
| 29 | Existing-use-only weighting gives 3.30% (§4) | `fairshare_t33_oat_sensitivity.csv` | [OA] |
| 30 | 8.1–15.3 km³ = 2.1+6 to 5.3+10; 36–78% of generation (Exec, §4) | arithmetic on rows 8, 17 and 1 | [OA] |
| 31 | Qosh Tepa signatures 18.5 → 190.5 km; water only km 0–70; 68 km max (2024Q1); 14 km (2026Q3) (§5) | `reports/qosh_tepa_satellite_watch.md` §1 | [OA] |
| 32 | No delivery to command area by Feb 2026 (§5) | Faizee et al. (2026) | [R] |
| 33 | Nov 2023 breach about 30 m; Afghan "controlled event … groundwater"; Uzbekkosmos signs of excavation; Rivers Without Boundaries: structural failure (§5) | Eurasianet (2024), re-checked today | [R] |
| 34 | Open water 3.01 km² on 10 Nov 2023; persistent pond (§5) | `qosh_tepa_satellite_watch.md` §1.4 | [OA] |
| 35 | New green 162 km² (2025), 191 km² (2026); implies 0.09–0.55 km³/yr if all irrigated; not attributed to canal (§5) | `qosh_tepa_satellite_watch.md` §1.5–1.6 | [OA] |
| 36 | Design range 6.37–13.02 km³ (§5) | Kuchins et al. (2024); Faizee et al. (2026) | [R]; 13.02 traces to AACS 2019 [S] |
| 37 | Unlined loss 22% (first 40 km), 8% beyond (§6) | Kuchins et al. (2024) citing the 2019 feasibility study | [R]/[S] |
| 38 | Karakum conveyance loss 3.47 km³/yr, 2010–15 (§6) | `reports/efficiency_downstream_review.md`, derived from Sorokin (2016) | [R]/derived |
| 39 | Other Afghan rivers flow to Iran and Pakistan and are contested (§6) | Ariana News (2026) (Helmand) [E]; benefit-options report Q22/Q37 (Kunar) [E] | [E] |
| 40 | Lining saves 1.56–3.19 km³/yr; offset 12.9–23.0 points (6.37 case), 14.9–27.5 (7.1 case) (Exec, §7) | `qosh_offset_required_gain.csv`; research draft Table 8; central assumptions only (e0 = 0.40, lined loss 0.05, no return flow, sequential unlined loss, f = ⅓ / 0.4 / ½); `src/bundle_arithmetic_checks.py` F1–F2 | [OA] |
| 41 | Only Russia formally recognises the Kabul authorities (§7) | Reuters (2025); benefit-options §0.5 (status to 6 Dec 2026) | [E] |
| 42 | Mekong: China data since 2002; year-round agreement 22 Oct 2020 (§7) | MRC via PreventionWeb (read in REM-10; curl 403 today) | [R] |
| 43 | Afghan–Tajik data MoU from 2015 (§7) | UNECE (2014) | [E] |
| 44 | Station rehabilitation stalled (§7) | CREWS Initiative (2026) | [E] |
| 45 | Indus fund almost US$900 million (§7) | World Bank (1960) | [R] |
| 46 | CASA-1000 ring-fence quote; "cannot operate unless…" (§7) | World Bank (2026a), re-checked today | [R] |
| 47 | Uzbek lining offer (§7) | Rivers.Help (2026); Times of Central Asia, 5 Jun 2026 | [E]. **No primary government statement or budget found** |
| 48 | Helmand 1973 "normal water year" at a named gauge (§7) | Afghanistan & Iran (1973), OCR text | [R] |
| 49 | Lesotho JPTC; expert for hydrological data disputes (§7) | South Africa & Lesotho (1986), Arts 9 and 12 | [R] |
| 50 | Afghanistan imports most of its electricity (§7) | DABS planning figures via benefit-options [Q27] (6.75 of 8.01 TWh, 2025 plan) | [E] |
| 51 | TAPI and Trans-Afghan railway cross Afghanistan (§7) | benefit-options §4 [Q23][Q25] | [E] |
| 52 | Syr Darya 1998 water-for-energy; mixed compliance (§7) | Bernauer & Siegfried (2008) | Scite-verified; content not read; agreement text [E] |
| 53 | NEPA: excluded from COP30 (§7) | NEPA (2025) | [E] |
| 54 | GCF FP129 US$17.2 million via UNDP, 2020 (§7) | Green Climate Fund (2020) | [R] |
| 55 | OFAC GL20 basic human needs (§7) | U.S. Treasury (2022) | [R] |
| 56 | Amu-Zang primary canal efficiency 0.65–0.70 → 0.90 (design) (§7) | `efficiency_downstream_review.md` F43–F45 (WB PAD, government note) | [R] |
| 57 | MRC dialogue partners China and Myanmar (§7) | precedents review [M2] | [S]. Check the MRC page before publication |
| 58 | IFAS/ICWC observer category | not verified; stated as such in §7 | — |

## Reference verification (position paper)
- **Scite `verify_papers` (verified, no retractions):**
  - Sadoff & Grey (2002)
  - Kamil (2021), not cited in final text
  - Wegerich (2008), not cited
  - Gari et al. (2023)
  - Karim et al. (2024)
  - Ahmad & Wasiq (2004)
  - Bernauer & Siegfried (2008)
  - Nathan Associates & Louis Berger (1992), which now has the correct title and DOI
- Carried over from the research-paper checks: FAO (2012), Horsman (2008), Faizee et al. (2026), Kuchins et al. (2024), Klemm & Shobair (2010), Sorokin (2016), Schiavina et al. (2023), United Nations (1997), IPC (2025).
- **Web sources re-fetched today (live):** Kun.uz, UzDaily, Times of Central Asia, Gazeta.uz, Eurasianet, World Bank CASA-1000 Q&A, Helsinki Rules PDF, UNWC PDF, GCF FP129, US Treasury, Lesotho treaty, Indus press release, Helmand treaty, UzA, CREWS.
- **Bot-blocked today (HTTP 403), read in earlier runs:** PreventionWeb (MRC), IPC on fscluster, UNECE.
- **Not re-checked this run:**
  - Ariana News
  - Rivers.Help
  - NEPA
  - Reuters
  - the European Commission action document
  - ASBP-3 PDF
  - Nezami (2026), which is the author's own manuscript in preparation; its citation format depends on the preprint DOI
- **Dropped:** Derouin (2025), whose leak-area study Scite could not match to a record, and the Uzbekcosmos gov.uz release, which was only seen via search text (replaced by Eurasianet's account).
- **APA notes:**
  - Group-author abbreviations (FAO, IPC, IFAS, NEPA) should be introduced at first citation in the copy-edit.
  - "World Bank, 2026a/b" are lettered by title.
