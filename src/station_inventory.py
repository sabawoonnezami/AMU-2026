"""Build data/processed/validation/station_inventory.csv: every gauge considered in gates 7-9 with location, catchment,
period, source, licence, usability and known human-influence notes (only notes backed by a cited source or by the data)."""
import json, glob, pandas as pd, geopandas as gpd
V = 'data/processed/validation'
dl = {}
for f in glob.glob(f'{V}/station_delineation_hybas12*.json'):
    for s in json.load(open(f))['stations']:
        dl[s['CODE']] = s
q = pd.DataFrame(gpd.read_file('data/raw/CA-discharge.gpkg', layer='quality_flags')).drop(columns='geometry', errors='ignore').set_index('CODE')
cand = json.load(open(f'{V}/station_candidates.json'))
nm = {m['id']: m for m in json.load(open(f'{V}/neespi_station_meta.json'))}
met = pd.read_csv(f'{V}/station_validation_metrics_screening.csv')
NOTES = {
    'KERKI_17011': 'Measured flow is downstream of Garagumdarya (Karakum Canal) and Karshi Canal intakes and upstream irrigation; ICWC naturalises it by adding these intakes and Nurek regulation (SIC ICWC PEER report 2.1; BWO Amudarya doc). Not natural flow.',
    '14-0.000-1M': 'Lower Kunduz below irrigated Kunduz/Khanabad plains: observed mean is below the sum of upstream gauges (Char Dara + Pul-i-Chugha) -> consumptive use upstream; not natural.',
    '17459': 'Below Nurek reservoir (regulated).',
    '17461': 'Inflow to Rovatkhodzha headworks (Zarafshan, irrigation system).',
}
BLIND = ('BALKH', 'KHULM', 'SHIRINTAGAB')
rows = []
for c in cand:
    d = dl.get(c['CODE'], {}); qq = q.loc[c['CODE']] if c['CODE'] in q.index else None
    if isinstance(qq, pd.DataFrame): qq = qq.iloc[0]
    note = NOTES.get(c['CODE'], '')
    if c['BASIN'] in BLIND: note = (note + ' "Blind" river: consumed by irrigation, does not reach the Amu (World Bank/Ahmad & Wasiq 2004; FAO AQUASTAT 2012).').strip()
    if c['BASIN'] in ('ZERAFSHAN', 'QASHQADARYA'): note = (note + ' Basin no longer discharges to the Amu (FAO AQUASTAT 2012); outside the Kerki catchment.').strip()
    usable = d.get('in_main_bas', False) and d.get('area_ratio_hybas_to_gpkg') and 0.9 <= d['area_ratio_hybas_to_gpkg'] <= 1.1
    rows.append(dict(station=c['CODE'], name=c['NAME_ENG'], river=c['RIVER'], country=c['COUNTRY'], basin=c['BASIN'], lon=c['LON'], lat=c['LAT'],
                     ref_area_km2=c['gpkg_area_km2'], hybas12_area_km2=d.get('sub_area_sum_km2'), area_ratio=d.get('area_ratio_hybas_to_gpkg'),
                     snap_dist_m=d.get('snap_dist_m'), resolution=c['res'], obs_start=c['ts_start'], obs_end=c['ts_end'],
                     source=f"CA-discharge v1.0 (Zenodo 10.5281/zenodo.8147591); original: {c['SOURCE']}", licence='CC-BY-4.0 (CA-discharge)' + ('; underlying USGS DS 529 public domain' if 'USGS' in str(c['SOURCE']) else ''),
                     qual_wb=None if qq is None else qq.get('qual_wb'), qual_area=None if qq is None else qq.get('qual_area'),
                     usable_for_volume_check=bool(usable), human_influence_note=note))
for i, m in nm.items():
    code = 'KERKI_17011' if i == '17011' else 'NEESPI_' + i
    d = dl.get(code, {})
    ref = float(m['drainage_area'].split()[0]) or None
    rows.append(dict(station=code, name=m['name'], river="Amu Darya/Panj/Vakhsh/Surkhandarya", country=m['country'], basin='NEESPI', lon=float(m['lon']), lat=float(m['lat']),
                     ref_area_km2=ref, hybas12_area_km2=d.get('sub_area_sum_km2'), area_ratio=(d.get('sub_area_sum_km2') / ref) if (d and ref) else None,
                     snap_dist_m=d.get('snap_dist_m'), resolution='month', obs_start=m['start_year'], obs_end=m['end_year'],
                     source=f"UNH/NEESPI station page {m['page']} (accessed {m['accessed_utc']}); related compilation Bodo 2000 doi:10.5065/1SJK-Y197",
                     licence='Not stated on UNH page -> raw kept gitignored; Bodo/NCAR compilation is CC-BY-4.0 but not downloaded (login)',
                     usable_for_volume_check=bool(d),
                     human_influence_note=NOTES.get(code, 'Delta/lower-reach station: dominated by withdrawals; not delineated.' if not d else ('Duplicate of CA-discharge series (cross-check only).' if i in ('17045', '17047', '17089') else ''))))
inv = pd.DataFrame(rows)
inv.to_csv(f'{V}/station_inventory.csv', index=False, float_format='%.4f')
print(len(inv), inv.usable_for_volume_check.sum())
