# AMU-2026

Independent, reproducible research on Amu Darya runoff generation, water use and allocation. Scientific project brief: held by the project owner (not copied here).
**Status: early set-up.** Nothing in this repository is a scientific result yet; see `PROJECT_STATE.md` for gate-by-gate evidence and `BLOCKERS.md` for what is waiting on a human.

## Layout
| path | purpose |
|---|---|
| `PROJECT_STATE.md` | gates 1-16 with status and evidence (single source of truth; update first, then commit) |
| `TASKS.md`, `DECISIONS.md`, `BLOCKERS.md`, `UNCERTAINTY.md`, `BIBLIOGRAPHY.md` | registers |
| `DATA_MANIFEST.csv` | every dataset: source URL, date, size, checksums, licence, status |
| `src/` | Python scripts (inspection, checks) |
| `gee/` | Earth Engine JavaScript (`amu_runoff_screening.js` = original, unchanged; `_v2` = reviewed draft, **not run**) |
| `config/` | access/platform notes and model configs |
| `data/raw` | downloads (gitignored; re-create from `DATA_MANIFEST.csv`), `data/processed` derived tables |
| `validation/`, `maps/`, `reports/`, `audit/`, `logs/`, `notebooks/` | outputs and evidence |

## Reproduce what exists so far
```bash
uv venv .venv && uv pip install --python .venv/bin/python -r logs/requirements_freeze.txt
mkdir -p data/raw && curl -L -C - -o data/raw/CA-discharge.gpkg https://zenodo.org/api/records/8147591/files/CA-discharge.gpkg/content
md5sum data/raw/CA-discharge.gpkg   # expect e0ba6664aaec3e0b27138abdfd4ba263 (24,576,000 bytes)
.venv/bin/python src/inspect_gpkg.py
```
HydroBASINS check: download `https://data.hydrosheds.org/file/HydroBASINS/standard/hybas_as_lev08_v1c.zip`, unzip to `data/raw/hybas_as_lev08/`, run `src/check_hybas_*.py`.

## Rules
No secrets, tokens or credentials in git (see `.gitignore`). No result is marked complete without evidence in `logs/` or `audit/`. Not peer reviewed.
