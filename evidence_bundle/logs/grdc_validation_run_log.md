# GRDC validation run log (7 December 2026)

**Input.** GRDC request 92084, `data/raw/grdc/grdc_92084.zip` (1,444,771 bytes; md5 036381b3bf76b301242001606bf0cbbe), unzipped to `data/raw/grdc/grdc_92084/`: 52 `*_Q_Day.Cmd.txt` files (generated 7 December 2026) and `stationbasins.geojson`. Raw data are gitignored and are never committed, copied into the evidence bundle or redistributed (GRDC Terms of Use). Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany.

**Command.** `/workspace/gee-venv/bin/python src/grdc_validation.py` (Python 3.13; pandas 3.1.2, numpy 2.5.5, matplotlib 3.11.2). Runtime about 4 s. No Earth Engine call: model series are read from the saved checkpoints of `src/gee_station_validation.py` (`data/processed/validation/checkpoints/`).

**Rules.** A month is valid with at least 90% of days valid (not −999), its mean being the mean of valid days; a calendar or water year needs 12 valid months. Stations were matched to earlier HydroBASINS level-12 delineations within 6 km and an area ratio of 0.8–1.25 (20 of the 26 data-bearing stations matched; not matched: Chatly, Near Nayak on the Balkh, and the four small Tajik gauges). Nothing was tuned to any target figure.

**Outputs.** `data/derived/grdc_station_inventory.csv`, `grdc_annual_means.csv`, `grdc_kerki_check.csv`, `grdc_vs_cadischarge.csv`, `grdc_model_validation.csv`, `grdc_afghan_contribution.csv`, `grdc_afghan_contribution_by_year.csv`; `figures/grdc_kerki_annual_flow.png`, `grdc_afghan_share_by_year.png`, `grdc_model_vs_observed.png`. Monthly series derived from daily data are written only to the gitignored `data/raw/grdc/derived/`.

**Console output (run of 7 December 2026).**
```
wrote data/derived/grdc_station_inventory.csv 52
wrote data/derived/grdc_annual_means.csv 710
wrote data/derived/grdc_kerki_check.csv 17
wrote data/derived/grdc_vs_cadischarge.csv 18
wrote data/derived/grdc_model_validation.csv 40
wrote data/derived/grdc_afghan_contribution.csv 13
done
```

**Key results.**
- 26 of 52 files hold daily values: 19 Afghan gauges (1960–1978), Kerki 2617110 (1936–1989), Chatly 2817100 (1936–1973), Garm 2517920 (1936–1986), and Takfon, Dagana-Ata, Chinor and Langar mouth (1978–1986). The other 26 (including Nizhniy Pyandzh 2517950, Tutkaul, Komsomolabad, Tartki, Khorog and all Uzbek gauges) have header metadata only.
- The Afghan GRDC series equal the CA-discharge (USGS) series: mean differences −0.79% to +1.52%. Kerki GRDC vs NEESPI: annual means differ by 0.04% on average (largest 1.18%).
- Kerki: 53.44 km³/yr over the 32 years 1936–1985 complete in GRDC (1937 lacks January); 51.91 km³/yr over 36 complete years 1936–1989; Sen slope −13.4% per decade (95% interval −20.3 to −8.4; p < 0.001); 1986–1989 mean 39.63 km³/yr.
- ERA5-Land / TerraClimate annual ratios: Kerki 1.53 / 1.13; Kokcha at Khojagar 1.11 / 1.29; Kunduz at Kulukh Tepa 1.56 / 3.68; Garm 0.84 / 0.55. Monthly KGE ≤ 0.52 everywhere (unrouted runoff).
- Observed Afghan budget 1965–1977 (non-concurrent period means): Kokcha + Kunduz 9.48 km³/yr = 15.3% of 61.75 km³/yr gauged inflow; with 0.30 / 0.36 / 0.51 of the Panj difference (26.11 km³/yr, 4 years): 28.0% / 30.6% / 36.9%. Against Kerki in 12 concurrent years Kokcha + Kunduz are 18.0%.

**Verdict.** Kerki mean confirmed (53.4 km³/yr); Afghan share 26.77–32.34% confirmed as consistent, not narrowed; no headline figure changed.

**Not done.** The four small Tajik gauges and Chatly were not compared with gridded runoff (no catchment delineation; Chatly lies below the main intakes). The corrected shares (Table 4) were not recomputed, because GRDC adds no Panj, Vakhsh-Tutkaul or Kafirnigan series and its Afghan series repeat CA-discharge.

**Update, 30 December 2026 (red-team review RT-03).** The three PERIOD-MEAN 1965–1977 rows for the Afghan total in `data/derived/grdc_afghan_contribution.csv` now use the unrounded Panj-bank proxy fractions 0.2948 / 0.3610 / 0.5141, as Table A5(d) of the research paper does. They give 27.8% / 30.6% / 37.1% of gauged inflow (previously 28.0% / 30.6% / 36.9% with the fractions rounded to two decimals). The single-year rows (1971) are unchanged and keep the two-decimal fractions, as in the 26.1% / 28.7% / 35.4% reported in the research paper. `src/grdc_validation.py` was re-run on 30 December 2026; no other output changed apart from the legend of `figures/grdc_afghan_share_by_year.png`.
