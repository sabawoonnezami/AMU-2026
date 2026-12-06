import geopandas as gpd, numpy as np
from shapely.geometry import Point
from shapely import get_num_coordinates
g=gpd.read_file('data/raw/hybas_as_lev08/hybas_as_lev08_v1c.shp')
for lon,lat,name in [(65.22,37.84,'script point'),(65.23,37.83,'NEESPI/GRDC-style Kerki 17011 (65.230,37.830)'),(65.2106,37.8357,'latitude.to Atamurat town'),(65.2120,37.8329,'Wikipedia Kerki town')]:
    c=g[g.contains(Point(lon,lat))]
    print(name,(lon,lat),c[['HYBAS_ID','UP_AREA','ORDER','SUB_AREA']].values.tolist())
p=gpd.GeoSeries([Point(65.22,37.84)],crs=4326).to_crs(32642).iloc[0]
for lon,lat,name in [(65.23,37.83,'NEESPI Kerki'),(65.2106,37.8357,'town')]:
    q=gpd.GeoSeries([Point(lon,lat)],crs=4326).to_crs(32642).iloc[0]; print(name,'distance from script point km',round(p.distance(q)/1000,2))
# union of upstream (excl. Karakul) vertex count
oid=4080517910; ns=g[g.HYBAS_ID==oid].NEXT_SINK.iloc[0]
pre=g[g.NEXT_SINK==ns]; d={}
for h,n in zip(pre.HYBAS_ID,pre.NEXT_DOWN): d.setdefault(n,[]).append(h)
seen=set(); todo=[oid]
while todo:
    x=todo.pop()
    if x in seen: continue
    seen.add(x); todo+=d.get(x,[])
sel=g[g.HYBAS_ID.isin(seen)]
u=sel.geometry.union_all()
print('selected',len(sel),'sum vertices of polygons',int(sum(get_num_coordinates(x) for x in sel.geometry)),'vertices of dissolved union',int(get_num_coordinates(u)),'bounds',np.round(u.bounds,3))
import json
print('approx GeoJSON bytes of dissolved union (6 dp):',len(json.dumps(u.__geo_interface__)))
# cells
import math
print('ERA5-Land 0.1deg cell area at 37N ~ km2',round(111.32*0.1*math.cos(math.radians(37))*110.95*0.1,1),'; TerraClimate 1/24 deg',round(111.32/24*math.cos(math.radians(37))*110.95/24,1))
print('approx cells: ERA5-Land',round(285859/(111.32*0.1*math.cos(math.radians(37))*110.95*0.1)),' TC',round(285859/(111.32/24*math.cos(math.radians(37))*110.95/24)))
print('1632 m3/s ->',1632*31557600/1e9,'km3/yr; 1696 ->',1696*31557600/1e9)
