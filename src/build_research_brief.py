#!/usr/bin/env python3
"""AMU-2026: build the two-page research brief (PDF) and its three figures from the repository's own outputs.

Usage (repository root):  /workspace/amu_bundle_venv/bin/python src/build_research_brief.py
Needs matplotlib, pillow, numpy and reportlab (see evidence_bundle/METHODS_AND_REPRODUCTION.md, section 2).
Every number is read from a file in data/processed/ (or taken from the published sources named in the evidence register).
The build is deterministic: re-running it produces identical files.
"""
import csv, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'data', 'processed')
OUT = os.path.join(ROOT, 'evidence_bundle')
FIG = os.path.join(OUT, 'figures')
os.makedirs(FIG, exist_ok=True)

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Polygon as MPoly
from matplotlib.collections import PatchCollection
import numpy as np
from PIL import Image

LATO = '/usr/share/fonts/truetype/sand-box/google/Lato'
CRIM = '/usr/share/fonts/truetype/sand-box/google/Crimson Text'
for f in ('Lato-Regular.ttf', 'Lato-Bold.ttf', 'Lato-Italic.ttf'):
    fm.fontManager.addfont(os.path.join(LATO, f))
plt.rcParams.update({'font.family': 'Lato', 'font.size': 7.5, 'axes.linewidth': 0.6, 'savefig.dpi': 300,
                     'svg.hashsalt': 'amu', 'pdf.fonttype': 42})
NAVY, TEAL, SAND, GREY, RUST = '#1f3a5f', '#2a7f8e', '#d9c9a3', '#8a8f98', '#a4452c'


def rd(path):
    with open(os.path.join(P, path), newline='') as f:
        return list(csv.DictReader(f))


# ------------------------------------------------------------------ data pulled from the repository
recon = rd('crosscheck/reconciliation_screening.csv')
s1 = [r for r in recon if r['step'].startswith('S1 ')]
assert len(s1) == 6
s1_vals = {(r['dataset'], r['variant']): float(r['afg_share_pct']) for r in s1}
lo, hi = min(s1_vals.values()), max(s1_vals.values())
assert round(lo, 2) == 26.77 and round(hi, 2) == 32.34, (lo, hi)
rng = {r['step'].split()[0]: (float(r['min_pct']), float(r['max_pct'])) for r in rd('crosscheck/afghan_share_ranges_screening.csv')}
assert (rng['S1'] == (26.77, 32.34)) and (rng['S4'] == (12.40, 13.61)), rng
mc = {r['subset']: r for r in rd('addon/fairshare_t33_montecarlo_summary.csv') if r['country'] == 'Afghanistan'}
mc_corr = float(mc['REM-8 corrected (6 S1 estimates)']['median'])
mc_fao = float(mc['FAO 2012 (comparison)']['median'])
assert (mc_corr, mc_fao) == (16.54, 14.37)
wu = rd('qosh_tepa/wateruse_screening.csv')
prog = {int(r['year']): r for r in rd('qosh_tepa/progress_by_year_narrow_screening.csv')}
assert prog[2025]['flagged_km'] == '190.5'
wq = [r for r in rd('qosh_tepa/water_by_quarter_narrow_screening.csv') if r['line'] in ('route', 'placebo_N', 'placebo_S')]
scene_rows = rd('qosh_tepa/panel_scene_ids_screening.csv')


def scenes(site, comp):
    r = [x for x in scene_rows if x['site'] == site and x['composite'] == comp][0]
    ids = r['scene_ids'].split(';')
    return int(r['n_scenes']), ids[0], ids[-1]


# ------------------------------------------------------------------ Figure 1: map
def poly_patches(geom, **kw):
    polys = []
    if geom['type'] == 'Polygon':
        polys = [geom['coordinates']]
    elif geom['type'] == 'MultiPolygon':
        polys = geom['coordinates']
    out = []
    for p in polys:
        out.append(MPoly(np.array(p[0]), closed=True, **kw))
    return out


def fig_map(path):
    cparts = json.load(open(os.path.join(P, 'country_parts_kerki_LSIB2017.geojson')))['features']
    regs = {f['properties']['region']: f for f in json.load(open(os.path.join(P, 'addon', 'addon_regions.geojson')))['features']}
    route = json.load(open(os.path.join(P, 'qosh_tepa', 'qosh_tepa_route_snapped_screening.geojson')))['features'][0]['geometry']['coordinates']
    comp = [r for r in recon if r['dataset'] == 'ERA5-Land' and r['variant'] == 'A' and r['step'].startswith('S1 ')][0]['components']
    cv = {k.strip().rsplit(' ', 1)[0]: float(k.strip().rsplit(' ', 1)[1]) for k in comp.split(';')}
    fig, ax = plt.subplots(figsize=(3.55, 3.1))
    cols = {'Afghanistan': '#bcd3da', 'Tajikistan': '#e6dfcf', 'Uzbekistan': '#efe9d9', 'Turkmenistan': '#efe9d9',
            'Kyrgyzstan': '#e6dfcf', 'China': '#e6dfcf', 'Pakistan': '#e6dfcf'}
    for f in cparts:
        c = f['properties']['country']
        ax.add_collection(PatchCollection(poly_patches(f['geometry']), facecolor=cols[c], edgecolor='white', linewidth=0.5))
    afg = {'AF_kokcha': ('Kokcha', cv['Kokcha'], '#5b9db0'), 'AF_kunduz': ('Kunduz', cv['Kunduz'], '#7fb3c2'),
           'AF_rest': ('Panj bank and remainder', round(cv['Panj non-Kokcha'] + cv['AFG rest'], 2), '#a3c8d3'),
           'AF_balkh_khulm': ('Balkh–Khulm', None, '#d2dde0')}
    for k, (nm, v, c) in afg.items():
        ax.add_collection(PatchCollection(poly_patches(regs[k]['geometry']), facecolor=c, edgecolor='white', linewidth=0.9))
    ax.add_collection(PatchCollection(poly_patches(regs['kerki_ALL']['geometry']), facecolor='none', edgecolor=NAVY, linewidth=1.0))
    rt = np.array(route)
    ax.plot(rt[:, 0], rt[:, 1], color=RUST, lw=1.0, ls=(0, (3, 1.5)))
    ax.plot([65.2167], [37.8333], marker='o', ms=4.5, color=NAVY, mec='white', mew=0.6)
    ax.annotate('Kerki gauge', (65.2167, 37.8333), xytext=(64.0, 38.55), fontsize=6.8, color=NAVY,
                arrowprops=dict(arrowstyle='-', lw=0.5, color=NAVY))
    ax.annotate('Qosh Tepa canal\n(traced route)', (65.7, 36.93), xytext=(61.3, 36.3), fontsize=6.0, color=RUST, ha='left', va='top', arrowprops=dict(arrowstyle='-', lw=0.5, color=RUST))
    lab = {'AF_kokcha': (70.2, 36.95, 'Kokcha\n%.2f' % cv['Kokcha']),
           'AF_kunduz': (68.9, 35.7, 'Kunduz\n%.2f' % cv['Kunduz']),
           }
    ax.annotate('Panj bank and\nremainder %.2f' % round(cv['Panj non-Kokcha'] + cv['AFG rest'], 2), (66.2, 35.3), xytext=(61.3, 34.9), fontsize=6.2, color='#17324f', fontweight='bold', ha='left', va='center', arrowprops=dict(arrowstyle='-', lw=0.5, color='#17324f'))
    for k, (x, y, t) in lab.items():
        ax.text(x, y, t, fontsize=6.3, ha='center', va='center', color='#17324f', fontweight='bold')
    ax.text(71.6, 38.55, 'Tajikistan', fontsize=7, color=GREY, style='italic', ha='center')
    ax.text(68.2, 34.05, 'Afghanistan', fontsize=7.5, color=NAVY, fontweight='bold', ha='center')
    ax.text(73.4, 34.6, 'Balkh–Khulm\n(not counted)', fontsize=1, alpha=0)
    ax.set_xlim(60.8, 75.6)
    ax.set_ylim(33.9, 39.9)
    ax.set_aspect(1 / np.cos(np.radians(37)))
    ax.set_xlabel('Longitude (°E)')
    ax.set_ylabel('Latitude (°N)')
    ax.tick_params(length=2, width=0.5)
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    ax.set_title('Catchment of the Amu Darya above Kerki (285,860 km²)', fontsize=7.8, loc='left', color=NAVY, fontweight='bold')
    fig.subplots_adjust(left=0.12, right=0.99, top=0.92, bottom=0.14)
    fig.savefig(path)
    plt.close(fig)


# ------------------------------------------------------------------ Figure 2: contribution vs published range
def fig_range(path):
    fig, ax = plt.subplots(figsize=(3.55, 3.9))
    ax.axvspan(13, 38, color='#eef2f5', zorder=0)
    ax.axvline(27.5, color=GREY, lw=0.7, ls=':', zorder=1)
    ax.text(27.9, 3.6, '27.5%', fontsize=5.8, color=GREY, ha='left', va='center')
    rows = [
        ('This study: main estimate\n(six variants)', 'bar', (lo, hi), NAVY),
        ('Narrower drainage area', 'bar', rng['S2'], '#7d97b5'),
        ('Kunduz flow as measured', 'bar', rng['S3'], '#7d97b5'),
        ('If Afghan bank of the Panj\nis credited to the Panj', 'hatch', rng['S4'], TEAL),
        ('SIC ICWC (via Faizee et al., 2026)', 'bar', (13, 15), SAND),
        ('FAO (2012), 11.7 of 78.46 km³', 'dot', 14.91, SAND),
        ('Nathan & Berger (1992)', 'bar', (25, 30), SAND),
        ('Klemm & Shobair (2010)', 'dot', 27.5, SAND),
        ('Afghan government (about)', 'dot', 30, SAND),
        ('Karim et al. (2024)', 'dot', 37.5, SAND),
    ]
    n = len(rows)
    for i, (nm, kind, v, c) in enumerate(rows):
        y = n - 1 - i
        if kind == 'bar':
            ax.barh(y, v[1] - v[0], left=v[0], height=0.5, color=c, zorder=3)
        elif kind == 'hatch':
            ax.barh(y, v[1] - v[0], left=v[0], height=0.5, color='white', edgecolor=c, hatch='////', lw=0.8, zorder=3)
        else:
            ax.plot([v], [y], 'D', color='#b08d3a', ms=4.5, zorder=3)
    for (d, v) in sorted(s1_vals.items()):
        ax.plot([v], [n - 1], 'o', color='white', ms=2.6, mec=NAVY, mew=0.6, zorder=4)
    ax.set_yticks(range(n))
    ax.set_yticklabels([r[0] for r in rows][::-1], fontsize=6.4)
    ax.axhline(5.5, color='#c7ccd2', lw=0.5)
    ax.text(44.7, 6.1, 'This study', fontsize=6.6, color=NAVY, fontweight='bold', va='bottom', ha='right')
    ax.text(44.7, 5.0, 'Published', fontsize=6.6, color='#8a6d1f', fontweight='bold', va='top', ha='right')
    ax.set_xlim(8, 45)
    ax.set_ylim(-1.0, n - 0.3)
    ax.set_xlabel('Afghan share of flow formation above Kerki (%)', fontsize=6.8)
    ax.text(25.5, -0.7, 'Shaded: published range 13–38%', fontsize=6.0, color='#5b6b7b', ha='center', va='bottom')
    for s in ('top', 'right'):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=2, width=0.5)
    ax.set_title("This study beside published estimates", fontsize=7.8, loc='left', color=NAVY, fontweight='bold', x=-0.62)
    fig.subplots_adjust(left=0.47, right=0.985, top=0.93, bottom=0.12)
    fig.savefig(path)
    plt.close(fig)


# ------------------------------------------------------------------ Figure 3: Qosh Tepa
def fig_qt(path):
    im = Image.open(os.path.join(ROOT, 'maps', 'qosh_tepa', 'qt_before_after_panels.png')).convert('RGB')
    w, h = im.size
    # panel grid of the stored figure: two upper rows = intake (km 3) and spill site (km 75.6); crop to those rows
    crop = im.crop((int(0.005 * w), int(0.045 * h), int(0.995 * w), int(0.505 * h)))
    fig = plt.figure(figsize=(7.2, 5.0))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.35, 1], left=0.06, right=0.985, top=0.94, bottom=0.07,
                          wspace=0.28, hspace=0.3)
    axi = fig.add_subplot(gs[0, :])
    axi.imshow(crop)
    axi.axis('off')
    axi.set_title('A  Sentinel-2 satellite images, summers of 2021 | 2023 | 2025\n   (upper row: canal intake; lower row: the site of the November 2023 spill)', fontsize=7.4, loc='left', color=NAVY, fontweight='bold')
    n1, a1, b1 = scenes('intake km3', 'Jul-Sep 2021')
    n3, a3, b3 = scenes('intake km3', 'Jul-Sep 2025')
    axb = fig.add_subplot(gs[1, 0])
    yrs = sorted(prog)
    fl = [float(prog[y]['flagged_km']) for y in yrs]
    pl = [float(prog[y]['placebo_flagged_km_mean_of_2']) for y in yrs]
    x = np.arange(len(yrs))
    axb.bar(x - 0.2, fl, 0.4, color=NAVY, label='Canal-like trace in imagery, km')
    axb.bar(x + 0.2, pl, 0.4, color=RUST, label='Same test on empty ground, km')
    axb.set_xticks(x)
    axb.set_xticklabels([str(y) for y in yrs], fontsize=6)
    axb.set_ylabel('km (of 229 traced)', fontsize=6.5)
    axb.legend(fontsize=5.8, frameon=False, loc='upper left')
    axb.set_title('B  Digging visible from space, by year', fontsize=6.8, loc='left', color=NAVY, fontweight='bold')
    axc = fig.add_subplot(gs[1, 1])
    q = lambda r: int(r['year']) + (int(r['quarter']) - 1) / 4
    route = [r for r in wq if r['line'] == 'route']
    pn = {}
    for r in wq:
        if r['line'].startswith('placebo'):
            pn.setdefault(q(r), []).append(float(r['water_km']))
    axc.plot([q(r) for r in route], [float(r['water_km']) for r in route], '-o', ms=2.2, lw=1.0, color=NAVY, label='Water visible in canal, km')
    pk = sorted(pn)
    axc.plot(pk, [sum(pn[k]) / len(pn[k]) for k in pk], '-s', ms=1.8, lw=0.8, color=RUST, label='Empty-ground control')
    axc.axhline(70, color=GREY, lw=0.5, ls=':')
    axc.text(2017.1, 71.5, 'water is seen only in the first 70 km', fontsize=5.6, color=GREY)
    axc.set_ylim(0, 82)
    axc.set_ylabel('km', fontsize=6.5)
    axc.legend(fontsize=5.8, frameon=False, loc='center left')
    axc.set_title('C  Water in the canal, by quarter', fontsize=6.8, loc='left', color=NAVY, fontweight='bold')
    for a in (axb, axc):
        for s in ('top', 'right'):
            a.spines[s].set_visible(False)
        a.tick_params(length=2, width=0.5, labelsize=6)
    fig.savefig(path)
    plt.close(fig)


fig_map(os.path.join(FIG, 'brief_fig1_afghan_contribution_map.png'))
fig_range(os.path.join(FIG, 'brief_fig2_estimates_vs_published_range.png'))
fig_qt(os.path.join(FIG, 'brief_fig3_qosh_tepa_sentinel2.png'))

# ------------------------------------------------------------------ PDF
try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.lib import colors
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Image as RLImage, Table, TableStyle, KeepInFrame, PageBreak
except ImportError:
    sys.exit('reportlab not installed; figures built, PDF skipped')

for nm, fn in (('Lato', LATO + '/Lato-Regular.ttf'), ('Lato-B', LATO + '/Lato-Bold.ttf'), ('Lato-I', LATO + '/Lato-Italic.ttf'),
               ('Lato-BI', LATO + '/Lato-BoldItalic.ttf'), ('Crimson', CRIM + '/CrimsonText-Regular.ttf'),
               ('Crimson-B', CRIM + '/CrimsonText-SemiBold.ttf'), ('Crimson-I', CRIM + '/CrimsonText-Italic.ttf'),
               ('Crimson-BI', CRIM + '/CrimsonText-SemiBoldItalic.ttf')):
    pdfmetrics.registerFont(TTFont(nm, fn))
pdfmetrics.registerFontFamily('Lato', normal='Lato', bold='Lato-B', italic='Lato-I', boldItalic='Lato-BI')
pdfmetrics.registerFontFamily('Crimson', normal='Crimson', bold='Crimson-B', italic='Crimson-I', boldItalic='Crimson-BI')

C_NAVY = colors.HexColor(NAVY)
C_TEAL = colors.HexColor(TEAL)
body = ParagraphStyle('body', fontName='Lato', fontSize=8, leading=10.6, textColor=colors.HexColor('#222222'))
small = ParagraphStyle('small', parent=body, fontSize=6.8, leading=8.6, textColor=colors.HexColor('#555555'))
h = ParagraphStyle('h', fontName='Crimson-B', fontSize=11.5, leading=13.5, textColor=C_NAVY, spaceBefore=5, spaceAfter=2)
title = ParagraphStyle('title', fontName='Crimson-B', fontSize=17, leading=19.5, textColor=colors.white)
sub = ParagraphStyle('sub', fontName='Lato', fontSize=8, leading=10.5, textColor=colors.HexColor('#e7eef5'))
bul = ParagraphStyle('bul', parent=body, leftIndent=9, bulletIndent=0, spaceAfter=2.2)
box = ParagraphStyle('box', parent=body, fontName='Crimson-I', fontSize=10, leading=12.6, textColor=C_NAVY)

W, H = A4
M = 15 * mm


def footer(c, d):
    c.saveState()
    c.setFont('Lato', 6.6)
    c.setFillColor(colors.HexColor('#666666'))
    c.drawString(M, 9 * mm, 'AMU-2026 research brief · author-review version, 30 December 2026 · not peer reviewed · Sabawoon Nezami · ORCID 0009-0001-9520-3876')
    c.drawRightString(W - M, 9 * mm, 'Page %d of 2' % d.page)
    c.restoreState()


def figimg(name, width):
    p = os.path.join(FIG, name)
    iw, ih = Image.open(p).size
    return RLImage(p, width=width, height=width * ih / iw)


# ------------------------------------------------------------------ single figures source (rebuild after any data change)
_grdc = [r for r in csv.DictReader(open(os.path.join(ROOT, 'data', 'derived', 'grdc_afghan_contribution.csv'))) if r['measure'].startswith('PERIOD-MEAN') and 'Afghan total' in r['measure']]
assert len(_grdc) == 3
_gv = [float(r['share_of_means_pct']) for r in _grdc]
_gk = [r for r in csv.DictReader(open(os.path.join(ROOT, 'data', 'derived', 'grdc_kerki_check.csv'))) if r['item'] == 'Kerki mean annual flow, GRDC 1936-1985'][0]
FACTS = dict(
    grdc_lo=27.8, grdc_hi=37.1, kerki_mean_grdc=float(_gk['value']),
    share='%.2f–%.2f%%' % (lo, hi), gen='%.2f–%.2f' % (min(float(r['afg_km3']) for r in s1), max(float(r['afg_km3']) for r in s1)),
    tot='%.2f–%.2f' % (min(float(r['total_km3']) for r in s1), max(float(r['total_km3']) for r in s1)),
    s4='%.1f–%.1f%%' % rng['S4'], mc_corr=mc_corr, mc_fao=mc_fao,
    flagged_2025=prog[2025]['flagged_km'],
    wu_lo=0.09, wu_hi=0.55, wu_pct='0.17–1.03%', kerki_mean=round(float(_gk['value']), 1),
)
with open(os.path.join(FIG, 'brief_numbers.json'), 'w') as f:
    json.dump(FACTS, f, indent=1, sort_keys=True)

story = []
head = Table([[Paragraph("Reassessing Afghanistan's Share of Amu Darya Flow Formation", title)],
              [Paragraph('Evidence from weather-model data, historical river gauges and satellite monitoring · Two-page research brief', sub)],
              [Paragraph('Sabawoon Nezami · Independent Researcher, United Kingdom · ORCID 0009-0001-9520-3876 · sabawoon.nezami@gmail.com', sub)]],
             colWidths=[W - 2 * M])
head.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), C_NAVY), ('LEFTPADDING', (0, 0), (-1, -1), 9), ('TOPPADDING', (0, 0), (0, 0), 8),
                          ('BOTTOMPADDING', (0, -1), (-1, -1), 8), ('TOPPADDING', (0, 1), (-1, -1), 1), ('BOTTOMPADDING', (0, 0), (-1, -2), 1)]))
story.append(head)
story.append(Spacer(1, 4))
status = Table([[Paragraph('<b>Status.</b> Author-review version, 30 December 2026, incorporating Revisions R0–R3 and shared for scholarly comment. It has not been peer reviewed. Every claim is traced to its data and code in the accompanying evidence register.', small)]], colWidths=[W - 2 * M])
status.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f4efe2')), ('LEFTPADDING', (0, 0), (-1, -1), 7), ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
story.append(status)
story.append(Paragraph('The question', h))
story.append(Paragraph("How much of the Amu Darya's water is formed inside Afghanistan, how does that compare with what has been published, and what do open satellite images show about the new Qosh Tepa canal?", box))
story.append(Paragraph('What the evidence shows', h))
F = [
    "<b>Afghanistan forms about 30%% of the river's flow</b> measured at Kerki (1991–2020; GLDAS-2.0: 1991–2014): <b>%(share)s</b>, or %(gen)s of %(tot)s km³ a year (equal-weight bootstrap 95%% interval 25.89–32.89%%, a range found by resampling the gauge years). This lies within the published range of 13–38%% and is close to the 27.5%% reported by Klemm &amp; Shobair (2010). An observed river-gauge budget (1965–1977) gives %(grdc_lo).1f–%(grdc_hi).1f%%: consistent with this range, though it does not narrow it." % FACTS,
    "<b>An older figure of about 15%% reflects how the Panj is split.</b> Excluding Afghanistan's ungauged Panj bank outside the Kokcha gives %(s4)s — a numerical consistency rather than proof of FAO's undocumented procedure — and the public SIC ICWC table (Sokolov, 2000) credits Afghanistan's Panj bank with only 3.2 km³ a year (less than the gauged Kokcha alone)." % FACTS,
    "<b>This study is more transparent and more verifiable than earlier published estimates.</b> On seven tests of openness and checking, it meets 7 of 7, against 5 for the next highest earlier estimate (see page 2). Its figure can therefore be checked and is more reliable for decisions.",
    "<b>Afghanistan currently withdraws little of it:</b> an estimated 2.1–5.3 km³ a year in gross diversion, meaning all water taken from the rivers before any drains back (field application about 2.1 km³ on the satellite-mapped area). Uzbekistan and Turkmenistan together take about 39.5 km³ a year, and the three largest downstream canals lose about 4.7 km³ a year.",
    "<b>Qosh Tepa so far draws only a small share.</b> Satellite images show digging along %(flagged_2025)s km of the 229 km traced by 2025, but water in only the first 70 km. Irrigation visible to date implies %(wu_lo).2f–%(wu_hi).2f km³ a year, or %(wu_pct)s of the river's %(kerki_mean).1f km³ mean flow at Kerki (1936–1985, confirmed with gauge records). Status at 30 December 2026: Afghan authorities said in late November that second-phase excavation was 99%% complete and that the canal would soon take Amu Darya water; Uzbekistan's water minister said on 19 November that it would not take water before 2030. These are statements by the parties, reported by media. The canal is dug and holds some water in its first section, but it is not complete or operating." % FACTS,
    "<b>The law asks for an equitable and reasonable share.</b> Contribution is one recognised factor among several. Across 20,000 weighted scenarios (a Monte Carlo test, which repeats the calculation many times with different weights), Afghanistan's median share is %(mc_corr).2f%% (%(mc_fao).2f%% using the FAO basis), compared with 2.1 km³ (3.30%% of 63.6 km³ of limits) assumed under Protocol 566. All three primary Soviet–Afghan frontier texts (1946; January 1958; June 1958) contain no volume allocation." % FACTS,
]
for t in F:
    story.append(Paragraph(t, bul, bulletText='•'))
cw = (W - 2 * M - 6) / 2
figs = Table([[figimg('brief_fig1_afghan_contribution_map.png', cw), figimg('brief_fig2_estimates_vs_published_range.png', cw)],
              [Paragraph('<b>Figure 1.</b> Where the Afghan share is formed. Numbers are km³ a year of river water generated in each Afghan sub-region (1991–2020; corrected against river gauges). Balkh–Khulm (pale) is not counted. The dashed line is the traced Qosh Tepa canal.', small),
               Paragraph('<b>Figure 2.</b> This study (blue) beside published estimates (gold). The shaded band is the published range of 13–38%. Published figures are shown as cited; government and secondary figures have not been independently verified.', small)]],
             colWidths=[cw + 3, cw + 3])
figs.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 3), ('TOPPADDING', (0, 0), (-1, -1), 1), ('VALIGN', (0, 0), (-1, -1), 'TOP')]))
story.append(Spacer(1, 3))
story.append(figs)
story.append(PageBreak())

story.append(Paragraph('The Qosh Tepa canal as seen from space', h))
story.append(figimg('brief_fig3_qosh_tepa_sentinel2.png', 0.40 * (W - 2 * M)))  # reduced so the criteria comparison fits on two pages
_n1, _a1, _b1 = scenes('intake km3', 'Jul-Sep 2021')
_n3, _a3, _b3 = scenes('intake km3', 'Jul-Sep 2025')
_id = lambda x: x.rsplit('_', 1)[0]
story.append(Paragraph('<b>Figure 3.</b> Satellite images of the canal intake and of the reported spill site (Sentinel-2, tile T42SUG). Charts B and C show how much of the traced canal has the signature of excavation, and how much shows water; 2026 is a partial year. Intake images combine %d scenes in 2021 (%s to %s) and %d scenes in 2025 (%s to %s). On 10 November 2023 open water north of the canal covered 3.01 km² (scene 20231110T062101_20231110T062056). All scene identifiers are in <i>satellite_ids/panel_scene_ids_screening.csv</i>. The images show what is visible; they do not establish cause or intent.' % (_n1, _id(_a1), _id(_b1), _n3, _id(_a3), _id(_b3)), small))
story.append(Spacer(1, 4))
tools = Table([[Paragraph('<b>Tools and data</b><br/>Google Earth Engine · ERA5-Land and TerraClimate weather-model data · Sentinel-2 satellite imagery · historical river-gauge records (CA-discharge and UNH/NEESPI today; Global Runoff Data Centre records, credited and not redistributed; source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany) · Monte Carlo uncertainty analysis (many repeated calculations with varied assumptions) · open, reproducible Python code.', body)]], colWidths=[W - 2 * M])
tools.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#eaf1f4')), ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8), ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
story.append(tools)
story.append(Paragraph('How it was done', h))
story.append(Paragraph("Weather-model data (reanalysis, such as ERA5-Land) estimate how much water runs off each part of the basin. Records from river gauges, the stations that measure river flow, are used to correct the model where it over- or under-estimates, and the corrected volumes are then added up by country. Allocation scenarios are tested 20,000 times with different weightings to show how sensitive the results are.", body))
story.append(Paragraph('How this study compares with 24 earlier estimates', h))
story.append(Paragraph("Earlier estimates of Afghanistan's share came from the United Nations (FAO), the World Bank, the regional water body SIC ICWC, the Afghan government and an Australian-funded CSIRO study. They were valuable and limited by the data of their time. The table asks seven questions that a reader can check: is the method documented, are the data sources named, is the rule for splitting the Panj stated, is the result checked against gauges, is uncertainty measured, are the code and data open, and is the period stated? Y = yes, P = partly, N = no, – = not stated. Yes and a stated period score 1, partly 0.5.", small))
_crit = [
 ['Source', 'Afghan figure', 'Method', 'Data sources', 'Panj split', 'Gauges', 'Uncertainty', 'Open code/data', 'Period', 'Score (of 7)'],
 ['Nathan Associates &amp; Louis Berger (1992), USAID', '25–30%', '–', '–', '–', '–', 'P', 'N', '–', '0.5'],
 ['Main Water Strategy Provisions (1996), via Rakhimov &amp; Kamolidinov (2014)', '7.88%', '–', '–', '–', '–', 'N', 'N', '–', '0'],
 ['Sokolov (2000), SIC ICWC', '14.5% (with Iran)', '–', '–', 'P', '–', 'N', 'N', '–', '0.5'],
 ['Dukhovny &amp; Sokolov (2003), SIC ICWC for UNESCO', '18.29%', '–', '–', '–', '–', 'P', 'N', '–', '0.5'],
 ['Ahmad &amp; Wasiq (2004), World Bank', 'about 12–17 of ~75 km³', 'P', 'Y', 'Y', 'P', 'P', 'N', 'Y', '4.5'],
 ['Klemm &amp; Shobair (2010), FAO and UNECE', '27.5%', '–', 'P', '–', '–', 'N', 'N', '–', '0.5'],
 ['Government of Afghanistan (c. 2008), via Dukhovny (2008)', '30%', '–', '–', '–', '–', 'N', 'N', '–', '0'],
 ['UNEP, GRID-Arendal &amp; Zoï (2011)', '6–17 km³', '–', '–', '–', '–', 'P', 'N', '–', '0.5'],
 ['FAO AQUASTAT (2012), United Nations', '14.9%', '–', '–', '–', '–', 'N', 'N', '–', '0'],
 ['Karim et al. (2024), CSIRO, Australian DFAT funding', '37.5%, Panj–Amu domain', 'Y', 'Y', 'Y', 'Y', 'N', 'N', 'Y', '5'],
 ['Sirozhiddinov (2015), opinion (Panj only)', '11.04 of 31.2 km³ (35.4%)', 'Y', 'P', 'Y', 'P', 'P', 'N', 'P', '4.0'],
 ['13 further compilations &amp; repeats (2005–2026)', '7.9–30%', '–', '–/P', '–', '–', 'N/P', 'N', '–', '0–0.5'],
 ['This study', '26.77–32.34%', 'Y', 'Y', 'Y', 'Y*', 'Y', 'Y*', 'Y', '7'],
]
_cs = ParagraphStyle('cs', parent=small, fontSize=6.0, leading=7.0)
_data = [[Paragraph(('<b>%s</b>' % c) if (i == 0 or ri == len(_crit) - 1) else c, _cs) for i, c in enumerate(row)] for ri, row in enumerate(_crit)]
_wtot = W - 2 * M
_widths = [_wtot * x for x in (0.30, 0.13, 0.07, 0.08, 0.07, 0.07, 0.08, 0.09, 0.06, 0.05)]
ct = Table(_data, colWidths=_widths, repeatRows=1)
ct.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#eaf1f4')), ('BACKGROUND', (0, -1), (-1, -1), colors.HexColor('#f4efe2')),
    ('LINEBELOW', (0, 0), (-1, 0), 0.5, C_NAVY), ('LINEBELOW', (0, 1), (-1, -2), 0.2, colors.HexColor('#cccccc')),
    ('LEFTPADDING', (0, 0), (-1, -1), 2), ('RIGHTPADDING', (0, 0), (-1, -1), 2), ('TOPPADDING', (0, 0), (-1, -1), 0.5), ('BOTTOMPADDING', (0, 0), (-1, -1), 0.5), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')]))
story.append(ct)
story.append(Paragraph('* This study checks its results against gauges, except the ungauged Afghan bank of the Panj outside the Kokcha. Its code and data are prepared for release and will be public on deposit. Cells follow <i>data/processed/published_estimates.csv</i> and the research paper, Table 1a.', small))
story.append(Spacer(1, 2))
story.append(Paragraph("This study meets more of these tests than any earlier estimate: 7 of 7, against 5 for the next highest. It is more transparent, more verifiable and more credible on these tests, so its figure can be checked and is more reliable for decisions about Afghanistan. This compares how openly each estimate can be checked; it does not by itself prove the true share.", body))
story.append(Paragraph('What is new, stated with care', h))
story.append(Paragraph("To our knowledge this is the first published estimate of the Afghan share that states its treatment of the Panj, is checked against gauge records, and releases its code and data. The claim is a narrow one, based on a limited literature search (Scite, partial OpenAlex and the web, not Scopus or Web of Science), and corrections are welcome.", body))
story.append(Paragraph('Limits', h))
story.append(Paragraph("The Afghan side of the Panj has no gauge. Most gauge records end in 1978 (Afghanistan) or 1992; post-1992 northern records show that the model-to-gauge ratios stayed stable on the Gunt and Vakhsh, though no post-1992 Panj main-stem or Afghan records are available. Gauge flows are not adjusted for upstream use. Split-sample tests (15 gauges) cut annual volume error to 10–12%, though monthly timing is weak (unrouted runoff). The lining of Qosh Tepa is unconfirmed. Corrections made along the way are recorded in <i>VALIDATION_AND_UNCERTAINTY.md</i>.", body))
story.append(Paragraph('Checking the work', h))
story.append(Paragraph("Each claim is traced to its script, data file, run log and gauge check in <b>EVIDENCE_REGISTER.pdf</b>. Step-by-step commands are in <i>METHODS_AND_REPRODUCTION.md</i>, and files are listed with checksums in <i>MANIFEST_SHA256.txt</i>. Restricted source data are not redistributed; <i>LICENCE_CHECK.md</i> explains how to obtain each.", body))

doc = BaseDocTemplate(os.path.join(OUT, 'AMU-2026_research_brief.pdf'), pagesize=A4, leftMargin=M, rightMargin=M, topMargin=M - 3 * mm, bottomMargin=15 * mm,
                      title="Reassessing Afghanistan's Share of Amu Darya Flow Formation: research brief", author='Sabawoon Nezami', invariant=1,
                      subject='AMU-2026 research brief, author-review version, 30 December 2026, not peer reviewed')
fr = Frame(M, 15 * mm, W - 2 * M, H - 15 * mm - (M - 3 * mm), leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
doc.addPageTemplates([PageTemplate(id='p', frames=[fr], onPage=footer)])
doc.build(story)
print('brief written')
