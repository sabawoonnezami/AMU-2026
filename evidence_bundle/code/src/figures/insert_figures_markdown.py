"""Insert publication figures with numbered captions and in-text callouts into the research paper
and the position paper (markdown sources). Idempotent: skips a figure that is already inserted."""

RP = "/workspace/AMU-2026/reports/drafts/research_paper_draft.md"
PP = "/workspace/AMU-2026/reports/drafts/position_paper_draft.md"
REL = "../../figures/final/"

CAP = {
1: ("fig01_study_area_map", "The Amu Darya basin above the Kerki gauge.",
    "Country parts of the Kerki catchment (LSIB 2017 boundaries; HydroBASINS level 8, Lehner & Grill, 2013), the Afghan and Tajik banks of the Panj, the main rivers (HydroRIVERS), the Kerki gauge and other key gauges used for the correction, and the traced Qosh Tepa centreline. The Balkh–Khulm area (hatched) does not reach the Amu Darya and is not counted. The inset shows where the catchment lies in Central Asia. Sources: data/processed/catchment_kerki_hybas8.geojson, country_parts_kerki_LSIB2017.geojson, addon/addon_regions.geojson, qosh_tepa/qosh_tepa_route_traced_screening.geojson, validation/station_inventory.csv and data/derived/grdc_station_inventory.csv; drawn by src/figures/fig01_fig07_maps.py."),
2: ("fig02_afghan_share_raw_vs_corrected", "Afghanistan's share of runoff generation above Kerki, before and after correction against river gauges.",
    "Open circles show each of the eight products uncorrected. Filled diamonds (variant A) and squares (variant B) show the three gauge-corrected products, with their bootstrap 95% intervals. The shaded band is the corrected range of 26.8–32.3%, and the hatched band is the pooled bootstrap 95% interval of 25.89–32.89%. Five products were not corrected because the gauges show that they miss much of the mountain runoff. Sources: data/processed/crosscheck/kerki_split_by_dataset_1991_2020_screening.csv, data/processed/r2/s1_reproduction_and_common_period.csv, data/processed/r2/item7_s1_bootstrap_intervals.csv and data/processed/crosscheck/afghan_share_ranges_screening.csv; drawn by src/figures/fig02_to_fig08_charts.py."),
3: ("fig03_published_estimates_by_year_and_score", "Published estimates of Afghanistan's share, by year of publication and transparency score.",
    "Each numbered point is one of the 24 earlier published estimates, coloured by its score on the seven transparency and verification criteria (0 = light, 7 = dark; Table 1a). Vertical bars show ranges. Four estimates give only a volume and state no total, so they are shown in the lower panel in km³/yr. Sirozhiddinov (2015) gives a share of the Panj only, not of the Amu Darya. This study (26.8–32.3%, score 7 of 7) is shown in orange. Sources: Table 1a and reports/published_estimates_comparison.md; plotted values in figures/final/fig03_data.csv; drawn by src/figures/fig02_to_fig08_charts.py."),
4: ("fig05_split_sample_kge", "Gauge skill before and after correction, tested on years not used to fit the correction.",
    "Kling–Gupta efficiency (KGE, 2012 form) at 15 core gauges, from a split-sample test in which the correction was fitted on one half of the years and tested on the other. Thin lines join each gauge before and after correction; the thick line is the median. Annual skill improves in every product, while monthly skill stays low because a constant multiplier cannot correct the timing of monthly flows. GLDAS-2.0 was available only as annual totals. Sources: data/processed/r2/split_sample_skill_summary.csv and data/processed/r2/split_sample_skill_by_gauge.csv; drawn by src/figures/fig02_to_fig08_charts.py."),
5: ("fig07_panj_banks_map", "The two banks of the Panj above Nizhniy Pyandzh.",
    "The Afghan bank of the Panj outside the Kokcha is ungauged; the Kokcha is gauged at Khojaghar. Dashed lines show the catchments above the upstream Panj gauges used for the reach check. Sources: the polygons built by src/r1_boundaries.py (as in figures/r1/r1_panj_banks_reaches.png), validation/station_catchments_hybas12*.geojson and HydroRIVERS; drawn by src/figures/fig01_fig07_maps.py."),
6: ("fig06_karim_like_for_like", "Like-for-like comparison with Karim et al. (2024) for 2008–2020.",
    "Afghan and non-Afghan volumes in the Panj–Amu domain (D1) and in the upper Amu above Kerki (D2). Bars show the top of each range and the black marks show the range across correction variants and Afghan boundaries. On the Afghan side the volumes are close; the difference in share comes mainly from the non-Afghan side, where Karim et al. (2024) model 26.7 km³/yr in D1 and do not report a D2 volume. GLDAS-2.0 covers 2008–2014. Source: data/processed/r2/karim_like_for_like_2008_2020.csv; drawn by src/figures/fig02_to_fig08_charts.py."),
7: ("fig04_water_volumes_compared", "Water Afghanistan generates, water it uses, and downstream withdrawals.",
    "Bars that do not start at zero show a range. Afghanistan generates 19.6–22.3 km³/yr above Kerki after gauge correction and withdraws an estimated 2.1–5.3 km³/yr. Published design estimates for Qosh Tepa run from 6.37 to 13.02 km³/yr. Uzbekistan and Turkmenistan together took about 39.5 km³/yr from the Amu Darya in 2010–2015, and losses in the three largest downstream main canals were about 4.7 km³/yr. Sources: data/processed/crosscheck/afghan_share_ranges_screening.csv, data/processed/addon/afghan_use_sources.csv, data/processed/addon/afghan_use_vs_contribution.csv and data/processed/efficiency/efficiency_figures.csv; plotted values in figures/final/fig04_data.csv; drawn by src/figures/fig02_to_fig08_charts.py."),
8: ("fig08_qosh_tepa_timeline", "Qosh Tepa canal: construction and water seen in Sentinel-2 imagery.",
    "(A) Length of the traced centreline with a canal-like signature, by year, beside the same test on empty ground. (B) Length of canal with water-like pixels, by quarter, beside the empty-ground control. Water has been seen only in the first 70 km. Sources: data/processed/qosh_tepa/progress_by_year_narrow_screening.csv and data/processed/qosh_tepa/water_by_quarter_narrow_screening.csv; drawn by src/figures/fig02_to_fig08_charts.py."),
9: ("fig09_qosh_tepa_before_after_panels", "Qosh Tepa canal: the same places in Sentinel-2 summer images, 2021, 2023 and 2025.",
    "Rows show the intake area, the spill site reported at km 75.6, km 150, and the western end of the traced canal at km 220. The canal appears as a dark line from 2023 at the intake and at km 150; at km 220 a faint line is visible in 2025. The dark patch north of the canal at km 75.6 in 2025 is the pond left after the November 2023 spill. Source: maps/qosh_tepa/qt_before_after_panels.png (Sentinel-2, Copernicus), relabelled by src/figures/fig09_qosh_tepa_panels.py."),
}

WIDTH = {1: "6.5in", 2: "6.3in", 3: "6.5in", 4: "6.5in", 5: "6.5in", 6: "6.4in", 7: "6.3in", 8: "6.5in", 9: "6.3in"}


def block(n, label=None):
    f, title, rest = CAP[n]
    lab = label or f"Figure {n}"
    return f"![]({REL}{f}.png)" + "{width=" + WIDTH[n] + "}\n\n" + f"**{lab}.** {title} {rest}\n"


def insert_after(text, anchor, addition, key):
    if key in text:
        return text
    i = text.find(anchor)
    if i < 0:
        raise SystemExit("anchor not found: " + anchor[:80])
    j = text.find("\n\n", i)
    if j < 0:
        j = len(text)
    return text[:j] + "\n\n" + addition + text[j:]


def rp():
    t = open(RP).read()
    if "**Figure 1.**" in t:
        print("RP already has figures"); return
    reps = [
        ("so we exclude them and report an Afghan contributing area of 121,023 km².", "so we exclude them and report an Afghan contributing area of 121,023 km² (Figure 1)."),
        ("Each cell records only what the source itself says. Where it says nothing, the cell reads \"not stated\".",
         "Each cell records only what the source itself says. Where it says nothing, the cell reads \"not stated\". Figure 3 shows the same 24 estimates by year of publication, coloured by score."),
        ("Uncorrected, the products put Afghanistan's share of generation above Kerki between 32.5% and 59.7% (Table 2).",
         "Uncorrected, the products put Afghanistan's share of generation above Kerki between 32.5% and 59.7% (Table 2; Figure 2)."),
        ("After correction, the three products converge for 1991–2020 (GLDAS-2.0: 1991–2014; Table 4, step S1).",
         "After correction, the three products converge for 1991–2020 (GLDAS-2.0: 1991–2014; Table 4, step S1; Figure 2)."),
        ("The Afghan Panj bank, the largest component, is ungauged.",
         "The Afghan Panj bank, the largest component, is ungauged (Figure 5)."),
        ("Three results stand out, including clear weaknesses of our approach.",
         "Three results stand out, including clear weaknesses of our approach (Figure 4)."),
        ("Two plain conclusions follow. First, on the **Afghan side**,",
         "Figure 6 shows this comparison. Two plain conclusions follow. First, on the **Afghan side**,"),
        ("Published estimates of Afghan withdrawals from Amu-feeding rivers are 2.1 km³/yr",
         "Figure 7 sets Afghan generation beside Afghan use, the Qosh Tepa design range and downstream withdrawals. Published estimates of Afghan withdrawals from Amu-feeding rivers are 2.1 km³/yr"),
        ("Canal-like signatures along the traced centreline grew from 18.5 km in 2022",
         "Figures 8 and 9 show the satellite record. Canal-like signatures along the traced centreline grew from 18.5 km in 2022"),
    ]
    for a, b in reps:
        if a not in t:
            raise SystemExit("RP callout anchor missing: " + a[:70])
        t = t.replace(a, b, 1)
    t = insert_after(t, "The HydroBASINS level-8 catchment above Kerki covers", block(1), "fig01_study_area_map")
    t = insert_after(t, "Figure 3 shows the same 24 estimates", block(3), "fig03_published_estimates")
    t = insert_after(t, "(Table 2; Figure 2).", block(2), "fig02_afghan_share")
    t = insert_after(t, "is ungauged (Figure 5).", block(5), "fig07_panj_banks_map")
    t = insert_after(t, "(Figure 4).", block(4), "fig05_split_sample_kge")
    t = insert_after(t, "Figure 6 shows this comparison.", block(6), "fig06_karim_like_for_like")
    t = insert_after(t, "Figure 7 sets Afghan generation", block(7), "fig04_water_volumes")
    t = insert_after(t, "Figures 8 and 9 show the satellite record.", block(8) + "\n" + block(9), "fig08_qosh_tepa_timeline")
    open(RP, "w").write(t)
    print("RP figures inserted")


def pp():
    t = open(PP).read()
    if "**Figure 1.**" in t:
        print("PP already has figures"); return
    reps = [
        ("The central question is which of these figures can be trusted for decisions about Afghanistan.",
         "The central question is which of these figures can be trusted for decisions about Afghanistan. Figure 1 shows the basin above Kerki, and Figure 2 shows the 24 earlier estimates by year and transparency score."),
        ("Afghanistan seeks only what it brings to the river:",
         "Figure 3 sets the water Afghanistan generates beside the water it uses and the withdrawals downstream. Afghanistan seeks only what it brings to the river:"),
        ("Open satellite imagery allows the canal to be tracked independently.",
         "Open satellite imagery allows the canal to be tracked independently (Figure 4)."),
    ]
    for a, b in reps:
        if a not in t:
            raise SystemExit("PP callout anchor missing: " + a[:70])
        t = t.replace(a, b, 1)
    t = insert_after(t, "Figure 1 shows the basin above Kerki", block(1, "Figure 1") + "\n" + block(3, "Figure 2"), "fig01_study_area_map")
    t = insert_after(t, "Figure 3 sets the water Afghanistan generates", block(7, "Figure 3"), "fig04_water_volumes")
    t = insert_after(t, "(Figure 4).", block(9, "Figure 4"), "fig09_qosh_tepa_before_after")
    open(PP, "w").write(t)
    print("PP figures inserted")


if __name__ == "__main__":
    rp(); pp()
