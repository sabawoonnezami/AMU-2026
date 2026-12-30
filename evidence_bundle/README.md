# AMU-2026 evidence bundle (author-review version)

**Reassessing Afghanistan's Share of Amu Darya Flow Formation: Evidence from Reanalysis, Historical Gauges and Satellite Monitoring**

*Companion position paper:* The Upstream Riparian: Afghanistan's Equitable Entitlement in the Amu Darya Basin.

## What this bundle is

A reproducible record of the original analysis behind the two AMU-2026 papers on the Amu Darya: the code, derived data, run logs, satellite scene identifiers, gauge validation and an evidence register that traces each of 53 own-analysis claims to its script, data file, log, figure or scene, and gauge check. It is offered so that any reader may check the work, and so that it can later be archived with a persistent identifier.

**Status: author-review version, 30 December 2026, not peer reviewed.** Every modelled figure is screening-grade and is presented with its limits. Built 30 December 2026 from repository commit e4abdca (30 December 2026); working copy had uncommitted changes to the inputs.

## Author

Sabawoon Nezami, Independent Researcher, United Kingdom  
ORCID: https://orcid.org/0009-0001-9520-3876  
E-mail: sabawoon.nezami@gmail.com

## Where to begin

1. `AMU-2026_research_brief.pdf` — a two-page visual summary.
2. `EVIDENCE_REGISTER.pdf` — every claim and its evidence chain (also `.md` and `.csv`).
3. `METHODS_AND_REPRODUCTION.md` — data sources, software, and the commands that reproduce each headline number.
4. `VALIDATION_AND_UNCERTAINTY.md` — gauge validation, the uncertainty log and corrections made.

## Folder map

| Path | Contents |
|---|---|
| `README.md` | This file |
| `AMU-2026_research_brief.pdf` | Two-page brief with figures |
| `EVIDENCE_REGISTER.pdf` / `.md` / `.csv` | Combined register of own-analysis claims from both papers (53 rows) |
| `EXTERNAL_SOURCE_STATUS.md` | Claims that rest on published sources, with the reading status of each |
| `METHODS_AND_REPRODUCTION.md` | Sources, licences, access dates, environment, reproduction steps, re-run record |
| `VALIDATION_AND_UNCERTAINTY.md` | Gauge validation tables, uncertainty log, corrections |
| `OPEN_ITEMS.md` | What is still to be completed, stated openly |
| `LICENCE_CHECK.md` | What is and is not redistributed, and why |
| `MANIFEST_SHA256.txt` | SHA-256 checksum of every file in the archive |
| `code/` | Analysis scripts (`src/`, `gee/`) and package versions |
| `data_derived/` | Derived statistics and checkpoints (1210 files in this archive; 11 larger files in the full archive) |
| `logs/` | Run logs and raw run outputs |
| `figures/` | Brief figures and Qosh Tepa satellite-watch figures, with captions |
| `satellite_ids/` | Sentinel-2 scene identifiers |
| `methods_reports/` | The project's own analysis reports |

## Archive sizes

The e-mail archive `AMU-2026_evidence_bundle_v0.1.zip` is 55.5 MB (above a typical e-mail limit; a download link is suggested instead). The full archive `AMU-2026_evidence_bundle_v0.1_full.zip` (67.3 MB) adds the larger derived files; it is intended for the Zenodo deposit.

## What is not included

Restricted or unlicensed source data are not redistributed: the raw GRDC daily records (only derived summary statistics are included; source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany), raw downloads, copyrighted documents, UNH/NEESPI row-level series and one per-glacier table (2 file(s) excluded). `LICENCE_CHECK.md` explains how to obtain each. The author's private notes are not part of the bundle. A scan of 1392 text files for keys, tokens and credentials found nothing.

## Licence (suggestion, pending the author's approval)

- Text, figures and derived data: CC BY 4.0.
- Code: MIT Licence.
- Third-party data and documents keep their own licences (see `LICENCE_CHECK.md`).

## How to cite

Nezami, S. (2026). *AMU-2026 evidence bundle for “Reassessing Afghanistan's Share of Amu Darya Flow Formation: Evidence from Reanalysis, Historical Gauges and Satellite Monitoring”* (Version 0.1) [Draft evidence bundle, not peer reviewed]. Zenodo. DOI to be assigned on archiving.

## Rebuilding

`python3 src/build_evidence_bundle.py` in the repository regenerates every document, the manifest and the archives from the current files.

*Spelling in the documents, reports and register of this bundle is standardised to British English; quotations and proper names are unchanged.*
