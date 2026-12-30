#!/usr/bin/env python3
"""AMU-2026: build the shareable evidence bundle (evidence_bundle/) and its zip archives.  Idempotent: re-running on unchanged
inputs reproduces identical files (fixed zip timestamps, no wall-clock text; the provenance line quotes the last commit that
touched the inputs).

Usage (repository root):   python3 src/build_evidence_bundle.py        (optionally  --no-brief  to skip the PDF brief)
PDF output needs reportlab, matplotlib and pillow; the script re-uses /workspace/amu_bundle_venv if present.

Inputs  : reports/drafts/evidence_register.md, reports/drafts/position_paper_evidence.md (parsed; never edited), src/, gee/,
          data/processed/, logs/, maps/, UNCERTAINTY.md, DATA_MANIFEST.csv, selected reports/*.md.
Outputs : evidence_bundle/{README.md, EVIDENCE_REGISTER.(md|csv|pdf), METHODS_AND_REPRODUCTION.md, VALIDATION_AND_UNCERTAINTY.md,
          LICENCE_CHECK.md, EXTERNAL_SOURCE_STATUS.md, OPEN_ITEMS.md, MANIFEST_SHA256.txt, code/, data_derived/, logs/, figures/,
          satellite_ids/, methods_reports/, AMU-2026_research_brief.pdf} and two zips (email-sized and full).
The author's private notes/ folder is never read."""
import csv, fnmatch, glob, hashlib, io, json, os, re, shutil, subprocess, sys, zipfile
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'evidence_bundle')
VER = 'v0.1'  # archive file-name suffix only (kept so existing file names and links stay valid)
STATUS = 'author-review version, 30 December 2026'
STATUS_SHORT = 'author-review version'
BNAME = 'AMU-2026_evidence_bundle_' + VER
VENV_SITE = glob.glob('/workspace/amu_bundle_venv/lib/python3*/site-packages')
AUTHOR = dict(name='Sabawoon Nezami', aff='Independent Researcher, United Kingdom', orcid='0009-0001-9520-3876', email='sabawoon.nezami@gmail.com')
EMAIL_ZIP_LIMIT_MB = 20
TITLE_RP = "Reassessing Afghanistan's Share of Amu Darya Flow Formation: Evidence from Reanalysis, Historical Gauges and Satellite Monitoring"
TITLE_PP = "The Upstream Riparian: Afghanistan's Equitable Entitlement in the Amu Darya Basin"


def R(*p):
    return os.path.join(ROOT, *p)


def O(*p):
    return os.path.join(OUT, *p)


def git(*a):
    return subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True, text=True).stdout.strip()


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def readtext(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def rdcsv(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def human_date(iso):
    import datetime
    d = datetime.date.fromisoformat(iso[:10])
    return '%d %s %d' % (d.day, d.strftime('%B'), d.year)


# ------------------------------------------------------------------------------------------ provenance
INPUT_PATHS = ['src', 'gee', 'data/processed', 'data/derived', 'logs', 'maps', 'UNCERTAINTY.md', 'DATA_MANIFEST.csv',
               'reports/drafts/evidence_register.md', 'reports/drafts/position_paper_evidence.md']
SRC_COMMIT = git('log', '-1', '--format=%H', '--', *INPUT_PATHS)
SRC_DATE = git('log', '-1', '--format=%cI', '--', *INPUT_PATHS)
DIRTY = bool(git('status', '--porcelain', '--', *INPUT_PATHS))
PROV = 'repository commit %s (%s)%s' % (SRC_COMMIT[:7], human_date(SRC_DATE), '; working copy had uncommitted changes to the inputs' if DIRTY else '')
BUILD_DATE = human_date(SRC_DATE)

# ------------------------------------------------------------------------------------------ British English sweep
US_UK = [('analyze', 'analyse'), ('analyzed', 'analysed'), ('analyzing', 'analysing'), ('analyzes', 'analyses'), ('modeled', 'modelled'),
         ('modeling', 'modelling'), ('color', 'colour'), ('colors', 'colours'), ('colored', 'coloured'), ('behavior', 'behaviour'),
         ('organization', 'organisation'), ('organizations', 'organisations'), ('normalize', 'normalise'), ('normalized', 'normalised'),
         ('summarize', 'summarise'), ('summarized', 'summarised'), ('recognize', 'recognise'), ('recognized', 'recognised'),
         ('utilize', 'utilise'), ('minimize', 'minimise'), ('maximize', 'maximise'), ('characterize', 'characterise'),
         ('standardize', 'standardise'), ('prioritize', 'prioritise'), ('optimize', 'optimise'), ('finalize', 'finalise'),
         ('emphasize', 'emphasise'), ('categorize', 'categorise'), ('neighbor', 'neighbour'), ('neighbors', 'neighbours'),
         ('favor', 'favour'), ('honor', 'honour'), ('gray', 'grey'), ('kilometer', 'kilometre'), ('kilometers', 'kilometres'),
         ('meter', 'metre'), ('meters', 'metres'), ('artifact', 'artefact'), ('artifacts', 'artefacts'), ('catalog', 'catalogue'),
         ('license', 'licence'), ('licenses', 'licences'), ('naturalized', 'naturalised'), ('naturalize', 'naturalise'),
         ('generalize', 'generalise'), ('realize', 'realise'), ('visualize', 'visualise'), ('parameterize', 'parameterise'),
         ('center', 'centre'), ('centers', 'centres'), ('defense', 'defence'), ('fulfill', 'fulfil'), ('labeled', 'labelled'),
         ('labeling', 'labelling'), ('traveled', 'travelled'), ('canceled', 'cancelled'), ('judgment', 'judgement')]
US_RE = {u: re.compile(r'(?<![A-Za-z0-9_/.\-`])' + u + r'(?![A-Za-z0-9_/\-`])') for u, _ in US_UK}
# words that stay as written (proper names, units, code, quotations, ratios such as "meter" in "parameter")
US_SKIP_LINE = re.compile(r'(https?://|^\s*\||`[^`]*(center|license|color|catalog|meter)[^`]*`|"[^"]{20,}"|“[^”]{20,}”)', re.I)


def britishise(text, report=None, label=''):
    """Replace US spellings in prose; skip URL lines, code spans, quotations and proper names (capitalised forms are left alone)."""
    out = []
    for line in text.split('\n'):
        if US_SKIP_LINE.search(line) and ('http' in line or '"' in line or '“' in line):
            out.append(line)
            continue
        for (u, k) in US_UK:
            if u in ('license', 'licenses'):
                # keep the verb "to license"; keep capitalised proper names (MIT License)
                pat = re.compile(r'(?<![A-Za-z0-9_/.\-`])(?<!to )' + u + r'(?![A-Za-z0-9_/\-`])')
            else:
                pat = US_RE[u]
            new, n = pat.subn(k, line)
            if n:
                if report is not None:
                    report.append((label, u, k, n))
                line = new
        out.append(line)
    return '\n'.join(out)


LANG_REPORT = []
LEFTOVER = []


def sweep_check(label, text):
    """Report any US spelling still present (after britishise) outside quotations/URLs."""
    for line in text.split('\n'):
        if US_SKIP_LINE.search(line) and ('http' in line or '"' in line or '“' in line):
            continue
        for u, _ in US_UK:
            if u in ('license', 'licenses', 'center', 'centers', 'meter', 'meters'):
                continue
            if US_RE[u].search(line):
                LEFTOVER.append((label, u, line.strip()[:100]))


# ------------------------------------------------------------------------------------------ markdown table parser
def split_row(line):
    cells, cur, tick = [], '', False
    for ch in line.strip().strip('|'):
        if ch == '`':
            tick = not tick
        if ch == '|' and not tick:
            cells.append(cur.strip())
            cur = ''
        else:
            cur += ch
    cells.append(cur.strip())
    return cells


def parse_tables(md):
    tables, sect, i, lines = [], '', 0, md.split('\n')
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('#'):
            sect = ln.lstrip('#').strip()
        if ln.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s:\-|]+\|\s*$', lines[i + 1]):
            hdr = split_row(ln)
            rows = []
            i += 2
            while i < len(lines) and lines[i].startswith('|'):
                rows.append(split_row(lines[i]))
                i += 1
            tables.append((sect, hdr, rows))
            continue
        i += 1
    return tables


def clean_md(t):
    t = re.sub(r'\*\*(.+?)\*\*', r'\1', t)
    return t.replace('<br>', ' ').strip()


# ------------------------------------------------------------------------------------------ file index and chain rules
IDX = {}
for base in ('data/processed', 'data/derived', 'reports', 'logs', 'src', 'maps', 'gee'):
    for dp, dn, fn in os.walk(R(base)):
        if '__pycache__' in dp:
            continue
        for f in fn:
            rel = os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, '/')
            IDX.setdefault(f, []).append(rel)
ALLREL = sorted({p for v in IDX.values() for p in v})

# producing script (writer) for each derived file, by glob on relative path; first match wins
PRODUCERS = [
    ('data/derived/grdc_*', 'grdc_validation.py'),
    ('data/processed/catchment_*_hybas8.geojson', 'gee_runoff_screening.py'), ('data/processed/delineation_summary.json', 'gee_runoff_screening.py'),
    ('data/processed/domain_ids.json', 'gee_runoff_screening.py'), ('data/processed/country_parts_*_LSIB2017.geojson', 'gee_runoff_screening.py'),
    ('data/processed/country_areas.json', 'gee_runoff_screening.py'), ('data/processed/boundary_comparison_*', 'gee_runoff_screening.py'),
    ('data/processed/terminal_tributary_subtrees.json', 'check_kerki_terminal_tribs.py'),
    ('data/processed/checkpoints/*', 'gee_runoff_screening.py'), ('data/processed/national_runoff_*', 'aggregate_screening.py'),
    ('data/processed/negative_runoff_*', 'aggregate_screening.py'), ('data/processed/volume_closure_*', 'aggregate_screening.py'),
    ('data/processed/context_2024_2025_*', 'aggregate_screening.py'), ('data/processed/checkpoint_inventory.csv', 'aggregate_screening.py'),
    ('data/processed/crosscheck/checkpoints/*', 'crosscheck_gee.py'), ('data/processed/crosscheck/region_areas.json', 'crosscheck_gee.py'),
    ('data/processed/crosscheck/*', 'crosscheck_analyze.py'),
    ('data/processed/validation/afghanistan_kerki_excl_blind_rivers_screening.csv', 'sensitivity_blind_rivers.py'),
    ('data/processed/validation/station_inventory.csv', 'station_inventory.py'), ('data/processed/validation/station_candidates.json', 'export_station_candidates.py'),
    ('data/processed/validation/neespi_station_meta.json', 'fetch_neespi.py'),
    ('data/processed/validation/station_catchments_*', 'gee_station_validation.py'), ('data/processed/validation/station_delineation_*', 'gee_station_validation.py'),
    ('data/processed/validation/checkpoints/*', 'gee_station_validation.py'),
    ('data/processed/validation/*', 'validation_compare.py'),
    ('data/processed/addon/checkpoints/*', 'addon_gee.py'), ('data/processed/addon/addon_regions.*', 'addon_gee.py'),
    ('data/processed/addon/fairshare_t33_*', 'fairshare_t33.py'), ('data/processed/addon/fairshare_*', 'addon_fairshare.py'),
    ('data/processed/addon/afghan_*', 'addon_afghan_use.py'), ('data/processed/addon/nine_km3_claim_verification.csv', 'addon_afghan_use.py'),
    ('data/processed/addon/climate_*', 'addon_climate_need.py'), ('data/processed/addon/spi_*', 'addon_climate_need.py'),
    ('data/processed/addon/population_*', 'addon_climate_need.py'), ('data/processed/addon/need_vulnerability.csv', 'addon_climate_need.py'),
    ('data/processed/addon/ipc_north_afghanistan.csv', 'addon_climate_need.py'), ('data/processed/addon/gauge_*', 'addon_trends_gauges.py'),
    ('data/processed/addon/qosh_offset_*', 'addon_qosh_offset.py'), ('data/processed/addon/arithmetic_checks.csv', 'bundle_arithmetic_checks.py'),
    ('data/processed/efficiency/*', 'scenario_calc.py'), ('data/processed/glacier/glacier_imbalance_*', 'glacier_compare_runoff.py'),
    ('data/processed/glacier/*', 'glacier_by_country.py'),
    ('data/processed/qosh_tepa/osm_*', 'qosh_tepa_maps.py'), ('data/processed/qosh_tepa/qosh_tepa_route_traced_*', 'qosh_tepa_route.py'),
    ('data/processed/qosh_tepa/qosh_tepa_route_snapped_*', 'qosh_tepa_stations.py'), ('data/processed/qosh_tepa/stations*', 'qosh_tepa_stations.py'),
    ('data/processed/qosh_tepa/station_quarter_indices*', 'qosh_tepa_progress.py'), ('data/processed/qosh_tepa/station_year_flags*', 'qosh_tepa_analyze_progress.py'),
    ('data/processed/qosh_tepa/water_by_quarter_screening.csv', 'qosh_tepa_analyze_progress.py'), ('data/processed/qosh_tepa/progress_by_year_screening.csv', 'qosh_tepa_analyze_progress.py'),
    ('data/processed/qosh_tepa/water_by_quarter_narrow_screening.csv', 'qosh_tepa_progress_summary.py'), ('data/processed/qosh_tepa/progress_*', 'qosh_tepa_progress_summary.py'),
    ('data/processed/qosh_tepa/route_station_quarter_detail*', 'qosh_tepa_progress_summary.py'), ('data/processed/qosh_tepa/segment_first_detection*', 'qosh_tepa_firstdetect.py'),
    ('data/processed/qosh_tepa/landsat_*', 'qosh_tepa_landsat.py'), ('data/processed/qosh_tepa/command_area_*', 'qosh_tepa_cropland_summary.py'),
    ('data/processed/qosh_tepa/wateruse_*', 'qosh_tepa_cropland_summary.py'), ('data/processed/qosh_tepa/canal_flank_*', 'qosh_tepa_seepage.py'),
    ('data/processed/qosh_tepa/panel_scene_ids_*', 'qosh_tepa_seepage.py'), ('data/processed/qosh_tepa/spill_site_monthly_*', 'qosh_tepa_spill_site.py'),
    ('data/processed/qosh_tepa/spill_site_scene_*', 'qosh_tepa_seepage.py'),
]
SCRIPT_LOG = [  # script -> (run log(s), date(s), raw logs)
    (('gee_runoff_screening.py', 'aggregate_screening.py', 'check_kerki_terminal_tribs.py'), 'logs/gate4-6_run_log.md', '6 Dec 2026'),
    (('crosscheck_gee.py', 'crosscheck_analyze.py'), 'logs/crosscheck_run_log.md', '6 Dec 2026 (analysis re-run 7 Dec 2026, 00:05)'),
    (('gee_station_validation.py', 'validation_compare.py', 'export_station_candidates.py', 'fetch_neespi.py', 'station_inventory.py', 'sensitivity_blind_rivers.py'), 'logs/gate7-9_run_log.md', '6 Dec 2026'),
    (('qosh_tepa_*',), 'logs/qosh_tepa_run_log.md', '6 Dec 2026'),
    (('addon_*',), 'logs/addon_run_log.md', '6–7 Dec 2026'),
    (('fairshare_t33.py',), 'logs/fairshare_t33_run1.txt', '7 Dec 2026'),
    (('grdc_validation.py',), 'logs/grdc_validation_run_log.md', '7 Dec 2026'),
    (('bundle_arithmetic_checks.py',), 'logs/arithmetic_checks_run.txt', 'bundle build (see MANIFEST)'),
    (('glacier_by_country.py', 'glacier_compare_runoff.py'), 'logs/glacier_run_log.md', '7 Dec 2026'),
    (('scenario_calc.py',), 'logs/efficiency_run_log.md', '7 Dec 2026'),
    (('published_estimates_decomposition.py',), 'logs/published_estimates_decomposition_run_log.md', '7 Dec 2026'),
    (('r1_*',), 'logs/r1/r1_run_log.txt', '26 Dec 2026'),
    (('r2_*',), 'logs/r2/r2_run4.txt', '26 Dec 2026'),
    (('r3_use_components.py',), 'logs/r3/r3_use_run.txt', '26 Dec 2026'),
    (('r3_glacier_*',), 'logs/r3/r3_glacier_run.txt', '26 Dec 2026'),
    (('r3_allocation_scenarios.py',), 'logs/r3/r3_allocation_run.txt', '26 Dec 2026'),
    (('audit_recompute.py',), 'reports/audit/audit_numbers_checked.csv', '26 Dec 2026'),
]
RERUN_OK = {'validation_compare.py', 'crosscheck_analyze.py', 'aggregate_screening.py', 'fairshare_t33.py', 'addon_fairshare.py', 'addon_qosh_offset.py',
            'addon_afghan_use.py', 'addon_climate_need.py', 'addon_trends_gauges.py', 'qosh_tepa_cropland_summary.py', 'bundle_arithmetic_checks.py',
            'glacier_by_country.py', 'glacier_compare_runoff.py', 'scenario_calc.py', 'grdc_validation.py'}

# topic rules: (regex on claim+source text) -> extras. Fields: data (globs), script, validation, fig
VALID_GAUGE = ('Gauge-corrected against historical records: station_validation_metrics_screening.csv, validation_ratios_by_dataset_screening.csv, '
               'kerki_subperiods_screening.csv (see VALIDATION_AND_UNCERTAINTY.md, section 2)')
TOPICS = [
    (r'HydroBASINS|catchment|135,570|285,86|Balkh/Khulm', dict(data=['data/processed/catchment_kerki_hybas8.geojson', 'data/processed/country_parts_kerki_LSIB2017.geojson'], script=['gee_runoff_screening.py'],
        val='Area closure <= 0.02 km2 per domain (gate 4/6 log); catchment area vs gauge-station area ratios in station_validation_metrics_screening.csv (U-01, U-02)')),
    (r'closure', dict(val='Monthly volume closure (sum of country parts vs whole domain) in volume_closure_screening.csv')),
    (r'[Gg]auge ratio|Kunduz|NSE|Khulm at Tangi|validation|40.60%|datasets fail', dict(data=['data/processed/crosscheck/validation_ratios_by_dataset_screening.csv'], script=['crosscheck_analyze.py'], val=VALID_GAUGE)),
    (r'26\.77|S1 |Afghan share|contribution|S2–S4|S4|Panj|AFG|Kerki totals|reconcil', dict(data=['data/processed/crosscheck/reconciliation_screening.csv'], script=['crosscheck_analyze.py'], val=VALID_GAUGE)),
    (r'Qosh Tepa|km 0–70|new green|signature|spill|[Oo]pen water|Crosslin|pond', dict(fig='qosh', data=['data/processed/qosh_tepa/progress_by_year_narrow_screening.csv', 'data/processed/qosh_tepa/water_by_quarter_narrow_screening.csv'],
        script=['qosh_tepa_analyze_progress.py', 'qosh_tepa_progress_summary.py'],
        val='Remote-sensing result: no gauge exists on the canal. Placebo lines (empty ground at +/-3 km) bound the false-positive rate (progress_by_year_*_screening.csv); '
        'imagery cross-checked with Landsat 8/9 (landsat_summer_green_screening.csv); published reports compared in qosh_tepa_satellite_watch.md section 1')),
    (r'[Nn]ew green|implies 0\.09|greening|command.area', dict(data=['data/processed/qosh_tepa/command_area_summary_screening.csv', 'data/processed/qosh_tepa/wateruse_screening.csv', 'data/processed/qosh_tepa/landsat_summer_green_screening.csv'],
        script=['qosh_tepa_cropland.py', 'qosh_tepa_cropland_summary.py', 'qosh_tepa_landsat.py'])),
    (r'[Oo]pen water|pond|spill|breach', dict(data=['data/processed/qosh_tepa/spill_site_scene_water_screening.csv', 'data/processed/qosh_tepa/spill_site_monthly_water_screening.csv'],
        script=['qosh_tepa_spill_site.py', 'qosh_tepa_seepage.py'])),
    (r'9 km³|9 km3', dict(data=['data/processed/addon/nine_km3_claim_verification.csv'], documentary=True,
        val='Documentary check: 1946 Agreement (English and Russian texts read in full) and 1958 Treaty water articles contain no quantity; secondary chain recorded in nine_km3_claim_verification.csv (UNCERTAINTY U-29)')),
    (r'Monte Carlo|OAT|scenario|Allocation|fair-share|Table 7|[Ee]xisting-use|Status quo|status quo', dict(data=['data/processed/addon/fairshare_t33_scenarios.csv'], script=['fairshare_t33.py'],
        val='Sensitivity rather than gauge validation: 20,000 Dirichlet draws (fixed seed) and one-at-a-time tests (fairshare_t33_montecarlo_summary.csv, fairshare_t33_oat_sensitivity.csv); inputs from published tables, see fairshare_inputs.csv')),
    (r'[Uu]se |irrigated|cropland|Table 6', dict(data=['data/processed/addon/afghan_use_vs_contribution.csv', 'data/processed/addon/afghan_irrigated_proxy_trend.csv'], script=['addon_afghan_use.py'], val='Use is not gauged: satellite irrigated-area proxy compared with published use (afghan_use_vs_contribution.csv); NDVI proxy not validated in the field (U-30, U-32)')),
    (r'[Pp]opulation|IPC|[Uu]ndernourish|per-resident|Per-person|SPI|drought', dict(val='Not a gauge quantity: population (GHSL), published IPC/WDI figures and SPI from reanalysis precipitation; see need_vulnerability.csv and U-36')),
    (r'[Tt]rend|Table 9|Nurek', dict(val='Gauge-based: Mann-Kendall and Sen slope on observed annual series (gauge_trends.csv); series not naturalised (U-18, U-35)')),
    (r'Offset|lining|Lining|offset|efficiency|[Cc]anal losses|Karakum', dict(data=['data/processed/addon/qosh_offset_required_gain.csv', 'data/processed/efficiency/efficiency_figures.csv'], script=['addon_qosh_offset.py', 'scenario_calc.py'],
        val='Scenario arithmetic: assumptions listed in UNCERTAINTY.md U-34; published efficiency figures in efficiency_figures.csv with their sources')),
    (r'arithmetic|times|per resident|÷|= ?\d', dict(data=['data/processed/addon/arithmetic_checks.csv'], script=['bundle_arithmetic_checks.py'], val='Re-computation against the quoted value in arithmetic_checks.csv')),
    (r'[Gg]lacier', dict(data=['data/processed/glacier/glacier_imbalance_vs_screening_runoff.csv'], script=['glacier_compare_runoff.py'], val='Mass-balance term compared with screening runoff by country; periods differ (2000–2019 vs 1991–2020): indicative only (U-17)')),
    (r'novelty|To our knowledge', dict(script=[], data=['logs/rem11_search_log.md'], val='Literature search record (Scite, OpenAlex partial, web); not a Scopus/Web of Science search')),
]
GEE_ID = re.compile(r"['\"]((?:ECMWF|IDAHO_EPSCOR|NASA|UCSB-CHG|MODIS|COPERNICUS|LANDSAT|WWF|USDOS|FAO|JRC|ESA|projects|USGS)/[A-Za-z0-9_./\-]+)['\"]")


def gee_ids(script):
    p = R('src', script)
    if not os.path.exists(p):
        p = R('data/processed/efficiency', script)
    if not os.path.exists(p):
        return []
    return sorted(set(GEE_ID.findall(readtext(p))))


def expand(token):
    """Resolve a backticked token from a register to repository-relative paths."""
    tok = token.strip().strip('`')
    if not re.search(r'\.(csv|json|geojson|md|py|js|txt|png)$|/$|\*', tok):
        return []
    if '*' in tok:
        pat = tok if '/' in tok else '*/' + tok
        return [p for p in ALLREL if fnmatch.fnmatch(p, pat) or fnmatch.fnmatch(os.path.basename(p), tok)]
    if tok.endswith('/'):
        return [p for p in ALLREL if p.startswith(tok)][:3]
    if tok in ALLREL or os.path.exists(R(tok)):
        return [tok]
    return IDX.get(os.path.basename(tok), [])


def producer(rel):
    for pat, sc in PRODUCERS:
        if fnmatch.fnmatch(rel, pat):
            return sc
    return None


def log_for(script):
    for pats, lg, dt in SCRIPT_LOG:
        if any(fnmatch.fnmatch(script, p) for p in pats):
            return lg, dt
    return None, None


# ------------------------------------------------------------------------------------------ register
def parse_trace(cell):
    """Parse the author's trace cell:  **E01**: `scripts` → `data` → `logs` → figure/image ID → gauge/check: text."""
    if not cell or '→' not in cell:
        return None
    parts = [x.strip() for x in cell.split('→')]
    m = re.match(r'\*\*(E\d+)\*\*:?\s*(.*)', parts[0])
    tid = m.group(1) if m else ''
    p0 = m.group(2) if m else parts[0]
    scripts = [os.path.basename(x) for x in re.findall(r'`([^`]+)`', p0) if x.endswith('.py')]
    data = []
    for tk in re.findall(r'`([^`]+)`', parts[1] if len(parts) > 1 else ''):
        for f in expand(tk) or ([] if '/' not in tk else []):
            data.append(f)
    logs = []
    for tk in re.findall(r'`([^`]+)`', parts[2] if len(parts) > 2 else ''):
        lg = expand(tk if '/' in tk else 'logs/' + tk) or expand(tk)
        logs += lg if lg else [tk]
    ids = re.sub(r'^(none)$', '', clean_md(parts[3]) if len(parts) > 3 else '').strip()
    chk = clean_md(parts[4]) if len(parts) > 4 else ''
    chk = re.sub(r'^gauge/check:\s*', '', chk)
    if chk.lower() == 'none':
        chk = ''
    return dict(id=tid, scripts=scripts, data=data, logs=logs, ids=ids, check=chk)


def build_register():
    rows, external = [], []
    srcs = [('reports/drafts/evidence_register.md', 'Research paper', 'RP'), ('reports/drafts/position_paper_evidence.md', 'Position paper', 'PP')]
    for path, paper, pre in srcs:
        md = readtext(R(path))
        n = 0
        for sect, hdr, trows in parse_tables(md):
            h = [c.lower() for c in hdr]
            ci = next((i for i, c in enumerate(h) if c.startswith('claim')), None)
            si = next((i for i, c in enumerate(h) if c.startswith('source')), None)
            ti = next((i for i, c in enumerate(h) if c.startswith('status')), None)
            tri = next((i for i, c in enumerate(h) if c.startswith('trace')), None)
            if ti is None and si is not None and 'status' in h[si]:
                ti = si
            if ci is None or si is None or ti is None:
                if pre == 'PP' and sect.startswith('A.'):
                    for r in trows:
                        external.append(dict(paper=paper, sect=sect, a=clean_md(r[0]), b=clean_md(r[1]), c=clean_md(r[2]) if len(r) > 2 else ''))
                continue
            sec_tag = 'B' if sect.startswith('B.') else ('D' if sect.startswith('D.') else '')
            numi = 0 if h[0] == '#' else None
            for k, r in enumerate(trows, 1):
                if len(r) <= max(ci, si, ti):
                    continue
                rid = '%s%s-%s' % (pre, ('-' + sec_tag) if sec_tag else '', (r[numi].zfill(2) if numi is not None and r[numi].isdigit() else str(k).zfill(2)))
                claim, source, status = clean_md(r[ci]), r[si], clean_md(r[ti])
                if 'OA]' in status:
                    rows.append(dict(id=rid, paper=paper, claim=claim, source_cell=source, status=status, trace=(r[tri] if tri is not None and len(r) > tri else '')))
                else:
                    external.append(dict(paper=paper, sect=sect, a=rid, b=claim, c=clean_md(source) + ' — ' + status))
    for r in rows:
        files = []
        for t in re.findall(r'`([^`]+)`', r['source_cell']):
            files += expand(t)
        files = list(OrderedDict.fromkeys(files))
        data = [f for f in files if f.startswith('data/processed') or f.startswith('data/derived/grdc') or f.startswith('logs/rem11')]
        scripts = [os.path.basename(f) for f in files if f.endswith('.py')]
        reports = [f for f in files if f.startswith('reports/')]
        val, fig, extra_data = [], '', []
        text = r['claim'] + ' ' + r['source_cell']
        for pat, ex in TOPICS:
            if re.search(pat, r['claim'] if ex.get('documentary') else text):
                for g in ex.get('data', []):
                    extra_data.append(g)
                scripts += ex.get('script', [])
                if ex.get('val') and ex['val'] not in val:
                    val.append(ex['val'])
                if ex.get('fig'):
                    fig = ex['fig']
                if ex.get('documentary'):
                    r['documentary'] = True
        data = list(OrderedDict.fromkeys(data + [d for d in extra_data if os.path.exists(R(d))]))
        for d in list(data):
            sc = producer(d)
            if sc:
                scripts.append(sc)
        scripts = list(OrderedDict.fromkeys([s for s in scripts if s]))
        logs, dates = [], []
        for s in scripts:
            lg, dt = log_for(s)
            if lg and lg not in logs:
                logs.append(lg)
                dates.append(dt)
        ids = []
        if fig == 'qosh':
            ids = ['figures/qt_*.png', 'satellite_ids/panel_scene_ids_screening.csv', 'satellite_ids/spill_site_scene_water_screening.csv']
        for s in scripts:
            ids += ['EE: ' + g for g in gee_ids(s) if g.count('/') >= 1][:6]
        ids = list(OrderedDict.fromkeys(ids))
        tr = parse_trace(r.get('trace', ''))
        if tr:
            r['trace_id'] = tr['id']
            scripts = list(OrderedDict.fromkeys(tr['scripts'] + scripts))
            data = list(OrderedDict.fromkeys(tr['data'] + data))
            logs = list(OrderedDict.fromkeys(tr['logs'] + logs))
            if tr['ids']:
                ids = [tr['ids']] + ids
            if tr['check']:
                val = [tr['check']] + [v for v in val if v not in (tr['check'],)]
        r['script'] = scripts
        r['data'] = data
        r['reports'] = reports
        r['log'] = logs
        r['date'] = dates
        r['ids'] = ids
        r['validation'] = val
        r['rerun'] = any(s in RERUN_OK for s in scripts)
        miss = []
        if not scripts:
            miss.append('script')
        if not data:
            miss.append('data file')
        if not logs:
            miss.append('run log')
        if not val:
            miss.append('validation or gauge check')
        r['missing'] = miss
        if r.get('documentary') and not scripts:
            miss = [m for m in miss if m not in ('script', 'run log')]
            r['chain'] = 'Documentary check (no script)' if not miss else 'Partial: no ' + ', '.join(miss)
        else:
            r['chain'] = 'Complete' if not miss else 'Partial: no ' + ', '.join(miss)
        r['missing'] = miss
    seen = {}
    for r in rows:
        seen[r['id']] = seen.get(r['id'], 0) + 1
    cnt = {}
    for r in rows:
        if seen[r['id']] > 1:
            cnt[r['id']] = cnt.get(r['id'], 0) + 1
            r['id'] = r['id'] + 'abcdefgh'[cnt[r['id']] - 1]
        out = []
        for d in r['data']:
            act = lic_for(d)[1] if d.startswith('data/') else 'lean'
            if d.startswith('data/derived/'):
                b = 'data_derived/grdc/' + d[len('data/derived/'):]
            elif d.startswith('data/processed/'):
                b = 'data_derived/' + d[len('data/processed/'):]
            else:
                b = d
            if act == 'exclude':
                b += ' (not included: licence; see LICENCE_CHECK.md)'
            elif act == 'full':
                b += ' (full archive only)'
            out.append(b)
        r['data'] = out
    return rows, external


# ------------------------------------------------------------------------------------------ PDF of the register
def make_register_pdf(rows, path):
    for sp in VENV_SITE:
        if sp not in sys.path:
            sys.path.append(sp)
    try:
        from reportlab.lib.pagesizes import A4, landscape
        from reportlab.lib import colors
        from reportlab.lib.units import mm
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak
    except ImportError:
        print('reportlab missing: register PDF skipped')
        return False
    LATO = '/usr/share/fonts/truetype/sand-box/google/Lato'
    CRIM = '/usr/share/fonts/truetype/sand-box/google/Crimson Text'
    for nm, fn in (('Lato', LATO + '/Lato-Regular.ttf'), ('Lato-B', LATO + '/Lato-Bold.ttf'), ('Lato-I', LATO + '/Lato-Italic.ttf'), ('Lato-BI', LATO + '/Lato-BoldItalic.ttf'),
                   ('Crimson-B', CRIM + '/CrimsonText-SemiBold.ttf')):
        pdfmetrics.registerFont(TTFont(nm, fn))
    pdfmetrics.registerFontFamily('Lato', normal='Lato', bold='Lato-B', italic='Lato-I', boldItalic='Lato-BI')
    from xml.sax.saxutils import escape
    navy = colors.HexColor('#1f3a5f')
    cell = ParagraphStyle('c', fontName='Lato', fontSize=5.9, leading=7.2)
    cellb = ParagraphStyle('cb', parent=cell, fontName='Lato-B', textColor=navy)
    hd = ParagraphStyle('h', fontName='Lato-B', fontSize=6.3, leading=7.5, textColor=colors.white)
    body = ParagraphStyle('b', fontName='Lato', fontSize=8.4, leading=11.5)
    ttl = ParagraphStyle('t', fontName='Crimson-B', fontSize=22, leading=26, textColor=navy)
    h2 = ParagraphStyle('h2', fontName='Crimson-B', fontSize=13, leading=16, textColor=navy, spaceBefore=8, spaceAfter=3)
    W, H = landscape(A4)
    M = 12 * mm

    def short(p):
        return p.replace('data_derived/', '').replace(' (not included: licence; see LICENCE_CHECK.md)', ' (not included)').replace(' (full archive only)', ' (full archive)')

    def P(t, st=cell):
        return Paragraph(escape(t).replace('\n', '<br/>'), st)

    def L(items, sep='\n'):
        return sep.join(items) if items else '—'

    def footer(c, d):
        c.saveState()
        c.setFont('Lato', 6.5)
        c.setFillColor(colors.HexColor('#666666'))
        c.drawString(M, 7 * mm, 'AMU-2026 evidence register · %s · not peer reviewed · %s' % (STATUS_SHORT, AUTHOR['name']))
        c.drawRightString(W - M, 7 * mm, 'Page %d' % d.page)
        c.restoreState()
    story = [Spacer(1, 18 * mm), Paragraph('AMU-2026 Evidence Register', ttl), Spacer(1, 3 * mm),
             Paragraph('Own-analysis claims in the two papers, each traced from claim to script, data file, run log, figure or scene identifier, and validation or gauge check.', body), Spacer(1, 5 * mm),
             Paragraph('<b>Papers:</b> %s; %s.' % (escape(TITLE_RP), escape(TITLE_PP)), body), Spacer(1, 2 * mm),
             Paragraph('<b>Author:</b> %s, %s · ORCID %s · %s' % (AUTHOR['name'], AUTHOR['aff'], AUTHOR['orcid'], AUTHOR['email']), body), Spacer(1, 2 * mm),
             Paragraph('<b>Status:</b> %s, not peer reviewed. Version date: %s. Built from %s.' % (STATUS, BUILD_DATE, escape(PROV)), body), Spacer(1, 2 * mm),
             Paragraph('<b>Rows:</b> %d own-analysis claims (%d in the research-paper register, %d in the position-paper register); %d with a complete evidence chain, %d with items still to be completed (see OPEN_ITEMS.md).'
                       % (len(rows), sum(r['paper'] == 'Research paper' for r in rows), sum(r['paper'] == 'Position paper' for r in rows), sum(not r['missing'] for r in rows), sum(bool(r['missing']) for r in rows)), body),
             Spacer(1, 4 * mm),
             Paragraph('How to read the table', h2),
             Paragraph('Paths are relative to the bundle (data files to <i>data_derived/</i>, scripts to <i>code/src/</i>). “Re-run” marks claims whose producing script was re-run from the committed inputs on 7 December 2026 with byte-identical outputs (see METHODS_AND_REPRODUCTION.md, section 6). '
                       '“EE:” lists the Google Earth Engine collection identifiers read by the producing scripts. All modelled figures are screening-grade (uncalibrated reanalysis, corrected against historical gauges); the register states what each claim rests on, not a claim of final accuracy. '
                       'Claims that rest on published sources rather than our own analysis are listed separately in EXTERNAL_SOURCE_STATUS.md.', body),
             PageBreak()]
    hdr = [P(x, hd) for x in ('ID', 'Claim', 'Script(s)', 'Data file(s)', 'Run log · date', 'Figure / scene identifier', 'Validation or gauge check', 'Chain')]
    data = [hdr]
    for r in rows:
        data.append([P(r['id'], cellb), P(r['claim']), P(L(r['script'])), P(L([short(x) for x in r['data']][:5])),
                     P(L(r['log']) + '\n' + L(r['date']) + ('\nRe-run: yes' if r['rerun'] else '')), P(L(r['ids'][:6])), P(L(r['validation'])), P(r['chain'])])
    cw = [13, 62, 30, 46, 32, 36, 52, 17]
    tot = sum(cw)
    cws = [(W - 2 * M) * c / tot for c in cw]
    t = Table(data, colWidths=cws, repeatRows=1)
    st = [('BACKGROUND', (0, 0), (-1, 0), navy), ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('GRID', (0, 0), (-1, -1), 0.25, colors.HexColor('#c9ced6')),
          ('LEFTPADDING', (0, 0), (-1, -1), 2.5), ('RIGHTPADDING', (0, 0), (-1, -1), 2.5), ('TOPPADDING', (0, 0), (-1, -1), 2), ('BOTTOMPADDING', (0, 0), (-1, -1), 2)]
    for i, r in enumerate(rows, 1):
        if i % 2 == 0:
            st.append(('BACKGROUND', (0, i), (-1, i), colors.HexColor('#f3f6f9')))
        if r['missing']:
            st.append(('BACKGROUND', (7, i), (7, i), colors.HexColor('#fbefe0')))
    t.setStyle(TableStyle(st))
    story.append(t)
    doc = BaseDocTemplate(path, pagesize=landscape(A4), leftMargin=M, rightMargin=M, topMargin=M, bottomMargin=12 * mm, title='AMU-2026 Evidence Register',
                          author=AUTHOR['name'], invariant=1, subject='Evidence register, %s, not peer reviewed' % STATUS_SHORT)
    doc.addPageTemplates([PageTemplate(id='p', frames=[Frame(M, 12 * mm, W - 2 * M, H - 2 * M, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)], onPage=footer)])
    doc.build(story)
    return True


# ------------------------------------------------------------------------------------------ licence rules for data/processed
LIC = [  # (glob, licence / handling note, action) first match wins; action: lean | full | exclude | neespi_filter
    ('data/processed/addon/gauge_annual_series.csv', 'CA-discharge v1.0 (CC BY 4.0) rows only; UNH/NEESPI-derived rows (terms not stated) are removed from the bundle copy', 'neespi_filter'),
    ('data/processed/glacier/glacier_kerki_rgi6_hugonnet_per_glacier.csv', 'Derived from Hugonnet et al. (2021) per-glacier rates; redistribution licence NOT VERIFIED (DATA_MANIFEST GLA02)', 'exclude'),
    ('data/processed/glacier/glacier_kerki_rgi7_area_per_glacier.csv', 'RGI 7.0 outlines, CC BY 4.0 (not re-verified, DATA_MANIFEST GLA04)', 'full'),
    ('data/processed/glacier/*', 'RGI 6.0 CC BY 4.0 and Hugonnet et al. (2021) aggregates; summary statistics only', 'lean'),
    ('data/processed/catchment_domain_A_hybas8.geojson', 'HydroSHEDS licence (derived polygons); confirm terms before a public archive', 'full'),
    ('data/processed/catchment_*', 'HydroSHEDS licence (derived polygons); confirm terms before a public archive', 'lean'),
    ('data/processed/country_parts_domain_A_*', 'LSIB 2017 (US Department of State, public domain) intersected with HydroSHEDS polygons', 'full'),
    ('data/processed/country_parts_*', 'LSIB 2017 (US Department of State, public domain) intersected with HydroSHEDS polygons', 'lean'),
    ('data/processed/boundary_comparison_*', 'Area statistics only; GAUL terms (FAO) to be confirmed; no GAUL geometries included', 'lean'),
    ('data/processed/validation/station_catchments_*', 'HydroSHEDS-derived catchments for CA-discharge and UNH/NEESPI gauge locations', 'full'),
    ('data/processed/validation/neespi_station_meta.json', 'Station metadata from UNH/NEESPI pages (terms not stated)', 'full'),
    ('data/processed/validation/station_annual_pairs_screening.csv', 'Observed annual values from CA-discharge v1.0 stations only (CC BY 4.0); UNH/NEESPI and GRDC series are not included', 'lean'),
    ('data/processed/validation/*', 'Derived statistics; observed series only from CA-discharge v1.0 (CC BY 4.0)', 'lean'),
    ('data/processed/qosh_tepa/station_quarter_indices*', 'Derived from Sentinel-2 (Copernicus open licence); large file', 'full'),
    ('data/processed/qosh_tepa/route_station_quarter_detail_screening.csv', 'Derived from Sentinel-2 (Copernicus open licence); wide-rectangle variant, large file', 'full'),
    ('data/processed/qosh_tepa/stations_rects*', 'Station rectangles (geometry); large file', 'full'),
    ('data/processed/qosh_tepa/osm_*', 'ODbL 1.0, © OpenStreetMap contributors; the derivative database remains under ODbL', 'lean'),
    ('data/processed/qosh_tepa/*', 'Derived from Sentinel-2 and Landsat 8/9 (open licences) and ESA WorldCover (CC BY 4.0)', 'lean'),
    ('data/processed/addon/ipc_north_afghanistan.csv', 'Province figures transcribed from IPC (2025); the IPC report is cited, not redistributed', 'lean'),
    ('data/processed/addon/checkpoints/*', 'ERA5-Land (Copernicus licence), CHIRPS (public domain), MODIS/GHSL/WorldCover/GFSAD open licences; aggregates only', 'lean'),
    ('data/processed/checkpoints/*', 'ERA5-Land (Copernicus licence, attribution required); TerraClimate (public domain/CC0); aggregates only', 'lean'),
    ('data/processed/r1/r1_boundaries.geojson', 'Derived from FAO/AIMS polygon (licence unconfirmed); excluded — regenerate with src/r1_boundaries.py', 'exclude'),
    ('data/processed/*', 'Derived statistics; sources and licences in DATA_MANIFEST.csv and LICENCE_CHECK.md', 'lean'),
]
OWN_REPORTS = ['screening_summary_gate4-6.md', 'crosscheck_independent.md', 'validation_screening.md', 'qosh_tepa_satellite_watch.md',
               'addon_use_fairshare_need_trends.md', 'efficiency_downstream_review.md', 'glacier_climate_outlook.md']
NEESPI_ONLY = {'17011', '17026', '17043', '17082', '17187', '17189', '17193', '17403', '17001', '17084', '17085', '17391'}


def lic_for(rel):
    for pat, note, act in LIC:
        if fnmatch.fnmatch(rel, pat):
            return note, act
    return 'unclassified', 'exclude'


# ------------------------------------------------------------------------------------------ copy trees
def clean_generated():
    for d in ('code', 'data_derived', 'logs', 'satellite_ids', 'methods_reports'):
        shutil.rmtree(O(d), ignore_errors=True)
    os.makedirs(O('figures'), exist_ok=True)
    for f in glob.glob(O('figures', 'qt_*.png')):
        os.remove(f)
    for f in glob.glob(O('*.md')) + glob.glob(O('*.csv')) + glob.glob(O('MANIFEST*')) + [O('EVIDENCE_REGISTER.pdf')] + glob.glob(O('*.zip')):
        if os.path.exists(f):
            os.remove(f)


def copy_file(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)


def copy_code():
    for f in sorted(glob.glob(R('src', '*.py'))):
        copy_file(f, O('code', 'src', os.path.basename(f)))
    for f in sorted(glob.glob(R('gee', '*'))):
        copy_file(f, O('code', 'gee', os.path.basename(f)))
    copy_file(R('data/processed/efficiency/scenario_calc.py'), O('code', 'src', 'scenario_calc.py'))
    copy_file(R('logs/requirements_freeze.txt'), O('code', 'requirements_repo_venv.txt'))
    gp = '/workspace/gee-venv/bin/pip'
    txt = None
    if os.path.exists(gp):
        txt = subprocess.run([gp, 'list', '--format=freeze'], capture_output=True, text=True).stdout
    if txt:
        write(O('code', 'requirements_earth_engine_venv.txt'), txt)
    else:
        write(O('code', 'requirements_earth_engine_venv.txt'), 'earthengine-api==1.7.55\nmatplotlib==3.11.2\nnumpy==2.5.5\npandas==3.1.2\npillow==13.0.0\nscikit-image==0.26.0\nscipy==1.18.1\n')
    write(O('code', 'README.md'), '# Code\n\nScripts copied unchanged from `src/` and `gee/` of the AMU-2026 repository (%s). Run them from the repository root, as described in `METHODS_AND_REPRODUCTION.md`. '
          '`scenario_calc.py` comes from `data/processed/efficiency/`. Package versions: `requirements_repo_venv.txt` (analysis environment) and `requirements_earth_engine_venv.txt` (Google Earth Engine environment).\n' % PROV)


GRDC_LIC = 'Summary statistics derived from GRDC daily records (annual means, ratios, shares). No daily or monthly GRDC series. Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany'


def copy_data():
    full_only, excluded, included = [], [], []
    for dp, dn, fn in os.walk(R('data', 'processed')):
        dn.sort()
        for f in sorted(fn):
            if f == '.gitkeep' or f.endswith('.py'):
                continue
            src = os.path.join(dp, f)
            rel = os.path.relpath(src, ROOT).replace(os.sep, '/')
            sub = rel[len('data/processed/'):]
            note, act = lic_for(rel)
            entry = dict(path='data_derived/' + sub, source=rel, size=os.path.getsize(src), licence=note)
            if act == 'exclude':
                entry['reason'] = note
                excluded.append(entry)
            elif act == 'full':
                entry['sha256'] = sha256(src)
                full_only.append(entry)
            elif act == 'neespi_filter':
                rows = rdcsv(src)
                keep = [r for r in rows if not r['series'].startswith('NEESPI_')]
                buf = io.StringIO()
                w = csv.DictWriter(buf, fieldnames=list(rows[0].keys()), lineterminator='\n')
                w.writeheader()
                w.writerows(keep)
                write(O('data_derived', sub), buf.getvalue())
                entry['note'] = '%d of %d rows retained (UNH/NEESPI-derived rows removed)' % (len(keep), len(rows))
                included.append(entry)
            else:
                copy_file(src, O('data_derived', sub))
                included.append(entry)
    for f in sorted(glob.glob(R('data', 'derived', 'grdc_*.csv'))):
        rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
        copy_file(f, O('data_derived', 'grdc', os.path.basename(f)))
        included.append(dict(path='data_derived/grdc/' + os.path.basename(f), source=rel, size=os.path.getsize(f),
                             licence=GRDC_LIC))
    # safeguard: no NEESPI-only station in the observed annual pairs
    pairs = rdcsv(O('data_derived', 'validation', 'station_annual_pairs_screening.csv'))
    bad = sorted({r['station'] for r in pairs} & NEESPI_ONLY)
    if bad:
        sys.exit('STOP: UNH/NEESPI-only stations found in station_annual_pairs: %s' % bad)
    return included, full_only, excluded


def copy_misc():
    for f in sorted(glob.glob(R('figures', 'grdc_*.png'))):
        copy_file(f, O('figures', os.path.basename(f)))
    for f in sorted(glob.glob(R('figures', 'r1', '*.png'))):
        copy_file(f, O('figures', 'r1', os.path.basename(f)))
    for f in sorted(glob.glob(R('maps', 'qosh_tepa', '*.png'))):
        copy_file(f, O('figures', os.path.basename(f)))
    for f in sorted(glob.glob(R('figures', 'final', '*'))):
        copy_file(f, O('figures', 'final', os.path.basename(f)))
    for f in sorted(glob.glob(R('src', 'figures', '*.py'))):
        copy_file(f, O('code', 'src', 'figures', os.path.basename(f)))
    for f in ('panel_scene_ids_screening.csv', 'spill_site_scene_water_screening.csv', 'spill_site_monthly_water_screening.csv'):
        copy_file(R('data/processed/qosh_tepa', f), O('satellite_ids', f))
    write(O('satellite_ids', 'README.md'), '# Satellite scene identifiers\n\nSentinel-2 (COPERNICUS/S2_SR_HARMONIZED) scene identifiers behind the Qosh Tepa results. `panel_scene_ids_screening.csv` lists the scenes combined into each true-colour panel '
          '(three summers, four sites); `spill_site_scene_water_screening.csv` lists the 144 scenes measured around the November 2023 spill, with open-water area; `spill_site_monthly_water_screening.csv` gives monthly values. '
          'Scenes are identified by acquisition start, acquisition end and tile (for example `20231110T062101_20231110T062056`, tile T42SUG). Imagery may be retrieved from the Copernicus Data Space or Google Earth Engine by these identifiers.\n')
    for dp, dn, fn in os.walk(R('logs')):
        dn.sort()
        for f in sorted(fn):
            src = os.path.join(dp, f)
            rel = os.path.relpath(src, R('logs'))
            copy_file(src, O('logs', rel))
    for f in OWN_REPORTS + ['published_estimates_comparison.md']:
        t = readtext(R('reports', f))
        write(O('methods_reports', f), britishise(t, LANG_REPORT, 'methods_reports/' + f))
    for f in sorted(glob.glob(R('reports', 'revisions', 'R*.md'))):
        t = readtext(f)
        write(O('methods_reports', os.path.basename(f)), britishise(t, LANG_REPORT, 'methods_reports/' + os.path.basename(f)))
    if os.path.exists(R('reports', 'audit', 'audit_numbers_checked.csv')):
        copy_file(R('reports', 'audit', 'audit_numbers_checked.csv'), O('data_derived', 'audit', 'audit_numbers_checked.csv'))
    write(O('methods_reports', 'README.md'), '# Methods reports\n\nThe project\'s own analysis reports, copied from `reports/` with spelling standardised to British English (no figure or quotation altered). They give the full reasoning behind each analysis; every number is screening-grade.\n')
    cap = ('# Figure captions\n\n'
           '- `brief_fig1_afghan_contribution_map.png`: Afghan sub-regions and their modelled runoff generation within the Kerki catchment (1991–2020, ERA5-Land, gauge-corrected step S1, km³ a year). Balkh–Khulm is not counted. Data: `data_derived/crosscheck/reconciliation_screening.csv`, `data_derived/addon/addon_regions.geojson`, `data_derived/country_parts_kerki_LSIB2017.geojson`.\n'
           '- `brief_fig2_estimates_vs_published_range.png`: the six step-S1 estimates and sensitivity steps beside published estimates (values as cited in the evidence register). Data: `data_derived/crosscheck/afghan_share_ranges_screening.csv`.\n'
           '- `brief_fig3_qosh_tepa_sentinel2.png`: Sentinel-2 summer composites at the intake and the spill site; excavation signature and water presence along the traced canal. Data: `data_derived/qosh_tepa/progress_by_year_narrow_screening.csv`, `water_by_quarter_narrow_screening.csv`; scenes in `satellite_ids/`.\n'
           '- `qt_*.png`: original figures from the Qosh Tepa satellite watch (`methods_reports/qosh_tepa_satellite_watch.md`).\n'
           '- `r1/r1_overlay_boundaries.png`, `r1/r1_overlay_difference_classes.png`, `r1/r1_panj_banks_reaches.png`: catchment boundary reconciliation overlays and Panj-bank reach maps (`code/src/r1_maps.py`).\n'
           '- `brief_numbers.json`: the numbers used in the research brief, written by `code/src/build_research_brief.py`.\n')
    write(O('figures', 'FIGURE_CAPTIONS.md'), cap)


# ------------------------------------------------------------------------------------------ documents
def md_table(headers, rows):
    out = ['| ' + ' | '.join(headers) + ' |', '|' + '|'.join(['---'] * len(headers)) + '|']
    for r in rows:
        out.append('| ' + ' | '.join(str(c).replace('|', '/').replace('\n', ' ') for c in r) + ' |')
    return '\n'.join(out)


def register_files(rows):
    fields = ['id', 'paper', 'claim', 'script', 'data', 'log', 'date', 'ids', 'validation', 'rerun', 'chain']
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(['ID', 'Paper', 'Claim', 'Script(s)', 'Data file(s)', 'Run log', 'Run date(s)', 'Figure or scene identifier', 'Validation or gauge check', 'Re-run verified', 'Evidence chain'])
    for r in rows:
        w.writerow([r['id'], r['paper'], r['claim'], '; '.join(r['script']), '; '.join(r['data']), '; '.join(r['log']), '; '.join(r['date']), '; '.join(r['ids']),
                    ' | '.join(r['validation']), 'yes' if r['rerun'] else 'no', r['chain']])
    write(O('EVIDENCE_REGISTER.csv'), buf.getvalue())
    head = ('# Evidence register\n\nEvery own-analysis claim in the research paper and the position paper, traced from claim to script, data file, run log, figure or scene identifier, and validation or gauge check. '
            'A formatted version is in `EVIDENCE_REGISTER.pdf`; a machine-readable version is in `EVIDENCE_REGISTER.csv`.\n\n'
            'Status: %s, not peer reviewed. Built from %s.\n\n'
            '%d claims: %d with a complete chain, %d with items still to be completed (listed in `OPEN_ITEMS.md`). Paths are relative to the bundle; data files are under `data_derived/`, scripts under `code/src/`.\n\n'
            % (STATUS, PROV, len(rows), sum(not r['missing'] for r in rows), sum(bool(r['missing']) for r in rows)))
    t = md_table(['ID', 'Paper', 'Claim', 'Script(s)', 'Data file(s)', 'Run log · date', 'Figure or scene ID', 'Validation or gauge check', 'Chain'],
                 [[r['id'], r['paper'], r['claim'], ', '.join(r['script']) or '—', ', '.join(x for x in r['data'][:6]) or '—',
                   ('; '.join(r['log']) + ' · ' + '; '.join(r['date'])) if r['log'] else '—', ', '.join(r['ids'][:5]) or '—', ' / '.join(r['validation']) or '—', r['chain']] for r in rows])
    write(O('EVIDENCE_REGISTER.md'), britishise(head + t + '\n', LANG_REPORT, 'EVIDENCE_REGISTER.md'))


def external_doc(external):
    parts = ['# Claims that rest on published sources\n\nThe papers also rely on published sources. They are not our own analysis, so they are not in the evidence register, but their status is recorded here for transparency. '
             'Status codes: **[R]** source read in full or in the relevant part; **[E]** excerpt or abstract only; **[S]** secondary report, original not opened. These codes are taken unchanged from the working registers.\n']
    for paper in ('Research paper', 'Position paper'):
        rr = [e for e in external if e['paper'] == paper]
        if not rr:
            continue
        parts.append('\n## %s\n' % paper)
        parts.append(md_table(['Reference', 'Claim', 'Source and status'], [[e['a'], e['b'], e['c']] for e in rr]))
    write(O('EXTERNAL_SOURCE_STATUS.md'), britishise('\n'.join(parts) + '\n', LANG_REPORT, 'EXTERNAL_SOURCE_STATUS.md'))


def open_items(rows):
    miss = [r for r in rows if r['missing']]
    t = ['# Items still to be completed\n',
         'The author prefers that gaps are stated openly rather than concealed. Nothing below has been invented or filled in; each item names what is still needed.\n',
         '## 1. Register rows with an incomplete evidence chain\n']
    if miss:
        t.append(md_table(['ID', 'Claim', 'Still needed'], [[r['id'], r['claim'][:140], ', '.join(r['missing'])] for r in miss]))
    else:
        t.append('None.')
    t += ['\n## 2. Points noted while building the bundle\n',
          '- **Denominator for the Qosh Tepa percentage.** The 0.17–1.03% figure divides by the Kerki mean flow of 53.4 km³ a year (1936–1985). The GRDC daily record reproduces it (53.44 km³ a year over 32 complete years) and the UNH/NEESPI series gives 53.4–53.6 km³ depending on the year set (`data_derived/grdc/grdc_kerki_check.csv`). An earlier draft of the satellite-watch report (in `methods_reports/`) quotes 53.5 km³; that rounding does not change the percentage range.',
          '- **Glacier share (closed).** The research paper states the figure as 1.6–1.8% of corrected Kerki generation (1.56–1.79% of 68.98–78.73 km³ a year) and 2.3% of the observed Kerki mean. Against uncorrected screening runoff the same mass loss is 1.55% (ERA5-Land) or 2.10% (TerraClimate) (`data_derived/addon/arithmetic_checks.csv`, checks E1–E2). The position paper does not quote a glacier share.',
          '- **Offset range (closed).** The 12.9–23.0 point range (and 14.9–27.5 for the 7.1 km³ case) is the Table 8 central-assumption subset: baseline efficiency 0.40, lined loss 0.05, no return flow, sequential unlined loss, and recoverable fractions one-third, 0.4 and one-half (`data_derived/addon/arithmetic_checks.csv`, checks F1–F2). Over all reachable scenario rows the range is wider (8.2–31.4). The position paper now names those assumptions.',
          '- **Ratio statements (closed).** The “7.5–18.8 times”, “4.9–5.6 times” and “1.8–2.2 times” statements reproduce from their stated inputs (`code/src/bundle_arithmetic_checks.py`, checks G1–G3).',
          '- **GRDC validation.** The GRDC records (request 92084) were obtained on 7 December 2026 and analysed with `code/src/grdc_validation.py`; only derived summary statistics are included (`data_derived/grdc/`), credited to the GRDC. The check is consistent with, and does not narrow, the 26.77–32.34% range. Four small Tajik gauges and Chatly were not compared with gridded runoff, and the corrected shares (Table 4) were not recomputed because GRDC adds no Panj, Vakhsh-Tutkaul or Kafirnigan series.',
          '- **Registers.** The research-paper and position-paper registers were updated on 7 December 2026 (GRDC check as row 21a; glacier and efficiency logs; offset subset and ratio checks). Rebuild this bundle after any later register edit (`python3 src/build_evidence_bundle.py`).',
          '- **Run logs.** Glacier and efficiency runs are recorded in `logs/glacier_run_log.md` and `logs/efficiency_run_log.md` (7 December 2026). Outputs were unchanged.',
          '\n## 3. Decisions awaiting the author\n',
          '- Approval of the suggested licences (CC BY 4.0 for text and derived data; MIT for code); see `README.md`.',
          '- Confirmation of the HydroSHEDS and FAO GAUL terms before any public archive; see `LICENCE_CHECK.md`.',
          '- Whether to seek permission to include the UNH/NEESPI annual series and the Hugonnet et al. per-glacier table; both are currently excluded.']
    write(O('OPEN_ITEMS.md'), britishise('\n'.join(t) + '\n', LANG_REPORT, 'OPEN_ITEMS.md'))


def validation_doc():
    unc = readtext(R('UNCERTAINTY.md')).strip().split('\n')
    unc = [l for l in unc if not l.startswith('# ')]
    sub = rdcsv(R('data/processed/validation/kerki_subperiods_screening.csv'))
    metrics = rdcsv(R('data/processed/validation/station_validation_metrics_screening.csv'))
    key = {'17011': 'Amu Darya at Kerki', '14-0.000-1M': 'Kunduz at Kulukh Tepa (river mouth)', '15-0.000-1M': 'Kokcha at Khojaghar'}
    km = [m for m in metrics if m['station'] in key]
    nse = [float(m['NSE_monthly']) for m in metrics if m['NSE_monthly'] not in ('', 'nan')]
    neg = sum(1 for v in nse if v < 0)
    kz = rdcsv(R('data/processed/crosscheck/kunduz_gauge_ratios_screening.csv'))
    kc = rdcsv(R('data/processed/crosscheck/kunduz_correction_scenarios_screening.csv'))
    pr = rdcsv(R('data/processed/crosscheck/panj_bank_split_screening.csv'))
    f = lambda x, n=2: ('%.*f' % (n, float(x))) if x not in ('', None) else ''
    grdc_k = rdcsv(R('data/derived/grdc_kerki_check.csv'))
    grdc_a = rdcsv(R('data/derived/grdc_afghan_contribution.csv'))
    grdc_c = rdcsv(R('data/derived/grdc_vs_cadischarge.csv'))
    t = ['# Validation and uncertainty\n',
         'Status: %s, not peer reviewed; every modelled figure is screening-grade. Built from %s.\n' % (STATUS, PROV),
         '## 1. Approach\n',
         'Modelled runoff generation (ERA5-Land, TerraClimate and further products, aggregated over HydroBASINS catchments) is compared with observed discharge at historical gauges. Observed flows are not naturalised, so abstraction and regulation affect the comparison, and gauge records end in 1978 for Afghanistan and mostly in 1992 elsewhere (UNCERTAINTY items U-18 and U-19). The ratios are used to correct the Afghan and non-Afghan generation separately (`code/src/crosscheck_analyze.py`). '
         'Observed series come from CA-discharge v1.0 (CC BY 4.0) and UNH/NEESPI; the Global Runoff Data Centre (GRDC) daily records (request 92084, 7 December 2026) provide a further check; only derived summary statistics are included, with credit to the GRDC. Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany.\n',
         '## 2. Gauge validation tables\n',
         '### 2.1 Summary of monthly skill\n',
         'Across %d station–product comparisons, the monthly Nash–Sutcliffe efficiency (NSE) is below zero in %d, so monthly timing is not reproduced well (UNCERTAINTY U-21); the annual correlation and the volume ratio are the more informative measures and are shown below. Full table: `data_derived/validation/station_validation_metrics_screening.csv`.\n' % (len(nse), neg),
         '### 2.2 Key gauges (volumes in km³ a year over the shared complete years)\n',
         md_table(['Gauge', 'Product', 'Years', 'Observed', 'Model', 'Model/observed', 'Annual r', 'Monthly NSE', 'Monthly KGE'],
                  [[key[m['station']], m['dataset'], m['years'], f(m['obs_mean_km3']), f(m['model_mean_km3']), f(m['bias_ratio_model_to_obs']), f(m['r_annual']), f(m['NSE_monthly']), f(m['KGE_monthly'])] for m in km]),
         '\n### 2.3 Kerki gauge by sub-period\n',
         md_table(['Period', 'Product', 'Years', 'Observed', 'Model', 'Model/observed'], [[s['period'], s['dataset'], s['n_years'], ('53.4' if (s['period'] == '1936-1985' and s['dataset'] == 'observed only') else f(s['obs_mean_km3'], 1)), f(s['model_mean_km3'], 1), f(s['ratio'], 3)] for s in sub]),
         '\nThe rising model-to-observed ratio for ERA5-Land after 1960 (1.094 in 1952–1960, 1.429 in 1961–1972 and 1.731 in 1973–1985) reflects the decline in observed Kerki flow while modelled generation stayed near 74–78 km³ a year; it is consistent with growing upstream withdrawals (not proven; U-35).\n\n',
         'Note on the 1936–1985 observed mean. It is printed as 53.4 km³ a year, the figure used in both papers (Table 10 of the research paper). That figure is the mean discharge over the 33 complete years (1,691.57 m³/s) converted with 365.25 days, which gives 53.38 km³ a year (`data_derived/addon/gauge_trends.csv`). The source file `data_derived/validation/kerki_subperiods_screening.csv` stores 53.59 km³ a year for the same 33 years, because it sums the monthly volumes (each monthly mean discharge multiplied by the days in that month); an earlier version of this table printed that value as 53.6. Section 2.8 gives 53.44 km³ a year over the 32 years complete in both the GRDC and NEESPI records.\n',
         '### 2.4 Kunduz gauges used for the correction\n',
         md_table(['Product', 'Gauge', 'Years', 'Observed', 'Model', 'Model/observed', 'Annual r'], [[k['dataset'], k['name'], k['years'], f(k['obs_mean_km3']), f(k['model_mean_km3']), f(k['ratio_model_to_obs'], 3), f(k['r_annual'])] for k in kz]),
         '\n### 2.5 Kunduz correction scenarios (the overestimate that was corrected)\n',
         md_table(['Product', 'Scenario', 'Model/observed', 'Correction factor', 'Model 1991–2020', 'Corrected'], [[k['dataset'], k['scenario'], f(k['model_to_obs_ratio'], 3), f(k['correction_factor'], 3), f(k['kunduz_model_1991_2020_km3']), f(k['kunduz_corrected_km3'])] for k in kc]),
         '\n### 2.6 Afghan bank of the Panj: proxy transfer\n',
         'The Afghan bank of the Panj (outside the Kokcha) is ungauged. The table gives the Afghan share of the Nizhniy Pyandzh flow by proxy; observed Nizhniy Pyandzh minus Kokcha = 26.83 km³ a year (five common years, 1965–1978). Hypothesis only (U-23, U-24).\n',
         md_table(['Proxy', 'Years', 'Afghan non-Kokcha', 'Tajik Panj', 'Nizhniy Pyandzh total', 'Afghan share of total'], [[p['proxy'], p['years'], f(p['AFG_nonKokcha']), f(p['TJK_Panj_NP']), f(p['NP_total']), f(p['AFG_share_of_NP'], 3)] for p in pr]),
         '\n### 2.7 Remote-sensing checks\n',
         'The Qosh Tepa results have no gauge to validate against. False-positive rates are bounded with placebo lines (empty ground 3 km either side; 0–2.75 km flagged a year, about 1% of the length), results are cross-checked with Landsat 8/9, and published reports are compared in `methods_reports/qosh_tepa_satellite_watch.md`. Detector revisions made during the run are disclosed there, and thresholds were set from the placebo lines alone.\n',
         '### 2.8 GRDC observed records (added 7 December 2026)\n',
         'GRDC daily records (request 92084) were summarised by `code/src/grdc_validation.py` (run log: `logs/grdc_validation_run_log.md`; Table A5 of the research paper). Only derived summaries are included (`data_derived/grdc/`). Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany.\n',
         '**Kerki, observed.**\n',
         md_table(['Item', 'Years', 'Value', 'Unit'], [[g['item'], g['years'], f(g['value'], 2), g['unit']] for g in grdc_k if g['value'] != '']),
         '\n**Observed Afghan contribution (non-concurrent period means; gauged tributaries only unless stated).**\n',
         md_table(['Measure', 'Years', 'Numerator (km³)', 'Denominator (km³)', 'Share of means (%)', 'Annual range (%)'], [[g['measure'].replace('Panj-bank fraction 0.3)', 'Panj-bank fraction 0.2948, unrounded minimum proxy)').replace('Panj-bank fraction 0.36)', 'Panj-bank fraction 0.3610, unrounded median proxy)').replace('Panj-bank fraction 0.51)', 'Panj-bank fraction 0.5141, unrounded maximum proxy)') if g['measure'].startswith('PERIOD-MEAN') else g['measure'], g['n_years'].split('.')[0], f(g['numerator_mean_km3']), f(g['denominator_mean_km3']), f(g['share_of_means_pct'], 1), '%s–%s' % (f(g['annual_share_min_pct'], 1), f(g['annual_share_max_pct'], 1))] for g in grdc_a]),
         '\nThe three PERIOD-MEAN rows for the Afghan total use the unrounded Panj-bank proxy fractions 0.2948, 0.3610 and 0.5141, as in Table A5(d) of the research paper, and give 27.8–37.1% (median proxy 30.6%). The rows above them for single concurrent years keep the fractions rounded to two decimals (0.30, 0.36, 0.51), as in the 1971 figures 26.1%, 28.7% and 35.4% reported in the research paper.\n',

         '\nThe check is consistent with the 26.77–32.34% range and does not narrow it. GRDC adds no Panj, Vakhsh-Tutkaul or Kafirnigan series and its Afghan series repeat CA-discharge (mean differences −0.79% to +1.52%), so the corrected shares were not recomputed. Not compared with gridded runoff: four small Tajik gauges and Chatly.\n',
         '**GRDC compared with CA-discharge (common months).**\n',
         md_table(['Station', 'Common months', 'Mean difference (%)', 'Median absolute monthly difference (%)'], [[g['station'].title(), g['n_common_months'], f(g['mean_diff_pct']), f(g['median_abs_monthly_diff_pct'])] for g in grdc_c]),
         '\nFigures: `figures/grdc_kerki_annual_flow.png`, `figures/grdc_afghan_share_by_year.png`, `figures/grdc_model_vs_observed.png`.\n',
         '## 3. Uncertainty log\n',
         'Reproduced unchanged from `UNCERTAINTY.md` in the repository. “Open” means not yet resolved; “quantified” means a range is reported.\n',
         '\n'.join(unc),
         '\n\n## 4. Corrections made along the way\n',
         'In keeping with the project\'s standard that weaknesses are corrected openly, the following changes were made after checking. Each is documented in the file named.\n',
         md_table(['Item', 'Before', 'After', 'Where recorded'], [
             ['Qosh Tepa share of Kerki mean flow', '0.2–2%', '0.17–1.03% (0.09 and 0.55 km³ over 53.4 km³; up to 1.9% over all 54 cases)', 'reports/drafts/position_paper_evidence.md (section B); `data_derived/addon/arithmetic_checks.csv`'],
             ['Downstream canal losses against Afghan use', 'Losses exceed all Afghan use', 'Losses are about twice Afghanistan\'s published use (2.1–2.5 km³)', 'position-paper evidence file, section C'],
             ['Kunduz generation', 'Raw model value (ratio 1.54 at the river mouth)', 'Gauge-corrected through scenarios K1–K3 (ratios 1.03, 1.27, 1.54)', '`data_derived/crosscheck/kunduz_correction_scenarios_screening.csv`'],
             ['Afghan contribution', 'Provisional 33%', '26.77–32.34% after gauge correction', '`data_derived/crosscheck/reconciliation_screening.csv`'],
             ['Irrigated-area proxy range', '2,740–5,510 km²', '2,921–5,218 km²', 'UNCERTAINTY U-30'],
             ['PML evapotranspiration scale', 'Values 100 times too large', 'Scale factor 0.01 applied before the full run', 'logs/crosscheck_run_log.md'],
             ['GHSL population nodata', 'Negative nodata gave a −1.26e9 sum', 'Negative pixels masked; all 44 checkpoints recomputed', 'logs/addon_run_log.md'],
             ['SPI period labels', 'Impossible labels such as “1981-1970”', 'Skip logic for periods with end before start', 'logs/addon_run_log.md'],
             ['Qosh Tepa detector', 'Placebo 99th percentile per station (too high); wide rectangles', 'Seven-station rolling median; narrow rectangles as primary; thresholds from placebo lines only', 'logs/qosh_tepa_run_log.md'],
             ['TerraClimate projection and hung requests', 'KeyError; three requests hung', 'Projection object passed; five-minute deadline and resume from checkpoints', 'logs/gate4-6_run_log.md'],
             ['“9 km³ Soviet entitlement”', 'Cited in secondary sources', 'Unverified; not used as a legal claim', 'UNCERTAINTY U-29; `data_derived/addon/nine_km3_claim_verification.csv`'],
             ['Unconfirmed claims in the position paper', 'Several statements without a verified source', 'Removed, corrected or softened in the citation sweep', 'position-paper evidence file, section C'],
         ])]
    write(O('VALIDATION_AND_UNCERTAINTY.md'), britishise('\n'.join(t) + '\n', LANG_REPORT, 'VALIDATION_AND_UNCERTAINTY.md'))


def pkg_versions():
    want = ['numpy', 'pandas', 'geopandas', 'shapely', 'pyproj', 'pyogrio', 'fiona', 'xarray', 'requests', 'scipy', 'matplotlib', 'pillow', 'scikit-image', 'earthengine-api']
    got = {}
    for fn in ('requirements_repo_venv.txt', 'requirements_earth_engine_venv.txt'):
        for ln in readtext(O('code', fn)).split('\n'):
            m = re.match(r'([A-Za-z0-9_.\-]+)==(.+)', ln.strip())
            if m and m.group(1).lower() in want:
                got.setdefault(m.group(1).lower(), {})[fn.split('_')[1] if 'repo' in fn else 'ee'] = m.group(2)
    return got


EE_LIC = [('ECMWF/', 'ERA5-Land hourly/monthly reanalysis (ECMWF)', 'Copernicus licence; attribution required'), ('IDAHO_EPSCOR/', 'TerraClimate (University of Idaho)', 'CC0 / public domain as recorded in DATA_MANIFEST D009'),
          ('UCSB-CHG/', 'CHIRPS precipitation (Climate Hazards Group)', 'public domain'), ('NASA/GLDAS', 'GLDAS land-surface models (NASA)', 'NASA open data'), ('NASA/FLDAS', 'FLDAS (NASA)', 'NASA open data'),
          ('MODIS/', 'MODIS products (NASA)', 'NASA open data'), ('COPERNICUS/S2', 'Sentinel-2 (ESA/Copernicus)', 'Copernicus open licence'), ('LANDSAT/', 'Landsat 8/9 Collection 2 (USGS)', 'USGS open data'),
          ('WWF/HydroSHEDS', 'HydroBASINS catchments (WWF/HydroSHEDS)', 'HydroSHEDS licence'), ('USDOS/LSIB', 'LSIB 2017 boundaries (US Department of State)', 'public domain'),
          ('FAO/GAUL', 'FAO GAUL 2015 boundaries', 'FAO terms (to be confirmed)'), ('JRC/GHSL', 'GHSL population grid (EU JRC)', 'CC BY 4.0'), ('JRC/GSW', 'Global Surface Water (EU JRC)', 'Copernicus open licence'),
          ('ESA/WorldCover', 'ESA WorldCover', 'CC BY 4.0'), ('USGS/GFSAD', 'GFSAD1000 cropland (USGS)', 'public domain'), ('USGS/SRTM', 'SRTM elevation (USGS)', 'public domain'),
          ('projects/sat-io', 'RGI 7.0 glacier outlines (community asset)', 'CC BY 4.0 (not re-verified)'), ('projects/pml', 'PML-V2 evapotranspiration', 'to be confirmed (see DATA_MANIFEST)')]


def ee_table():
    ids = {}
    for f in sorted(glob.glob(R('src', '*.py'))):
        for g in GEE_ID.findall(readtext(f)):
            ids.setdefault(g, set()).add(os.path.basename(f))
    rows = []
    for g in sorted(ids):
        if g == 'projects/amu-2026/assets':
            continue
        d, l = next(((a, b) for p, a, b in EE_LIC if g.startswith(p)), ('', 'see DATA_MANIFEST'))
        rows.append(['`%s`' % g, d, l, ', '.join(sorted(ids[g]))[:80]])
    return md_table(['Earth Engine identifier', 'Dataset', 'Licence', 'Read by'], rows)


def methods_doc(rows):
    pv = pkg_versions()
    man = rdcsv(R('DATA_MANIFEST.csv'))
    dm = []
    for m in man:
        what = m['file'] if len(m['file']) < 90 else m['file'][:87] + '…'
        dm.append([m['id'], what, m['source_url'][:80] if m['source_url'] else '', m['retrieved_utc'], (m['license'] or '')[:90], (m['status'] or '')[:70]])
    pk = md_table(['Package', 'Analysis environment', 'Earth Engine environment'], [[k, v.get('repo', '—'), v.get('ee', '—')] for k, v in sorted(pv.items())])
    t = ['# Methods and reproduction\n',
         'Status: %s, not peer reviewed. All modelled figures are screening-grade: they are modelled runoff generation, corrected against historical gauges, and not calibrated or naturalised discharge. Built from %s.\n' % (STATUS, PROV),
         '## 1. Purpose and scope\n',
         'This document lets a reader repeat each headline number of the research paper and the position paper from the files in the bundle. Section 5 gives the commands, section 6 the independent re-run record, and section 7 what cannot be repeated without outside access. '
         'Reading order for a quick check: `EVIDENCE_REGISTER.pdf`, then section 5 below.\n',
         '## 2. Environment\n',
         '- Operating system: Linux; Python 3.13.5; times in this project are Europe/London (UTC in December).',
         '- Analysis environment (`.venv`, created with `uv`): see `code/requirements_repo_venv.txt`. Earth Engine environment (`gee-venv`): see `code/requirements_earth_engine_venv.txt`. Key versions:\n',
         pk,
         '\n- **Google Earth Engine project:** `amu-2026` (Google Cloud project; non-commercial research use). Earth Engine access is personal: a reader repeating the online steps needs their own Earth Engine account and project, and should change `ee.Initialize(project=\'amu-2026\')` in the scripts accordingly. No credentials are stored in the repository or in this bundle.',
         '- Set-up of the analysis environment: `python3 -m venv .venv && .venv/bin/pip install -r code/requirements_repo_venv.txt`. Set-up of the Earth Engine environment: `python3 -m venv gee-venv && gee-venv/bin/pip install earthengine-api numpy pandas scipy matplotlib pillow scikit-image`, then `gee-venv/bin/earthengine authenticate` (an interactive step performed by the user).',
         '- Layout assumed by the scripts: run from the repository root; scripts read `data/processed/` and write there. Copy `code/src/*` to `src/` and `data_derived/*` to `data/processed/` to reproduce the layout.\n',
         '## 3. Data sources, licences and access dates\n',
         'Dates are in UTC as recorded when the data were retrieved. “Not redistributed” means the source file is not part of this bundle and must be obtained from the source named (see `LICENCE_CHECK.md`).\n',
         md_table(['ID', 'File or dataset', 'Source', 'Retrieved', 'Licence', 'Handling'], dm),
         '\n### 3.1 Google Earth Engine collections read by the scripts\n',
         'Earth Engine collections were queried on 6–7 December 2026. The aggregated results (not rasters) are in `data_derived/checkpoints/`, `data_derived/crosscheck/checkpoints/`, `data_derived/validation/checkpoints/` and `data_derived/addon/checkpoints/`.\n',
         ee_table(),
         '\n### 3.2 Gauge records\n',
         '- **CA-discharge v1.0** (Marti et al., 2023; Zenodo 10.5281/zenodo.8147591; CC BY 4.0): 56 Amu-region gauges with series, including 34 Afghan gauges (1960–1978, from USGS Data Series 529).',
         '- **UNH/NEESPI station pages**: monthly series for Kerki (1936–1985) and 15 other stations; terms not stated, therefore not redistributed.',
         '- **Global Runoff Data Centre (GRDC):** observed daily gauge records, obtained by request 92084 on 7 December 2026 under the GRDC terms of use. The raw files are not redistributed; derived summary tables (`data_derived/grdc/`, `logs/grdc_validation_run_log.md`, Table A5 of the research paper) are included. Source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany. The GRDC check is step 9 of the pipeline and section 5.9.\n'
         '## 4. Pipeline in brief\n',
         '1. **Delineation** (`gee_runoff_screening.py delineate`): the Kerki catchment and the wider Amu domain from HydroBASINS level 8; country parts from LSIB 2017.',
         '2. **Runoff generation** (`gee_runoff_screening.py runoff`, `crosscheck_gee.py`): monthly runoff from ERA5-Land, TerraClimate, GLDAS, FLDAS and others summed over catchments and country parts, 1991–2025.',
         '3. **Aggregation** (`aggregate_screening.py`, `crosscheck_analyze.py`): annual and mean volumes by country and product.',
         '4. **Gauge correction** (`gee_station_validation.py`, `validation_compare.py`, `crosscheck_analyze.py`): model-to-observed ratios at gauges; steps S0–S5 (below).',
         '5. **Use, need, trends** (`addon_*.py`): irrigated-area proxy, population and drought indicators, gauge trends.',
         '6. **Allocation scenarios and uncertainty** (`fairshare_t33.py`): seven Article 6 factors; scenarios S0–S5 and Ref; 20,000 Dirichlet draws; one-at-a-time tests.',
         '7. **Qosh Tepa satellite watch** (`qosh_tepa_*.py`): canal route, excavation and water signatures, greening, implied use, spill-site open water.',
         '8. **Offsets** (`addon_qosh_offset.py`, `scenario_calc.py`): lining and downstream-efficiency scenarios.',
         '9. **GRDC observed check** (`grdc_validation.py`): annual and monthly summaries of GRDC daily records, Kerki mean and trend, and the observed Afghan budget.\n',
         'Reconciliation steps (`data_derived/crosscheck/afghan_share_ranges_screening.csv`): S0 raw model generation (Balkh–Khulm excluded); S1 gauge-based bias correction (26.77–32.34%); S2 actively drained area only; S3 Kunduz as observed flow at the mouth; S4 hypothesis, Afghan Panj bank credited to the Panj (12.40–13.61%); S5 residual against the published 11.7 of 78.46 km³ (14.91%).\n'
         'Allocation scenarios (`data_derived/addon/fairshare_t33_scenarios.csv`): S0 pure contribution; S1 equal weights, seven factors; S2 physical-geography emphasis; S3 existing-use emphasis; S4 needs emphasis; S5 contribution-anchored; Ref status quo (Protocol 566 limits, 3.30%).\n',
         '## 5. How to reproduce each headline number\n',
         'Commands are run from the repository root. “Online” steps need Earth Engine access and take minutes to hours; “offline” steps use only files in the bundle (plus the gauge files named). Offline steps marked ✔ were re-run from committed inputs on 7 December 2026 with byte-identical outputs (section 6).\n',
         '### 5.1 Afghan contribution 26.77–32.34% (and steps S0–S5)\n',
         'Expected: `reconciliation_screening.csv` step S1 gives 26.77% (GLDAS-2.0, variant A) to 32.34% (ERA5-Land, variant A); 19.62–22.31 km³ of 68.98–78.73 km³.\n',
         '```\n# online (once): regions and runoff checkpoints\ncd src && ../gee-venv/bin/python crosscheck_gee.py areas && ../gee-venv/bin/python crosscheck_gee.py run --workers 8 && cd ..\n'
         '# offline ✔ (needs the gauge files, see 7): station comparison, then reconciliation\n.venv/bin/python src/validation_compare.py\n.venv/bin/python src/crosscheck_analyze.py\n```\n',
         'Outputs: `data/processed/crosscheck/reconciliation_screening.csv`, `afghan_share_ranges_screening.csv`. The first-stage Kerki catchment and country parts come from `gee_runoff_screening.py delineate|countries|runoff` followed by `aggregate_screening.py` ✔ (offline).\n',
         '### 5.2 Qosh Tepa: excavation to km 190.5 of 229 km; water only to km 70; implied use 0.09–0.55 km³ = 0.17–1.03% of Kerki flow\n',
         '```\n# online: route, stations, quarterly indices (Sentinel-2/Landsat via Earth Engine)\npython src/qosh_tepa_route.py\nNARROW=1 python src/qosh_tepa_stations.py && python src/qosh_tepa_stations.py\nNARROW=1 python src/qosh_tepa_progress.py && python src/qosh_tepa_progress.py\n'
         'python src/qosh_tepa_analyze_progress.py && NARROW=1 python src/qosh_tepa_analyze_progress.py\npython src/qosh_tepa_progress_summary.py && python src/qosh_tepa_firstdetect.py\npython src/qosh_tepa_cropland.py && python src/qosh_tepa_landsat.py\npython src/qosh_tepa_spill_site.py && python src/qosh_tepa_seepage.py\n'
         '# offline ✔: implied use and the percentage check\n.venv/bin/python src/qosh_tepa_cropland_summary.py   # needs matplotlib and ee importable (use gee-venv)\npython3 src/bundle_arithmetic_checks.py\n```\n',
         'Expected: `progress_by_year_narrow_screening.csv` (2025: 190.5 km); `wateruse_screening.csv` (central 2025 cases 0.09–0.55 km³; all 54 cases 0.05–1.03 km³); `arithmetic_checks.csv` rows A1–A4. See `methods_reports/qosh_tepa_satellite_watch.md` for the detector design and the false-positive (placebo) test. The 53.4 km³ denominator is explained in `OPEN_ITEMS.md`.\n',
         '### 5.3 Fair-share scenarios S0–S5 and Monte Carlo\n',
         '```\npython src/fairshare_t33.py      # offline ✔; reads crosscheck/reconciliation_screening.csv and addon/fairshare_inputs.csv\npython src/addon_fairshare.py    # offline ✔; earlier FAO-basis version, kept for provenance\n```\n',
         'Expected: Afghan median share 14.37% (FAO basis) and 16.54% (gauge-corrected basis; 5–95% range 11.20–22.72%) in `fairshare_t33_montecarlo_summary.csv`; status quo 3.30% in `fairshare_t33_scenarios.csv`. Random draws use fixed seeds, so the outputs are exactly repeatable.\n',
         '### 5.4 Afghan use 2.1–5.3 km³\n',
         '```\ncd src && ../gee-venv/bin/python addon_gee.py regions && ../gee-venv/bin/python addon_gee.py cropland && cd ..   # online\n../gee-venv/bin/python src/addon_afghan_use.py   # offline ✔\n```\n',
         'Expected: `afghan_use_vs_contribution.csv` (5.26 km³ from 405,000 ha at 13,000 m³/ha; 2.11 km³ at 5,200 m³/ha; Protocol 566 assumption 2.1 km³); `afghan_irrigated_proxy_trend.csv` (2,921–5,218 km² across thresholds).\n',
         '### 5.5 Need, drought and population\n',
         '```\ncd src && ../gee-venv/bin/python addon_gee.py climate && ../gee-venv/bin/python addon_gee.py population && cd ..   # online\n../gee-venv/bin/python src/addon_climate_need.py   # offline ✔\n```\n',
         '### 5.6 Gauge trends\n',
         '```\n../gee-venv/bin/python src/addon_trends_gauges.py   # offline ✔, needs the gauge files (7)\n```\n',
         '### 5.7 Offsets, canal losses and glaciers\n',
         '```\n.venv/bin/python src/addon_qosh_offset.py   # offline ✔\npython3 data/processed/efficiency/scenario_calc.py\n.venv/bin/python src/glacier_by_country.py data/raw/glacier && .venv/bin/python src/glacier_compare_runoff.py   # glacier tables need RGI 6.0 and Hugonnet et al. (2021) downloads (see 7); log: logs/glacier_run_log.md\npython3 src/bundle_arithmetic_checks.py   # canal-loss sum, per-resident figures, use percentages, ratios and offset subset\n```\n',
         '### 5.8 GRDC observed check (Table A5): Kerki 53.4 km³ a year (1936–1985); Afghan share 27.8–37.1% (1965–1977, unrounded Panj-bank proxies)\n',
         'The raw GRDC files are not part of the bundle. Request the stations from the GRDC (https://grdc.bafg.de; the request used here is 92084), unzip to `data/raw/grdc/grdc_92084/`, then:\n\n```\n../gee-venv/bin/python src/grdc_validation.py   # offline; needs the GRDC files and the validation checkpoints; about 4 s\n```\n'
         'Expected: `data_derived/grdc/grdc_kerki_check.csv` (Kerki 1936–1985: 53.44 km³ a year; GRDC against NEESPI 0.04% mean difference) and `grdc_afghan_contribution.csv`. The derived tables in the bundle can be inspected without the raw files.\n',
         '### 5.9 Rebuilding this bundle\n',
         '```\npython3 src/build_evidence_bundle.py\n```\nThe script reads the registers, regenerates every document in the bundle, scans for secrets, writes `MANIFEST_SHA256.txt` and builds the zip archives. It is idempotent.\n',
         '## 6. Independent re-run record\n',
         'On 7 December 2026 the repository was exported at the last commit touching the analysis inputs (%s) into an empty directory, and the following scripts were re-run: `aggregate_screening.py`, `validation_compare.py`, `crosscheck_analyze.py`, `fairshare_t33.py`, `addon_fairshare.py`, `addon_qosh_offset.py`, `addon_afghan_use.py`, `addon_climate_need.py`, `addon_trends_gauges.py` and `qosh_tepa_cropland_summary.py`. '
         'The observed-gauge files that these scripts require (`data/raw`, not redistributed) were supplied from the original download. A recursive comparison of `data/processed` with the committed copy showed no differences: the outputs were byte-identical. Steps that need Earth Engine were not repeated; their checkpoints are the committed record.\n' % PROV,
         '## 7. What cannot be repeated from the bundle alone\n',
         '- **Earth Engine steps** need the reader\'s own Earth Engine account (section 2); the aggregated checkpoint files are included so that the offline steps can start from them.',
         '- **Gauge files** required by `validation_compare.py`, `crosscheck_analyze.py` and `addon_trends_gauges.py`: obtain CA-discharge v1.0 from Zenodo (10.5281/zenodo.8147591, CC BY 4.0) and run `src/export_station_candidates.py`; obtain the UNH/NEESPI station CSVs with `src/fetch_neespi.py` (public pages). GRDC records, when received, must not be shared.',
         '- **Glacier tables**: RGI 6.2 (`rgi62_stats.csv`) and the Hugonnet et al. (2021) per-glacier rates are public downloads named at the top of `glacier_by_country.py`.',
         '- **Published documents** (treaties, reports, articles) are cited, not included; the evidence register and `EXTERNAL_SOURCE_STATUS.md` state what was read.\n',
         '## 8. Limits\n',
         'See `VALIDATION_AND_UNCERTAINTY.md` for the uncertainty log and `OPEN_ITEMS.md` for what remains to be completed. This bundle documents a draft; it does not claim peer review.\n']
    write(O('METHODS_AND_REPRODUCTION.md'), britishise('\n'.join(t) + '\n', LANG_REPORT, 'METHODS_AND_REPRODUCTION.md'))


def licence_doc(included, full_only, excluded):
    t = ['# Licence and redistribution check\n',
         'Status: %s. This check records what the bundle includes, what it leaves out and why. It is a working record, not legal advice; licence choices for the author\'s own material await his approval.\n' % VER,
         '## 1. Not included, and where to obtain it\n',
         md_table(['Material', 'Reason', 'How to obtain'], [
             ['GRDC observed gauge records (raw daily files, `data/raw/grdc/`)', 'GRDC terms forbid redistribution; only derived summary statistics are included', 'Global Runoff Data Centre, Koblenz (https://grdc.bafg.de) through its data request portal; credit the GRDC when used'],
             ['`data/raw/` (all raw downloads)', 'Size, and third-party licences', 'Sources and checksums in `DATA_MANIFEST.csv` (CA-discharge, HydroBASINS, RGI, treaty and report PDFs)'],
             ['UNH/NEESPI row-level observed series (Kerki 1936–1985 and others)', 'Terms not stated on the source pages', 'Public station pages at neespi.sr.unh.edu; `src/fetch_neespi.py`. Derived statistics are included; the annual series rows are removed from `data_derived/addon/gauge_annual_series.csv`'],
             ['Hugonnet et al. (2021) per-glacier table (`glacier_kerki_rgi6_hugonnet_per_glacier.csv`)', 'Redistribution licence not verified', 'Theia/Sedoo doi:10.6096/13 or the OGGM mirror named in `glacier_by_country.py`'],
             ['Literature PDFs (treaties, FAO, World Bank, CFTNI, journal articles)', 'Publisher copyright', 'Citations in the papers; DOIs and URLs in `BIBLIOGRAPHY.md` of the repository'],
             ['IPC Afghanistan report (2025)', 'IPC terms', 'IPC website; only transcribed province figures are included'],
             ['Author\'s private notes (`notes/`) and working files (`config/`, task and decision logs)', 'Private', 'Not part of the bundle'],
             ['Credentials, tokens and keys', 'None exist in the repository; a scan is run on every build', '—']]),
         '\n## 2. Included data, with licence notes\n',
         'Derived aggregates only (no rasters). Files marked “email zip” are in the zip intended for e-mail; files marked “full zip only” are in the larger archive and in the repository.\n']
    rows = []
    for e in included:
        rows.append([e['path'].replace('data_derived/', ''), e['licence'], 'email zip' + (' — ' + e['note'] if e.get('note') else '')])
    for e in full_only:
        rows.append([e['path'].replace('data_derived/', ''), e['licence'], 'full zip only'])
    for e in excluded:
        rows.append([e['path'].replace('data_derived/', ''), e['licence'], 'EXCLUDED'])
    rows = [r for r in rows if not r[0].startswith(('checkpoints/', 'crosscheck/checkpoints/', 'validation/checkpoints/', 'addon/checkpoints/'))]
    t.append(md_table(['File', 'Licence or handling', 'Where'], rows))
    t += ['\nCheckpoint files (`checkpoints/`, `crosscheck/checkpoints/`, `validation/checkpoints/`, `addon/checkpoints/`): yearly Earth Engine aggregates of ERA5-Land (Copernicus licence, attribution required), TerraClimate (public domain), CHIRPS (public domain), GLDAS/FLDAS/MODIS (NASA open data), GHSL, WorldCover and GFSAD (open licences); no source rasters.\n',
          '## 3. Items to confirm before a public archive\n',
          '- HydroSHEDS licence terms for the derived catchment polygons.',
          '- FAO GAUL terms (only area statistics derived from GAUL are included).',
          '- ODbL obligations for `osm_qosh_tepa_canal_ODbL.geojson` (attribution and share-alike for the derivative database).',
          '- Whether UNH/NEESPI and Hugonnet et al. data may be shared; if so, the excluded files can be added.\n',
          '## 4. Licence suggestion for the author\'s own material (pending the author\'s approval)\n',
          '- Text, figures and derived data: Creative Commons Attribution 4.0 International (CC BY 4.0).',
          '- Code: MIT Licence.',
          '- Third-party material keeps its own licence, as listed above.\n',
          '## 5. Secret scan\n',
          'Every build scans all text files in the bundle for access keys, tokens, private keys, passwords and credential files, and stops without writing the archive if anything is found. The result of the last scan is stated in `README.md`.\n']
    write(O('LICENCE_CHECK.md'), britishise('\n'.join(t) + '\n', LANG_REPORT, 'LICENCE_CHECK.md'))


SECRET_RES = [re.compile(p) for p in (r'AKIA[0-9A-Z]{16}', r'ya29\.[0-9A-Za-z_\-]{20,}', r'gh[pousr]_[A-Za-z0-9]{30,}', r'github_pat_[A-Za-z0-9_]{20,}', r'-----BEGIN [A-Z ]*PRIVATE KEY-----',
                                       r'xox[baprs]-[A-Za-z0-9\-]{10,}', r'AIza[0-9A-Za-z_\-]{35}', r'sk-[A-Za-z0-9]{32,}', r'Bearer\s+[A-Za-z0-9\-._~+/]{20,}',
                                       r'(?i)\b(api[_-]?key|secret|passwd|password|client_secret|refresh_token|access_token|auth_token)\b\s*[:=]\s*[\'"]?[A-Za-z0-9_\-./+]{12,}')]
SECRET_NAMES = ('.env', '.netrc', '_netrc', '.cdsapirc', 'credentials.json')


def secret_scan():
    hits, nfiles = [], 0
    for dp, dn, fn in os.walk(OUT):
        for f in fn:
            p = os.path.join(dp, f)
            rel = os.path.relpath(p, OUT)
            if f in SECRET_NAMES or f.startswith('.env') or f.endswith(('.pem', '.key', '.token', '.p12')) or f.startswith('service-account'):
                hits.append((rel, 'filename'))
                continue
            if f.endswith(('.png', '.pdf', '.zip')) or os.path.getsize(p) > 80 * 1024 * 1024:
                continue
            nfiles += 1
            txt = readtext_safe(p)
            for rx in SECRET_RES:
                m = rx.search(txt)
                if m:
                    hits.append((rel, 'pattern ' + rx.pattern[:30] + ' -> ' + m.group(0)[:12] + '…'))
                    break
    return hits, nfiles


def readtext_safe(p):
    with open(p, encoding='utf-8', errors='replace') as f:
        return f.read()


def readme(rows, included, full_only, excluded, scan_n, lean_mb, full_mb):
    nOA = len(rows)
    t = ['# AMU-2026 evidence bundle (%s)\n' % STATUS_SHORT,
         '**%s**\n' % TITLE_RP,
         '*Companion position paper:* %s.\n' % TITLE_PP,
         '## What this bundle is\n',
         'A reproducible record of the original analysis behind the two AMU-2026 papers on the Amu Darya: the code, derived data, run logs, satellite scene identifiers, gauge validation and an evidence register that traces each of %d own-analysis claims to its script, data file, log, figure or scene, and gauge check. '
         'It is offered so that any reader may check the work, and so that it can later be archived with a persistent identifier.\n' % nOA,
         '**Status: %s, not peer reviewed.** Every modelled figure is screening-grade and is presented with its limits. Built %s from %s.\n' % (STATUS, BUILD_DATE, PROV),
         '## Author\n',
         '%s, %s  \nORCID: https://orcid.org/%s  \nE-mail: %s\n' % (AUTHOR['name'], AUTHOR['aff'], AUTHOR['orcid'], AUTHOR['email']),
         '## Where to begin\n',
         '1. `AMU-2026_research_brief.pdf` — a two-page visual summary.',
         '2. `EVIDENCE_REGISTER.pdf` — every claim and its evidence chain (also `.md` and `.csv`).',
         '3. `METHODS_AND_REPRODUCTION.md` — data sources, software, and the commands that reproduce each headline number.',
         '4. `VALIDATION_AND_UNCERTAINTY.md` — gauge validation, the uncertainty log and corrections made.\n',
         '## Folder map\n',
         md_table(['Path', 'Contents'], [
             ['`README.md`', 'This file'], ['`AMU-2026_research_brief.pdf`', 'Two-page brief with figures'],
             ['`EVIDENCE_REGISTER.pdf` / `.md` / `.csv`', 'Combined register of own-analysis claims from both papers (%d rows)' % nOA],
             ['`EXTERNAL_SOURCE_STATUS.md`', 'Claims that rest on published sources, with the reading status of each'],
             ['`METHODS_AND_REPRODUCTION.md`', 'Sources, licences, access dates, environment, reproduction steps, re-run record'],
             ['`VALIDATION_AND_UNCERTAINTY.md`', 'Gauge validation tables, uncertainty log, corrections'],
             ['`OPEN_ITEMS.md`', 'What is still to be completed, stated openly'], ['`LICENCE_CHECK.md`', 'What is and is not redistributed, and why'],
             ['`MANIFEST_SHA256.txt`', 'SHA-256 checksum of every file in the archive'],
             ['`code/`', 'Analysis scripts (`src/`, `gee/`) and package versions'],
             ['`data_derived/`', 'Derived statistics and checkpoints (%d files in this archive; %d larger files in the full archive)' % (len(included), len(full_only))],
             ['`logs/`', 'Run logs and raw run outputs'], ['`figures/`', 'Brief figures and Qosh Tepa satellite-watch figures, with captions'],
             ['`satellite_ids/`', 'Sentinel-2 scene identifiers'], ['`methods_reports/`', 'The project\'s own analysis reports']]),
         '\n## Archive sizes\n',
         'The e-mail archive `%s.zip` is %.1f MB%s. The full archive `%s_full.zip` (%.1f MB) adds the larger derived files; it is intended for the Zenodo deposit.\n' % (
             BNAME, lean_mb, ' (within a typical e-mail attachment limit)' if lean_mb < EMAIL_ZIP_LIMIT_MB else ' (above a typical e-mail limit; a download link is suggested instead)', BNAME, full_mb),
         '## What is not included\n',
         'Restricted or unlicensed source data are not redistributed: the raw GRDC daily records (only derived summary statistics are included; source of data: The Global Runoff Data Centre, 56068 Koblenz, Germany), raw downloads, copyrighted documents, UNH/NEESPI row-level series and one per-glacier table (%d file(s) excluded). `LICENCE_CHECK.md` explains how to obtain each. '
         'The author\'s private notes are not part of the bundle. A scan of %d text files for keys, tokens and credentials found nothing.\n' % (len(excluded), scan_n),
         '## Licence (suggestion, pending the author\'s approval)\n',
         '- Text, figures and derived data: CC BY 4.0.\n- Code: MIT Licence.\n- Third-party data and documents keep their own licences (see `LICENCE_CHECK.md`).\n',
         '## How to cite\n',
         'Nezami, S. (2026). *AMU-2026 evidence bundle for “%s”* (Version 0.1) [Draft evidence bundle, not peer reviewed]. Zenodo. DOI to be assigned on archiving.\n' % TITLE_RP,
         '## Rebuilding\n',
         '`python3 src/build_evidence_bundle.py` in the repository regenerates every document, the manifest and the archives from the current files.\n',
         '*Spelling in the documents, reports and register of this bundle is standardised to British English; quotations and proper names are unchanged.*\n']
    write(O('README.md'), '\n'.join(t))


def manifest():
    lines = []
    for dp, dn, fn in os.walk(OUT):
        dn.sort()
        for f in sorted(fn):
            if f.startswith('MANIFEST') or f.endswith('.zip'):
                continue
            p = os.path.join(dp, f)
            lines.append('%s  %s' % (sha256(p), os.path.relpath(p, OUT).replace(os.sep, '/')))
    lines.sort(key=lambda s: s.split('  ', 1)[1])
    write(O('MANIFEST_SHA256.txt'), '\n'.join(lines) + '\n')
    return lines


ZIP_DT = None


def build_zip(path, extra=None, manifest_name=None):
    import datetime
    d = datetime.datetime.fromisoformat(SRC_DATE.replace('Z', '+00:00')) if SRC_DATE else datetime.datetime(2026, 12, 7)
    dt = (d.year, d.month, d.day, 0, 0, 0)
    files = []
    for dp, dn, fn in os.walk(OUT):
        dn.sort()
        for f in sorted(fn):
            if f.endswith('.zip'):
                continue
            p = os.path.join(dp, f)
            files.append((os.path.relpath(p, OUT).replace(os.sep, '/'), p))
    extra = extra or []
    allf = sorted(files + [(e['path'], R(e['source'])) for e in extra])
    full_manifest = None
    if extra:
        lines = [l for l in readtext(O('MANIFEST_SHA256.txt')).split('\n') if l] + ['%s  %s' % (e['sha256'], e['path']) for e in extra]
        lines.sort(key=lambda s: s.split('  ', 1)[1])
        full_manifest = '\n'.join(lines) + '\n'
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for arc, p in allf:
            zi = zipfile.ZipInfo(BNAME + '/' + arc, dt)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            with open(p, 'rb') as f:
                z.writestr(zi, f.read(), compresslevel=9)
        if full_manifest:
            zi = zipfile.ZipInfo(BNAME + '/MANIFEST_SHA256_FULL.txt', dt)
            zi.external_attr = 0o644 << 16
            z.writestr(zi, full_manifest, compresslevel=9)
    return os.path.getsize(path) / 1e6


def main():
    no_brief = '--no-brief' in sys.argv
    os.makedirs(OUT, exist_ok=True)
    write(O('.gitignore'), '*.zip\n')
    # 1. arithmetic checks, brief
    ac = subprocess.run([sys.executable, R('src', 'bundle_arithmetic_checks.py')], capture_output=True, text=True, cwd=ROOT)
    if ac.returncode:
        sys.exit('arithmetic checks failed:\n' + ac.stderr)
    write(R('logs', 'arithmetic_checks_run.txt'), 'bundle_arithmetic_checks.py output (inputs: committed data/processed files)\n' + ac.stdout)
    if not no_brief:
        py = '/workspace/amu_bundle_venv/bin/python'
        br = subprocess.run([py if os.path.exists(py) else sys.executable, R('src', 'build_research_brief.py')], capture_output=True, text=True, cwd=ROOT)
        if br.returncode:
            print('brief build failed:\n' + br.stderr[-800:])
    clean_generated()
    # 2. register
    rows, external = build_register()
    for r in rows:
        r['claim'] = britishise(r['claim'])
        r['validation'] = [britishise(v) for v in r['validation']]
    register_files(rows)
    external_doc(external)
    if not no_brief or os.path.exists(O('EVIDENCE_REGISTER.pdf')) is False:
        make_register_pdf(rows, O('EVIDENCE_REGISTER.pdf'))
    # 3. copies
    copy_code()
    included, full_only, excluded = copy_data()
    copy_misc()
    # 4. documents
    open_items(rows)
    validation_doc()
    methods_doc(rows)
    licence_doc(included, full_only, excluded)
    write(O('data_derived', 'DATA_NOT_IN_EMAIL_ZIP.csv'), 'path,source,size_bytes,sha256,licence_or_handling\n' + ''.join(
        '%s,%s,%d,%s,"%s"\n' % (e['path'], e['source'], e['size'], e['sha256'], e['licence'].replace('"', "'")) for e in full_only))
    write(O('data_derived', 'DATA_EXCLUDED.csv'), 'path,size_bytes,reason\n' + ''.join('%s,%d,"%s"\n' % (e['path'], e['size'], e['reason'].replace('"', "'")) for e in excluded))
    # first pass readme (sizes unknown), scan, manifest, zip, then final readme with sizes
    readme(rows, included, full_only, excluded, 0, 0.0, 0.0)
    for name in ('README.md', 'METHODS_AND_REPRODUCTION.md', 'VALIDATION_AND_UNCERTAINTY.md', 'LICENCE_CHECK.md', 'OPEN_ITEMS.md', 'EXTERNAL_SOURCE_STATUS.md', 'EVIDENCE_REGISTER.md'):
        sweep_check(name, readtext(O(name)))
    hits, n = secret_scan()
    if hits:
        print('SECRET SCAN FAILED:')
        for h in hits:
            print('  ', h)
        sys.exit(2)
    manifest()
    lean = build_zip(O(BNAME + '.zip'))
    full = build_zip(O(BNAME + '_full.zip'), extra=full_only)
    readme(rows, included, full_only, excluded, n, lean, full)
    manifest()
    lean = build_zip(O(BNAME + '.zip'))
    full = build_zip(O(BNAME + '_full.zip'), extra=full_only)
    readme(rows, included, full_only, excluded, n, lean, full)  # sizes stable to one decimal place in practice
    manifest()
    lean = build_zip(O(BNAME + '.zip'))
    full = build_zip(O(BNAME + '_full.zip'), extra=full_only)
    # report
    print('PROVENANCE:', PROV)
    print('register rows: %d (research %d, position %d); complete chains %d; partial %d' % (len(rows), sum(r['paper'] == 'Research paper' for r in rows), sum(r['paper'] == 'Position paper' for r in rows), sum(not r['missing'] for r in rows), sum(bool(r['missing']) for r in rows)))
    print('external-source rows: %d' % len(external))
    print('data files: included %d, full-only %d, excluded %d' % (len(included), len(full_only), len(excluded)))
    print('secret scan: %d text files, no hits' % n)
    print('zip sizes: email %.2f MB; full %.2f MB (limit %d MB)' % (lean, full, EMAIL_ZIP_LIMIT_MB))
    print('US-spelling replacements:', sum(x[3] for x in LANG_REPORT), 'in', len({x[0] for x in LANG_REPORT}), 'files; leftovers:', len(LEFTOVER))
    for x in LEFTOVER[:20]:
        print('  leftover', x)
    for r in rows:
        if r['missing']:
            print('  PARTIAL', r['id'], r['missing'])


if __name__ == '__main__':
    main()
