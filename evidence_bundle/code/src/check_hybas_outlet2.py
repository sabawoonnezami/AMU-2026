import geopandas as gpd, numpy as np
g=gpd.read_file('data/raw/hybas_as_lev08/hybas_as_lev08_v1c.shp')
oid=4080517910
d={}
for h,n in zip(g.HYBAS_ID,g.NEXT_DOWN): d.setdefault(n,[]).append(h)
seen=set(); todo=[oid]
while todo:
    x=todo.pop()
    if x in seen: continue
    seen.add(x); todo+=d.get(x,[])
sel=g[g.HYBAS_ID.isin(seen)]
print('ENDO==2 in upstream set:'); print(sel[sel.ENDO==2][['HYBAS_ID','NEXT_DOWN','SUB_AREA','UP_AREA','DIST_MAIN','ORDER']].to_string(), sel[sel.ENDO==2].geometry.bounds.values)
print('sum SUB_AREA',sel.SUB_AREA.sum(),' UP_AREA of kerki poly',g.set_index('HYBAS_ID').loc[oid,'UP_AREA'])
# sum excluding sink
print('sum SUB_AREA excl ENDO==2',sel[sel.ENDO!=2].SUB_AREA.sum())
# is a sink in set because it is the (self-referencing) NEXT_DOWN of something?
print('NEXT_DOWN==0 count in set',(sel.NEXT_DOWN==0).sum())
# geometry area check (equal-area)
a=sel.to_crs('ESRI:54009').area.sum()/1e6; print('geometry area Mollweide-ish km2',round(a))
a2=sel.to_crs('EPSG:6933').area.sum()/1e6; print('geometry area EPSG:6933 km2',round(a2))
# main-stem upstream: what ORDER-1 path upstream from Kerki
m=sel[sel.ORDER==1].sort_values('DIST_MAIN',ascending=False).head(3); print(m[['HYBAS_ID','DIST_MAIN','UP_AREA']])
# check: do the Amu's known sub-catchments get included: bounding of ORDER-1 upstream
print('mainstem bbox',sel[sel.ORDER==1].total_bounds)
# Is the Qosh Tepa intake (approx 37.2N 66.2E?) polygon upstream/downstream? skip
