# Efficiency scenario run log (7 December 2026)

**Command.** `python3 data/processed/efficiency/scenario_calc.py` from the repository root (Python 3.13; standard library only). Runtime under 1 s. No Earth Engine call and no external download. Inputs are the figures transcribed from Sorokin (2016) into `data/processed/efficiency/efficiency_figures.csv` and the constants labelled in the script.

**Purpose.** Reproduce the downstream-efficiency scenarios and the Qosh Tepa sensitivity tables used in the research paper (Section 4.7 and Table 8's companion arithmetic).

**Result (7 December 2026).** The four output files were rewritten and are byte-identical to the committed versions:

- `data/processed/efficiency/efficiency_scenarios.csv`
- `data/processed/efficiency/efficiency_scenarios_vs_qosh_tepa.csv`
- `data/processed/efficiency/qosh_tepa_efficiency_sensitivity.csv`
- `data/processed/efficiency/efficiency_figures.csv` (input; unchanged)

Console output includes the 2010–2015 mean intakes (Uzbekistan 19.81 km³ a year excluding Surkhandarya; Turkmenistan 19.68; together 39.5) and the on-farm/conveyance sensitivity grid.

**Not done.** The canal-loss figures themselves remain a hand transcription from Sorokin (2016), Tables 1.8–1.10, as recorded in `reports/efficiency_downstream_review.md`. The Qosh Tepa offset required-gain table is produced by `src/addon_qosh_offset.py` (see `logs/addon_run_log.md`).
