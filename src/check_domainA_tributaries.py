"""Offline (HydroBASINS v1c Asia lev08 shapefile) check: where do disconnected/terminal tributaries join the Amu path in the DEM topology?"""
import json, geopandas as gpd
from shapely.geometry import Point
g=gpd.read_file('data/raw/hybas_as_lev08/hybas_as_lev08_v1c.shp').set_index('HYBAS_ID',drop=False)
ids=json.load(open('data/processed/domain_ids.json'))
K=set(ids['kerki']); A=set(ids['domain_A'])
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
# main-stem path Kerki -> sink
path=[];x=4080517910
while x and x in g.index: path.append(x); x=g.loc[x,'NEXT_DOWN']
P=set(path)
pts={'Zarafshan (Samarkand)':(66.95,39.67),'Kashkadarya (Karshi)':(65.80,38.86),'Balkhab (Mazar)':(67.10,36.70),
     'Khulm (Tashqurghan)':(67.69,36.67),'Sar-e-Pul (Asiabad gauge)':(65.95,36.20),'Shirin Tagab (gauge)':(64.89,36.58),
     'Surkhandarya (Termez N)':(67.45,37.6),'Kunduz (Kulukh Tepa)':(68.30,36.98),'Sherabad (Maidan)':(67.02,38.21)}
out={}
for n,(lon,lat) in pts.items():
    c=g[g.contains(Point(lon,lat))]
    if not len(c): out[n]=None; continue
    h=int(c.HYBAS_ID.iloc[0]); x=h; prev=None; steps=0
    while x not in P and x in g.index and x!=0: prev=x; x=g.loc[x,'NEXT_DOWN']; steps+=1
    root=prev if prev else h
    sub=ups(root)
    jp=g.loc[x] if x in g.index else None
    out[n]=dict(hybas=h,in_kerki=h in K,in_domainA=h in A,joins_path_at=int(x),join_index_downstream_of_kerki=path.index(x) if x in P else None,
                join_lonlat=[round(v,2) for v in jp.geometry.centroid.coords[0]] if jp is not None else None,
                tributary_root=int(root),subtree_polygons=len(sub),subtree_km2=round(g.loc[list(sub)].SUB_AREA.sum(),1))
    print(n,out[n])
json.dump(out,open('logs/check_domainA_tributaries.json','w'),indent=1)
