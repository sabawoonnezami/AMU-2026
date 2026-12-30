# Research paper compliance table (revision 2, 7 December 2026; updated for Revision 3 on 30 December 2026)

Paper: `research_paper_draft.md` (and `.docx`). Rulebook: `docs/PROJECT_CONCLUSIONS_AND_STANDARDS.md` (commit 3e05b5d and later). Section numbers are those of the paper. "N/A" rows say why. Position-paper items (rulebook B) are not part of this paper.

## Section C: project standards

| Item | Where in the paper | What was changed in revision 2 | Why / note |
|---|---|---|---|
| C1 Afghanistan at the centre | Abstract; §1; §2.2; §4.4; §4.8; §5 (second paragraph); §7 | Added the three-part position of Afghanistan (generation share, withdrawals, institutional position) side by side, and per-resident figures | Neutral tone kept; no claim about what the share should be |
| C2 Evidence behind every claim | Whole paper; Appendix A Table A1; `evidence_register.md` | Every outside statement, figure and date now has an in-text citation that resolves to the reference list (checked programmatically). Own results are tied to Table A1 identifiers E01–E16 | Items not traced to a primary source are attributed, softened or removed (`reference_checklist.md`) |
| C3 Exact figures | §4.1; §4.2; §4.5; §4.6; §4.8 | Replaced "1–2 points" with 1.7–2.5; "25–93%" with 27–93%; "40–60%" with 40.2–59.7%; FLDAS 0.17–0.33 (was 0.17–0.39); TerraClimate on the Kunduz 2.7–4.3 (was 2.5–3.7); "roughly 16–23%" with 16.0–22.7%; Afghan part larger by 3.6–6.3 km³/yr (was 4–6); "roughly twice" avoided | Figures re-derived from the saved tables |
| C4 Proportion | §4.10; §4.6; §5 | Glacier loss stated as net mass loss, 1.6–1.8% of corrected generation (1.56–1.79%), with total melt noted as larger (4.4% of upper-basin runoff; Khanal et al., 2021). Qosh Tepa use stated as 0.17–1.03% of Kerki flow, with 1.9% only as the top of the 54-case range | Rulebook A7 now states 1.6–1.8% of corrected generation, and names the screening-runoff comparison (1.55% ERA5-Land; 2.10% TerraClimate). The figure is storage loss, so the wording was made exact |
| C5 Weaknesses fixed and reported calmly | §3.11; §6 | New corrections reported: Kunduz mouth flow versus generation; NDVI range 2,740–5,510 → 2,921–5,218 km²; per-resident 1,082 → 1,814–2,062 m³; status quo 3.30% restated as 2.1 of 63.6 km³; removed the Beck et al. (2017) claim | The Kunduz wording follows the project's earlier summary; the author should confirm it GRDC check (7 December 2026; Table A5): 26 of 52 requested series hold data; none for the Panj, Tutkaul or Tartki; Kerki record now to 1989; reported in §3.2, §4.2, §4.9 and §6. |
| C6 Two separate papers | Whole paper | Neutral voice kept; no demands; Panj-bank item stated as a hypothesis | Position paper is a separate file and was not edited |
| C7 Reproducible | Appendix A; Tables A1–A5; `evidence_register.md`; Data availability | Added the how-to-reproduce appendix, evidence trace (script → data → log → image ID → gauge check), validation table (A2), uncertainty table (A3), scene IDs (A4) | Zenodo DOI is not yet issued; the text says the repository will be archived with a DOI before publication. The glacier console output was not saved and is flagged in Appendix A |
| C8 References checked (APA 7, Scite) | References; Appendix B; `reference_checklist.md` | Added 16 references; removed Beck and Bamgboye; corrected the Faizee report entry and the 1958 treaty title; added APA abbreviations at first citation; Scite verified all new DOIs (RGI DOI corrected to 10.7265/N5-RGI-60) | Contrasting-evidence flags on Xu (2006) and Hugonnet et al. (2021) are noted; neither affects use |
| C9 Cooperation, not enmity | §5; §7 | Closing sentence offers the figures in support of cooperative discussion among all riparian states | Neutral paper, so no mutual-interest proposals (those belong to the position paper) |
| C10 Strategic and creative | N/A | | Belongs to the position paper; the neutral paper makes no strategic proposals |
| C11 Novelty stated honestly | §1 ("What is and is not new"); §7 | Lists earlier work that already published shares of 25–30%, 27.5%, 37.5%, the withdrawal estimates and the satellite timeline; the "first" claim is limited to the stated search record (Scite, OpenAlex, web; not Scopus or Web of Science) | Author may soften the final sentence (submission notes, decision 6) |
| C12 Author approval first | Header ("DRAFT for the author's review"); submission notes | Nothing submitted, posted or sent; all new wording is in the draft for the author's approval | |
| C13 Dignified, diplomatic voice | Title; all headings; §2.2; §4.1; §5; §7 | Headings refined (e.g. 4.1 "Agreement and divergence among the gridded products", 4.3 "Reconciling the published figures", 4.11 "The provenance of the '9 km³' figure", 3.11 "Limitations identified and corrections made"). Removed "fail", "collapse", "symptom", "wastes", "left out", "stands outside", "implausibly". Afghanistan's position is described as "not a member of" and "not included in". Added a closing sentence in a spirit of partnership | The paper remains neutral and exact; no demands are made |
| C14 British English | Whole paper and companion files | Swept with a regex list for US forms (-ize/-yze, center, catalog, license (verb), percent, behavior, modeling, etc.) and US dates. Dates in text and in reference entries are day–month–year (7 December 2026; "2024, 2 April"). Units are spaced | Kept unchanged: quotation "approximately 25 to 30 percent"; proper names and official titles (Scientific Information Center, Center for the National Interest, Organization); the CRediT role names "Conceptualization" and "Visualization" (official taxonomy); the APA-style bracket "Honors thesis" |

## Later decisions

| Item | Where | What changed | Why |
|---|---|---|---|
| Byline | Lines 8–11 | "Sabawoon Nezami", "Independent Researcher, United Kingdom", ORCID 0009-0001-9520-3876, corresponding email sabawoon.nezami@gmail.com (as set by the parent in the working copy). No degrees, schools or nationality | The rulebook says "email placeholder"; the author asked for the address to be shown, so no bracketed placeholder remains |
| Competing interests | End matter | "The author declares no competing interests." | |
| AI disclosure | End matter | Kept (the journal requires it). Names Grok Bot and December 2026; states that the author verified everything and is responsible | Author to confirm the wording |
| Style (human voice, no stock phrasing) | Whole paper | Rewrote the introduction and sections by hand; avoided stock phrases | The author is to rewrite key sections himself |
| "9 km³" entitlement | §4.11; abstract; §7 | Not in the 1946 or 1958 texts; treated as unverified; the origin of the figure traced through the sources; the Votrin thesis was not opened | Never used as a legal claim |
| Afghan contribution 26.77–32.34% | Abstract; §4.2; §7 | Current figure, with 19.62–22.31 km³/yr; published range 13–38% | |
| Position paper author note; Essex | N/A | | Position paper only; Essex not used in this paper |
| Evidence register and bundle | `evidence_register.md`; Appendix A | Rewritten with trace columns for every own-analysis claim (59 rows) | |
| Per-resident figures (parent steering) | §4.8; §3.11; §5; §7 | 1,082 m³ is the FAO-based figure; the corrected range is 1,814–2,062 m³; 194 m³ is Protocol 566's assumed use, never written as measured use; the other states' figures are limits | |
| Steering t88u "verify everything" | Whole paper | See the "Statements not traced to a primary source" section in `reference_checklist.md` | |

## Section A: findings the neutral paper must cover

| Item | Where | What changed | Why / note |
|---|---|---|---|
| A1 Contribution about 30% | Abstract; §4.2; §4.3 (Table 5); §7 | 26.77–32.34%; consistent with 27.5% (Klemm & Shobair, 2010) and the Afghan government figure of about 30% (via Faizee, Faqiryar, et al., 2026); products giving 40.2–59.7% are not supported by gauges and are not used; Kunduz correction described in §3.11 | The rulebook credits the 27.5% to "FAO/UNECE"; the paper cites Klemm & Shobair (2010) as read |
| A2 Panj hypothesis | Abstract; highlight 3; §3.3; §4.3; §5; §7 | 12.4–13.6% flagged as a hypothesis pending the ICWC primary tables, in bold in §4.3 | |
| A3 Exclusion | §2.2; abstract | Neutral institutional facts: not a member of ICWC or IFAS; party to neither global water convention (UN Treaty Collection lists, 7 December 2026); not included in the EU 2023 action (verbatim quotation, p. 5, note 1); GEF 10714 cancelled 14 June 2023; SPECA membership and former UNRCCA observer status also stated; closing line that these facts establish no entitlement | New section; sources re-read |
| A4 Use | §4.4; §4.7; §4.8 | Downstream intake 39.5 km³/yr (19.7 + 19.8; Sorokin, 2016); Afghan use 2.1–5.3 km³/yr; per-person generation versus assumed use and limits | |
| A5 Qosh Tepa | §4.6; Table A4; Appendix A | Timeline, water confined to km 0–70, spill record with scene IDs, lining unconfirmed and disputed, implied use 0.09–0.55 km³/yr = 0.17–1.03% of Kerki flow (1.9% only across 54 cases) | Reported views on the spill attributed to each party |
| A6 Downstream losses | §3.8; §4.7 (Table 9); §5 | Three largest canals 4.71 km³/yr (Karakum 3.47); sources disagree on Karakum efficiency; savings scenario 2.6–4.7 km³/yr at a recoverable fraction of 0.4 (⅓ and ½ as sensitivities) | Rulebook says "several km³" could be saved; the paper gives the scenario range and its assumptions |
| A7 Glaciers | §3.9; §4.10 (Table 11); §5; §6 | 1.232 km³ w.e./yr = 1.6–1.8% of corrected generation, stated as net mass loss; uncertainty ±0.057 to ±1.36 km³/yr; future runoff uncertain in both directions (Khanal et al., 2021) | Pamir-glacier limitation now quantified |
| A8 Law | §3.5; §4.5; §4.11; §5 | UNWC Art. 6 factors; scenarios include contribution only (14.91 / 26.77 / 32.34%); status quo 3.30% = 2.1 of 63.6 km³ (2.59 km³ of the 78.46 pool) | Weights are illustrative; no recommendation |
| A9 Need and trends | §3.7; §4.8; §4.9 | Population 4.61 → 8.72 M; IPC 5.22 M (37.3%) and 6.38 M (45.6%); SPI-12 26.3% vs 4.6% (ratio 5.7), the same as 1950–1970 (25.3%); Kerki −11.5% per decade 1936–85 | Nurek date now cited (Great Soviet Encyclopedia, 1979) |

## Section B and D
B (position paper) and D (post-publication steps): N/A for this file; see `position_paper_compliance.md`. Dari and Pashto versions and the Zenodo deposit follow the author's approval.

## Checks run
- Abstract: 225 words including labels (limit 225). Highlights: five, longest 82 characters (limit 85).
- Main text: 8,497 words excluding table cells (9,732 with tables), within the Water International limit of 8,500 (trimmed on 7 December 2026 from 8,582 plus the GRDC additions, by removing repetitions only; no evidence removed); appendices 2,123 with tables (Table A5 added); references about 1,790.
- In-text citations against the reference list: checked programmatically, all resolved except Votrin (2003), cited only as cited in Favre & Kamal (2004).
- Brackets: no author-to-complete placeholders remain in the paper. The one open item is the Zenodo DOI, which the Data availability text states will be issued before publication.
- Consistency with the position paper: 1,814–2,062 m³; 194 m³ (assumed); 0.17–1.03%; 9.4–26.8%; 2.6–4.7 km³/yr; 63.6 km³ agree. Kerki observed mean reconciled on 7 December 2026: 53.4 km³/yr (1936–1985, 33 complete years, Table 10) in both papers. The position paper's earlier 53.5 came from a secondary GRDC catalogue figure (1,696 m³/s, "1932–1989") that the GRDC daily data do not reproduce (all valid days 1936–1989 give 1,675.9 m³/s, 52.9 km³/yr); the GRDC data confirm 53.44 km³/yr over the 32 years 1936–1985 complete in both sources. The percentages 0.17–1.03% are unchanged.

## Revision 3 update (author-review version, 30 December 2026)

The table above records revision 2 (7 December 2026). Since then the paper has been through Revisions R0–R3 and the final integration pass (commit 2eb2de8, 26 December 2026) and the independent red-team review (`reports/audit/RED_TEAM_REVIEW_FINAL.md`, commit bd99e0b). The current state of the paper is as follows.

| Item | Revision 3 state |
|---|---|
| C2 Evidence behind every claim | Own-analysis claims are traced in `reports/drafts/evidence_register.md` and the bundle register; the red-team review found no unsupported headline figure |
| C3 Exact figures | Afghan share 26.77–32.34% (19.62–22.31 of 68.98–78.73 km³/yr); GLDAS-2.0 labelled 1991–2014; equal-weight bootstrap 95% interval 25.89–32.89%; GRDC observed Afghan budget 1965–1977 27.8–37.1% with the unrounded Panj-bank proxies (Table A5(d)); Kerki observed mean 53.4 km³/yr (1936–1985) |
| C4 Proportion | S4 (12.4–13.6%) is described as a numerical consistency with the 14.9% AQUASTAT figure, not a confirmed reconstruction of AQUASTAT's procedure; Sokolov (2000) decomposition in Table 5a |
| C5 Weaknesses reported | Boundary reconciliation with Karim et al. (2024), Panj-bank proxy dependence, post-1992 gauge tests and bootstrap intervals added in R1–R2; the FAO Panj–Amu polygon check used a public TerraClimate v1.1 copy to scale the products because Earth Engine was unavailable, and Section 6 now says so |
| C7 Reproducible | Replication package in `evidence_bundle/`; Zenodo DOI not yet issued (awaits the author's decision after Dr Radean's reply) |
| Legal texts | All three primary Soviet–Afghan frontier texts checked (1946 Agreement; 18 January 1958 Treaty; 25 June 1958 Protocol); none contains a volume allocation; the "9 km³" figure is not used as a legal claim |
| Length | Structured abstract 309 words (EJRH limit 225); Highlight 4 shortened to 84 characters on 30 December 2026 (limit 85); main text §1–§7 about 12,400 words, kept in full for author and expert review; *Water International* submission would need the trim plan in the red-team review, Section 5 |
| Rounding notes | Table 5a states that it uses proxy fractions rounded to two decimals; Table 6 states that percentages are computed from unrounded values |
| Item 13 (byline, author note, CRediT, AI declaration) | Left untouched |
