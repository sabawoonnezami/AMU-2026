"""R1 item 2: overlay maps of the Afghan catchment boundaries.
Outputs: figures/r1/r1_overlay_boundaries.png, figures/r1/r1_overlay_difference_classes.png,
         figures/r1/r1_panj_banks_reaches.png
Run from repo root: /workspace/r1_nc_venv/bin/python src/r1_maps.py"""
import os, sys
import numpy as np, pandas as pd, geopandas as gpd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
sys.path.insert(0, 'src')
from r1_boundaries import load, boundaries, area

os.makedirs('figures/r1', exist_ok=True)
g = load(); b = boundaries(g)
G = lambda geom: gpd.GeoSeries([geom], crs=4326)
kp = gpd.read_file('data/processed/country_parts_kerki_LSIB2017.geojson')

def base(ax, xlim=(63.5, 75.5), ylim=(34.3, 39.2)):
    G(g['kerki']).boundary.plot(ax=ax, color='0.35', linewidth=0.8)
    kp.boundary.plot(ax=ax, color='0.6', linewidth=0.4, linestyle=':')
    ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_xlabel('Longitude (°E)'); ax.set_ylabel('Latitude (°N)')
    ax.set_aspect(1 / np.cos(np.deg2rad(37)))

# ---- Map 1: outlines
fig, ax = plt.subplots(figsize=(11, 7.5))
base(ax)
G(b['S_contrib']).plot(ax=ax, color='#cfe3f7', edgecolor='none')
G(b['BK']).plot(ax=ax, color='#eeeeee', edgecolor='none', hatch='///')
G(b['AFG_rest']).boundary.plot(ax=ax, color='none')
G(b['S_contrib']).boundary.plot(ax=ax, color='#08519c', linewidth=1.8)
G(b['C_active']).boundary.plot(ax=ax, color='#238b45', linewidth=1.6, linestyle='--')
G(g['FAO_PA']).boundary.plot(ax=ax, color='#d94801', linewidth=1.6)
G(g['FAO_N']).boundary.plot(ax=ax, color='#756bb1', linewidth=1.0, linestyle='-.')
G(b['AFG_Kokcha']).boundary.plot(ax=ax, color='0.2', linewidth=0.6)
h = [Patch(facecolor='#cfe3f7', label=f"This study: Afghan contributing area, Kerki minus Balkh/Khulm ({area(b['S_contrib']):,.0f} km² geodesic)"),
     Patch(facecolor='#eeeeee', hatch='///', label=f"Balkh/Khulm subtree, excluded by this study ({area(b['BK']):,.0f} km²)"),
     Line2D([], [], color='#08519c', lw=1.8, label='This study contributing-area boundary'),
     Line2D([], [], color='#238b45', lw=1.6, ls='--', label=f"Actively drained: Panj above Nizhniy Pyandzh (Afghan bank) + Kunduz ({area(b['C_active']):,.0f} km²)"),
     Line2D([], [], color='#d94801', lw=1.6, label=f"FAO/AIMS Panj-Amu basin, Afghanistan ({area(g['FAO_PA']):,.0f} km²)"),
     Line2D([], [], color='#756bb1', lw=1.0, ls='-.', label=f"FAO/AIMS Northern basin, Afghanistan ({area(g['FAO_N']):,.0f} km²)"),
     Line2D([], [], color='0.35', lw=0.8, label='Kerki catchment (HydroBASINS level 8)'),
     Line2D([], [], color='0.6', lw=0.4, ls=':', label='Country parts (LSIB 2017)')]
ax.legend(handles=h, loc='lower left', fontsize=8, framealpha=0.95)
ax.set_title('Afghan catchment boundaries compared\nKarim et al. (2024) report 92,041 km² for the Panj-Amu basin in Afghanistan but do not publish the polygon',
             fontsize=10)
fig.tight_layout(); fig.savefig('figures/r1/r1_overlay_boundaries.png', dpi=160); plt.close(fig)

# ---- Map 2: difference classes
contrib, act, fao = b['S_contrib'], b['C_active'], g['FAO_PA']
classes = [
    ('In all three (this study, actively drained, FAO Panj-Amu)', contrib.intersection(act).intersection(fao), '#3182bd'),
    ('This study and FAO Panj-Amu, outside actively drained', contrib.difference(act).intersection(fao), '#9ecae1'),
    ('This study only (mostly FAO Northern basin)', contrib.difference(act).difference(fao), '#fdae6b'),
    ('Actively drained, outside FAO Panj-Amu', act.difference(fao), '#74c476'),
    ('FAO Panj-Amu outside this study (incl. part of Balkh/Khulm)', fao.difference(contrib), '#de2d26'),
]
fig, ax = plt.subplots(figsize=(11, 7.5))
base(ax)
G(b['BK']).plot(ax=ax, color='#f0f0f0', edgecolor='0.5', linewidth=0.4)
h = []
for name, geom, col in classes:
    if geom.is_empty:
        continue
    G(geom).plot(ax=ax, color=col, edgecolor='none')
    h.append(Patch(facecolor=col, label=f'{name}: {area(geom):,.0f} km²'))
G(fao).boundary.plot(ax=ax, color='#d94801', linewidth=1.0)
G(contrib).boundary.plot(ax=ax, color='#08519c', linewidth=1.0)
h.append(Patch(facecolor='#f0f0f0', edgecolor='0.5', label=f"Balkh/Khulm subtree: {area(b['BK']):,.0f} km²"))
ax.legend(handles=h, loc='lower left', fontsize=8, framealpha=0.95)
ax.set_title('Where the Afghan boundaries differ (areas geodesic, km²)', fontsize=11)
fig.tight_layout(); fig.savefig('figures/r1/r1_overlay_difference_classes.png', dpi=160); plt.close(fig)
for name, geom, col in classes:
    print(name, round(area(geom), 1))

# ---- Map 3: Panj banks and reaches
st = pd.concat([gpd.read_file('data/processed/validation/station_catchments_hybas12_neespi.geojson'), gpd.read_file('data/processed/validation/station_catchments_hybas12.geojson')], ignore_index=True)
fig, ax = plt.subplots(figsize=(11, 7.5))
base(ax, xlim=(67.8, 75.5), ylim=(35.3, 39.2))
afg_nk = b['AFG_Panj_nonKokcha']; kok = b['AFG_Kokcha']; tjk = g['NP'].intersection(g['K_TJK'])
G(tjk).plot(ax=ax, color='#dadaeb', edgecolor='none')
G(afg_nk).plot(ax=ax, color='#a1d99b', edgecolor='none')
G(kok).plot(ax=ax, color='#31a354', edgecolor='none')
for code, col in [('NEESPI_17391', '#e6550d'), ('NEESPI_17043', '#756bb1'), ('17045', '#08519c')]:
    G(g['NP'].intersection(st[st.domain == code].geometry.union_all())).boundary.plot(ax=ax, color=col, linewidth=1.2, linestyle='--')
G(g['NP']).boundary.plot(ax=ax, color='k', linewidth=1.0)
kp.boundary.plot(ax=ax, color='0.3', linewidth=0.6, linestyle=':')
h = [Patch(facecolor='#a1d99b', label=f'Afghan bank of the Panj outside the Kokcha, ungauged ({area(afg_nk):,.0f} km²)'),
     Patch(facecolor='#31a354', label=f'Kokcha at Khojaghar, gauged ({area(kok):,.0f} km²)'),
     Patch(facecolor='#dadaeb', label=f'Tajik bank of the Panj above Nizhniy Pyandzh ({area(tjk):,.0f} km²)'),
     Line2D([], [], color='#e6550d', lw=1.2, ls='--', label='Catchment above Ishkashim'),
     Line2D([], [], color='#756bb1', lw=1.2, ls='--', label='Catchment above Shidz'),
     Line2D([], [], color='#08519c', lw=1.2, ls='--', label='Catchment above Khirmandzho'),
     Line2D([], [], color='k', lw=1.0, label='Catchment above Nizhniy Pyandzh'),
     Line2D([], [], color='0.3', lw=0.6, ls=':', label='Country parts (LSIB 2017)')]
ax.legend(handles=h, loc='lower left', fontsize=8, framealpha=0.95)
ax.set_title('Panj banks and upstream gauge catchments used for the reach check', fontsize=11)
fig.tight_layout(); fig.savefig('figures/r1/r1_panj_banks_reaches.png', dpi=160); plt.close(fig)
print('maps written')
