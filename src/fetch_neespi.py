"""Fetch station metadata + monthly discharge CSVs from the public UNH/NEESPI station pages (no login).
Raw CSVs go to data/raw/neespi/ (gitignored: redistribution terms not stated on the page). Metadata JSON is written
to data/processed/validation/neespi_station_meta.json."""
import re, html, json, subprocess, sys, datetime as dt
IDS = sys.argv[1:]
BASE = 'https://neespi.sr.unh.edu/cgi-bin/station'
meta = []
def get(url):
    return subprocess.run(['curl', '-s', '-m', '90', url], capture_output=True, text=True, encoding='latin-1').stdout
for i in IDS:
    s = get(f'{BASE}/hydro_station.pl?id={i}')
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
    f = lambda k: (re.search(k + r':\s*(.*?)\s{1,}(?=[A-Z][a-zA-Z ]+:|Data Graph)', t) or [None, None])[1]
    m = dict(id=i, name=f('Station Name'), lat=f('Latitude'), lon=f('Longitude'), country=f('Country'), drainage_area=f('Drainage Area'),
             long_term_mean=f('Long Term Mean Discharge'), start_year=f('Start Year'), end_year=f('End Year'),
             page=f'{BASE}/hydro_station.pl?id={i}', accessed_utc=dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'))
    rng = re.search(r"frmt=csv&date_start=(\d{4})';.*?date_end=(\d{4})-12-00&ts=monthly", s, re.S)
    if rng:
        url = f'{BASE}/h_station_graph.pl?id={i}&frmt=csv&date_start={rng[1]}-01-00&date_end={rng[2]}-12-00&ts=monthly'
        c = get(url); open(f'data/raw/neespi/neespi_{i}_monthly.csv', 'w').write(c)
        m.update(csv_url=url, csv_lines=c.count('\n'))
    meta.append(m); print(m)
json.dump(meta, open('data/processed/validation/neespi_station_meta.json', 'w'), indent=1)
