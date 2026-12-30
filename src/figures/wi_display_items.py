"""Water International display items: keep Tables 1 and 2 and the credibility table (renumbered
Table 3), move the withdrawal and allocation tables to the Supplementary Material (Tables S14 and S15),
and add captions for three separate figure files. Idempotent."""
import re, sys

SUB = "/workspace/amu_publication_prep/submission/"

FIGCAP = """**Figure 1.** The Amu Darya basin above the Kerki gauge. Country parts of the Kerki catchment (LSIB 2017 boundaries; HydroBASINS level 8, Lehner & Grill, 2013), the Afghan and Tajik banks of the Panj, the main rivers (HydroRIVERS), the Kerki gauge and other key gauges used for the correction, and the traced Qosh Tepa centreline. The Balkh–Khulm area (hatched) does not reach the Amu Darya and is not counted. The inset shows where the catchment lies in Central Asia.

**Figure 2.** Afghanistan's share of runoff generation above Kerki, before and after correction against river gauges. Open circles show each of the eight products uncorrected. Filled diamonds (variant A) and squares (variant B) show the three gauge-corrected products, with their bootstrap 95% intervals. The shaded band is the corrected range of 26.8–32.3%, and the hatched band is the pooled bootstrap 95% interval of 25.89–32.89%. Five products were not corrected because the gauges show that they miss much of the mountain runoff.

**Figure 3.** Published estimates of Afghanistan's share, by year of publication and transparency score. Each numbered point is one of the 24 earlier published estimates, coloured by its score on the seven transparency and verification criteria (0 = light, 7 = dark; Table 3). Vertical bars show ranges. Four estimates give only a volume and state no total, so they are shown in the lower panel in km³/yr. Sirozhiddinov (2015) gives a share of the Panj only, not of the Amu Darya. This study (26.8–32.3%, score 7 of 7) is shown in orange.
"""


def split_tables(t):
    i = t.index("\n**Table 1.**")
    head, tail = t[:i + 1], t[i + 1:]
    parts = re.split(r"(?m)^(?=\*\*Table \d\.\*\*)", tail)
    tabs = {}
    for p in parts:
        if p.strip():
            tabs[int(p[8])] = p
    return head, tabs


def manuscript(path):
    t = open(path).read()
    if "**Figure 1.**" in t:
        print(path, "already done"); return
    head, tabs = split_tables(t)
    assert sorted(tabs) == [1, 2, 3, 4, 5], sorted(tabs)
    moved = {3: tabs[3], 4: tabs[4]}
    t5 = tabs[5].replace("**Table 5.**", "**Table 3.**", 1)
    new_tail = FIGCAP + "\n" + tabs[1].rstrip() + "\n\n" + tabs[2].rstrip() + "\n\n" + t5.rstrip() + "\n"
    t = head + new_tail
    reps = [
        ("(Table 3). We also mapped", "(Supplementary Material, Table S14). We also mapped"),
        ("a field application of 2.11 km³/yr (Table 3)", "a field application of 2.11 km³/yr (Supplementary Material, Table S14)"),
        ("Across the illustrative Table 4 scenarios", "Across the illustrative allocation scenarios (Supplementary Material, Table S15)"),
        ("(Table 5)", "(Table 3)"),
        ("Table 5 scores 24 earlier estimates", "Table 3 scores 24 earlier estimates"),
        ("Table 4 shows Afghanistan's share", "Supplementary Material, Table S15, shows Afghanistan's share"),
        ("the comparison in Table 5:", "the comparison in Table 3:"),
        ("the seven-criteria comparison is Table 5)", "the seven-criteria comparison is Table 3)"),
    ]
    for a, b in reps:
        n = t.count(a)
        if n == 0:
            raise SystemExit(f"{path}: missing {a}")
        t = t.replace(a, b)
    # figure callouts
    calls = [
        ("Of this, 14,547 km² drains to the Balkh", None),
    ]
    a = "Afghanistan's part is 135,570 km²."
    assert a in t
    # add map callout at end of the catchment paragraph
    i = t.index(a); j = t.index("\n", i)
    t = t[:j] + " Figure 1 shows the catchment, the Afghan and Tajik banks of the Panj, the main rivers and the gauges." + t[j:]
    a = "between 32.5% and 59.7% (Table 1)."
    assert a in t
    t = t.replace(a, "between 32.5% and 59.7% (Table 1; Figure 2).", 1)
    a = "(GLDAS-2.0: 1991–2014; Table 2, step S1)."
    assert a in t
    t = t.replace(a, "(GLDAS-2.0: 1991–2014; Table 2, step S1; Figure 2).", 1)
    a = "Table 3 scores 24 earlier estimates"
    i = t.index(a); j = t.index("\n", i)
    para = t[i:j]
    if "Figure 3" not in para:
        t = t[:j] + " Figure 3 shows these estimates by year of publication, coloured by score." + t[j:]
    assert "Table 5" not in t and "Table 4" not in t, [m.start() for m in re.finditer("Table [45]", t)]
    open(path, "w").write(t)
    return moved


def supplement(moved):
    p = SUB + "WI_supplementary_material.md"
    t = open(p).read()
    if "Table S14." in t:
        print("supplement already done"); return
    t3 = moved[3].replace("**Table 3.**", "**Table S14.**", 1).rstrip()
    t4 = moved[4].replace("**Table 4.**", "**Table S15.**", 1).rstrip()
    a = "## Section S22."
    i = t.index(a)
    t = t[:i] + t3 + "\n\n" + t[i:]
    a = "## Section S23."
    i = t.index(a)
    t = t[:i] + t4 + "\n\n" + t[i:]
    # contents
    t = t.replace("- Section S21. Afghan irrigated area, withdrawal components and trends, in full (from Section 4.4)",
                  "- Section S21. Afghan irrigated area, withdrawal components and trends, in full (from Section 4.4), with Table S14", 1)
    t = t.replace("- Section S22. Factors that pull the allocation scenarios down or up (from Section 4.5)",
                  "- Section S22. Factors that pull the allocation scenarios down or up (from Section 4.5), with Table S15", 1)
    open(p, "w").write(t)
    print("supplement updated")


if __name__ == "__main__":
    moved = manuscript(SUB + "WI_manuscript.md")
    manuscript(SUB + "WI_manuscript_anonymised.md")
    if moved:
        supplement(moved)
