"""R1 item 2: boundary reconciliation for the Afghan part of the Amu Darya basin.
Builds candidate Afghan boundaries from repo vectors and the saved FAO basin layer (notes/r1/fao_afg_basins.geojson),
computes geodesic areas and pairwise overlaps, and writes derived polygons and an overlay table.
Run from the repo root:  /workspace/r1_nc_venv/bin/python src/r1_boundaries.py
Areas are geodesic on the WGS84 ellipsoid (as Earth Engine geometry.area), in km2."""
import json, os
import numpy as np, pandas as pd, geopandas as gpd
from shapely.ops import unary_union
from pyproj import Geod

GEOD = Geod(ellps='WGS84')
OUT = 'data/processed/r1'
os.makedirs(OUT, exist_ok=True)

def area(g):
    if g is None or g.is_empty:
        return 0.0
    return abs(GEOD.geometry_area_perimeter(g)[0]) / 1e6

def load():
    kp = gpd.read_file('data/processed/country_parts_kerki_LSIB2017.geojson')
    dp = gpd.read_file('data/processed/country_parts_domain_A_LSIB2017.geojson')
    st = gpd.read_file('data/processed/validation/station_catchments_hybas12.geojson')
    fao = gpd.read_file('notes/r1/fao_afg_basins.geojson')
    g = {}
    g['kerki'] = gpd.read_file('data/processed/catchment_kerki_hybas8.geojson').geometry.union_all()
    g['K_AFG'] = kp[kp.country == 'Afghanistan'].geometry.union_all()
    g['K_TJK'] = kp[kp.country == 'Tajikistan'].geometry.union_all()
    g['DA_AFG'] = dp[dp.country == 'Afghanistan'].geometry.union_all()
    g['BK'] = gpd.read_file('data/processed/catchment_balkh_khulm_hybas8.geojson').geometry.union_all()
    g['SS'] = gpd.read_file('data/processed/catchment_sarepul_shirintagab_hybas8.geojson').geometry.union_all()
    for code, name in [('15-0.000-1M', 'KOK'), ('14-0.000-1M', 'KUN'), ('17047', 'NP'), ('17045', 'KH'), ('17459', 'VAKHSH')]:
        g[name] = st[st.domain == code].geometry.union_all()
    for b, name in [('Panj Amu', 'FAO_PA'), ('Northern', 'FAO_N'), ('Harirod Murghab', 'FAO_HM'), ('Kabul Indus', 'FAO_KI')]:
        g[name] = fao[fao.BASIN_NAME == b].geometry.union_all()
    for k in list(g):
        if not g[k].is_valid:
            g[k] = g[k].buffer(0)
    return g

def boundaries(g):
    afg = g['K_AFG']
    b = {}
    b['S_contrib'] = afg.difference(g['BK'])                       # this study: Kerki AFG minus Balkh/Khulm
    b['S_kerki_AFG'] = afg                                          # Kerki AFG including Balkh/Khulm
    b['C_active'] = afg.intersection(g['NP']).union(afg.intersection(g['KUN']))   # NP x AFG + Kunduz
    b['FAO_PA'] = g['FAO_PA']                                       # FAO/AIMS Panj-Amu basin (Afghanistan)
    b['FAO_PA_in_contrib'] = g['FAO_PA'].intersection(b['S_contrib'])
    b['AFG_rest'] = b['S_contrib'].difference(g['NP']).difference(g['KUN'])
    b['AFG_Panj_nonKokcha'] = afg.intersection(g['NP']).difference(g['KOK'])
    b['AFG_Kokcha'] = g['KOK'].intersection(afg)
    b['AFG_Kunduz'] = g['KUN'].intersection(afg)
    b['BK'] = g['BK']
    b['NP_TJK'] = g['NP'].intersection(g['K_TJK'])
    b['NP_all'] = g['NP']
    return b

if __name__ == '__main__':
    g = load()
    b = boundaries(g)
    rows = []
    for k, v in b.items():
        rows.append(dict(boundary=k, area_km2=round(area(v), 2)))
    A = pd.DataFrame(rows)
    print(A.to_string(index=False))
    names = ['S_contrib', 'C_active', 'FAO_PA', 'FAO_PA_in_contrib', 'AFG_rest', 'S_kerki_AFG']
    ov = []
    for i in names:
        for j in names:
            ov.append(dict(a=i, b=j, intersection_km2=round(area(b[i].intersection(b[j])), 2),
                           a_minus_b_km2=round(area(b[i].difference(b[j])), 2)))
    OV = pd.DataFrame(ov)
    # where does AFG_rest and S_contrib fall in the FAO classification?
    fao_rows = []
    for comp in ['S_contrib', 'AFG_rest', 'C_active', 'BK', 'AFG_Kunduz', 'AFG_Kokcha', 'AFG_Panj_nonKokcha', 'S_kerki_AFG']:
        r = dict(component=comp, area_km2=round(area(b[comp]), 2))
        for f in ['FAO_PA', 'FAO_N', 'FAO_HM', 'FAO_KI']:
            r['in_' + f] = round(area(b[comp].intersection(g[f])), 2)
        r['in_no_FAO_basin'] = round(area(b[comp].difference(unary_union([g[f] for f in ['FAO_PA', 'FAO_N', 'FAO_HM', 'FAO_KI']]))), 2)
        fao_rows.append(r)
    F = pd.DataFrame(fao_rows)
    print(F.to_string(index=False))
    # FAO Panj-Amu parts outside our components
    fp = g['FAO_PA']
    parts = dict(
        FAO_PA_total=area(fp),
        FAO_PA_in_C_active=area(fp.intersection(b['C_active'])),
        FAO_PA_in_AFG_rest=area(fp.intersection(b['AFG_rest'])),
        FAO_PA_in_BK=area(fp.intersection(g['BK'])),
        FAO_PA_outside_kerki_AFG=area(fp.difference(g['K_AFG'])),
        FAO_PA_in_Tajik_or_other_kerki=area(fp.intersection(g['kerki']).difference(g['K_AFG'])),
    )
    print({k: round(v, 2) for k, v in parts.items()})
    A.to_csv(f'{OUT}/boundary_areas.csv', index=False)
    OV.to_csv(f'{OUT}/boundary_overlaps.csv', index=False)
    F.to_csv(f'{OUT}/components_by_fao_basin.csv', index=False)
    json.dump({k: round(v, 2) for k, v in parts.items()}, open(f'{OUT}/fao_panj_amu_parts.json', 'w'), indent=1)
    recs = [dict(boundary=k, geometry=v) for k, v in b.items()]
    gpd.GeoDataFrame(recs, crs=4326).to_file(f'{OUT}/r1_boundaries.geojson', driver='GeoJSON')
