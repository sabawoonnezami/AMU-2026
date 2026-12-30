"""Fig. 9: Qosh Tepa canal before-and-after Sentinel-2 panels, rebuilt from the project image.

Source image: maps/qosh_tepa/qt_before_after_panels.png (Sentinel-2 true-colour summer composites,
made by src/qosh_tepa_maps.py). The image panels are kept pixel for pixel; only the titles are
redrawn in the shared figure style, and the output is saved at 300 dpi with PDF and SVG copies.
"""
import os, sys
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(__file__))
from figstyle import apply_style, save, p

apply_style()
src = np.array(Image.open(p("maps/qosh_tepa/qt_before_after_panels.png")).convert("RGB"))
xs = [(15, 445), (460, 891), (906, 1336)]
ys = [(95, 276), (364, 545), (634, 815), (903, 1084)]
sites = ["Intake area, km 3", "Spill site reported at km 75.6\n(open water, 10 November 2023)", "km 150",
         "Western end of the traced canal, km 220"]
years = ["July–September 2021\n(before canal works)", "July–September 2023", "July–September 2025"]

fig, axes = plt.subplots(4, 3, figsize=(7.4, 6.3))
for r in range(4):
    for c in range(3):
        ax = axes[r, c]
        y0, y1 = ys[r]; x0, x1 = xs[c]
        ax.imshow(src[y0:y1, x0:x1], interpolation="lanczos")
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values():
            s.set_visible(True); s.set_linewidth(0.5); s.set_edgecolor("#555555")
        if r == 0:
            ax.set_title(years[c], fontsize=8)
        if c == 0:
            ax.set_ylabel(sites[r], fontsize=7.2)
fig.suptitle("Qosh Tepa canal: the same places in Sentinel-2 summer images, 2021, 2023 and 2025", x=0.01, ha="left",
             fontsize=10, fontweight="bold")
fig.tight_layout(rect=(0, 0, 1, 0.97))
save(fig, "fig09_qosh_tepa_before_after_panels")
