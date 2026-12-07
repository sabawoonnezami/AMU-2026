// AMU-2026: first-pass runoff attribution, NOT calibrated natural discharge.
// Paste into https://code.earthengine.google.com/ (registered Cloud project required).
// Inspect the highlighted outlet and upstream catchment before starting exports.
// The initial point is approximate Kerki; move it to the agreed gauge and re-run.
var outlet = ee.Geometry.Point([65.22, 37.84]);
var startYear = 1991, endYear = 2025;
var basinLevel = 'hybas_8';
var basins = ee.FeatureCollection('WWF/HydroSHEDS/v1/Basins/' + basinLevel);
var candidates = basins.filterBounds(outlet);
Map.centerObject(outlet, 7);
Map.addLayer(candidates, {color:'orange'}, 'Outlet polygon candidate');
print('Check outlet polygon (HYBAS_ID, UP_AREA, NEXT_DOWN)', candidates);
// Use a regional subset large enough for all potential upstream tributaries.
var regional = basins.filterBounds(ee.Geometry.Rectangle([55, 32, 80, 43], null, false));
var topology = regional.map(function(f) {
  return ee.Feature(null, f.toDictionary(['HYBAS_ID','NEXT_DOWN']));
});
var countries = ee.FeatureCollection('USDOS/LSIB_SIMPLE/2017');
var era = ee.ImageCollection('ECMWF/ERA5_LAND/MONTHLY_AGGR').select('runoff_sum');
var tc = ee.ImageCollection('IDAHO_EPSCOR/TERRACLIMATE').select('ro');
// Reduce at native grid; no synthetic high-resolution runoff claims.
function annualRowCollection(regions, source, scaleFactor, name, year) {
  var begin = ee.Date.fromYMD(year,1,1), finish = begin.advance(1,'year');
  var subset = source.filterDate(begin,finish);
  var count = subset.size();
  var proj = ee.Image(source.first()).projection();
  var volume = subset.sum().multiply(scaleFactor).multiply(ee.Image.pixelArea())
      .divide(1e9).rename('runoff_km3');
  var results = volume.reduceRegions({collection:regions, reducer:ee.Reducer.sum().setOutputs(['runoff_km3']),
    crs:proj, scale:proj.nominalScale(), tileScale:4});
  return results.map(function(f) {return ee.Feature(null, {
    country:f.get('country_na'), area_km2:f.get('area_km2'), year:year, dataset:name,
    months:count, runoff_km3:ee.Algorithms.If(count.eq(12), f.get('runoff_km3'), null)
  });});
}
// Client-side graph traversal; do not use MAIN_BAS alone (could include other drainage).
candidates.aggregate_array('HYBAS_ID').evaluate(function(ids, err) {
  if (err || !ids || ids.length !== 1) {print('Select exactly one outlet polygon', err, ids);return;}
  topology.evaluate(function(obj, error) {
    if (error || !obj) {print('Topology fetch failed', error);return;}
    var upstream = {}, seen = {}, todo = [ids[0]];
    obj.features.forEach(function(f){var p=f.properties; (upstream[p.NEXT_DOWN]||(upstream[p.NEXT_DOWN]=[])).push(p.HYBAS_ID);});
    while(todo.length){var id=todo.pop();if(seen[id])continue;seen[id]=true;(upstream[id]||[]).forEach(function(x){todo.push(x);});}
    var keys=Object.keys(seen).map(Number);
    var selected=regional.filter(ee.Filter.inList('HYBAS_ID',keys));
    var basin=selected.geometry(100);
    Map.addLayer(selected,{color:'cyan'},'Upstream catchment - verify');
    print('Catchment area km2',basin.area(100).divide(1e6));
    // Keep every intersecting country rather than imposing a five-country denominator.
    var regions=countries.filterBounds(basin).map(function(f){
      var g=f.geometry().intersection(basin,100);
      return ee.Feature(g,{country_na:f.get('country_na'),area_km2:g.area(100).divide(1e6)});
    }).filter(ee.Filter.gt('area_km2',0));
    print('Country areas: compare against basin area; audit boundary gaps/overlap',regions);
    Map.addLayer(regions,{color:'green'},'Country intersections');
    var rows=ee.FeatureCollection([]);
    for(var y=startYear;y<=endYear;y++){
      rows=rows.merge(annualRowCollection(regions,era,1,'ERA5-Land',y));
      rows=rows.merge(annualRowCollection(regions,tc,0.001,'TerraClimate',y));
    }
    Export.table.toDrive({collection:rows,description:'AMU_runoff_screening_1991_2025',fileFormat:'CSV',
      selectors:['country','area_km2','year','dataset','months','runoff_km3']});
    Export.table.toDrive({collection:regions,description:'AMU_country_basin_boundaries',fileFormat:'GeoJSON'});
    // Do not run the exports until you have checked the basin map and outlet.
    // After export: inspect negative runoff artifacts, incomplete months, native resolution,
    // spatial coverage, area closure; compare to independent gauges, calibrate and validate.
    // Neither product alone resolves glacier mass change, human abstractions or cross-border groundwater.
  });
});
