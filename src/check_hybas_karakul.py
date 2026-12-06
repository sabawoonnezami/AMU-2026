import geopandas as gpd
g=gpd.read_file('data/raw/hybas_as_lev08/hybas_as_lev08_v1c.shp').set_index('HYBAS_ID',drop=False)
oid=4080517910
d={}
for h,n in zip(g.HYBAS_ID,g.NEXT_DOWN): d.setdefault(n,[]).append(h)
def ups(start):
    seen=set(); todo=[start]
    while todo:
        x=todo.pop()
        if x in seen: continue
        seen.add(x); todo+=d.get(x,[])
    return seen
k=4080051940
print(g.loc[k,['HYBAS_ID','NEXT_DOWN','NEXT_SINK','MAIN_BAS','UP_AREA','SUB_AREA','ENDO','ORDER','DIST_SINK','DIST_MAIN']].to_dict())
nd=g.loc[k,'NEXT_DOWN']; print('NEXT_DOWN row:',g.loc[nd,['HYBAS_ID','NEXT_DOWN','NEXT_SINK','MAIN_BAS','ENDO','ORDER']].to_dict(), 'bounds',g.loc[nd].geometry.bounds)
uk=ups(k); print('polygons upstream of Karakul sink incl itself:',len(uk),'area',g.loc[list(uk)].SUB_AREA.sum())
print('their MAIN_BAS',g.loc[list(uk)].MAIN_BAS.value_counts().to_dict())
full=ups(oid)
print('all upstream',len(full),' MAIN_BAS counts',g.loc[list(full)].MAIN_BAS.value_counts().to_dict())
print('NEXT_SINK of oid',g.loc[oid,'NEXT_SINK'],'ENDO of upstream except karakul:',g.loc[list(full-uk)].ENDO.value_counts().to_dict())
main=g[g.MAIN_BAS==g.loc[oid,'MAIN_BAS']]
print('MAIN_BAS filter rows',len(main),' contains all upstream except Karakul?', (full-uk)<=set(main.HYBAS_ID), ' contains karakul?',k in set(main.HYBAS_ID))
print('Area (SUB_AREA sum) of upstream excluding Karakul:',g.loc[list(full-uk)].SUB_AREA.sum(),' vs UP_AREA',g.loc[oid,'UP_AREA'])
# v2 rule check: pre-filter on NEXT_SINK == NEXT_SINK of outlet polygon, then traverse NEXT_DOWN
ns=g.loc[oid,'NEXT_SINK']
pre=g[g.NEXT_SINK==ns]
d2={}
for h,n in zip(pre.HYBAS_ID,pre.NEXT_DOWN): d2.setdefault(n,[]).append(h)
seen=set(); todo=[oid]
while todo:
    x=todo.pop()
    if x in seen: continue
    seen.add(x); todo+=d2.get(x,[])
print('\nV2 RULE: prefilter rows',len(pre),' traversed',len(seen),' area',round(g.loc[list(seen)].SUB_AREA.sum(),1),' equals full-karakul set?',seen==(full-uk))
# polygon count in Asia file by NEXT_SINK==ns vs sample
