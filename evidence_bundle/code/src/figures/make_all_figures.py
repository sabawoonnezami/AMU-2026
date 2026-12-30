"""Rebuild all AMU-2026 publication figures in figures/final/.

Usage (from the repository root):
    /workspace/r1-venv/bin/python src/figures/make_all_figures.py
Basemap files for the maps must be in data/raw/basemap/ (see fig01_fig07_maps.py).
"""
import runpy, os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
os.chdir(os.path.abspath(os.path.join(here, "..", "..")))
for s in ("fig01_fig07_maps.py", "fig02_to_fig08_charts.py", "fig09_qosh_tepa_panels.py"):
    runpy.run_path(os.path.join(here, s), run_name="__main__")
