"""Offline check of the GEE script's outlet/topology logic using the HydroBASINS v1c Asia level-8 shapefile
(same product as WWF/HydroSHEDS/v1/Basins/hybas_8; the GEE asset is a copy - equivalence assumed, not verified)."""
import geopandas as gpd, pandas as pd, numpy as np
from shapely.geometry import Point, box
g=gpd.read_file('data/raw/hybas_as_lev08/hybas_as_lev08_v1c.shp')
print('rows',len(g),'cols',list(g.columns),'crs',g.crs)
rect=box(55,32,80,43)
inrect=g[g.intersects(rect)]
print('polygons intersecting rectangle [55,32,80,43]:',len(inrect))
def test_point(lon,lat):
    p=Point(lon,lat); c=g[g.contains(p)]
    print(f'\npoint ({lon},{lat}): polygons containing =',len(c))
    print(c[['HYBAS_ID','NEXT_DOWN','MAIN_BAS','SUB_AREA','UP_AREA','ORDER','ENDO','DIST_MAIN','PFAF_ID']].to_string())
    return c
c=test_point(65.22,37.84)
def upstream(ids):
    d={}
    for h,n in zip(g.HYBAS_ID,g.NEXT_DOWN): d.setdefault(n,[]).append(h)
    seen=set(); todo=list(ids)
    while todo:
        x=todo.pop()
        if x in seen: continue
        seen.add(x); todo+=d.get(x,[])
    return seen
res={}
for hid in c.HYBAS_ID:
    s=upstream([hid]); sel=g[g.HYBAS_ID.isin(s)]
    inr=sel[sel.intersects(rect)]
    print('\nupstream of',hid,': polygons',len(sel),'SUB_AREA sum km2',round(sel.SUB_AREA.sum(),0),'UP_AREA field',c.set_index("HYBAS_ID").loc[hid,"UP_AREA"])
    print(' bbox of upstream',sel.total_bounds.round(3),' all within rectangle? ',sel.within(rect).all(),' polys intersecting rect',len(inr))
    print(' MAIN_BAS values',sel.MAIN_BAS.unique()[:5],' ENDO',sel.ENDO.value_counts().to_dict())
    print(' ORDER dist',sel.ORDER.value_counts().sort_index().to_dict())
# Neighbouring polygons along the main stem around Kerki
cen=g[(g.ORDER==1)&(g.MAIN_BAS==c.MAIN_BAS.iloc[0])].copy() if len(c) else None
if cen is not None:
    cen['d']=cen.geometry.centroid.distance(Point(65.22,37.84))
    print('\nnearest ORDER=1 mainstem polygons to Kerki point (same MAIN_BAS):')
    print(cen.nsmallest(6,'d')[['HYBAS_ID','NEXT_DOWN','SUB_AREA','UP_AREA','DIST_MAIN']].to_string())
# sensitivity: nearby points
for lon,lat in [(65.19,37.83),(65.25,37.85),(65.15,37.80),(65.22,37.90),(65.22,37.78)]:
    cc=g[g.contains(Point(lon,lat))]; print((lon,lat),cc[['HYBAS_ID','UP_AREA','ORDER']].values.tolist())
# whole Amu: the sink
print('\nMain basin rows (MAIN_BAS) of Kerki polygon: count',len(g[g.MAIN_BAS==c.MAIN_BAS.iloc[0]]) if len(c) else None)
