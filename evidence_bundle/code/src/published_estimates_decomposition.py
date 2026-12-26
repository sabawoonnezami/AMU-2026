"""Decompose the SIC ICWC (Sokolov, 2000) flow-formation table and related
published figures for Afghanistan's share of Amu Darya flow.

Every input is a printed number from a cited source, or a value from this
project's own derived files. Every assumption is labelled A1, A2, ... and is
listed in the output. Nothing here is fitted or tuned.

Outputs:
  data/processed/published_estimates_decomposition.csv
  logs/published_estimates_decomposition_run_log.md
Run: python src/published_estimates_decomposition.py
"""
from __future__ import annotations

import csv
import datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_CSV = ROOT / "data/processed/published_estimates_decomposition.csv"
OUT_LOG = ROOT / "logs/published_estimates_decomposition_run_log.md"

# ---------------------------------------------------------------------------
# 1. Sokolov (2000) table as printed on CAWater-Info
#    https://www.cawater-info.net/amudarya-knowledge-base/water_e.htm (English)
#    https://www.cawater-info.net/amudarya-knowledge-base/water.htm   (Russian)
#    Columns: KGZ, TJK, UZB, TKM, "Afghanistan and Iran", printed row total
# ---------------------------------------------------------------------------
SOKOLOV = {
    "Pyandj":                (0.000, 31.089, 0.000, 0.000, 3.200, 34.289),
    "Vakhsh":                (1.604, 18.400, 0.000, 0.000, 0.000, 20.004),
    "Kafirnigan":            (0.000, 5.452, 0.000, 0.000, 0.000, 5.452),
    "Surkhandarya":          (0.000, 0.320, 3.004, 0.000, 0.000, 3.324),
    "Kashkadarya":           (0.000, 0.000, 1.232, 0.000, 0.000, 1.232),
    "Zeravshan":             (0.000, 4.637, 0.500, 0.000, 0.000, 5.137),
    "Murgab":                (0.000, 0.000, 0.000, 0.868, 0.868, 1.736),
    "Tedjen":                (0.000, 0.000, 0.000, 0.560, 0.561, 1.121),
    "Atrek":                 (0.000, 0.000, 0.000, 0.121, 0.121, 0.242),
    "Rivers of Afghanistan": (0.000, 0.000, 0.000, 0.000, 6.743, 6.743),
}
SOKOLOV_PRINTED_COL_TOTALS = (1.604, 59.898, 4.736, 1.549, 11.593, 79.280)
SOKOLOV_PRINTED_PCT = (2.0, 75.6, 6.0, 1.9, 14.5, 100.0)
AFG = 4  # index of the "Afghanistan and Iran" column

# Rows that never reach the Amu Darya (Murgab, Tedjen terminate in the
# Karakum; the Atrek drains to the Caspian) - CAWater-Info Russian page lists
# all three, plus Zeravshan, Kashkadarya and the northern Afghan rivers, as
# "Greater Amu Darya" rivers that have lost hydrological connection.
NON_AMU_ROWS = ["Murgab", "Tedjen", "Atrek"]
NO_LONGER_REACHING_ROWS = ["Zeravshan", "Kashkadarya"]

# ---------------------------------------------------------------------------
# 2. Observed flows (this project's derived files)
#    data/derived/grdc_afghan_contribution.csv, PERIOD-MEAN 1965-1977 row
#    reports/validation_screening.md section 5 (USGS-era means)
# ---------------------------------------------------------------------------
KOKCHA_OBS = (6.11, 6.25)          # GRDC 1965-77 (n=13) .. USGS DS 529 1964-78
KUNDUZ_MOUTH_OBS = (3.35, 3.37)    # Kulukh Tepa: validation 1966-78 .. GRDC 1965-77
PANJ_FRACTION = {"low": 0.30, "median": 0.36, "high": 0.51}  # paper sec. 4.2, 12 proxies

# ---------------------------------------------------------------------------
# 3. Afghan "blind" (local) rivers that do not reach the Amu:
#    Ahmad & Wasiq (2004), Table 6, p. 11 (citing ICWC, Tashkent): Shultz 2.152,
#    Master Plan 1967 2.069, Pyatigorsky 1978 2.0484 km3/yr.
# ---------------------------------------------------------------------------
BLIND_RIVERS = (2.0484, 2.152)

# ---------------------------------------------------------------------------
# 4. Other tables used for consistency checks
# ---------------------------------------------------------------------------
# Dukhovny & Sokolov (2003), UNESCO PCCP, Table 2, p. 3 - Amu Darya column
PCCP_2003 = {"KGZ": 1.604, "TJK": 55.73, "TKM": 1.53, "UZB": 5.056, "AFG": 14.50, "IRN": 0.86, "TOTAL": 79.280}
# Main Water Strategy Provisions (1996) via Rakhimov & Kamolidinov (2014), Table 2, p. 162
MAIN_PROVISIONS_1996 = {"KGZ": 1.90, "TJK": 62.90, "TKM_IRN": 2.78, "UZB": 4.70, "AFG": 6.18, "TOTAL": 78.46}
# Same paper, Table 1, p. 161 (USSR Ministry of Land Reclamation, 1984): river totals
USSR_1984_RIVERS = {"Panj": 33.4, "Vakhsh": 20.22, "Kunduz": 3.48, "Kafirnigan": 5.66,
                    "Surkhan Darya": 3.91, "Sherabad": 0.23, "Kashka Darya": 1.41,
                    "Zeravshan": 5.3, "Rivers of North Afghanistan": 2.01,
                    "Rivers of Turkmenistan": 2.79, "TOTAL": 78.41}
# FAO (2012) AQUASTAT, p. 5 and Table 3, p. 6
FAO_2012 = {"KGZ": 1.93, "TJK": 59.45, "UZB": 4.70, "AFG": 11.70, "TKM": 0.68, "TOTAL": 78.46,
            "TJK_Zeravshan": 3.09, "AFG_northern_excluded": 1.9}
# CAWater-Info table1.pdf (undated, unattributed on the page)
CAWATER_TABLE1 = {"Pyandj_TJK": 30.081, "Pyandj_AFG_IRN": 3.300, "AFG_IRN_printed": 10.814,
                  "TOTAL": 74.22, "rows_AFG_IRN": (3.300, 0.771, 0.489, 0.137, 6.167)}

rows: list[dict] = []
assumptions: list[str] = []


def add(block, step, desc, afg, total, note=""):
    rows.append({
        "block": block, "step": step, "description": desc,
        "afghan_km3": f"{afg:.3f}" if isinstance(afg, float) else afg,
        "total_km3": f"{total:.3f}" if isinstance(total, float) else total,
        "afghan_share_pct": f"{100*afg/total:.2f}" if isinstance(afg, float) and isinstance(total, float) else "",
        "note": note,
    })


def rng(a, b):
    return f"{min(a, b):.2f}-{max(a, b):.2f}"


# --- Block A: arithmetic check of the printed table ------------------------
col_sums = [round(sum(v[i] for v in SOKOLOV.values()), 3) for i in range(6)]
row_check = {k: round(sum(v[:5]) - v[5], 3) for k, v in SOKOLOV.items()}
afg_col = col_sums[AFG]
grand = col_sums[5]
add("A", "A0", "Printed 'Afghanistan and Iran' total over printed grand total", SOKOLOV_PRINTED_COL_TOTALS[AFG], SOKOLOV_PRINTED_COL_TOTALS[5],
    "as printed: 11.593 / 79.280")
add("A", "A1", "Recomputed column sum (rows add to 11.493, not 11.593)", afg_col, grand,
    f"other columns recompute exactly: {col_sums[:4]}; grand total of row totals {grand}")

# --- Block B: Iran and non-Amu rivers --------------------------------------
iran_min = SOKOLOV["Atrek"][AFG]                       # A2
iran_max = SOKOLOV["Atrek"][AFG] + SOKOLOV["Tedjen"][AFG]
assumptions.append("A1  The 'Afghanistan and Iran' column is used with its recomputed sum (11.493); the printed 11.593 is treated as a typographical slip because the grand total 79.280 only closes with 11.493.")
assumptions.append("A2  Iran's part of the column lies between the Atrek entry alone (0.121; Afghanistan has no Atrek catchment) and Atrek plus the whole Tedjen entry (0.682). The Murgab entry is treated as Afghan. The table does not state the split; Dukhovny & Sokolov (2003, Table 2) give Iran 0.86 km3 for the same 79.280 total.")
add("B", "B1", "Afghanistan only, Iran at most Atrek (A2)", afg_col - iran_min, grand, "upper bound on the Afghan part of the column")
add("B", "B2", "Afghanistan only, Iran = Atrek + all Tedjen (A2)", afg_col - iran_max, grand, "lower bound")
afg_nonamu = sum(SOKOLOV[r][AFG] for r in NON_AMU_ROWS)
tot_nonamu = sum(SOKOLOV[r][5] for r in NON_AMU_ROWS)
afg_B3 = afg_col - afg_nonamu
tot_B3 = grand - tot_nonamu
add("B", "B3", "Drop Murgab, Tedjen, Atrek (never reach the Amu; removes all Iranian flow)", afg_B3, tot_B3,
    f"removes {afg_nonamu:.3f} from Afghan+Iran column and {tot_nonamu:.3f} from total")
tot_B4 = tot_B3 - sum(SOKOLOV[r][5] for r in NO_LONGER_REACHING_ROWS)
add("B", "B4", "Also drop Zeravshan and Kashkadarya (no longer reach the Amu)", afg_B3, tot_B4, "Amu-reaching rows only, blind Afghan rivers still inside 'Rivers of Afghanistan'")
assumptions.append("A3  'Rivers of Afghanistan' (6.743) is taken to contain the Kunduz and the northern blind rivers (Balkh, Khulm, Sarepul, Shirintagab), because the table has no separate row for any of them and the Russian page names the blind rivers as part of the Greater Amu basin. The table does not list its contents.")
for lab, b in (("Pyatigorsky 1978", BLIND_RIVERS[0]), ("Shultz", BLIND_RIVERS[1])):
    add("B", f"B5 ({lab})", "Also remove Afghan blind rivers from 'Rivers of Afghanistan' (A3; Ahmad & Wasiq 2004 Table 6)", afg_B3 - b, tot_B4 - b, f"blind rivers {b:.3f} km3")

# --- Block C: gauge consistency of the Afghan Amu-reaching volume -----------
gauged_lo = KOKCHA_OBS[0] + KUNDUZ_MOUTH_OBS[0]
gauged_hi = KOKCHA_OBS[1] + KUNDUZ_MOUTH_OBS[1]
room_B3 = (afg_B3 - gauged_hi, afg_B3 - gauged_lo)
room_B5 = (afg_B3 - BLIND_RIVERS[1] - gauged_hi, afg_B3 - BLIND_RIVERS[0] - gauged_lo)
add("C", "C1", "Gauged Kokcha (Khojaghar) + Kunduz (Kulukh Tepa), observed, 1964-78", f"{gauged_lo:.2f}-{gauged_hi:.2f}", "", "already depleted by Afghan use above the gauges")
add("C", "C2", "Room left in Sokolov's Afghan Amu-reaching volume for the ungauged Afghan Panj bank (blind rivers not in 6.743)", f"{rng(*room_B3)}", "", "9.943 minus gauged Kokcha + Kunduz")
add("C", "C3", "Same, if 6.743 includes the blind rivers (A3)", f"{rng(*room_B5)}", "", "negative = table total is below the gauged Kokcha + Kunduz alone")
add("C", "C4", "Reading R2 check: if the Kokcha sat in 'Rivers of Afghanistan', Kunduz+blind rivers would get", f"{rng(6.743-KOKCHA_OBS[1], 6.743-KOKCHA_OBS[0])}", "", "vs Kunduz at its mouth alone 3.35-3.37; R2 is inconsistent with gauges, so the Kokcha is read as inside the Pyandj row (R1)")
# Sokolov's Afghan credit within the Panj vs gauged Kokcha
add("C", "C5", "Sokolov's Afghan credit for the whole Panj vs the gauged Kokcha alone", f"3.200 vs {KOKCHA_OBS[0]:.2f}-{KOKCHA_OBS[1]:.2f}", "",
    f"Afghan share of the Panj row: {100*3.2/34.289:.2f}%")
# FAO 2012 bound
fao_room = (FAO_2012["AFG"] - gauged_hi, FAO_2012["AFG"] - gauged_lo)
add("C", "C6", "FAO (2012): room in 11.70 km3 for the ungauged Afghan Panj bank after gauged Kokcha + Kunduz", f"{rng(*fao_room)}", "", "assumes 11.70 contains the Kokcha and Kunduz (A4)")
assumptions.append("A4  FAO's 11.70 km3 is assumed to include the Kokcha and Kunduz, since they are Afghanistan's principal Amu-reaching rivers; FAO does not list its components.")

# --- Block D: change only the Panj split ------------------------------------
assumptions.append("A5  In block D every number in Sokolov's table is held fixed except the split of the Pyandj row (34.289) between banks. The Afghan part becomes Kokcha (observed) + f x (34.289 - Kokcha), f = 0.30/0.36/0.51 from the paper's 12 proxies (section 4.2). Kokcha = 6.11 km3 (GRDC 1965-77).")
panj = SOKOLOV["Pyandj"][5]
kok = KOKCHA_OBS[0]
base_afg_amu = afg_B3 - 3.200          # Rivers of Afghanistan only (6.743)
for basis, afg_rest, total, lab in (
    ("D-B3", base_afg_amu, tot_B3, "Amu-reaching rows incl. Zeravshan/Kashkadarya, blind rivers kept (B3 basis)"),
    ("D-B4", base_afg_amu, tot_B4, "Amu-reaching rows only (B4 basis)"),
    ("D-B5", base_afg_amu - BLIND_RIVERS[1], tot_B4 - BLIND_RIVERS[1], "Amu-reaching rows, Afghan blind rivers removed (B5 basis, Shultz 2.152)"),
):
    add("D", f"{basis}-0", f"Sokolov split (Afghan Panj 3.200): {lab}", afg_rest + 3.2, total, "")
    add("D", f"{basis}-K", f"Kokcha only on Afghan bank (gauge minimum): {lab}", afg_rest + kok, total, "ungauged Afghan Panj bank set to zero")
    for k, f in PANJ_FRACTION.items():
        afg_panj = kok + f * (panj - kok)
        add("D", f"{basis}-{k}", f"This study's split, f={f}: {lab}", afg_rest + afg_panj, total, f"Afghan Panj part {afg_panj:.3f} km3 = {100*afg_panj/panj:.1f}% of the Panj")

# --- Block E: other tables -------------------------------------------------
add("E", "E1", "Dukhovny & Sokolov (2003) Table 2: Afghanistan alone", PCCP_2003["AFG"], PCCP_2003["TOTAL"], "Iran 0.86 listed separately")
dT = PCCP_2003["TJK"] - SOKOLOV_PRINTED_COL_TOTALS[1]
dU = PCCP_2003["UZB"] - SOKOLOV_PRINTED_COL_TOTALS[2]
dA = PCCP_2003["AFG"] + PCCP_2003["IRN"] - afg_col
add("E", "E2", "Change 2000 -> 2003 tables (same 79.280 total)", f"AFG+IRN {dA:+.3f}", "", f"TJK {dT:+.3f}; UZB {dU:+.3f} (= the 0.320 Tajik Surkhandarya entry moved to UZB); remaining TJK change {dT+dU:+.3f}. Reason not stated in the 2003 text.")
add("E", "E3", "Main Water Strategy Provisions 1996 (via Rakhimov & Kamolidinov 2014)", MAIN_PROVISIONS_1996["AFG"], MAIN_PROVISIONS_1996["TOTAL"], "")
kun_nafg = USSR_1984_RIVERS["Kunduz"] + USSR_1984_RIVERS["Rivers of North Afghanistan"]
add("E", "E4", "Kunduz + 'Rivers of North Afghanistan' in the 1984 river table", kun_nafg, "", f"vs 6.18 credited to Afghanistan; Panj (33.4) has no country split in that table; TJK 62.90 - Vakhsh(20.22-1.90) - Kafirnigan 5.66 = {62.90-(20.22-1.90)-5.66:.2f} left for Panj + Tajik Zeravshan/Surkhan, i.e. consistent with the whole Panj credited to Tajikistan (inference, A6)")
assumptions.append("A6  Block E4 assumes the Kyrgyz 1.90 in the 1996 table is all Vakhsh (Kyzyl-Suu) flow. The 1996 source itself was not seen; only its reproduction in Rakhimov & Kamolidinov (2014).")
add("E", "E5", "FAO 2012 with the Tajik Zeravshan (3.09) removed from the total", FAO_2012["AFG"], FAO_2012["TOTAL"] - FAO_2012["TJK_Zeravshan"], "Zeravshan no longer reaches the Amu")
add("E", "E6", "CAWater-Info table1.pdf as printed", CAWATER_TABLE1["AFG_IRN_printed"], CAWATER_TABLE1["TOTAL"], f"its rows sum to {sum(CAWATER_TABLE1['rows_AFG_IRN']):.3f}; Afghan Panj 3.300 of 33.381")

OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
with OUT_CSV.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)

lines = [f"# Published-estimates decomposition run log", "",
         f"Run: {dt.datetime.now().strftime('%d %B %Y %H:%M')} (Europe/London), script `src/published_estimates_decomposition.py`", "",
         "## Assumptions", ""] + [f"- {a}" for a in assumptions] + ["", "## Results", "",
         "| block | step | description | Afghan km3 | total km3 | share % | note |", "|---|---|---|---|---|---|---|"]
for r in rows:
    lines.append(f"| {r['block']} | {r['step']} | {r['description']} | {r['afghan_km3']} | {r['total_km3']} | {r['afghan_share_pct']} | {r['note']} |")
OUT_LOG.parent.mkdir(parents=True, exist_ok=True)
OUT_LOG.write_text("\n".join(lines) + "\n")
print("\n".join(lines))
print("row-total checks (sum of country cells minus printed row total):", row_check)
