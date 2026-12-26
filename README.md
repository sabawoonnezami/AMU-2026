# AMU-2026

Independent, reproducible research on Amu Darya runoff generation, water use and allocation centred on Afghanistan.
**Status: integrated draft (Revision 3, 26 December 2026), not peer reviewed.** Neither paper has been submitted, and no licence or Zenodo DOI is assigned yet.

## Outputs
- **Neutral research paper:** `reports/drafts/research_paper_draft.md` and `.docx` (*Reassessing Afghanistan's Share of Amu Darya Flow Formation: Evidence from Reanalysis, Historical Gauges and Satellite Monitoring*).
- **Position paper:** `reports/drafts/position_paper_draft.md` and `.docx` (*The Upstream Riparian: Afghanistan's Equitable Entitlement in the Amu Darya Basin*).
- **Evidence bundle & two-page brief:** `evidence_bundle/` (`AMU-2026_research_brief.pdf`, `EVIDENCE_REGISTER.md`/`.csv`/`.pdf`, `MANIFEST_SHA256.txt`, lean and full zip archives).
- **Revision memos and audit:** `reports/published_estimates_comparison.md`, `reports/revisions/R0_audit_legal_fao.md` through `R3_use_glacier_allocation.md`, and `reports/audit/audit_numbers_checked.csv`.

## Layout
| path | purpose |
|---|---|
| `docs/PROJECT_CONCLUSIONS_AND_STANDARDS.md` | binding project standards (1–14) |
| `PROJECT_STATE.md`, `TASKS.md`, `DECISIONS.md`, `BLOCKERS.md`, `UNCERTAINTY.md` | project registers |
| `DATA_MANIFEST.csv` | every dataset: source URL, access date, size, checksums, licence, status |
| `src/` | Python scripts: core screening, gauge validation, GRDC check, Qosh Tepa, glaciers, allocation, published-estimates decomposition, R1–R3 revisions, numerical audit, brief and evidence-bundle builders |
| `gee/` | Google Earth Engine JavaScript |
| `data/raw` | downloads (gitignored; recreate from `DATA_MANIFEST.csv`) |
| `data/processed` and `data/derived` | derived tables (including `r1/`, `r2/`, `r3/` and GRDC derived statistics) |
| `figures/` and `maps/` | figures (GRDC checks, `figures/r1/` boundary & Panj-bank overlays, Qosh Tepa maps) |
| `reports/`, `logs/`, `evidence_bundle/` | drafts, revision memos, run logs and frozen replication package |

## Reproduce
```bash
uv venv .venv && uv pip install --python .venv/bin/python -r logs/requirements_freeze.txt
mkdir -p data/raw && curl -L -C - -o data/raw/CA-discharge.gpkg https://zenodo.org/api/records/8147591/files/CA-discharge.gpkg/content
md5sum data/raw/CA-discharge.gpkg   # expect e0ba6664aaec3e0b27138abdfd4ba263 (24,576,000 bytes)
```

Key offline verification and rebuild commands (from the repository root):
```bash
/workspace/gee-venv/bin/python src/published_estimates_decomposition.py
/workspace/gee-venv/bin/python src/r2_products_calibration_uncertainty.py
/workspace/gee-venv/bin/python src/r3_use_components.py
/workspace/gee-venv/bin/python src/r3_glacier_snow_components.py
/workspace/gee-venv/bin/python src/r3_allocation_scenarios.py
/workspace/gee-venv/bin/python src/bundle_arithmetic_checks.py
/workspace/gee-venv/bin/python src/audit_recompute.py
/workspace/amu_bundle_venv/bin/python src/build_evidence_bundle.py
```

R1 catchment overlays and maps use `/workspace/r1_nc_venv/bin/python src/r1_boundaries.py` (followed by `r1_boundary_rerun.py`, `r1_corrected_decomposition.py`, `r1_panj_bank.py`, `r1_maps.py`).

GRDC check: request daily discharge from the GRDC Data Portal (https://grdc.bafg.de/; our request 92084), unzip to `data/raw/grdc/grdc_92084/`, then run `/workspace/gee-venv/bin/python src/grdc_validation.py`. Derived statistics go to `data/derived/` and `figures/`; see `logs/grdc_validation_run_log.md`.

## Rules
No secrets, tokens or credentials in git (see `.gitignore`). GRDC raw data, copyrighted PDFs, `notes/`, and `data/processed/r1/r1_boundaries.geojson` are never committed or copied into the evidence bundle; only derived statistics are kept, credited to "The Global Runoff Data Centre, 56068 Koblenz, Germany". Not peer reviewed.
