"""Shared style for the AMU-2026 publication figures (colour-blind-safe Okabe-Ito palette).

Run from the repository root with a Python that has matplotlib, geopandas and shapely, e.g.
    /workspace/r1-venv/bin/python src/figures/make_all_figures.py
Outputs go to figures/final/ as 300 dpi PNG plus PDF and SVG.
"""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "figures", "final")
os.makedirs(OUT, exist_ok=True)

# Okabe & Ito (2008) colour-blind-safe palette
OI = {
    "black": "#000000", "orange": "#E69F00", "sky": "#56B4E9", "green": "#009E73",
    "yellow": "#F0E442", "blue": "#0072B2", "vermillion": "#D55E00", "purple": "#CC79A7",
    "grey": "#7F7F7F",
}
NAVY = "#17324F"


def apply_style():
    plt.rcParams.update({
        "font.family": "Liberation Sans",
        "font.size": 8.5,
        "axes.titlesize": 10,
        "axes.titleweight": "bold",
        "axes.labelsize": 9,
        "axes.edgecolor": "#444444",
        "axes.linewidth": 0.6,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8,
        "legend.fontsize": 7.5,
        "legend.frameon": False,
        "figure.dpi": 110,
        "savefig.dpi": 300,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
    })


def save(fig, name):
    for ext in ("png", "pdf", "svg"):
        fig.savefig(os.path.join(OUT, f"{name}.{ext}"), dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("wrote", name)


def p(rel):
    return os.path.join(ROOT, rel)
