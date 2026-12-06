"""First sustained canal-like / water-like quarter per 10 km segment (>=50% of stations; canal-like needs 2 consecutive quarters).
Reads route_station_quarter_detail_narrow_screening.csv. Writes segment_first_detection_screening.csv. Isolated early hits are noise (see placebo)."""
import os, sys, pandas as pd
sys.path.insert(0, os.path.dirname(__file__))
from qosh_tepa_common import OUT
d = pd.read_csv(os.path.join(OUT, 'route_station_quarter_detail_narrow_screening.csv')); d['t'] = (d.year - 2017) * 4 + d.quarter - 1
lab = lambda t: f"{2017 + t // 4}Q{t % 4 + 1}"
rows = []
for s in range(23):
    g = d[(d.station >= s*20) & (d.station < (s+1)*20)]
    c = g.groupby('t').canal_like.mean(); w = g.groupby('t').water.mean()
    okc = [t for t in c.index if c.get(t, 0) >= .5 and c.get(t+1, 0) >= .5]; okw = [t for t in w.index if w.get(t, 0) >= .5]
    rows.append(dict(segment_km=f'{s*10}-{(s+1)*10}', first_canal_like_quarter=lab(okc[0]) if okc else None, first_water_like_quarter=lab(okw[0]) if okw else None,
                     last_water_like_quarter=lab(okw[-1]) if okw else None, n_water_like_quarters=len(okw)))
pd.DataFrame(rows).to_csv(os.path.join(OUT, 'segment_first_detection_screening.csv'), index=False); print(pd.DataFrame(rows).to_string(index=False))
