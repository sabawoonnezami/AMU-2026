# AMU-2026 Revision Stream R0: Independent Numerical Audit, 1958 Protocol (Item 1) and FAO 11.7 km³ Qualification (Item 9)

**Date:** 26 December 2026  
**Scope:** Independent numerical recomputation (`src/audit_recompute.py`, `reports/audit/audit_numbers_checked.csv`), external review Item 1 (25 June 1958 USSR–Afghanistan Protocol and its technical annex), and external review Item 9 (qualifying all claims about reproducing the FAO 2012 11.7 km³ figure).  
**Status:** Read-only revision memo; neither `reports/drafts/research_paper_draft.md` nor `reports/drafts/position_paper_draft.md` has been edited yet (changes to be applied in the single final integration pass).

---

## 1. Independent Numerical Audit (`reports/audit/audit_numbers_checked.csv`)

`src/audit_recompute.py` checked **279** numerical and textual claims across both draft papers and supporting tables:
- **Verified:** 241
- **Verified by inspection:** 19
- **Mismatches requiring correction:** 15
- **Unverifiable from current derived tables:** 4 (`RP4.1-khulm`, `TR-Kafirnigan`, `TR-era5-kerki_total-1951-2025`, `TR-era5-kerki_total-1991-2025` — naming/location gaps to close in the replication package, Item 12)

### Priority Mismatches to Fix in the Integration Pass

1. **GLDAS-2.0 period truncation (`T4-period`, Critical):** RP Table 4 caption, Section 4.2 and the brief label the S1 range as `1991–2020`, but GLDAS-2.0 ends in 2014 (`26.77%` lower bound uses `1991–2014` only because `.loc[1991:2020]` silently truncates). Must state `1991–2014` for GLDAS-2.0 or recompute on a common period.
2. **Cross-border proxy transfer claim (`RP4.2-transfer`, Major):** RP Section 4.2 states that proxies transfer across the border "within about 15%". Recomputed `max |AFG-gauge/Gunt - 1|` exceeds 15% for most proxies (TerraClimate 59%, GLDAS-2.1 54%, GLDAS-2.0 48%, FLDAS 42%, CHIRPS-MOD16 34%, GLDAS-2.2 CLSM-DA 29%, CHIRPS precip 28%, CHIRPS-PML22 18%, MOD10A1 snow-cover area 86%; only ERA5-Land precip 13%, ERA5-Land runoff 14% and ERA5-Land snowmelt 15% are within 15%). Replace the blanket 15% claim with exact per-proxy transfer ratios.
3. **Kunduz sensitivity range (`RP4.1-kun-pp`, Moderate):** RP Section 4.1 states that Kunduz interpretation moves the share by `0.2–1` percentage points, whereas recomputation across the six estimates gives `0.32–1.66` pp.
4. **Per-resident population denominator inconsistency (`N-den`, Moderate):** RP Section 3.11 states that the per-resident figure used "the Afghan basin population" (`8.72 million` in 2020), whereas RP Section 4.8 divides by the Amu-served Afghan provinces (`10.82 million`). Align Section 3.11 with Section 4.8 (or report both).
5. **GRDC concurrent-year omission (`G-1971`, Moderate):** RP Appendix A5(d) omits the single fully concurrent gauge year (`1971`), which yields `12.9%` (Kokcha + Kunduz mouth alone) and `26.1%` / `28.7%` / `35.4%` at Panj-bank fractions of `0.3` (two variants) and `0.5`. Report 1971 explicitly alongside the 1965–1977 budget.
6. **GRDC budget rounding (`G-exact-lo`, `G-exact-hi`, Minor):** Using unrounded proxy bounds (`min 0.2948`, `RP4.2-frac-lo`) gives `27.8–37.1%` (`27.8123%`–`37.0835%`) rather than `28.0–36.9%`, and proxy min rounds to `0.29` rather than `0.30`.
7. **Conclusions allocation range (`RP7-range`, Minor):** RP Section 7 states "Illustrative allocations range from 3.30% to 32.34%", but one-at-a-time basin population at full weight gives `32.91%` (RP Section 4.5), and `3.30%` is a one-factor extreme rather than a Table 7 scenario.
8. **Position paper efficiency and recoverable fraction wording (`PP4-f`, `PP4-eff`, Moderate):** PP Section 4 attributes `2.6–4.7 km³` to a recoverable fraction of `1/3` to `1/2`, whereas `2.6–4.7` uses `f = 0.4` (`f = 1/3` gives `2.2–4.0`; `f = 1/2` gives `3.3–5.9`). It also presents source-to-crop efficiency of `0.3–0.5` as a finding rather than the baseline assumption (`0.35–0.50` in RP Section 3.8; World Bank 2025 implies `~0.36`).
9. **Rounding consistency (`RP4.3-karim-afghi`, `N-pc-490`, Minor):** `22.306` is printed as `22.30` in RP Section 4.3 and `22.31` elsewhere; `5.265 km³ / 10,817,311` gives `487 m³` per resident (`490` uses the rounded `5.3`).
10. **SIC ICWC / Sokolov (2000) table (`SOK-panj`, `SOK-pct`, Critical — overlaps Item 9):** RP Sections 4.3, 5 and 7 and PP Sections 2 and 10 state that "we have not seen the SIC ICWC flow-formation tables". The Sokolov (2000) table is publicly hosted on CAWater-Info (`cawater-info.net/amudarya-knowledge-base/water_e.htm`): it credits `3.200 km³` of the Pyandj to "Afghanistan and Iran" (against `31.089 km³` to Tajikistan), `6.743 km³` to "Rivers of Afghanistan", and prints a total of `11.593` of `79.280 km³` (`14.5%` printed; exact arithmetic `14.62%`, and the column entries sum to `11.493`).

---

## 2. Item 1: Analysis of the 25 June 1958 Afghan–Soviet Protocol and Its Technical Annex

### Primary Sources Located
- **FAOLEX record:** `LEX-FAOC054537` — *Protocol between the Union of Soviet Socialist Republics and Afghanistan on the joint execution of works for the integrated utilization of the water resources in the frontier section of the Amudarya river*, signed at Kabul on 25 June 1958 (English PDF: `https://faolex.fao.org/docs/pdf/bi-54537E.pdf`; record: `https://www.fao.org/faolex/en/documents/LEX-FAOC054537/protocol-between-the-union-of-soviet-socialist-republics-and-afg-1958`).
- **ECOLEX record:** `TRE-149847` (`https://www.ecolex.org/details/treaty/protocol-between-the-union-of-soviet-socialist-republics-and-afghanistan-on-the-joint-execution-of-works-for-the-integrated-utilization-of-the-water-resources-in-the-frontier-section-of-the-amudarya-river-tre-149847/`).
- **CAWater-Info:** English (`https://www.cawater-info.net/library/eng/afghanistan_ussr_en.pdf`) and Russian (`https://www.cawater-info.net/library/rus/afghanistan_ussr_ru.pdf`).
- **Russian legal compilation text:** `https://docs.dtkt.ua/doc/004_055`.

### Content Summary (7 Articles)
- **Article 1:** Both governments agree to cooperate on integrated water-resource works in the frontier section of the Amu Darya, particularly at **Kelif**. Because surveys of the right (Soviet) bank were already completed and shared with Afghanistan during negotiations, the parties agree to conduct joint survey and research works on the left (Afghan) bank in **1958–1959**, in accordance with a Programme agreed by technical experts of both parties and annexed to the Protocol.
- **Article 2:** Soviet organisations commission specialists and equipment at Soviet expense to work jointly with Afghan specialists.
- **Article 3:** Following the surveys, Soviet organisations and Afghan specialists are to submit a joint techno-economic report to both governments. If both governments remain interested in joint works, *"the parties shall additionally agree about principles, volumes, terms and other conditions for implementation of design and construction works aimed at integrated utilization of the Amudarya river water resources."*
- **Articles 4–6:** Frontier crossing rights, accommodation/transport support by Afghanistan, and customs-duty exemptions for survey equipment and supplies.
- **Article 7:** Entry into force on signature (25 June 1958, Kabul; Russian and Persian texts equally authentic).

### Status of the Technical Annex (*Программа*)
- Article 1 states that the survey works are to follow a technical Programme annexed as an integral part of the Protocol.
- In the published Russian legal compilation (`docs.dtkt.ua/doc/004_055`), Article 1 carries the explicit footnote: `* Программа не приводится.` ("The Programme is not reproduced.").
- Neither FAOLEX (`bi-54537E.pdf`) nor CAWater-Info (English or Russian PDFs) includes the annexed technical Programme. The annex therefore remains unlocated in public online treaty repositories; however, Article 1 defines it solely as the technical programme for the 1958–1959 left-bank survey works, while Article 3 explicitly defers any agreement on water **volumes** to a subsequent instrument after the techno-economic report.
- **Legal conclusion:** The 25 June 1958 Protocol contains **no water-volume allocation and no 9 km³ figure**. Together with the 1946 Frontier Agreement and the 18 January 1958 Frontier Regime Treaty, all three primary Soviet–Afghan frontier water texts confirm that no agreed Afghan volumetric share of the Amu Darya has ever existed.

### Affected Passages & Proposed Replacement Text (British English)
- **RP Section 4.11 (`research_paper_draft.md`, line 306):** Replace *"A protocol of 25 June 1958 on joint works in the frontier section is cited by Ahmad and Wasiq (2004), but we could not locate its text."* with:
  > "We also examined the Protocol of 25 June 1958 on joint works in the frontier section of the Amu Darya (Protocol, 1958, FAOLEX LEX-FAOC054537). Its seven articles provide for joint Soviet–Afghan surveys of the left (Afghan) bank near Kelif in 1958–1959 (Article 1) and a subsequent techno-economic report, after which the parties were to agree separately on 'principles, volumes, terms and other conditions' for any design and construction works (Article 3). It contains no volume allocation and no 9 km³ figure. The technical survey programme referenced in Article 1 is omitted from the published treaty compilations (*Программа не приводится*), but Article 3 confirms that volumes were left to a later agreement that was never concluded."
- **RP Section 6 (`research_paper_draft.md`, line 328):** Remove *"and the 1958 protocol"* from *"The text of Protocol 566 and the 1958 protocol were not available to us"*, leaving only Protocol 566 (and noting that the 1958 Protocol's technical survey annex is not reproduced in published compilations).
- **RP Section 7 (`research_paper_draft.md`, line 331):** Update *"does not appear in the 1946 or 1958 frontier texts"* to cite all three instruments (1946 Frontier Agreement; 18 January 1958 Frontier Regime Treaty; 25 June 1958 Protocol).
- **RP Section 7 (`research_paper_draft.md`, line 333):** Remove *"and the text of the 25 June 1958 protocol would settle the question of the 9 km³ figure"* (now settled) and remove *"The SIC ICWC flow-formation tables would show how the Panj is booked"* (now located via Sokolov, 2000).
- **RP Appendix A Table (`research_paper_draft.md`, line 380, row E16):** Update notes from *"treaty texts read in full; 1958 protocol text not found"* to *"1946 agreement, 18 January 1958 treaty and 25 June 1958 protocol read in full; 1958 technical survey annex not reproduced in public compilations"*.
- **RP Reference List (APA 7):** Add:
  > Protocol between the Union of Soviet Socialist Republics and Afghanistan on the joint execution of works for the integrated utilization of the water resources in the frontier section of the Amudarya river, Union of Soviet Socialist Republics–Afghanistan, 25 June 1958. FAOLEX Database, LEX-FAOC054537. https://faolex.fao.org/docs/pdf/bi-54537E.pdf
- **PP Section 2 (`position_paper_draft.md`, line 54):** Update *"found no quantity of water in the 1946 agreement or the 1958 frontier treaty"* to include *"or the 25 June 1958 protocol on joint works near Kelif, whose Article 3 deferred any agreement on volumes to later negotiations that never concluded"*.

---

## 3. Item 9: Qualifying Claims About Reproducing the FAO (2012) 11.7 km³ Figure

### Every Passage Requiring Qualification
1. **`research_paper_draft.md`, line 25 (Highlights):** *"The 14.9% AQUASTAT figure (FAO, 2012) is reproduced only if the Afghan Panj bank is credited to the Panj, a hypothesis we cannot yet test."*
   - **Proposed replacement:** *"Our sensitivity test yields shares near the 14.9% AQUASTAT figure (FAO, 2012) — 12.4–13.6% — only when runoff from the ungauged Afghan Panj bank outside the Kokcha is excluded from Afghanistan's total. Because AQUASTAT does not publish its sub-basin accounting method, this is a numerical consistency rather than a confirmed reproduction of FAO's historical procedure; it is consistent with the public SIC ICWC table (Sokolov, 2000), which credits the Afghan Panj bank with only 3.2 km³/yr."*
2. **`research_paper_draft.md`, line 178 (Table 5):** Keep `S4 (hypothesis)` and `12.4–13.6%`, and add a table note clarifying that S4 tests numerical consistency under Panj-bank exclusion rather than reconstructing AQUASTAT's undocumented calculation.
3. **`research_paper_draft.md`, line 182 (Section 4.3):** Replace *"That brings the share within 1.3–2.5 points of the published value. **This is a numerical consistency, not a finding about how the published figure was built.** The AQUASTAT text does not state how it splits the border river, and we have not seen the SIC ICWC flow-formation tables from which the 11.7 km³ derives."* with:
   > "That yields a share of 12.4–13.6%, numerically close to the 14.9% AQUASTAT figure (within 1.3–2.5 percentage points). **This is a numerical consistency, not proof of how the FAO figure was constructed.** AQUASTAT does not document its accounting rule, although the public SIC ICWC flow-formation table (Sokolov, 2000) — which gives 11.593 km³/yr for Afghanistan and Iran combined — credits the Afghan bank of the Panj with only 3.200 km³/yr (against 31.089 km³/yr for Tajikistan), about half of what the Kokcha gauge alone records (6.11 km³/yr, 1965–1977). Without the original underlying calculation sheets, we treat Panj-bank attribution as the primary plausible explanation for the low cluster rather than an established reconstruction."
4. **`research_paper_draft.md`, line 331 (Conclusions):** Replace *"The published figure of about 15% is reproduced only if water generated on the Afghan bank of the Panj is booked to the Panj. That is a testable hypothesis, not a finding."* with:
   > "A share close to the published 15% figure (12.4–13.6%) arises in our framework only if runoff from the Afghan bank of the Panj outside the Kokcha is excluded from Afghanistan's total; this is a numerical consistency — reinforced by the 3.2 km³/yr Panj entry in the SIC ICWC table (Sokolov, 2000) — rather than a confirmed reconstruction of AQUASTAT's undocumented accounting."
5. **`position_paper_draft.md`, line 58:** Already appropriately framed without claiming reproduction; add a brief clause referencing the Sokolov (2000) SIC ICWC table's 3.2 km³/yr Panj-bank entry once integrated.
