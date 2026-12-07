"""Inspect data/raw/CA-discharge.gpkg (Zenodo 8147591). Prints facts only; no modelling."""
import re, geopandas as gpd, pandas as pd
p='data/raw/CA-discharge.gpkg'
g=gpd.read_file(p,layer='gauges'); b=gpd.read_file(p,layer='basins')
ts=pd.DataFrame(gpd.read_file(p,layer='discharge_time_series'))
g['has_ts']=g['has_ts'].fillna(False).astype(bool) if g['has_ts'].dtype!=bool else g['has_ts']
print('gauges rows',len(g),'unique CODE',g.CODE.nunique(),'| basins rows',len(b),'unique CODE',b.CODE.nunique())
print('duplicated gauge CODEs:'); print(g[g.CODE.duplicated(keep=False)][['CODE','NAME_ENG','RIVER','COUNTRY','BASIN','LON','LAT']].to_string())
print('gauges w/o basin polygon:', g[~g.CODE.isin(b.CODE)][['CODE','NAME_ENG','RIVER','COUNTRY','BASIN']].to_string())
print('gauges COUNTRY NaN:'); print(g[g.COUNTRY.isna()][['CODE','NAME_ENG','RIVER','BASIN','LON','LAT']].to_string())
print('has_ts counts',g.has_ts.value_counts().to_dict())
# map REGION from basins polygons (one row per CODE)
reg=b.drop_duplicates('CODE').set_index('CODE')['REGION']
g['REGION']=g.CODE.map(reg)
print('gauges by REGION (via basins.CODE join):'); print(g.REGION.value_counts(dropna=False).to_dict())
print('BASIN x REGION'); print(pd.crosstab(g.BASIN.fillna('NA'),g.REGION.fillna('NA')).to_string())
ts['base']=ts.CODE.str.replace(r'[dm]$','',regex=True)
print('ts distinct CODE strings',ts.CODE.nunique(),'distinct base codes',ts.base.nunique())
print('ts CODE not in gauges.CODE:',sorted(set(ts.CODE)-set(g.CODE)))
print('ts base not in gauges.CODE:',sorted(set(ts.base)-set(g.CODE)))
print('ts resolution counts',ts.res.value_counts().to_dict(),'| date',ts.date.min().date(),ts.date.max().date(),'| value NaN',int(ts.value.isna().sum()),'neg',int((ts.value<0).sum()))
amu_codes=set(g[g.REGION=='AMU_DARYA'].CODE)
amu=g[g.CODE.isin(amu_codes)]
print('\nAMU_DARYA region: gauge rows',len(amu),'unique codes',amu.CODE.nunique())
print(' by COUNTRY',amu.COUNTRY.value_counts(dropna=False).to_dict())
print(' by BASIN',amu.BASIN.value_counts().to_dict())
print(' has_ts gauge rows',int(amu.has_ts.sum()))
tsa=ts[ts.base.isin(amu_codes)]
print(' ts distinct base codes in AMU_DARYA',tsa.base.nunique(),'rows',len(tsa),'by res',tsa.groupby('res').base.nunique().to_dict())
print(' ts distinct CODE strings',tsa.CODE.nunique())
other=ts[~ts.base.isin(amu_codes)]; print(' ts base codes outside AMU_DARYA',other.base.nunique())
# gauges near Kerki / candidate names
pat='kerki|atamurat|kelif|termez|kilif|chardzh|darband|kyzylaryk|nizhn|pul-i|khulm|hairaton|kunduz|imam|pyandzh|panj|nizhniy|kokcha|kampyr|khorog|dashti'
m=g[g.NAME_ENG.str.contains(pat,case=False,na=False)|g.RIVER.str.contains(pat,case=False,na=False)]
print('\nname-matched gauges:'); print(m[['CODE','NAME_ENG','RIVER','COUNTRY','BASIN','LON','LAT','q_m3s','has_ts','ts_start','ts_end']].to_string())
# nearest gauges to the script's outlet point
from shapely.geometry import Point
pt=gpd.GeoSeries([Point(65.22,37.84)],crs=4326).to_crs(32642)
gg=g.to_crs(32642); g['dist_km_to_outlet_pt']=gg.distance(pt.iloc[0])/1000
print('\nnearest 8 gauges to (65.22,37.84):'); print(g.nsmallest(8,'dist_km_to_outlet_pt')[['CODE','NAME_ENG','RIVER','COUNTRY','BASIN','LON','LAT','q_m3s','has_ts','dist_km_to_outlet_pt']].to_string())
print('\nlargest Amu basins by area:')
ba=b[b.REGION=='AMU_DARYA'].sort_values('area_km2',ascending=False).head(8)
print(ba[['CODE','BASIN','area_km2','q_m3s','q_km3a']].to_string())
