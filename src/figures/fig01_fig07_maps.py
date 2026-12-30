"""Fig. 1 study-area map and Fig. 7 Panj-banks map.

Basemap (not committed; data/raw is git-ignored):
  Natural Earth 1:10m and 1:110m admin-0 countries, public domain,
    https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_0_countries.zip
    https://naciscdn.org/naturalearth/110m/cultural/ne_110m_admin_0_countries.zip
  HydroRIVERS v1.0 Asia, HydroSHEDS (Lehner & Grill 2013), free for scientific use with attribution,
    https://data.hydrosheds.org/file/HydroRIVERS/HydroRIVERS_v10_as_shp.zip
Project layers: data/processed/catchment_kerki_hybas8.geojson, catchment_balkh_khulm_hybas8.geojson,
  country_parts_kerki_LSIB2017.geojson, addon/addon_regions.geojson, qosh_tepa/qosh_tepa_route_traced_screening.geojson,
  validation/station_inventory.csv, data/derived/grdc_station_inventory.csv.
Panj-bank polygons for Fig. 7 are rebuilt with src/r1_boundaries.py (same code as figures/r1/r1_panj_banks_reaches.png).
"""
import os, sys
import numpy as np
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, Rectangle
from matplotlib.lines import Line2D
from shapely.geometry import Point

sys.path.insert(0, os.path.dirname(__file__))
from figstyle import apply_style, save, p, OI, NAVY

apply_style()
CRS = 32642  # WGS 84 / UTM zone 42N, metres, for a true scale bar
BASE = p("data/raw/basemap")

kerki = gpd.read_file(p("data/processed/catchment_kerki_hybas8.geojson")).to_crs(CRS)
kerki["geometry"] = kerki.geometry.buffer(0)
bk = gpd.read_file(p("data/processed/catchment_balkh_khulm_hybas8.geojson")).dissolve().to_crs(CRS)
cparts = gpd.read_file(p("data/processed/country_parts_kerki_LSIB2017.geojson")).dissolve(by="country", as_index=False).to_crs(CRS)
regs = gpd.read_file(p("data/processed/addon/addon_regions.geojson")).dissolve(by="region", as_index=False).to_crs(CRS)
route = gpd.read_file(p("data/processed/qosh_tepa/qosh_tepa_route_traced_screening.geojson")).to_crs(CRS)
countries = gpd.read_file("zip://" + os.path.join(BASE, "ne_10m_admin_0_countries.zip")).to_crs(CRS)
world = gpd.read_file("zip://" + os.path.join(BASE, "ne_110m_admin_0_countries.zip"))
rivers = gpd.read_file(os.path.join(BASE, "HydroRIVERS_v10_as.shp"), bbox=(60, 33.5, 76, 41)).to_crs(CRS)

CCOL = {"Afghanistan": "#cfe3ea", "Tajikistan": "#f1e6cf", "Uzbekistan": "#ece7dc", "Turkmenistan": "#ece7dc",
        "Kyrgyzstan": "#e9e4d6", "China": "#e9e4d6", "Pakistan": "#e9e4d6"}


def gauges():
    inv = pd.read_csv(p("data/processed/validation/station_inventory.csv"))
    want = {
        "15-0.000-1M": "Kokcha,\nKhojaghar",
        "14-0.000-1M": "Kunduz,\nKulukh Tepa",
        "17047": "Panj,\nNizhniy Pyandzh",
        "17045": "Panj, Khirmandzho",
        "17050": "Gunt, Khorog",
        "17089": "Vakhsh, Tutkaul",
        "17137": "Kafirnigan, Tartki",
    }
    rows = []
    for code, lab in want.items():
        r = inv[inv.station == code].iloc[0]
        rows.append((code, lab, float(r.lon), float(r.lat)))
    g = pd.read_csv(p("data/derived/grdc_station_inventory.csv"))
    k = g[g.grdc_no == 2617110].iloc[0]
    rows.append(("KERKI", "Kerki", float(k.lon), float(k.lat)))
    df = pd.DataFrame(rows, columns=["code", "label", "lon", "lat"])
    return gpd.GeoDataFrame(df, geometry=[Point(xy) for xy in zip(df.lon, df.lat)], crs=4326).to_crs(CRS)


def scalebar(ax, x, y, length_km=100, color="#222222"):
    ax.plot([x, x + length_km * 1000], [y, y], color=color, lw=2.2, solid_capstyle="butt", zorder=10)
    ax.plot([x, x + length_km * 500], [y, y], color="white", lw=1.0, solid_capstyle="butt", zorder=11)
    for xx in (x, x + length_km * 500, x + length_km * 1000):
        ax.plot([xx, xx], [y - 4000, y + 4000], color=color, lw=0.8, zorder=11)
    ax.text(x, y + 9000, "0", ha="center", va="bottom", fontsize=7)
    ax.text(x + length_km * 1000, y + 9000, f"{length_km} km", ha="center", va="bottom", fontsize=7)


def north_arrow(ax, x, y, size=38000):
    ax.annotate("", xy=(x, y + size), xytext=(x, y), arrowprops=dict(facecolor="#222222", edgecolor="#222222", width=2.2, headwidth=8), zorder=10)
    ax.text(x, y + size + 6000, "N", ha="center", va="bottom", fontsize=9, fontweight="bold")


def draw_rivers(ax, clip_geom, min_upland=4000):
    rv = rivers[rivers.UPLAND_SKM >= min_upland].clip(clip_geom)
    for lo, hi, lw in [(4000, 12000, 0.3), (12000, 50000, 0.65), (50000, 1e9, 1.2)]:
        s = rv[(rv.UPLAND_SKM >= lo) & (rv.UPLAND_SKM < hi)]
        s.plot(ax=ax, color="#2b6f9c", linewidth=lw, zorder=4)
    return rv


def locator(fig, rect):
    ax = rect  # an inset axes
    w = world.to_crs(4326)
    w.plot(ax=ax, color="#eeeeee", edgecolor="#999999", linewidth=0.25)
    kerki.to_crs(4326).plot(ax=ax, color=OI["blue"], edgecolor=NAVY, linewidth=0.4)
    ax.set_xlim(44, 92); ax.set_ylim(22, 52)
    ax.set_axis_off()
    for s in ax.spines.values():
        s.set_visible(True)
    for s in ax.spines.values():
        s.set_visible(True); s.set_linewidth(0.5); s.set_edgecolor("#666666")
    ax.set_facecolor("#dceaf2")
    ax.text(0.03, 0.04, "Locator", transform=ax.transAxes, fontsize=6, color="#333333")
    return ax


# ------------------------------------------------------------------ Fig. 1
def fig1():
    fig, ax = plt.subplots(figsize=(7.4, 5.6))
    minx, miny, maxx, maxy = kerki.total_bounds
    padx, pady = 45000, 35000
    xlim = (minx - padx - 30000, maxx + padx)
    ylim = (miny - pady, maxy + pady)
    # surrounding countries, light
    countries.plot(ax=ax, color="#f7f6f2", edgecolor="#8a8a8a", linewidth=0.45, zorder=1)
    # country parts inside the Kerki catchment
    for _, r in cparts.iterrows():
        gpd.GeoSeries([r.geometry], crs=CRS).plot(ax=ax, color=CCOL.get(r.country, "#eeeeee"), edgecolor="none", zorder=2)
    # Afghan sub-regions
    afg = {"AF_kokcha": "#8fc4d4", "AF_kunduz": "#a9d2de", "AF_rest": "#bfdee7", "AF_balkh_khulm": "#e3e3e3"}
    for k, c in afg.items():
        regs[regs.region == k].plot(ax=ax, color=c, edgecolor="white", linewidth=0.5, zorder=3)
    regs[regs.region == "AF_balkh_khulm"].plot(ax=ax, facecolor="none", edgecolor="#777777", hatch="////", linewidth=0.0, zorder=3)
    cparts.boundary.plot(ax=ax, color="#555555", linewidth=0.5, linestyle=(0, (1, 1.2)), zorder=5)
    kerki.dissolve().boundary.plot(ax=ax, color=NAVY, linewidth=1.3, zorder=6)
    draw_rivers(ax, kerki.geometry.iloc[0].buffer(1500))
    route.plot(ax=ax, color=OI["vermillion"], linewidth=1.6, linestyle=(0, (3, 1.2)), zorder=7)
    gs = gauges()
    core = gs[gs.code != "KERKI"]
    core.plot(ax=ax, marker="^", color="white", edgecolor="#111111", linewidth=0.7, markersize=26, zorder=8)
    gs[gs.code == "KERKI"].plot(ax=ax, marker="o", color=NAVY, edgecolor="white", linewidth=0.8, markersize=48, zorder=9)

    def xy(code):
        r = gs[gs.code == code].iloc[0]
        return r.geometry.x, r.geometry.y

    lab_off = {
        "KERKI": ("Kerki gauge", (-6000, 16000), "right"),
        "15-0.000-1M": ("Kokcha, Khojaghar", (9000, -16000), "left"),
        "14-0.000-1M": ("Kunduz, Kulukh Tepa", (6000, -12000), "left"),
        "17047": ("Panj, Nizhniy Pyandzh", (4000, -17000), "left"),
        "17045": ("Panj, Khirmandzho", (8000, 9000), "left"),
        "17050": ("Gunt, Khorog", (8000, -4000), "left"),
        "17089": ("Vakhsh, Tutkaul", (10000, 22000), "left"),
        "17137": ("Kafirnigan, Tartki", (-20000, 40000), "center"),
    }
    # The three close western gauges are labelled separately below.
    separated = {
        "17047": ("Panj,\nNizhniy Pyandzh", 69.40, 37.60),
        "14-0.000-1M": ("Kunduz,\nKulukh Tepa", 68.95, 36.48),
        "15-0.000-1M": ("Kokcha,\nKhojaghar", 70.85, 37.02),
    }
    for code, (t, (dx, dy), ha) in lab_off.items():
        if code in separated:
            continue
        x, y = xy(code)
        ax.annotate(t, (x, y), xytext=(x + dx, y + dy), fontsize=6.6, ha=ha, va="center", color="#111111", zorder=11,
                    arrowprops=dict(arrowstyle="-", lw=0.4, color="#333333", shrinkA=1.5, shrinkB=4) if abs(dx) + abs(dy) > 12000 else None,
                    bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85))
    for code, (t, lon, lat) in separated.items():
        x, y = xy(code)
        pt = gpd.GeoSeries([Point(lon, lat)], crs=4326).to_crs(CRS).iloc[0]
        ax.annotate(t, (x, y), xytext=(pt.x, pt.y), fontsize=6.6, ha="center", va="center", multialignment="center",
                    color="#111111", zorder=11,
                    arrowprops=dict(arrowstyle="-", lw=0.5, color="#333333", shrinkA=1.5, shrinkB=4),
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9))

    # river names (positions chosen along each river; labels only)
    riv_lab = [
        ("Panj", 71.95, 37.18, 0), ("Panj", 73.15, 37.60, 5), ("Amu Darya", 67.05, 37.36, 8),
        ("Kokcha", 70.20, 36.55, 70), ("Kunduz", 69.35, 35.85, 75), ("Vakhsh", 68.98, 38.22, 65),
        ("Kafirnigan", 68.52, 38.55, 75),
    ]
    pts = gpd.GeoSeries([Point(a, b) for _, a, b, _ in riv_lab], crs=4326).to_crs(CRS)
    for (t, _, _, rot), pt in zip(riv_lab, pts):
        ax.text(pt.x, pt.y, t, fontsize=7.2, style="italic", color="#1b4f72", rotation=rot, ha="center", va="center", zorder=10,
                bbox=dict(boxstyle="round,pad=0.1", fc="white", ec="none", alpha=0.6))

    # country labels
    for t, lon, lat, col in [("TAJIKISTAN", 70.6, 38.95, "#6b5a33"), ("AFGHANISTAN", 67.55, 35.05, "#1f4e63"),
                             ("UZBEKISTAN", 66.9, 38.35, "#666666"), ("TURKMENISTAN", 64.95, 37.10, "#666666"),
                             ("KYRGYZSTAN", 72.45, 39.95, "#666666")]:
        pt = gpd.GeoSeries([Point(lon, lat)], crs=4326).to_crs(CRS).iloc[0]
        ax.text(pt.x, pt.y, t, fontsize=8, color=col, ha="center", va="center", fontweight="bold", alpha=0.85, zorder=10)

    # Qosh Tepa label
    rt = route.geometry.iloc[0]
    mid = rt.interpolate(0.55, normalized=True)
    lab = gpd.GeoSeries([Point(64.95, 36.25)], crs=4326).to_crs(CRS).iloc[0]
    ax.annotate("Qosh Tepa canal\n(traced centreline)", (mid.x, mid.y), xytext=(lab.x, lab.y), fontsize=6.8, color=OI["vermillion"],
                ha="center", arrowprops=dict(arrowstyle="-", lw=0.5, color=OI["vermillion"]), zorder=10,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8))
    # sub-region labels
    for k, t, lon, lat in [("AF_kokcha", "Kokcha", 70.75, 36.2), ("AF_kunduz", "Kunduz", 68.05, 35.55),
                           ("AF_balkh_khulm", "Balkh–Khulm\n(not counted)", 67.5, 36.62)]:
        pt = gpd.GeoSeries([Point(lon, lat)], crs=4326).to_crs(CRS).iloc[0]
        ax.text(pt.x, pt.y, t, fontsize=6.6, color="#17324f", ha="center", va="center", zorder=10)

    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    # graticule labels
    xt = np.arange(64, 76, 2); yt = np.arange(35, 40, 1)
    gx = gpd.GeoSeries([Point(v, 30) for v in xt], crs=4326).to_crs(CRS)
    gy = gpd.GeoSeries([Point(60, v) for v in yt], crs=4326).to_crs(CRS)
    ax.set_xticks([g.x for g in gx]); ax.set_xticklabels([f"{v}°E" for v in xt])
    ax.set_yticks([g.y for g in gy]); ax.set_yticklabels([f"{v}°N" for v in yt])
    ax.tick_params(length=2.5, width=0.5)
    ax.set_xlabel(""); ax.set_ylabel("")
    for s in ax.spines.values():
        s.set_visible(True); s.set_linewidth(0.6)

    scalebar(ax, xlim[0] + 25000, ylim[0] + 22000, 100)
    north_arrow(ax, xlim[1] - 30000, ylim[1] - 80000)

    handles = [
        Patch(facecolor="#bfdee7", edgecolor="white", label="Afghanistan within the Kerki catchment"),
        Patch(facecolor="#e3e3e3", edgecolor="#777777", hatch="////", label="Balkh–Khulm, not counted (does not reach the Amu)"),
        Patch(facecolor="#f1e6cf", edgecolor="none", label="Tajikistan within the Kerki catchment"),
        Patch(facecolor="#ece7dc", edgecolor="none", label="Uzbekistan, Turkmenistan and other parts"),
        Line2D([], [], color=NAVY, lw=1.3, label="Kerki catchment boundary (HydroBASINS level 8)"),
        Line2D([], [], color="#555555", lw=0.6, ls=(0, (1, 1.2)), label="Country boundaries (LSIB 2017)"),
        Line2D([], [], color="#2b6f9c", lw=1.2, label="Rivers (HydroRIVERS)"),
        Line2D([], [], color=OI["vermillion"], lw=1.6, ls=(0, (3, 1.2)), label="Qosh Tepa canal, traced centreline"),
        Line2D([], [], marker="o", color="none", markerfacecolor=NAVY, markeredgecolor="white", ms=7, label="Kerki gauge (catchment outlet)"),
        Line2D([], [], marker="^", color="none", markerfacecolor="white", markeredgecolor="#111111", ms=6, label="Other key gauges"),
    ]
    ax.legend(handles=handles, loc="upper center", ncol=2, fontsize=6.6, frameon=False, bbox_to_anchor=(0.5, -0.075), borderaxespad=0)
    ax.set_title("The Amu Darya basin above the Kerki gauge", loc="right")
    locator(fig, ax.inset_axes([0.012, 0.69, 0.18, 0.29]))
    save(fig, "fig01_study_area_map")


# ------------------------------------------------------------------ Fig. 7 Panj banks
def fig7():
    sys.path.insert(0, p("src"))
    from r1_boundaries import load, boundaries, area
    g = load(); b = boundaries(g)
    G = lambda geom: gpd.GeoSeries([geom], crs=4326).to_crs(CRS)
    kp = gpd.read_file(p("data/processed/country_parts_kerki_LSIB2017.geojson"))
    st = pd.concat([gpd.read_file(p("data/processed/validation/station_catchments_hybas12_neespi.geojson")),
                    gpd.read_file(p("data/processed/validation/station_catchments_hybas12.geojson"))], ignore_index=True)
    afg_nk = b["AFG_Panj_nonKokcha"]; kok = b["AFG_Kokcha"]; tjk = g["NP"].intersection(g["K_TJK"])
    fig, ax = plt.subplots(figsize=(7.4, 5.0))
    xlim_ll, ylim_ll = (67.8, 75.5), (35.3, 39.2)
    corners = gpd.GeoSeries([Point(xlim_ll[0], ylim_ll[0]), Point(xlim_ll[1], ylim_ll[1])], crs=4326).to_crs(CRS)
    countries.plot(ax=ax, color="#f7f6f2", edgecolor="#999999", linewidth=0.4)
    G(tjk).plot(ax=ax, color="#d9d3ea", edgecolor="none")
    G(afg_nk).plot(ax=ax, color="#bfe3ea", edgecolor="none")
    G(kok).plot(ax=ax, color="#5aa9c4", edgecolor="none")
    reach = [("NEESPI_17391", OI["vermillion"], "Catchment above Ishkashim"),
             ("NEESPI_17043", OI["purple"], "Catchment above Shidz"),
             ("17045", OI["blue"], "Catchment above Khirmandzho")]
    for code, col, _ in reach:
        G(g["NP"].intersection(st[st.domain == code].geometry.union_all())).boundary.plot(ax=ax, color=col, linewidth=1.0, linestyle="--")
    G(g["NP"]).boundary.plot(ax=ax, color="#222222", linewidth=1.0)
    kp.to_crs(CRS).boundary.plot(ax=ax, color="#444444", linewidth=0.5, linestyle=":")
    draw_rivers(ax, G(g["NP"]).geometry.iloc[0].buffer(500), min_upland=3000)
    gs = gauges()
    gs[gs.code.isin(["17047", "17045", "15-0.000-1M", "17050"])].plot(ax=ax, marker="^", color="white", edgecolor="#111111", markersize=26, linewidth=0.7, zorder=8)
    for code, t, lon, lat, ha in [
        ("17047", "Nizhniy Pyandzh", 68.05, 36.65, "left"),
        ("17045", "Khirmandzho", 70.30, 38.05, "left"),
        ("15-0.000-1M", "Kokcha, Khojaghar", 69.75, 37.30, "center"),
        ("17050", "Gunt, Khorog", 71.70, 37.60, "left"),
    ]:
        r = gs[gs.code == code].iloc[0]
        pt = gpd.GeoSeries([Point(lon, lat)], crs=4326).to_crs(CRS).iloc[0]
        ax.annotate(t, (r.geometry.x, r.geometry.y), xytext=(pt.x, pt.y), fontsize=6.6, ha=ha, va="center",
                    arrowprops=dict(arrowstyle="-", lw=0.5, color="#333333", shrinkA=1.5, shrinkB=4),
                    bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.9), zorder=9)
    for t, lon, lat in [("Afghan bank of the Panj\noutside the Kokcha (ungauged)", 72.55, 37.12), ("Kokcha\n(gauged)", 70.70, 36.40),
                        ("Tajik bank of the Panj", 72.30, 38.65)]:
        pt = gpd.GeoSeries([Point(lon, lat)], crs=4326).to_crs(CRS).iloc[0]
        ax.text(pt.x, pt.y, t, fontsize=7.2, ha="center", va="center", color="#17324f", fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.6))
    ax.set_xlim(corners.iloc[0].x, corners.iloc[1].x); ax.set_ylim(corners.iloc[0].y, corners.iloc[1].y)
    ax.set_aspect("equal")
    ax.set_xlabel(""); ax.set_ylabel("")
    xt = np.arange(68, 76, 1); yt = np.arange(36, 40, 1)
    gx = gpd.GeoSeries([Point(v, 30) for v in xt], crs=4326).to_crs(CRS)
    gy = gpd.GeoSeries([Point(60, v) for v in yt], crs=4326).to_crs(CRS)
    ax.set_xticks([q.x for q in gx]); ax.set_xticklabels([f"{v}°E" for v in xt])
    ax.set_yticks([q.y for q in gy]); ax.set_yticklabels([f"{v}°N" for v in yt])
    for s in ax.spines.values():
        s.set_visible(True)
    h = [Patch(facecolor="#bfe3ea", label=f"Afghan bank of the Panj outside the Kokcha, ungauged ({area(afg_nk):,.0f} km²)"),
         Patch(facecolor="#5aa9c4", label=f"Kokcha at Khojaghar, gauged ({area(kok):,.0f} km²)"),
         Patch(facecolor="#d9d3ea", label=f"Tajik bank of the Panj above Nizhniy Pyandzh ({area(tjk):,.0f} km²)")]
    h += [Line2D([], [], color=col, lw=1.0, ls="--", label=lab) for _, col, lab in reach]
    h += [Line2D([], [], color="#222222", lw=1.0, label="Catchment above Nizhniy Pyandzh"),
          Line2D([], [], color="#444444", lw=0.6, ls=":", label="Country boundaries (LSIB 2017)"),
          Line2D([], [], color="#2b6f9c", lw=1.0, label="Rivers (HydroRIVERS)")]
    ax.legend(handles=h, loc="upper center", ncol=2, fontsize=6.4, frameon=False, bbox_to_anchor=(0.5, -0.09), borderaxespad=0)
    x0, y0 = ax.get_xlim()[0], ax.get_ylim()[0]
    scalebar(ax, ax.get_xlim()[1] - 135000, y0 + 18000, 100)
    north_arrow(ax, ax.get_xlim()[1] - 30000, ax.get_ylim()[1] - 75000, 30000)
    ax.set_title("The two banks of the Panj above Nizhniy Pyandzh", loc="left")
    save(fig, "fig07_panj_banks_map")


if __name__ == "__main__":
    fig1()
    fig7()
