# Items still to be completed

The author prefers that gaps are stated openly rather than concealed. Nothing below has been invented or filled in; each item names what is still needed.

## 1. Register rows with an incomplete evidence chain

| ID | Claim | Still needed |
|---|---|---|
| PP-B-04 | 7.5–18.8 times; 4.9–5.6 times; 1.8–2.2 times (Exec, §2, §5) | script for the ratio calculation |

## 2. Points noted while building the bundle

- **Denominator for the Qosh Tepa percentage.** The 0.17–1.03% figure divides by the Kerki mean flow of 53.4 km³ a year (1936–1985). The GRDC daily record reproduces it (53.44 km³ a year over 32 complete years) and the UNH/NEESPI series gives 53.4–53.6 km³ depending on the year set (`data_derived/grdc/grdc_kerki_check.csv`). An earlier draft of the satellite-watch report (in `methods_reports/`) quotes 53.5 km³; that rounding does not change the percentage range.
- **Glacier share.** The rulebook figure of about 1.6% corresponds to the ERA5-Land basis (1.55%); the TerraClimate basis gives 2.10% (`data_derived/glacier/glacier_imbalance_vs_screening_runoff.csv`). The papers should name the basis.
- **Offset range.** The quoted offset range for the 6.37 km³ case (12.9–23.0 points) does not equal the minimum and maximum over all reachable scenario rows (8.2–31.4); the subset that produces the quoted range should be defined in the paper (`data_derived/addon/arithmetic_checks.csv`, check F1).
- **Ratio statements.** The “7.5–18.8 times”, “4.9–5.6 times” and “1.8–2.2 times” statements in the position paper have no script behind them yet; their definitions should be added to `code/src/bundle_arithmetic_checks.py`.
- **GRDC validation.** The GRDC records (request 92084) were obtained on 7 December 2026 and analysed with `code/src/grdc_validation.py`; only derived summary statistics are included (`data_derived/grdc/`), credited to the GRDC. The check is consistent with, and does not narrow, the 26.77–32.34% range. Four small Tajik gauges and Chatly were not compared with gridded runoff, and the corrected shares (Table 4) were not recomputed because GRDC adds no Panj, Vakhsh-Tutkaul or Kafirnigan series.
- **Registers under revision.** The research-paper register is being revised alongside the paper; this bundle reads the registers as committed and should be rebuilt (`python3 src/build_evidence_bundle.py`) after the revision.
- **Run logs.** The glacier analysis and the efficiency scenarios have no dedicated run log; their retrieval and parameters are recorded in `DATA_MANIFEST.csv` and the methods reports.

## 3. Decisions awaiting the author

- Approval of the suggested licences (CC BY 4.0 for text and derived data; MIT for code); see `README.md`.
- Confirmation of the HydroSHEDS and FAO GAUL terms before any public archive; see `LICENCE_CHECK.md`.
- Whether to seek permission to include the UNH/NEESPI annual series and the Hugonnet et al. per-glacier table; both are currently excluded.
