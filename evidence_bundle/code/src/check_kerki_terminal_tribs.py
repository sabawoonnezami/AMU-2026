"""Offline: subtrees of Balkhab and Khulm inside the Kerki catchment (DEM-connected, terminal in reality per literature; to be verified)."""
import json, geopandas as gpd
from shapely.geometry import Point
g=gpd.read_file('data/raw/hybas_as_lev08/hybas_as_lev08_v1c.shp').set_index('HYBAS_ID',drop=False)
K=set(json.load(open('data/processed/domain_ids.json'))['kerki'])
ch={}
for h,n,s in zip(g.HYBAS_ID,g.NEXT_DOWN,g.NEXT_SINK):
    if s==4080050220: ch.setdefault(n,[]).append(h)
def ups(x):
    seen=set();t=[x]
    while t:
        y=t.pop()
        if y in seen: continue
        seen.add(y); t+=ch.get(y,[])
    return seen
res={}
for n,(lon,lat) in {'Balkhab':(67.10,36.70),'Khulm':(67.69,36.67)}.items():
    h=int(g[g.contains(Point(lon,lat))].HYBAS_ID.iloc[0]); x=h; prev=None
    while g.loc[x,'ORDER']!=1: prev=x; x=g.loc[x,'NEXT_DOWN']
    sub=ups(prev)
    res[n]=dict(point_polygon=h,root=int(prev),joins_order1=int(x),join_centroid=[round(v,2) for v in g.loc[x].geometry.centroid.coords[0]],
                subtree_polygons=len(sub),subtree_km2=round(float(g.loc[list(sub)].SUB_AREA.sum()),1),all_in_kerki=sub<=K)
    print(n,res[n])
json.dump({k:{**v,'subtree_ids':sorted(int(i) for i in ups(v['root']))} for k,v in res.items()},open('data/processed/terminal_tributary_subtrees.json','w'),indent=1)
E=None
