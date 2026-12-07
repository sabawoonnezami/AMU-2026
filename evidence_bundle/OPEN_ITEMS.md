# Items still to be completed

The author prefers that gaps are stated openly rather than concealed. Nothing below has been invented or filled in; each item names what is still needed.

## 1. Register rows with an incomplete evidence chain

None.

## 2. Points noted while building the bundle

- **Denominator for the Qosh Tepa percentage.** The 0.17–1.03% figure divides by the Kerki mean flow of 53.4 km³ a year (1936–1985). The GRDC daily record reproduces it (53.44 km³ a year over 32 complete years) and the UNH/NEESPI series gives 53.4–53.6 km³ depending on the year set (`data_derived/grdc/grdc_kerki_check.csv`). An earlier draft of the satellite-watch report (in `methods_reports/`) quotes 53.5 km³; that rounding does not change the percentage range.
- **Glacier share (closed).** The research paper states the figure as 1.6–1.8% of corrected Kerki generation (1.56–1.79% of 68.98–78.73 km³ a year) and 2.3% of the observed Kerki mean. Against uncorrected screening runoff the same mass loss is 1.55% (ERA5-Land) or 2.10% (TerraClimate) (`data_derived/addon/arithmetic_checks.csv`, checks E1–E2). The position paper does not quote a glacier share.
- **Offset range (closed).** The 12.9–23.0 point range (and 14.9–27.5 for the 7.1 km³ case) is the Table 8 central-assumption subset: baseline efficiency 0.40, lined loss 0.05, no return flow, sequential unlined loss, and recoverable fractions one-third, 0.4 and one-half (`data_derived/addon/arithmetic_checks.csv`, checks F1–F2). Over all reachable scenario rows the range is wider (8.2–31.4). The position paper now names those assumptions.
- **Ratio statements (closed).** The “7.5–18.8 times”, “4.9–5.6 times” and “1.8–2.2 times” statements reproduce from their stated inputs (`code/src/bundle_arithmetic_checks.py`, checks G1–G3).
- **GRDC validation.** The GRDC records (request 92084) were obtained on 7 December 2026 and analysed with `code/src/grdc_validation.py`; only derived summary statistics are included (`data_derived/grdc/`), credited to the GRDC. The check is consistent with, and does not narrow, the 26.77–32.34% range. Four small Tajik gauges and Chatly were not compared with gridded runoff, and the corrected shares (Table 4) were not recomputed because GRDC adds no Panj, Vakhsh-Tutkaul or Kafirnigan series.
- **Registers.** The research-paper and position-paper registers were updated on 7 December 2026 (GRDC check as row 21a; glacier and efficiency logs; offset subset and ratio checks). Rebuild this bundle after any later register edit (`python3 src/build_evidence_bundle.py`).
- **Run logs.** Glacier and efficiency runs are recorded in `logs/glacier_run_log.md` and `logs/efficiency_run_log.md` (7 December 2026). Outputs were unchanged.

## 3. Decisions awaiting the author

- Approval of the suggested licences (CC BY 4.0 for text and derived data; MIT for code); see `README.md`.
- Confirmation of the HydroSHEDS and FAO GAUL terms before any public archive; see `LICENCE_CHECK.md`.
- Whether to seek permission to include the UNH/NEESPI annual series and the Hugonnet et al. per-glacier table; both are currently excluded.
