# REM-11: Quality benchmark and novelty review
Date: 2026-12-06 (Europe/London). Status: **internal working document**. Everything here is based on a literature and policy search run on this date. Nothing is submitted anywhere.

Evidence tags used below: **[V]** DOI/record confirmed (Scite `verify_papers`, Crossref or OpenAlex); **[A]** abstract read; **[X]** passages/excerpts read (Scite full-text excerpts or fetched page); **[F]** full text (or the relevant part of it) read; **[S]** secondary or search-engine summary only, not opened; **[U]** unverified. No reference below is cited from memory without a [V] tag.

---
## 0. Bottom line

1. **"Nothing like this has been published" cannot be claimed.** Several published or grey sources already estimate Afghanistan's share of Amu Darya flow generation, and they span about **13% to about 38%** depending on definition and domain (table 2.1). A share of about 30% is the *Afghan government's* own figure and appears in a 1992 donor-commissioned report (Nathan Associates / Louis Berger), a 2010 FAO/UNECE-SPECA paper and a 2023 consultancy note. The "~15%" figure is one end of a range, not "the" published number.
2. **What is genuinely new, to the extent my search could show**, is narrower but real: (a) an open, reproducible, area-based attribution of modelled runoff **generation** to **six countries for the whole catchment above Kerki**, using two independent products and tracing gauge-bias diagnostics; (b) an explicit, quantified demonstration that the Afghan share depends on the product (33% vs 52%), which most prior work hides; (c) a multi-year, quantitative **satellite timeline of the Qosh Tepa canal with an implied-withdrawal estimate** (prior satellite work is descriptive); (d) applying a **Gari-style UN Watercourses Convention factor-quantification, including a contribution-only scenario, to the Amu Darya with Afghanistan as a full riparian**, which I did not find anywhere (REM-9 output pending); (e) integration of these into one open package.
3. **Closest prior work** (details in section 2): Klemm & Shobair (2010) for the Afghan share and use table; Karim et al. (2024) for a calibrated Afghan/Tajik water-yield split in the Panj-Amu basin; Ahmad & Wasiq (2004) for Afghan tributary flows and use; Faizee et al. (2026) and Overland et al. (2025) for Qosh Tepa hydrology and politics; Crosslin (2025) and Deroin (2025) for satellite views of Qosh Tepa; Gari et al. (2020, 2023) for the fair-share method; Wegerich (2007, 2008) and Kamil (2021) for equity and legal exclusion of Afghanistan.
4. **Biggest credibility risks today** (section 4): uncalibrated screening numbers; ERA5-Land and TerraClimate disagree by ~18 percentage points on the Afghan share (33.4% vs 51.7%); no post-1992 main-stem validation; no formal uncertainty quantification; no independent human reproduction; heavy AI involvement that must be disclosed (and that **HESS's policy would not allow for text and interpretation**).
5. **Scite tools worked** (search with citation tallies, verify_papers, bibliography, read_fulltext). OpenAlex hit its shared free daily budget (HTTP 429) part-way; Crossref was rate limited; MDPI pages return 403 to scripted fetches.

---
## 1. Method and tool status
* Scite (`search_literature` with Boolean full-text queries, `verify_papers`, `bibliography`, `read_fulltext`): worked. Full text only for open-licensed papers; paywalled papers (e.g. Hou et al. 2023, Hagg et al. 2013, Wegerich 2008) return tallies but no text.
* OpenAlex API (no key): ~20 queries, then HTTP 429 (shared free budget). Crossref: partly rate limited (HTTP 429), so Scite `verify_papers` was used for DOI confirmation.
* Web search/fetch for journal policies. MDPI instruction/APC pages: 403 to WebFetch and curl; MDPI facts below come from search-result excerpts of mdpi.com pages and are tagged [S].
* Queries run are listed in `logs/rem11_search_log.md`. Scite tallies are "supporting/contrasting/mentioning" as classified by Scite and are only indicative.
* **Not found / not done:** SANIIRI or other Soviet flow-formation tables as primary documents (only secondary mentions through AQUASTAT/Ahmad & Wasiq); Thomas/Varis as a distinct Amu Darya country-share study (nothing located; Jalilov, Varis & Keskinen 2015 is the Varis-group item found); an ICG report on Qosh Tepa (none found; ICG's relevant report is the 2014 "Water Pressures in Central Asia", [S]); the UNECE/FAO PDF is behind a Cloudflare check on the box, but the same paper was read at cawater-info.net.

---
## 2. Novelty review

### 2.1 Published estimates of Afghanistan's share of Amu Darya flow generation
| Source | Afghan figure | Total / Tajik figure | What it is | Tag |
|---|---|---|---|---|
| Nathan Associates & Louis Berger Intl (1992), Afghanistan water constraints overview | "approximately 25 to 30 percent" of total runoff | n/a | Donor report (DOI 10.2458/azu_acku_pamphlet_hd1698_a3_a34_1992) | [X] |
| Ahmad & Wasiq (2004), World Bank WP 36 | ~12 bcm (rivers that reach the Amu) to ~17 bcm (all northern rivers) | basin mean ~75 bcm, so ~16% to ~23% (my arithmetic) | Compilation of ICWC and other flow tables; notes estimates vary with which rivers count | [F] |
| Klemm & Shobair (2010), FAO/UNECE-SPECA | **22 bcm = 27.5%** generated; ~5 bcm (7% of basin use) used in Afghanistan | Tajikistan 50 bcm = 62.5%; total 80 bcm | "Author's estimates adopted from various sources incl. MEW of Afghanistan" | [X], read at cawater-info |
| FAO AQUASTAT (2012) | 11.7 bcm (+1.9 northern blind rivers) of 78.46 = ~15% | Tajikistan 59.45 | Country internal renewable flow | [F] (per `validation_screening.md`) |
| SIC ICWC via Faizee et al. (2026) | **13-15%** | Tajikistan ~74% | Regional institution's split | [F] (quoted in Faizee) |
| Afghan government via Vinokurov et al. (2023), quoted in Faizee et al. (2026) | **~24 bcm = ~30%** | n/a | Government estimate | [S] (Vinokurov not opened) |
| Zhupankhan et al. (2017) | 22 bcm = 27.5% | n/a | Repeats Klemm & Shobair | [X] |
| hydrosolutions (2023), web note | 14.9 bcm; "~30%" of 50.7 bcm mean supply | n/a | Consultancy, not peer reviewed | [X] |
| Karim et al. (2024), PLOS Water | Panj-Amu basin: **16.0 of 42.7 bcm = 37.5%** from Afghan territory | 26.7 bcm (62.5%) from Tajik part | GR4J/GR4JSG, calibrated 2008-15, validated 2016-20, NSE 0.4-0.6, bias <10%; **domain is the Afghan Panj-Amu basin incl. its Tajik headwaters, not the whole Kerki catchment** (excludes Vakhsh etc.) | [F] |
| Salehie et al. (2022), Water | none | n/a | GRACE storage assessment, no country split of flow | [X] |
| **This project (screening)** | ERA5-Land **33.4%**; TerraClimate **51.7%** of Kerki generation, 1991-2020 | Tajikistan 58.0% / 41.6% | Uncalibrated grid-based generation | project files |

Reading: published numbers cluster in two groups, ~13-16% (flow-based or river-subset definitions; ICWC, AQUASTAT, Ahmad & Wasiq low case) and ~23-30% (generation-based; Klemm & Shobair, Afghan government, 1992 report, hydrosolutions), with Karim et al. at 37.5% for a smaller domain. **Our ERA5-Land 33% is within the span of published generation-based figures and close to the upper end; it is not an outlier or a discovery of a "hidden third".** The honest, strong framing is: *"the literature already disagrees by a factor of two to three because of definitional choices (generation vs flow after use; which Afghan rivers count; how the Panj border river is split). We make that choice explicit and test it with open data."* That is a clearer contribution than "the published figure is 15%". The TerraClimate 52% needs a stated reason (our gauge checks show Kunduz overestimated 2.5-3.7x) or it will be read as cherry-picking in either direction.

### 2.2 Closest prior work by theme
| Theme | Closest items (all [V]) | What they already do | Gap left for us |
|---|---|---|---|
| Afghan share / country generation | Klemm & Shobair 2010; Ahmad & Wasiq 2004; Karim et al. 2024 | Expert tables; compiled flows; calibrated model of Panj-Amu | No open reproducible whole-Kerki country attribution with two products, border-river rule and uncertainty |
| Afghan water use | Klemm & Shobair 2010 (~5 bcm, 1980 basis, 250,000 ha irrigated now); Ahmad & Wasiq 2004 (~5 bcm historic); Conrad et al. 2016 and Ragettli et al. 2018 (irrigated-area mapping, Aral Sea Basin / Central Asia, remote sensing) | Use estimated from irrigated area x duty | Our imagery-based, dated, per-tributary use estimate is an update, not a first |
| Qosh Tepa hydrology/impact | Faizee et al. 2026 (7.1 bcm net demand, 550,000 ha); Overland et al. 2025 (policy review); Bamgboye et al. 2026 (lower Amu scenarios, equity vs hydro-hegemony allocation of losses); Bamgboye et al. 2026 EGU abstract (Kashkadarya); Gafurov et al. 2023 and Busch et al. 2023 (via Faizee, [S]: 5% to 25% reduction scenarios; 2-3 bcm early diversion) | Demand scenarios, downstream socio-economic impact | None of these uses a dated satellite record to constrain current withdrawal |
| Qosh Tepa remote sensing | Crosslin 2025 (honors thesis, GEE Sentinel-2/HLS, canal ~206 km Dec 2024, ~230 km Mar 2025, breach lake >10 km long [F]); Deroin 2025 (review; Sentinel-2 panels of canal and leakage [A,X]); hydrosolutions 2023 (Sentinel-2 intake image); Jalali et al. 2026 (Landsat/Sentinel-2 + DBN for the **Helmand**, a method analogue [A]) | Visual construction/leakage timelines | Quantified route, water length, pond area, greening and implied water use with open code |
| Equity / allocation, Amu | Wegerich 2007 (critical review of equity concept); Wegerich 2008 (hydro-hegemony); Ziganshina 2022 (allocation formula, % of flow); Kamil 2021 (legal exclusion of Afghanistan); Hamdard & Gohari 2026 (EGU abstract, historical asymmetry [A]); Jalilov et al. 2015 (benefit sharing) | Qualitative/legal/benefit-sharing | No quantitative multi-factor allocation with Afghanistan |
| Quantified fair share (method) | Gari et al. 2020 (75 indicators, 215 experts) and 2023 (weighting ensembles x six sharing methods; Nile apportionment ranges, e.g. Ethiopia 32-38%) | Exactly the structure REM-9 is replicating | Not applied to Amu; ours is the transfer, not the invention |
| Basin hydrology and climate | Hou et al. 2023 (VIC-glacier, 1953-2019, streamflow composition at Kerki, by tributary not by country); Hagg et al. 2013; Salehie et al. 2022/2024; Shokory et al. 2023 (review of Afghan water resources) | Composition, trends, projections | Country attribution of runoff not provided |
| Country-resolved transboundary frameworks (other basins) | Degefu et al. 2018 (country-basin mesh, monthly scarcity); Munia et al. 2020; Smolenaars et al. 2022 (Indus) | Country/sub-basin accounting, upstream use vs downstream availability | Method precedent that country-level accounting is publishable |

Scite tallies (indicative): Wegerich 2008 mentioning 51, cited by 91; Zhupankhan 2017 mentioning 38, cited by 40; Jalilov 2015 mentioning 44, cited by 60; Kamil 2021 cited by 15; Overland 2025 cited by 2; Karim 2024 cited by 6 (new). Scite `verify_papers` flagged contrasting-evidence notes only for Degefu et al. (2018) (a later paper uses a different water-use definition) and Hagg et al. (2013) (later work finds smaller flow reductions); neither is a core prior for the Afghan-share claim. No paper in the set has a retraction/editorial notice or predatory-journal flag.

### 2.3 What is new, what is not, and how to word it
| Claim | Status | Safe wording |
|---|---|---|
| Afghanistan contributes a large share of Amu flow | **Not new.** 25-30% in 1992; 27.5% in 2010; ~30% Afghan government | "Estimates of Afghanistan's share range from about 13% to about 30% (Table X); we show which definition and data produce which value." |
| Afghanistan has been excluded from basin institutions | **Not new** (Kamil 2021; Ziganshina 2022; Wegerich 2007/2008; Klemm & Shobair 2010 "no formal allocation to Afghanistan") | Cite and build on. |
| Afghan use is small relative to contribution | **Partly known** (Klemm & Shobair: 7% of use vs 27.5% of generation; Ahmad & Wasiq) | "Updated, imagery-based estimate of Afghan withdrawals" (REM-9). |
| Open reproducible country attribution of generation above Kerki (6 countries, two products, border-river rule) | **New in this form, as far as searched** | "To our knowledge, the first open, code-published country-level attribution of modelled runoff generation for the whole catchment above Kerki." Say "to our knowledge, in the sources searched (Scite, OpenAlex, web), December 2026". |
| Share depends on product (33% vs 52%) and on diagnosable gauge bias | **New and valuable if kept honest** | Report as structural uncertainty. Do not publish a single number until calibrated. |
| Quantified Qosh Tepa satellite timeline with implied withdrawal | **New in quantification;** descriptive timelines exist (Crosslin 2025, Deroin 2025, hydrosolutions 2023) | "Quantitative, open, reproducible extension of earlier descriptive satellite monitoring." |
| Contribution-anchored UNWC fair-share ranges for Amu | **Not found elsewhere** (pending REM-9) | Frame as a transfer of the Gari et al. approach with a contribution-only scenario shown beside multi-factor scenarios. |
| "Will shock everyone" / "one of the best" | **Not supportable as a claim.** | Let reviewers decide; avoid superlatives in text. |

Wording rule: do not use "first", "never before", "unprecedented" unless a reviewer-proof search is attached; use "to our knowledge" plus the search date.

### 2.4 Discrepancies to reconcile before anything is published (found while benchmarking)
1. **Canal length timeline.** Our report: ~135 km (2024), ~190 km (2025) imagery-detected; Crosslin: ~206 km (Dec 2024), ~230 km (Mar 2025) of excavation. Likely a definition difference (excavated trench vs canal-like signature in 10 m imagery). State the definition and show both.
2. **Breach/pond area.** Our report: 3 km² (10 Nov 2023) growing to ~8 km², pond 4-11 km² in 2026. A web-search summary of Deroin (2025) quoted 450 ha (Nov 2023) growing to ~2,400 ha (Jul 2025); **I could not find those numbers in the Deroin text I accessed, so treat as [U]**, but check by opening Deroin's Section on Qosh Tepa (Figure 6 caption describes Sentinel-2 views of leakage) and Crosslin (">10 km long lake").
3. **Afghan share baseline.** Replace "published ~15%" in all drafts and messages by the range in 2.1.
4. **Lining:** sources conflict (NDC says lining works; Faizee says unlined). Already flagged in the watch report; keep it as "not determinable".
5. Karim et al. (2024) gives an independent calibrated Afghan share (37.5% in the Panj-Amu domain). Use it as a comparator, with domain differences explained; do not claim it as support for 33% without recomputing our share in their domain.

---
## 3. Benchmark

### 3.1 Exemplar papers and what makes them strong
| # | Paper | Why it is a benchmark | Specific practices to copy | Evidence level |
|---|---|---|---|---|
| B1 | Immerzeel et al. (2020), Nature, water towers | Country/basin-resolved *importance* of upstream supply relative to downstream demand, global, data and code statements, supplementary data deposit (OpenAlex shows Zenodo record 10.5281/zenodo.3521932, not opened) | Transparent indicator construction; area-weighted indicators; validated proxy choice (e.g. showed Government Effectiveness correlates best with management capacity); source data and code statements | [X] |
| B2 | Munia et al. (2020), Earth's Future | Upstream inflow and consumption by sub-basin; **ensemble median across hydrological models x climate models**; data deposit | Ensemble (multi-GHM x multi-GCM) with the median reported, decomposing drivers; derived data on Zenodo (DOI stated in the Data Availability Statement is 10.5281/zenodo.3898395; OpenAlex lists a sibling record 3898394, check before citing) | [X] |
| B3 | Hoang et al. (2016), HESS, Mekong | 10-member ensemble; compares to earlier ensemble (Lauri et al. 2012); explicit limitation list (no RCM, forcing choice) | Honest limitations paragraph; comparison with prior study; extremes statistics | [X] |
| B4 | Gari et al. (2023), Water, Nile equity | Quantifies UNWC factors via 7 factors/25 sub-factors, **ensemble of weighting scenarios x six sharing methods -> ranges**, not a point (Ethiopia 32-38%, Sudan/S. Sudan 25-33%, Egypt 26-35%) | Range reporting; indicator database; weights from FAHP plus mechanical weights | [A,X] |
| B5 | Degefu et al. (2018), Sci. Rep., country-basin mesh | Country x basin accounting at **monthly** resolution; shows annual aggregation hides scarcity | Country-basin mesh as accounting unit; monthly view | [A,X]; Scite shows one contrasting-use note from Munia et al. (different water-use definition) |
| B6 | Wheeler et al. (2020), Nat. Commun., GERD | Policy-relevant transboundary modelling with stochastic hydrology and stress-test sequences, clear risk language | Scenario/stress-test design, explicit recommendations; clear figures of storage and deficits | [X] |
| B7 | Wang et al. (2021), HESS, Central Asia water politics | Equity metric (Gini) between water and land/people/GDP, 591 events; "all data freely available" | Simple, auditable equity indices; data availability; Central Asia coverage incl. Amu | [A,X] |
| B8 | Karim et al. (2024), PLOS Water, Afghanistan | Closest regional benchmark: 207 sub-catchments, calibration 2008-15, validation 2016-20, NSE 0.4-0.6, bias <10%, explicit statement that diversions were not modelled | Split calibration/validation; transfer of calibrated parameters; **counter-example on data policy**: Data Availability says "will be available if selected", which a reproducibility reviewer would flag | [F] |
Additional standards-setting references used for methods checks: Beck et al. (2017) multi-dataset evaluation against gauges; Muñoz-Sabater et al. (2021) ERA5-Land documentation; Knoben et al. (2019) on NSE/KGE benchmark values; Gupta et al. (2009) KGE decomposition; Clark et al. (2011) multiple working hypotheses; Hutton et al. (2016) on reproducibility. All [V]; none read in full this run.
Not opened beyond metadata/excerpts: Smolenaars et al. (2022) (Indus upstream consumption, [V]) and Lu et al. (2021) (Lancang-Mekong socio-hydrology, [X]). Not claimed as exemplars above.

Common strengths across benchmarks: (i) state the *definition* of the quantity (generation vs flow vs availability), (ii) ensembles or scenario ranges, not point values, (iii) explicit comparison to earlier estimates, (iv) a limitations section tied to specific data gaps, (v) deposited data with DOI, (vi) plain figures (maps + country bars + ranges).

### 3.2 Target journals: policies (read 2026-12-06)
| Item | J. Hydrology: Regional Studies (Elsevier) | Water (MDPI) | Water International (T&F, IWRA) | HESS (Copernicus/EGU) |
|---|---|---|---|---|
| Fit | Region-specific hydrology; scope lists "transboundary basins" and "cultural and social water allocation" | Broad, fast | Policy-relevant water management; hydropolitics and law; published Ataev & Taylor (2026) | Process-level and methods; regional OK if hydrology is the contribution |
| Peer review | Single anonymized, min. two reviewers [F] | Not read (MDPI 403) | **Double blind**, at least one anonymous referee [F] | Interactive public discussion on EGUsphere, then final revised paper [S] |
| Article type/limits | Research Paper; abstract <=225 words, 1-7 keywords, **highlights required**, graphical abstract optional [F] | Article [S] | Research article <=8,500 words incl. refs and captions, 100-word unstructured abstract, 4-8 keywords, normally <=6 display items; Technical Note <=4,000 words [F] | Research article; Technical note; Brief communication 2-4 pages; **LESSONS Report** for null/limitation findings [F] |
| Data policy | "Option C": deposit data in a repository and link at submission, or explain why not [F]; **KML/KMZ of sites required** [F]; Data in Brief/MethodsX co-submission encouraged [F] | **Data Availability Statement mandatory** [S] | Basic data sharing policy: encouraged to deposit; DAS encouraged [F] | **Data availability statement required**; deposit with DOI in FAIR repository; code deposit encouraged and "Code availability" section; data to replicate figures must be public [F] |
| AI use | Declaration required at submission in a section before references; AI cannot be an author; authors responsible for checking AI-generated references [F] | GenAI not an author; disclose substantive use (text, data, graphics, analysis) in Methods/Acknowledgments; grammar editing exempt [S] | Declaration of generative AI use required in the submission, including a "not used" statement [F] | **Generative AI "must not be used for text or interpretations"**; permitted for illustrations if tool named; assistive grammar use exempt; must certify at registration [F] |
| Authorship/CRediT | Authorship criteria (conception, drafting, approval, accountability) [F] | **CRediT terms required** in Author Contributions for multi-author papers [S] | Not read in detail | Author contribution section required; no AI as authors; honest co-author list [F] |
| Preprints | Allowed; free **SSRN** posting offered at submission [F] | Not read | Not read | Preprints on EGUsphere are part of review |
| Open access / cost (verify before use) | Gold OA. DOAJ/aggregators: **USD 2,520** (others quote 2,150-2,600) [S] | **CHF 2,600** (page excerpt; MDPI announced price changes for 1 Jul 2026, so check) [S] | Hybrid. **No APC for subscription route** [F]; OA APC listed as **USD 2,950** by a third-party aggregator, use T&F's APC finder [S] | **EUR 1,800** list (EUR 1,620 for EGU members); 50% for European economically disadvantaged; waived for Research4Life countries; brief communications EUR 900 [F] |
| Waivers | Waivers exist; **eligibility depends on the corresponding author's affiliation** [S] | Waiver policy exists (not read) | Via institutional agreements; only the corresponding author is eligible [F] | By corresponding-author affiliation [F]. Afghanistan is Research4Life Group A [S]; whether an independent researcher qualifies depends on the affiliation chosen. **Unverified for this author.** |

Judgement (mine, not verified): HESS is the most prestigious fit for the hydrology but its AI rule is the hardest constraint here; EJRH is the best scope/data-policy fit and allows AI with declaration; Water International suits the legal/political layer and the Qosh Tepa scenario, and has the lowest cost on the subscription route; MDPI Water is fastest but some reviewers and institutions are more sceptical of MDPI titles, which matters for a "credibility first" goal.

### 3.3 Reporting standards and norms to meet
* **FAIR data**: Wilkinson et al. (2016) [V]. Practical meaning here: Zenodo DOI for code and processed tables, persistent IDs for input datasets with versions and access dates, machine-readable metadata, licence file (CC BY 4.0 for data, MIT/Apache for code).
* **Data citation**: HESS cites the Force11 Joint Declaration principles (data are citable products; DOI in reference list) [F, HESS data policy page].
* **CRediT**: Brand et al. (2015) [V]; standardised as ANSI/NISO Z39.104-2022 [S]. Required by MDPI; good practice everywhere. AI tools receive no CRediT role.
* **AI-use disclosure**: COPE position "Authorship and AI tools" (AI cannot be an author, disclose how used, authors accountable) [S, search excerpt]; plus each journal's rule above.
* **Computational reproducibility**: Hutton et al. (2016) [V]: publish code, data, environment and run logs.
* **Model evaluation**: use KGE decomposition (Gupta et al., 2009) and report bias, correlation and variability separately; interpret KGE against benchmark (Knoben et al., 2019); test multiple structures (Clark et al., 2011).

---
## 4. Gap analysis (ours vs benchmarks)
| Dimension | Benchmark practice | Where AMU-2026 stands (PROJECT_STATE/UNCERTAINTY) | Gap |
|---|---|---|---|
| Quantity definition | Defined and compared to prior definitions | Generation, not discharge; stated | Add the definitional crosswalk to prior numbers (2.1) |
| Calibration/validation | Split-sample, NSE/KGE, bias reported (Karim: NSE 0.4-0.6) | Gates 7-9 groundwork only; 63 gauges, mostly pre-1992; monthly NSE < 0 at most gauges; ERA5-Land +26% (Nizhniy Pyandzh), +54% (Kulukh Tepa); TerraClimate Kunduz 2.5-3.7x | **Largest gap** |
| Structural uncertainty | Ensembles | Two products, ~18-point disagreement on Afghan share | Add a third and fourth product (REM-8), bias-corrected ensemble, reported as range |
| Parametric/boundary uncertainty | Sensitivity analysis | Register exists (22 items, UNCERTAINTY.md); no Monte Carlo/sensitivity run (Gate 10 not started) | Quantify U-01..U-22 effects |
| Independent verification | Peer co-authors, reviewers; open code | Gate 15 red-team not started; no human domain co-author | Needed |
| Data/code availability | DOI-deposited, DAS | Private GitHub; manifest exists; no Zenodo | Release package |
| Reporting | Highlights, graphical abstract, KML (EJRH) | None yet | Prepare |
| Equity analysis | Indicator ensembles, ranges | REM-9 in progress | Follow Gari et al. structure |
| Remote-sensing accuracy | Accuracy assessment against reference data | Screening; no confusion matrix; lining undeterminable at 10 m | Add reference-sample accuracy, SAR water mask |
| Authorship/AI transparency | Declared; human accountable | Largely AI-executed analysis and drafting | Disclosure and human verification |
| Positionality/competing interests | Required statements | A position paper with an advocacy aim is planned next to the research paper | Declare the author's connection and keep the two papers visibly separate |

---
## 5. Prioritised upgrade plan
Ranked by credibility impact per effort. Costs are cash costs to the author, excluding APC unless noted.

| Rank | Upgrade | Credibility impact | Effort | Cash cost | Notes |
|---|---|---|---|---|---|
| 1 | **Calibrate and validate** the runoff products against gauges, including post-2000 data (GRDC request already drafted, CAREWIB/hydromet), split-sample test, KGE decomposition; bias-correct per sub-basin | Very high | High (weeks) | Free if GRDC approves (not yet requested); possible data fees from hydromet agencies are unverified | Fixes the weakest part. Report Afghan share as a **range**, not 33%. |
| 2 | **Replace the "33% vs published 15%" narrative** with the literature range table (2.1) and a definition crosswalk; compare with Karim et al. 2024 in their domain | Very high | Low (days) | 0 | Prevents the first reviewer objection. |
| 3 | **Formal uncertainty quantification**: multi-product ensemble (REM-8), boundary variants (LSIB vs GAUL, Balkhab/Khulm), Monte Carlo on bias factors, tornado figure | High | Medium | 0 | Gate 10. |
| 4 | **Independent human co-author or external reviewer** who reruns the headline numbers (hydrologist with Central Asia experience), plus Gate 15 red-team | Very high | Medium | 0 to modest (honorarium optional) | Also satisfies accountability expectations of every AI policy. |
| 5 | **Truthful AI-use statement and human verification of every reference** and number; pick a venue compatible with it (HESS bans generative AI for text/interpretation; EJRH, Water, Water International require disclosure); add CRediT and competing-interests/positionality statements | High | Low | 0 | Non-negotiable for credibility; undisclosed AI use is the fastest way to lose it. |
| 6 | **Open reproducible package**: tagged GitHub release, Zenodo DOI, environment file, run logs, input versions and access dates, licence, EE script export; KML of stations for EJRH | High | Low-Medium | 0 | FAIR; B1/B2 practice. Repository is currently private. |
| 7 | **Preprint** (EarthArXiv, or free SSRN if targeting EJRH) with the honest scoping above, to timestamp the work and attract informal review | Medium-High | Low | 0 | Decide wording of novelty first (2.3). |
| 8 | **Harden the Qosh Tepa watch**: reconcile with Crosslin and Deroin (2.4), accuracy assessment on a labelled sample, Sentinel-1 water mask, state the lining limit | Medium-High | Medium | 0 with Sentinel/Landsat; very-high-resolution imagery may cost (not priced this run) | |
| 9 | **Fair-share scenarios in the Gari et al. style**: UNWC factor indicators, several weighting methods, several sharing rules, contribution-only scenario shown alongside; ranges | High | Medium | 0 | This is the likeliest real novelty in the paper. |
| 10 | **Figures, plain-language summary and policy brief** (map, country bars with ranges, timeline, one-page brief; consider Dari/Pashto/Russian/Uzbek translations) plus EJRH highlights and graphical abstract | Medium | Low-Medium | Translation optional (not priced) | Dissemination; keep neutral language in the research paper. |

Venue and fees (as of this review; confirm at submission): EJRH USD 2,520 (reported); Water CHF 2,600; Water International free subscription route, OA about USD 2,950 (third-party); HESS EUR 1,800 (EUR 1,620 for EGU members). Suggested sequence: preprint -> EJRH or Water International for the research paper; position paper separately (Water International viewpoint or policy outlet). Fee waivers hinge on corresponding-author affiliation and need to be checked with each journal before relying on them.

---
## 6. Caveats of this review
* Search coverage is Scite, OpenAlex (partial, rate-limited), web search and targeted fetches in one session. A stronger statement of novelty needs a documented search in Scopus/Web of Science and Russian-language sources (SIC ICWC, SANIIRI), which I could not access.
* Fee and policy numbers come from journal pages or aggregators on 2026-12-06 and change; MDPI figures are from search excerpts.
* No paper cited here was assumed from memory without a DOI/record check; items marked [S] or [U] were not opened.
* This review does not assess the position paper's advocacy content; it only supports checking factual claims it will rely on.

## References
See `BIBLIOGRAPHY.md`, section "REM-11 additions (2026-12-06)".
