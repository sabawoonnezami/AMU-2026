# Published-estimates decomposition run log

Run: 07 December 2026 02:01 (Europe/London), script `src/published_estimates_decomposition.py`

## Assumptions

- A1  The 'Afghanistan and Iran' column is used with its recomputed sum (11.493); the printed 11.593 is treated as a typographical slip because the grand total 79.280 only closes with 11.493.
- A2  Iran's part of the column lies between the Atrek entry alone (0.121; Afghanistan has no Atrek catchment) and Atrek plus the whole Tedjen entry (0.682). The Murgab entry is treated as Afghan. The table does not state the split; Dukhovny & Sokolov (2003, Table 2) give Iran 0.86 km3 for the same 79.280 total.
- A3  'Rivers of Afghanistan' (6.743) is taken to contain the Kunduz and the northern blind rivers (Balkh, Khulm, Sarepul, Shirintagab), because the table has no separate row for any of them and the Russian page names the blind rivers as part of the Greater Amu basin. The table does not list its contents.
- A4  FAO's 11.70 km3 is assumed to include the Kokcha and Kunduz, since they are Afghanistan's principal Amu-reaching rivers; FAO does not list its components.
- A5  In block D every number in Sokolov's table is held fixed except the split of the Pyandj row (34.289) between banks. The Afghan part becomes Kokcha (observed) + f x (34.289 - Kokcha), f = 0.30/0.36/0.51 from the paper's 12 proxies (section 4.2). Kokcha = 6.11 km3 (GRDC 1965-77).
- A6  Block E4 assumes the Kyrgyz 1.90 in the 1996 table is all Vakhsh (Kyzyl-Suu) flow. The 1996 source itself was not seen; only its reproduction in Rakhimov & Kamolidinov (2014).

## Results

| block | step | description | Afghan km3 | total km3 | share % | note |
|---|---|---|---|---|---|---|
| A | A0 | Printed 'Afghanistan and Iran' total over printed grand total | 11.593 | 79.280 | 14.62 | as printed: 11.593 / 79.280 |
| A | A1 | Recomputed column sum (rows add to 11.493, not 11.593) | 11.493 | 79.280 | 14.50 | other columns recompute exactly: [1.604, 59.898, 4.736, 1.549]; grand total of row totals 79.28 |
| B | B1 | Afghanistan only, Iran at most Atrek (A2) | 11.372 | 79.280 | 14.34 | upper bound on the Afghan part of the column |
| B | B2 | Afghanistan only, Iran = Atrek + all Tedjen (A2) | 10.811 | 79.280 | 13.64 | lower bound |
| B | B3 | Drop Murgab, Tedjen, Atrek (never reach the Amu; removes all Iranian flow) | 9.943 | 76.181 | 13.05 | removes 1.550 from Afghan+Iran column and 3.099 from total |
| B | B4 | Also drop Zeravshan and Kashkadarya (no longer reach the Amu) | 9.943 | 69.812 | 14.24 | Amu-reaching rows only, blind Afghan rivers still inside 'Rivers of Afghanistan' |
| B | B5 (Pyatigorsky 1978) | Also remove Afghan blind rivers from 'Rivers of Afghanistan' (A3; Ahmad & Wasiq 2004 Table 6) | 7.895 | 67.764 | 11.65 | blind rivers 2.048 km3 |
| B | B5 (Shultz) | Also remove Afghan blind rivers from 'Rivers of Afghanistan' (A3; Ahmad & Wasiq 2004 Table 6) | 7.791 | 67.660 | 11.51 | blind rivers 2.152 km3 |
| C | C1 | Gauged Kokcha (Khojaghar) + Kunduz (Kulukh Tepa), observed, 1964-78 | 9.46-9.62 |  |  | already depleted by Afghan use above the gauges |
| C | C2 | Room left in Sokolov's Afghan Amu-reaching volume for the ungauged Afghan Panj bank (blind rivers not in 6.743) | 0.32-0.48 |  |  | 9.943 minus gauged Kokcha + Kunduz |
| C | C3 | Same, if 6.743 includes the blind rivers (A3) | -1.83--1.57 |  |  | negative = table total is below the gauged Kokcha + Kunduz alone |
| C | C4 | Reading R2 check: if the Kokcha sat in 'Rivers of Afghanistan', Kunduz+blind rivers would get | 0.49-0.63 |  |  | vs Kunduz at its mouth alone 3.35-3.37; R2 is inconsistent with gauges, so the Kokcha is read as inside the Pyandj row (R1) |
| C | C5 | Sokolov's Afghan credit for the whole Panj vs the gauged Kokcha alone | 3.200 vs 6.11-6.25 |  |  | Afghan share of the Panj row: 9.33% |
| C | C6 | FAO (2012): room in 11.70 km3 for the ungauged Afghan Panj bank after gauged Kokcha + Kunduz | 2.08-2.24 |  |  | assumes 11.70 contains the Kokcha and Kunduz (A4) |
| D | D-B3-0 | Sokolov split (Afghan Panj 3.200): Amu-reaching rows incl. Zeravshan/Kashkadarya, blind rivers kept (B3 basis) | 9.943 | 76.181 | 13.05 |  |
| D | D-B3-K | Kokcha only on Afghan bank (gauge minimum): Amu-reaching rows incl. Zeravshan/Kashkadarya, blind rivers kept (B3 basis) | 12.853 | 76.181 | 16.87 | ungauged Afghan Panj bank set to zero |
| D | D-B3-low | This study's split, f=0.3: Amu-reaching rows incl. Zeravshan/Kashkadarya, blind rivers kept (B3 basis) | 21.307 | 76.181 | 27.97 | Afghan Panj part 14.564 km3 = 42.5% of the Panj |
| D | D-B3-median | This study's split, f=0.36: Amu-reaching rows incl. Zeravshan/Kashkadarya, blind rivers kept (B3 basis) | 22.997 | 76.181 | 30.19 | Afghan Panj part 16.254 km3 = 47.4% of the Panj |
| D | D-B3-high | This study's split, f=0.51: Amu-reaching rows incl. Zeravshan/Kashkadarya, blind rivers kept (B3 basis) | 27.224 | 76.181 | 35.74 | Afghan Panj part 20.481 km3 = 59.7% of the Panj |
| D | D-B4-0 | Sokolov split (Afghan Panj 3.200): Amu-reaching rows only (B4 basis) | 9.943 | 69.812 | 14.24 |  |
| D | D-B4-K | Kokcha only on Afghan bank (gauge minimum): Amu-reaching rows only (B4 basis) | 12.853 | 69.812 | 18.41 | ungauged Afghan Panj bank set to zero |
| D | D-B4-low | This study's split, f=0.3: Amu-reaching rows only (B4 basis) | 21.307 | 69.812 | 30.52 | Afghan Panj part 14.564 km3 = 42.5% of the Panj |
| D | D-B4-median | This study's split, f=0.36: Amu-reaching rows only (B4 basis) | 22.997 | 69.812 | 32.94 | Afghan Panj part 16.254 km3 = 47.4% of the Panj |
| D | D-B4-high | This study's split, f=0.51: Amu-reaching rows only (B4 basis) | 27.224 | 69.812 | 39.00 | Afghan Panj part 20.481 km3 = 59.7% of the Panj |
| D | D-B5-0 | Sokolov split (Afghan Panj 3.200): Amu-reaching rows, Afghan blind rivers removed (B5 basis, Shultz 2.152) | 7.791 | 67.660 | 11.51 |  |
| D | D-B5-K | Kokcha only on Afghan bank (gauge minimum): Amu-reaching rows, Afghan blind rivers removed (B5 basis, Shultz 2.152) | 10.701 | 67.660 | 15.82 | ungauged Afghan Panj bank set to zero |
| D | D-B5-low | This study's split, f=0.3: Amu-reaching rows, Afghan blind rivers removed (B5 basis, Shultz 2.152) | 19.155 | 67.660 | 28.31 | Afghan Panj part 14.564 km3 = 42.5% of the Panj |
| D | D-B5-median | This study's split, f=0.36: Amu-reaching rows, Afghan blind rivers removed (B5 basis, Shultz 2.152) | 20.845 | 67.660 | 30.81 | Afghan Panj part 16.254 km3 = 47.4% of the Panj |
| D | D-B5-high | This study's split, f=0.51: Amu-reaching rows, Afghan blind rivers removed (B5 basis, Shultz 2.152) | 25.072 | 67.660 | 37.06 | Afghan Panj part 20.481 km3 = 59.7% of the Panj |
| E | E1 | Dukhovny & Sokolov (2003) Table 2: Afghanistan alone | 14.500 | 79.280 | 18.29 | Iran 0.86 listed separately |
| E | E2 | Change 2000 -> 2003 tables (same 79.280 total) | AFG+IRN +3.867 |  |  | TJK -4.168; UZB +0.320 (= the 0.320 Tajik Surkhandarya entry moved to UZB); remaining TJK change -3.848. Reason not stated in the 2003 text. |
| E | E3 | Main Water Strategy Provisions 1996 (via Rakhimov & Kamolidinov 2014) | 6.180 | 78.460 | 7.88 |  |
| E | E4 | Kunduz + 'Rivers of North Afghanistan' in the 1984 river table | 5.490 |  |  | vs 6.18 credited to Afghanistan; Panj (33.4) has no country split in that table; TJK 62.90 - Vakhsh(20.22-1.90) - Kafirnigan 5.66 = 38.92 left for Panj + Tajik Zeravshan/Surkhan, i.e. consistent with the whole Panj credited to Tajikistan (inference, A6) |
| E | E5 | FAO 2012 with the Tajik Zeravshan (3.09) removed from the total | 11.700 | 75.370 | 15.52 | Zeravshan no longer reaches the Amu |
| E | E6 | CAWater-Info table1.pdf as printed | 10.814 | 74.220 | 14.57 | its rows sum to 10.864; Afghan Panj 3.300 of 33.381 |
