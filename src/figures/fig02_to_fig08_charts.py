"""Figs 2-6 and 8: charts from the project's processed CSVs.

Fig. 2  Afghan share by product, uncorrected versus gauge-corrected.
Fig. 3  Published estimates of Afghanistan's share by year, coloured by transparency score.
Fig. 4  Water volumes compared: Afghan generation, Afghan use, Qosh Tepa design range, downstream intake and canal losses.
Fig. 5  Split-sample gauge skill (KGE) before and after correction, annual and monthly.
Fig. 6  Like-for-like comparison with Karim et al. (2024), 2008-2020.
Fig. 8  Qosh Tepa canal: digging visible by year and water visible by quarter (Sentinel-2).
Every plotted value is read from a CSV listed in the caption; derived values are simple sums or ratios of CSV values.
"""
import os, sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.cm import ScalarMappable

sys.path.insert(0, os.path.dirname(__file__))
from figstyle import apply_style, save, p, OI, NAVY, OUT

apply_style()


# ------------------------------------------------------------------ Fig. 2
def fig2():
    raw = pd.read_csv(p("data/processed/crosscheck/kerki_split_by_dataset_1991_2020_screening.csv"))
    raw = raw[raw.component == "AFG_exclBK"].set_index("dataset")
    cor = pd.read_csv(p("data/processed/r2/s1_reproduction_and_common_period.csv"))
    cor = cor[cor.period_label.str.startswith("nominal")]
    boot = pd.read_csv(p("data/processed/r2/item7_s1_bootstrap_intervals.csv"))
    steps = pd.read_csv(p("data/processed/crosscheck/afghan_share_ranges_screening.csv"))
    s1 = steps[steps.step.str.startswith("S1")].iloc[0]
    pooled = boot[boot.dataset.str.startswith("pooled")].iloc[0]

    order = ["ERA5-Land", "TerraClimate", "GLDAS-2.0", "GLDAS-2.1", "GLDAS-2.2 CLSM-DA", "FLDAS", "CHIRPS-MOD16", "CHIRPS-PML22"]
    label = {"CHIRPS-MOD16": "CHIRPS − MOD16", "CHIRPS-PML22": "CHIRPS − PML22"}
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    ax.axvspan(s1.min_pct, s1.max_pct, color=OI["sky"], alpha=0.22, zorder=0)
    ax.axvspan(pooled.share_p2_5, pooled.share_p97_5, facecolor="none", edgecolor=OI["blue"], hatch="////", linewidth=0.0, alpha=0.35, zorder=0)
    rows = []
    for i, ds in enumerate(order):
        y = len(order) - 1 - i
        rv = float(raw.loc[ds, "share_of_TOT_exclBK_pct"])
        yrs = str(raw.loc[ds, "years"]).split(" ")[0]
        c = cor[cor.dataset == ds]
        if len(c):
            xs = c.share.values
            ax.plot([rv, xs.min()], [y, y], color="#bbbbbb", lw=0.8, zorder=1)
            ax.plot([rv, xs.max()], [y, y], color="#bbbbbb", lw=0.8, zorder=1)
        ax.scatter([rv], [y], s=42, facecolor="white", edgecolor=OI["vermillion"], linewidth=1.4, zorder=3)
        ax.text(rv, y + 0.27, f"{rv:.1f}", ha="center", va="bottom", fontsize=6.6, color=OI["vermillion"])
        for _, r in c.iterrows():
            b = boot[(boot.dataset == ds) & (boot.variant == r.variant)].iloc[0]
            off = 0.0 if r.variant == "A" else -0.22
            ax.plot([b.share_p2_5, b.share_p97_5], [y + off, y + off], color=NAVY, lw=1.0, zorder=2)
            ax.scatter([r.share], [y + off], s=40, marker="D" if r.variant == "A" else "s", color=NAVY, zorder=4)
            side = 0.25 if r.variant == "A" else -0.40
            ax.text(r.share, y + side, f"{r.variant}: {r.share:.1f}", ha="center", va="bottom" if r.variant == "A" else "top", fontsize=6.4, color=NAVY)
            rows.append(dict(dataset=ds, years=yrs, raw_share_pct=round(rv, 2), variant=r.variant, corrected_share_pct=round(r.share, 2),
                             boot_p2_5=b.share_p2_5, boot_p97_5=b.share_p97_5))
        if not len(c):
            rows.append(dict(dataset=ds, years=yrs, raw_share_pct=round(rv, 2), variant="", corrected_share_pct=np.nan, boot_p2_5=np.nan, boot_p97_5=np.nan))
    ax.set_yticks(range(len(order)))
    ax.set_yticklabels([f"{label.get(d, d)}\n({str(raw.loc[d, 'years']).split(' ')[0]})" for d in order][::-1])
    ax.set_ylim(-0.7, len(order) - 0.3)
    ax.set_xlim(20, 64)
    ax.set_xlabel("Afghanistan's share of runoff generation above Kerki (%)")
    ax.grid(axis="x", color="#e3e3e3", lw=0.6)
    ax.set_axisbelow(True)
    handles = [
        Line2D([], [], marker="o", ls="none", markerfacecolor="white", markeredgecolor=OI["vermillion"], markeredgewidth=1.4, ms=7, label="Uncorrected product"),
        Line2D([], [], marker="D", ls="none", color=NAVY, ms=6, label="Gauge-corrected, variant A (Kunduz from headwater gauges)"),
        Line2D([], [], marker="s", ls="none", color=NAVY, ms=6, label="Gauge-corrected, variant B (Kunduz from mouth gauge)"),
        Line2D([], [], color=NAVY, lw=1.0, label="Bootstrap 95% interval of the corrected estimate"),
        Patch(facecolor=OI["sky"], alpha=0.3, label=f"Corrected range, six estimates ({s1.min_pct:.1f}–{s1.max_pct:.1f}%)".replace("-", "–")),
        Patch(facecolor="white", edgecolor=OI["blue"], hatch="////", label=f"Pooled bootstrap 95% interval ({pooled.share_p2_5:.2f}–{pooled.share_p97_5:.2f}%)"),
    ]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, fontsize=6.8)
    ax.set_title("Afghanistan's share before and after correction against river gauges", loc="left")
    pd.DataFrame(rows).to_csv(os.path.join(OUT, "fig02_data.csv"), index=False)
    save(fig, "fig02_afghan_share_raw_vs_corrected")


# ------------------------------------------------------------------ Fig. 3
# Values transcribed from reports/drafts/research_paper_draft.md Table 1a and
# reports/published_estimates_comparison.md (global literature search additions, 30 December 2026).
# share = stated percentage; volume-only figures are converted ONLY with a total stated by the same source.
PUB = [
    # key, short label, year, lo, hi, kind, score, note
    ("N92", "Nathan & Berger 1992", 1992, 25, 30, "share", 0.5, ""),
    ("MP96", "Main Provisions 1996", 1996, 7.88, 7.88, "share", 0.0, ""),
    ("S00", "Sokolov 2000 (Afgh. and Iran)", 2000, 14.62, 14.62, "share", 0.5, ""),
    ("DS03", "Dukhovny & Sokolov 2003", 2003, 18.29, 18.29, "share", 0.5, ""),
    ("AW04", "Ahmad & Wasiq 2004", 2004, 16.0, 22.7, "share", 4.5, "12–17 of ~75 km³"),
    ("M05", "Micklin 2005", 2005, 8, 8, "share", 0.5, ""),
    ("N05", "Nasyrov 2005", 2005, 10, 10, "share", 0.0, ""),
    ("GA08", "Govt of Afghanistan c. 2008", 2008, 30, 30, "share", 0.0, ""),
    ("KS10", "Klemm & Shobair 2010", 2010, 27.5, 27.5, "share", 0.5, ""),
    ("U11", "UNEP/GRID/Zoï 2011", 2011, 6, 17, "volume", 0.5, "km³; no total stated"),
    ("C11", "SIC ICWC/CAREWIB 2011", 2011, 13.25, 18, "volume", 0.5, "km³; no total stated"),
    ("F12", "FAO AQUASTAT 2012", 2012, 14.91, 14.91, "share", 0.0, ""),
    ("PB12", "CAWater-Info brief (2012)", 2012, 21.5, 21.5, "share", 0.0, ""),
    ("P14", "Pöyry/World Bank 2014", 2014, 7, 8, "share", 0.5, ""),
    ("Z17", "Zhupankhan et al. 2017", 2017, 27.5, 27.5, "share", 0.5, ""),
    ("O20", "OECD 2020", 2020, 13, 20, "volume", 0.5, "km³; no total stated"),
    ("R21", "Rahmatzai 2021 (abstract)", 2021, 30, 30, "share", 0.0, ""),
    ("H23", "hydrosolutions 2023", 2023, 14.9 / 70 * 100, 14.9 / 50.7 * 100, "share", 0.0, "14.9 km³: ~21% of a normal ~70 km³ year; ~30% of drought 50.7 km³"),
    ("T23", "Taraky 2023", 2023, 19, 19, "volume", 0.5, "km³; no total stated"),
    ("K24", "Karim et al. 2024 (Panj–Amu)", 2024, 37.5, 37.5, "share", 5.0, ""),
    ("M24", "Mohseni 2024", 2024, 14, 27.5, "share", 0.5, "~14% in text; 27.5% in table"),
    ("I25", "Ibragimova 2025", 2025, 30, 30, "share", 0.0, ""),
    ("H26", "Hussain 2026", 2026, 23, 23, "share", 0.0, ""),
]
SIRO = ("Sirozhiddinov 2015 (Panj only)", 2015, 35.4, 4.0)
CMAP = LinearSegmentedColormap.from_list("oi", ["#d9d9d9", "#56B4E9", "#0072B2", "#17324F"])


def fig3():
    fig = plt.figure(figsize=(7.6, 6.4))
    gs = fig.add_gridspec(2, 2, width_ratios=[3.3, 1.55], height_ratios=[3.0, 1.05], wspace=0.04, hspace=0.12)
    ax = fig.add_subplot(gs[0, 0])
    bx = fig.add_subplot(gs[1, 0], sharex=ax)
    tx = fig.add_subplot(gs[:, 1]); tx.axis("off")
    norm = Normalize(0, 7)
    recs = []
    n = 0
    key_lines = []
    for key, lab, yr, lo, hi, kind, score, note in PUB:
        n += 1
        recs.append(dict(no=n, key=key, label=lab, year=yr, low=round(lo, 2), high=round(hi, 2), unit="%" if kind == "share" else "km3/yr", score=score, note=note))
        col = CMAP(norm(score))
        tgt = ax if kind == "share" else bx
        if hi > lo:
            tgt.plot([yr, yr], [lo, hi], color=col, lw=3.2, solid_capstyle="round", zorder=3)
            tgt.plot([yr - 0.35, yr + 0.35], [lo, lo], color=col, lw=1.0, zorder=3)
            tgt.plot([yr - 0.35, yr + 0.35], [hi, hi], color=col, lw=1.0, zorder=3)
        tgt.scatter([yr], [(lo + hi) / 2] if kind == "share" else [(lo + hi) / 2], s=78, marker="o" if kind == "share" else "s",
                    color=col, edgecolor="#333333", linewidth=0.6, zorder=4)
        tcol = "white" if score >= 3.5 else "#111111"
        tgt.text(yr, (lo + hi) / 2, str(n), ha="center", va="center", fontsize=5.8, color=tcol, zorder=5, fontweight="bold")
        val = (f"{lo:g}%" if lo == hi else f"{lo:g}–{hi:g}%") if kind == "share" else (f"{lo:g}" if lo == hi else f"{lo:g}–{hi:g}") + " km³"
        if key == "H23":
            val = "14.9 km³ (~21% normal; ~30% drought)"
        if key == "M24":
            val = "~14% text; 27.5% table"
        if key == "AW04":
            val = "16.0–22.7% (~12–17 of ~75 km³)"
        key_lines.append((n, lab, val, score, col, kind))
    # Sirozhiddinov, Panj only
    n += 1
    lab, yr, v, score = SIRO
    ax.scatter([yr], [v], s=170, marker="*", color=CMAP(norm(score)), edgecolor=OI["vermillion"], linewidth=0.9, zorder=5)
    ax.text(yr, v, str(n), ha="center", va="center", fontsize=4.8, color="white", zorder=6, fontweight="bold")
    key_lines.append((n, lab, "35.4% of the Panj (not of the Amu)", score, CMAP(norm(score)), "panj"))
    recs.append(dict(no=n, key="S15", label=lab, year=yr, low=v, high=v, unit="% of Panj", score=score, note="Panj only"))
    # this study
    steps = pd.read_csv(p("data/processed/crosscheck/afghan_share_ranges_screening.csv"))
    s1 = steps[steps.step.str.startswith("S1")].iloc[0]
    ax.plot([2027.0, 2027.0], [s1.min_pct, s1.max_pct], color=OI["vermillion"], lw=5.5, solid_capstyle="butt", zorder=5)
    ax.annotate(f"This study\n{s1.min_pct:.1f}–{s1.max_pct:.1f}%\nscore 7 of 7", (2027.0, s1.max_pct), xytext=(0, 5), textcoords="offset points",
                fontsize=6.6, ha="center", va="bottom", color=OI["vermillion"], fontweight="bold")
    ax.axhspan(s1.min_pct, s1.max_pct, color=OI["vermillion"], alpha=0.08, zorder=0)
    recs.append(dict(no="", key="THIS", label="This study", year=2026, low=s1.min_pct, high=s1.max_pct, unit="%", score=7.0, note=""))
    bx.axhspan(s1.min_afg_km3, s1.max_afg_km3, color=OI["vermillion"], alpha=0.10, zorder=0)
    bx.text(1991.2, (s1.min_afg_km3 + s1.max_afg_km3) / 2, f"This study\n{s1.min_afg_km3:.1f}–{s1.max_afg_km3:.1f}", fontsize=6.0, color=OI["vermillion"], va="center")
    ax.set_ylim(3, 44)
    bx.set_ylim(3, 26)
    ax.set_xlim(1990.5, 2029.3)
    ax.set_ylabel("Afghanistan's share (%)")
    bx.set_ylabel("Volume (km³/yr)")
    bx.set_xlabel("Year of publication")
    bx.set_title("Estimates given only as a volume (no total stated by the source)", loc="left", fontsize=7.2, fontweight="normal")
    for a in (ax, bx):
        a.grid(axis="y", color="#e6e6e6", lw=0.6)
        a.set_axisbelow(True)
    ax.set_title("Published estimates of Afghanistan's share,\nby year and transparency score", loc="left")
    plt.setp(ax.get_xticklabels(), visible=False)
    # key
    tx.set_xlim(0, 1); tx.set_ylim(0, 1)
    tx.text(0.0, 1.0, "Key (number on chart)", fontsize=7.4, fontweight="bold", va="top")
    tx.text(0.99, 0.965, "Score", fontsize=6.2, va="top", ha="right", color="#333333")
    y = 0.94
    dy = 0.0365
    for no, lab, val, score, col, kind in key_lines:
        tx.scatter([0.035], [y - 0.008], s=70 if kind != "panj" else 110, marker="*" if kind == "panj" else ("s" if kind == "volume" else "o"),
                   color=col, edgecolor=OI["vermillion"] if kind == "panj" else "#333333", linewidth=0.5)
        tx.text(0.035, y - 0.008, str(no), ha="center", va="center", fontsize=4.6, color="white" if score >= 3.5 else "#111111", fontweight="bold")
        tx.text(0.09, y, lab, fontsize=5.9, va="top")
        tx.text(0.09, y - 0.0155, val, fontsize=5.5, va="top", color="#444444")
        tx.text(0.99, y - 0.006, f"{score:g}", fontsize=6.0, va="top", ha="right")
        y -= dy
    y -= 0.012
    tx.plot([0.015, 0.055], [y - 0.004, y - 0.004], color=OI["vermillion"], lw=4)
    tx.text(0.09, y + 0.004, f"This study, {s1.min_pct:.1f}–{s1.max_pct:.1f}%", fontsize=6.0, va="top", fontweight="bold", color=OI["vermillion"])
    tx.text(0.99, y + 0.004, "7", fontsize=6.2, va="top", ha="right", fontweight="bold", color=OI["vermillion"])
    y -= 0.024
    tx.text(0.0, y, "Colour = score on seven criteria\n(0 = light, 7 = dark). Squares = volume\nonly; star = Panj only.", fontsize=5.6, va="top", color="#333333")
    sm = ScalarMappable(norm=norm, cmap=CMAP)
    pd.DataFrame(recs).to_csv(os.path.join(OUT, "fig03_data.csv"), index=False)
    save(fig, "fig03_published_estimates_by_year_and_score")


# ------------------------------------------------------------------ Fig. 4
def fig4():
    steps = pd.read_csv(p("data/processed/crosscheck/afghan_share_ranges_screening.csv"))
    s1 = steps[steps.step.str.startswith("S1")].iloc[0]
    use = pd.read_csv(p("data/processed/addon/afghan_use_vs_contribution.csv"))
    eff = pd.read_csv(p("data/processed/efficiency/efficiency_figures.csv")).set_index("id")
    qt = eff.loc[["Q01", "Q04"]]
    gen = (s1.min_afg_km3, s1.max_afg_km3)
    src = pd.read_csv(p("data/processed/addon/afghan_use_sources.csv"))
    use_lo = float(src[src.source.str.startswith("Protocol 566")].value.iloc[0])
    sat = use[use.iloc[:, 0].str.contains("13,000")].iloc[0, 1]
    use_hi = float(sat)
    qt_lo, qt_hi = float(qt.loc["Q01", "value_low"]), float(qt.loc["Q04", "value_low"])
    down = float(eff.loc["F23", "value_low"]) + float(eff.loc["F24", "value_low"])
    import re
    f08 = re.search(r"Losses ([0-9.]+)", str(eff.loc["F08", "notes"])).group(1)
    f10 = re.search(r"losses ([0-9.]+)", str(eff.loc["F10", "source"])).group(1)
    losses = float(eff.loc["F02", "value_low"]) + float(f08) + float(f10)
    items = [
        ("Afghanistan: water generated\n(gauge-corrected, above Kerki)", gen[0], gen[1], OI["blue"]),
        ("Afghanistan: water withdrawn now\n(Protocol 566 assumption to satellite-based gross)", use_lo, use_hi, OI["sky"]),
        ("Qosh Tepa canal: design diversion\n(low case to full development)", qt_lo, qt_hi, OI["vermillion"]),
        ("Uzbekistan + Turkmenistan:\nintake from the Amu Darya (2010–2015)", down, down, OI["orange"]),
        ("Losses in the three largest\ndownstream main canals (2010–2015)", losses, losses, OI["purple"]),
    ]
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    for i, (lab, lo, hi, col) in enumerate(items):
        y = len(items) - 1 - i
        if hi > lo:
            ax.barh(y, hi - lo, left=lo, height=0.58, color=col, edgecolor="#333333", linewidth=0.5, zorder=3)
            ax.plot([lo, lo], [y - 0.29, y + 0.29], color="#333333", lw=0.6)
            ax.text(hi + 0.6, y, f"{lo:.1f}–{hi:.1f}" if hi - lo > 0.2 else f"{lo:.1f}–{hi:.2f}", va="center", fontsize=7.5)
        else:
            ax.barh(y, lo, height=0.58, color=col, edgecolor="#333333", linewidth=0.5, zorder=3)
            ax.text(lo + 0.6, y, f"{lo:.1f}", va="center", fontsize=7.5)
    ax.set_yticks(range(len(items)))
    ax.set_yticklabels([it[0] for it in items][::-1], fontsize=7.4)
    ax.set_xlabel("Volume (km³ per year)")
    ax.set_xlim(0, 46)
    ax.grid(axis="x", color="#e6e6e6", lw=0.6)
    ax.set_axisbelow(True)
    ax.set_title("Water Afghanistan generates, water it uses, and downstream withdrawals", loc="left")
    pd.DataFrame([dict(item=i[0].replace("\n", " "), low=round(i[1], 3), high=round(i[2], 3)) for i in items]).to_csv(os.path.join(OUT, "fig04_data.csv"), index=False)
    save(fig, "fig04_water_volumes_compared")
    print("fig4 values", gen, (use_lo, use_hi), (qt_lo, qt_hi), down, losses)


# ------------------------------------------------------------------ Fig. 5
def fig5():
    s = pd.read_csv(p("data/processed/r2/split_sample_skill_summary.csv"))
    g = pd.read_csv(p("data/processed/r2/split_sample_skill_by_gauge.csv"))
    panels = [("ERA5-Land", "annual"), ("ERA5-Land", "monthly"), ("TerraClimate", "annual"), ("TerraClimate", "monthly"), ("GLDAS-2.0", "annual")]
    fig, axes = plt.subplots(1, 5, figsize=(7.6, 4.2), sharey=True, gridspec_kw=dict(wspace=0.12))
    rng = np.random.default_rng(7)
    for ax, (ds, ts) in zip(axes, panels):
        gg = g[(g.dataset == ds) & (g.timescale == ts)]
        for _, r in gg.iterrows():
            j = rng.uniform(-0.06, 0.06)
            ax.plot([0 + j, 1 + j], [r.kge_raw, r.kge_cor], color="#c8c8c8", lw=0.6, zorder=1)
            ax.scatter([0 + j], [r.kge_raw], s=9, color=OI["vermillion"], alpha=0.75, zorder=2, linewidth=0)
            ax.scatter([1 + j], [r.kge_cor], s=9, color=NAVY, alpha=0.75, zorder=2, linewidth=0)
        row = s[(s.dataset == ds) & (s.timescale == ts)].iloc[0]
        ax.plot([0, 1], [row.med_kge_raw, row.med_kge_cor], color="#111111", lw=1.8, zorder=3)
        ax.scatter([0], [row.med_kge_raw], marker="_", s=260, color="#111111", lw=2.2, zorder=4)
        ax.scatter([1], [row.med_kge_cor], marker="_", s=260, color="#111111", lw=2.2, zorder=4)
        ax.text(0, row.med_kge_raw - 0.12, f"{row.med_kge_raw:.2f}", ha="center", va="top", fontsize=6.6, fontweight="bold")
        ax.text(1, row.med_kge_cor + 0.08, f"{row.med_kge_cor:.2f}", ha="center", va="bottom", fontsize=6.6, fontweight="bold")
        ax.axhline(0, color="#999999", lw=0.6, ls=":")
        ax.set_xlim(-0.45, 1.45)
        ax.set_xticks([0, 1]); ax.set_xticklabels(["Before", "After"])
        ax.set_title(f"{ds}\n{ts}", fontsize=8)
    axes[0].set_ylabel("KGE (2012), out-of-sample")
    axes[0].set_ylim(-2.7, 1.1)
    handles = [
        Line2D([], [], color="#111111", lw=1.8, label="Median of 15 gauges"),
        Line2D([], [], marker="o", ls="none", color=OI["vermillion"], ms=4, label="One gauge, before correction"),
        Line2D([], [], marker="o", ls="none", color=NAVY, ms=4, label="One gauge, after correction"),
    ]
    fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.05), fontsize=7)
    fig.suptitle("Gauge skill before and after correction, tested on years not used to fit it", x=0.01, ha="left", fontsize=10, fontweight="bold")
    s.to_csv(os.path.join(OUT, "fig05_data.csv"), index=False)
    save(fig, "fig05_split_sample_kge")


# ------------------------------------------------------------------ Fig. 6
def fig6():
    k = pd.read_csv(p("data/processed/r2/karim_like_for_like_2008_2020.csv"))
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 4.2), gridspec_kw=dict(wspace=0.25))
    groups = [("Karim et al.\n(2024)", None), ("This study\nERA5-Land", "ERA5-Land"),
              ("This study\nTerraClimate", "TerraClimate"), ("This study\nGLDAS-2.0\n(2008–2014)", "GLDAS-2.0")]
    rows = []
    for ax, dom, noncol, totcol, sharecol, title in [
        (axes[0], "D1", "tjk_panj_km3", "d1_total_km3", "d1_afg_share_pct", "D1: Panj–Amu domain\n(Panj, Kokcha and Kunduz)"),
        (axes[1], "D2", "non_afg_kerki_km3", "d2_total_km3", "d2_afg_share_pct", "D2: upper Amu above Kerki\n(adds the Vakhsh and Kafirnigan)"),
    ]:
        for i, (lab, ds) in enumerate(groups):
            if ds is None:
                if dom == "D1":
                    afg, non, share = (16.0, 16.0), (26.7, 26.7), (37.5, 37.5)
                else:
                    afg, non, share = (16.0, 16.0), None, None
            else:
                sub = k[k.dataset == ds]
                afg = (sub.afg_km3.min(), sub.afg_km3.max())
                non = (sub[noncol].min(), sub[noncol].max())
                share = (sub[sharecol].min(), sub[sharecol].max())
            fmt = lambda t: f"{t[0]:.1f}" if abs(t[1] - t[0]) < 0.05 else f"{t[0]:.1f}–{t[1]:.1f}"
            rows.append(dict(domain=dom, group=lab.replace("\n", " "), afg_low=round(afg[0], 2), afg_high=round(afg[1], 2),
                             non_low=None if non is None else round(non[0], 2), non_high=None if non is None else round(non[1], 2),
                             share_low=None if share is None else round(share[0], 1), share_high=None if share is None else round(share[1], 1)))
            for xpos, t, col in [(i - 0.19, afg, OI["blue"]), (i + 0.19, non, OI["orange"])]:
                if t is None:
                    ax.text(xpos, 1.0, "not reported", ha="center", va="bottom", fontsize=6.0, color="#555555", rotation=90)
                    continue
                ax.bar(xpos, t[1], width=0.36, color=col, edgecolor="#333333", lw=0.5, zorder=3)
                if t[1] - t[0] >= 0.05:
                    ax.plot([xpos, xpos], [t[0], t[1]], color="#111111", lw=0.9, zorder=4)
                    ax.plot([xpos - 0.07, xpos + 0.07], [t[0], t[0]], color="#111111", lw=0.9, zorder=4)
                if dom == "D1":
                    ax.text(xpos, t[1] + 1.0, fmt(t), ha="center", va="bottom", fontsize=6.0, rotation=90)
                else:
                    ax.text(xpos, t[1] + 1.0, fmt(t), ha="center", va="bottom", fontsize=6.2)
            if share is None:
                st = "Afghan share\nnot reported"
            else:
                st = "Afghan share\n" + (f"{share[0]:.1f}%" if abs(share[1] - share[0]) < 0.05 else f"{share[0]:.1f}–{share[1]:.1f}%")
            ax.text(i, 67.5, st, ha="center", va="top", fontsize=6.4, color="#222222",
                    bbox=dict(boxstyle="round,pad=0.2", fc="#f4f4f4", ec="none"))
        ax.set_xticks(range(len(groups)))
        ax.set_xticklabels([g[0] for g in groups], fontsize=6.8)
        ax.set_ylim(0, 68)
        ax.set_title(title, fontsize=8.5)
        ax.grid(axis="y", color="#e6e6e6", lw=0.6)
        ax.set_axisbelow(True)
    axes[0].set_ylabel("Mean volume (km³ per year)")
    handles = [Patch(facecolor=OI["blue"], edgecolor="#333333", label="Afghan volume"),
               Patch(facecolor=OI["orange"], edgecolor="#333333", label="Non-Afghan volume (D1: Tajik bank of the Panj; D2: all non-Afghan area above Kerki)")]
    fig.legend(handles=handles, loc="lower center", ncol=1, bbox_to_anchor=(0.5, -0.08), fontsize=7)
    fig.suptitle("Like-for-like comparison with Karim et al. (2024), 2008–2020", x=0.01, ha="left", fontsize=10, fontweight="bold")
    pd.DataFrame(rows).to_csv(os.path.join(OUT, "fig06_data.csv"), index=False)
    save(fig, "fig06_karim_like_for_like")


# ------------------------------------------------------------------ Fig. 8
def fig8():
    py = pd.read_csv(p("data/processed/qosh_tepa/progress_by_year_narrow_screening.csv"))
    wq = pd.read_csv(p("data/processed/qosh_tepa/water_by_quarter_narrow_screening.csv"))
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.4, 3.5), gridspec_kw=dict(wspace=0.25))
    ax.bar(py.year - 0.2, py.flagged_km, width=0.4, color=NAVY, label="Canal-like trace in imagery", zorder=3)
    ax.bar(py.year + 0.2, py.placebo_flagged_km_mean_of_2, width=0.4, color=OI["vermillion"], label="Same test on empty ground", zorder=3)
    for _, r in py.iterrows():
        if r.year >= 2022:
            ax.text(r.year - 0.2, r.flagged_km + 3, f"{r.flagged_km:.1f}".replace(".0", ""), ha="center", fontsize=6.2)
    ax.set_ylim(0, 230)
    ax.axhline(228.7, color="#777777", lw=0.6, ls=":")
    ax.text(2016.6, 231, "228.7 km traced", fontsize=6.2, color="#555555")
    ax.set_ylabel("km (of 228.7 km traced)")
    ax.set_xlabel("Year")
    ax.set_title("A  Digging visible from space, by year", loc="left", fontsize=9)
    ax.legend(loc="upper left", fontsize=6.6)
    ax.grid(axis="y", color="#e6e6e6", lw=0.6); ax.set_axisbelow(True)
    wq = wq.copy()
    wq["t"] = wq.year + (wq.quarter - 1) / 4
    route = wq[wq.line == "route"]
    plac = wq[wq.line.str.startswith("placebo")].groupby("t", as_index=False).water_km.mean()
    bx.plot(route.t, route.water_km, "-o", ms=2.6, lw=1.0, color=OI["blue"], label="Water visible in canal")
    bx.plot(plac.t, plac.water_km, "-s", ms=2.2, lw=0.9, color=OI["vermillion"], label="Empty-ground control")
    bx.axhline(70, color="#777777", lw=0.6, ls=":")
    bx.text(2017.1, 71.5, "Water is seen only in the first 70 km", fontsize=6.2, color="#555555")
    bx.set_ylim(0, 82)
    bx.set_ylabel("km with water-like pixels")
    bx.set_xlabel("Quarter")
    bx.set_title("B  Water in the canal, by quarter", loc="left", fontsize=9)
    bx.legend(loc="upper left", fontsize=6.6)
    bx.texts[0].set_position((2017.1, 63.5))
    bx.grid(axis="y", color="#e6e6e6", lw=0.6); bx.set_axisbelow(True)
    fig.suptitle("Qosh Tepa canal: construction and water seen in Sentinel-2 imagery", x=0.01, ha="left", fontsize=10, fontweight="bold")
    save(fig, "fig08_qosh_tepa_timeline")


if __name__ == "__main__":
    fig2(); fig3(); fig4(); fig5(); fig6(); fig8()
