# Reference checklist: research paper draft (2026-12-07)

Verification methods used in this run:
- **Scite `verify_papers`:** all 40 article/report DOIs in the draft resolved and matched title, authors and year. No retractions were flagged.
- **doi.org handle/HTTP check (200):** dataset DOIs, including:
  - GLDAS-2.0, GLDAS-2.1 and GLDAS-2.2
  - FLDAS
  - MOD10A1, MOD16A2GF, MOD13Q1 and MCD12Q1
  - ERA5-Land (CDS)
  - GHSL
  - WorldCover
  - GFSAD
  - SRTM
  - CHIRPS
  - JRC GSW
  - USGS DS 529 (Olson & Williams-Sether)
  - Bodo/NCAR ds553 (10.5065/1SJK-Y197)
  - CA-discharge (zenodo.8147591)
  - World Bank WP (10.1596/0-8213-5890-1)
- **URL check (HTTP 200, this run or REM-9/11):**
  - UN 1997 Convention
  - Klemm & Shobair
  - Crosslin thesis
  - Uzbek government page
  - Faizee et al. PDF
  - FAO AQUASTAT 2012 PDF
  - Kuchins et al. (CFTNI) PDF
  - Ilkhamov
  - Zonn et al.
  - UNTS treaty PDFs (cawater-info)
  - EE LSIB catalog page
  - World Bank WDI

## Needs checking by the author before submission
| Item | Issue |
|---|---|
| Marti et al. (2023), *Scientific Data* 10 | Scite returned the author list in Cyrillic transliteration. Crossref APA gives "Zhumabaev, A." The article number is missing from Crossref output, so it is left out; add it from the journal page. |
| Bodo (2000) | The title now follows the DataCite record ("Monthly discharges for rivers and streams of the former Soviet Union"). The older wording in BIBLIOGRAPHY.md ("2400 rivers…") should be aligned with it. |
| Olson & Williams-Sether (2010) | DOI resolves. Check the series wording (USGS Data Series 529). |
| Horsman (2008) | Editors, book title and page range were taken from the PDF front matter but not cross-checked against a library record. |
| Faizee et al. (2026) | BIBLIOGRAPHY.md has two author-list variants. Confirm the list on the PDF title page. |
| Ilkhamov (n.d./year as given) | No publisher or stable host identified. Web PDF only. |
| Sorokin (2016) PEER report | Title and URL taken from BIBLIOGRAPHY.md (efficiency review). Not re-opened in this run. |
| Törnqvist & Jarsjö (2012) | Issue (4) taken from the RePEc handle. Only the abstract was read. Confirm that the f = ⅓–½ band is clearly labelled as our assumption, not theirs. |
| McKee et al. (1993) | Conference paper with no DOI; not opened. A standard SPI citation, but not verified. |
| Muñoz-Sabater et al. (2021) | Check the diacritics/spelling of "Zsoter" against the ESSD page. |
| Beck et al. (2017) | Cited for CHIRPS under-catch of high-elevation snowfall. Metadata verified, but the specific point has not been checked in the text. |
| Gari et al. (2020, 2023) | Abstracts/excerpts only. Check that the description of the method matches. |
| Nathan Associates & Louis Berger (1992) | Scite excerpt only. The 25–30% figure was not seen in the full report. |
| Kamil (2021); Wegerich (2008) | Cited for Afghanistan's absence from ICWC/Protocol 566. Abstract-level only. |
| Treaty references (1946, 1958) | Format is a best effort for APA 7 legal/treaty materials. Titles now follow the UNTS registration text. Check the UNTS volume numbers (31 and 321 as given). |
| FAO, IPC group authors | APA requires the abbreviation to be introduced at first citation, e.g. "Food and Agriculture Organization of the United Nations [FAO], 2012". Fix in copy-edit. |

## Figures cited but not traced to a primary source (flagged in text)
- **Votrin (2003):** an unpublished thesis cited by Favre & Kamal (2004). Not located. Cited as a secondary source only and not listed in References (APA rule).
- **Protocol of 25 June 1958:** cited by Ahmad & Wasiq (2004). Text not located.
- **Qosh Tepa "10 km³/yr":** a news and policy figure. Primary source not identified; labelled as such in Table 8.
- **SIC ICWC 13–15%:** taken via Faizee et al. (2026). SIC ICWC original not opened.
- **Afghan government ~30% (~24 bcm):** taken via Faizee et al. citing Vinokurov et al. (2023). Not opened.
- **Protocol 566 limits:** taken from the Kuchins et al. (2024) Table 3 tabulation. The protocol text has not been opened.
- **AACS (2019) feasibility study (22%/8% losses; 13.02 km³ design figure):** taken via Kuchins et al. (2024) and the efficiency review. Not opened.
- **Nurek reservoir from 1972 (§4.8):** no citation given. Add one.

## Not used / removed
- Ziganshina (book chapter): verified, but not cited in the draft.
- The REM-9 approximate threshold range (2,740–5,510 km²) was superseded by 2,921–5,218 km². See the U-30 correction.
