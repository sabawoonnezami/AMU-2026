"""Export Amu Darya-region gauges that have time series in CA-discharge.gpkg (Zenodo 8147591) to a small JSON
used by src/gee_station_validation.py, and monthly observed discharge to data/raw/derived (gitignored copy) +
per-station monthly means (derived) for validation. Facts only; no modelling."""
import json, geopandas as gpd, pandas as pd, numpy as np
p='data/raw/CA-discharge.gpkg'
g=gpd.read_file(p,layer='gauges'); b=gpd.read_file(p,layer='basins')
reg=b.drop_duplicates('CODE').set_index('CODE')
g['REGION']=g.CODE.map(reg.REGION); g['gpkg_area_km2']=g.CODE.map(reg.area_km2)
g['has_ts']=g['has_ts'].astype(float).fillna(0).astype(bool)
a=g[(g.REGION=='AMU_DARYA')&g.has_ts].drop_duplicates('CODE').copy()
cols=['CODE','NAME_ENG','RIVER','COUNTRY','BASIN','LON','LAT','gpkg_area_km2','q_m3s','SOURCE','res','ts_start','ts_end']
out=a[cols].copy(); out['SOURCE']=out.SOURCE.str.replace('\xa0',' ')
json.dump(out.replace({np.nan:None}).to_dict('records'),open('data/processed/validation/station_candidates.json','w'),indent=1,default=str)
# monthly observed series
ts=pd.DataFrame(gpd.read_file(p,layer='discharge_time_series'))
ts['base']=ts.CODE.str.replace(r'[dm]$','',regex=True)
ts=ts[ts.base.isin(set(a.CODE))]
ts['ym']=pd.to_datetime(ts.date).dt.to_period('M')
rows=[]
for (code,res,ym),grp in ts.groupby(['base','res','ym']):
    v=grp.value.dropna()
    need={'month':1,'decade':3,'day':ym.days_in_month}[res]
    rows.append(dict(CODE=code,res=res,month=str(ym),q_m3s=v.mean() if len(v) else np.nan,n_obs=len(v),n_needed=need,complete=len(v)>=need))
m=pd.DataFrame(rows)
# if a code has several resolutions for a month, prefer month > decade > day only when complete
pref={'month':0,'decade':1,'day':2}
m['p']=m.res.map(pref); m=m[m.complete].sort_values(['CODE','month','p']).drop_duplicates(['CODE','month']).drop(columns='p')
m.to_csv('data/raw/derived_CA-discharge_monthly_amu.csv',index=False)
print(len(out),'stations;',len(m),'complete station-months;',m.groupby('CODE').size().describe().to_dict())
print(ts.groupby('base').res.unique().map(list).value_counts().to_dict() if False else ts.groupby(['res']).base.nunique().to_dict())
