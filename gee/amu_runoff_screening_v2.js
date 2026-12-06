// =============================================================================
// AMU-2026  amu_runoff_screening_v2.js
// STATUS: DRAFT. NOT RUN in Earth Engine. Only `node --check` (JS syntax) has been
//         executed on this file; no Earth Engine result exists for it.
// PURPOSE: first-pass country-by-country RUNOFF GENERATION screening (ERA5-Land and
//          TerraClimate) for the HydroBASINS-delineated catchment upstream of an outlet
//          point. This is NOT calibrated natural discharge and NOT a water-rights figure.
// HOW TO USE: paste into https://code.earthengine.google.com/ (needs a Cloud project
//          registered for noncommercial use). Run with CONFIG.defineExports = false,
//          inspect the printed checks and map layers, THEN set it to true, re-run and
//          press "Run" on the tasks in the Tasks tab.
// Review that motivated every change: audit/review_amu_runoff_screening.md
// -----------------------------------------------------------------------------
// CHANGELOG vs amu_runoff_screening.js (v1, kept unchanged next to this file)
//  C1  [HIGH]  Empty-collection crash: v1 calls sum().rename() for years that a product
//              does not cover yet. The EE catalog snapshot read on 2026-12-06 lists
//              TerraClimate to 2024-12-01, so v1's 2025 TerraClimate pass would build a
//              band-less image and (expected, UNTESTED) make the whole export fail.
//              v2 clips each source to its last available month on the server and
//              never builds an image for months that do not exist.
//  C2  [HIGH]  Karakul endorheic sink wrongly traversed: in HydroBASINS v1c Asia lev08,
//              8 polygons (about 4,460 km2, ENDO=2, NEXT_SINK=self) carry a NEXT_DOWN link
//              into the Amu main stem, so v1's NEXT_DOWN traversal includes them although
//              the HydroBASINS UP_AREA excludes them. v2 pre-filters the topology to
//              polygons with the same NEXT_SINK as the outlet polygon and checks the
//              traversed SUB_AREA sum against UP_AREA (closure ratio printed, warned if
//              off by more than 1%).
//  C3  [MED]   Fixed 55-80E/32-43N rectangle removed. It happened to contain all 459
//              upstream polygons for Kerki (checked offline), but fails silently for
//              any other outlet, and it pulls ~2,560 polygons into one evaluate() call
//              (limit 5,000 elements). v2 fetches only polygons sharing NEXT_SINK.
//  C4  [MED]   Calendar-year-only output replaced by MONTHLY rows with year, month and
//              water_year (Oct-Sep). Aggregate to calendar/water year in Python after a
//              completeness check. Months run from Oct (startYear-1) so that the first
//              water year is complete.
//  C5  [MED]   Duplicate country rows: LSIB has 312 features for 284 countries, so a
//              country can occur in several features. v2 merges features by country_na
//              before intersecting with the catchment.
//  C6  [MED]   Slivers: v1 kept any intersection area > 0. v2 keeps > minRegionAreaKm2
//              and prints the dropped area and the area-closure ratio (sum of country
//              parts / catchment area).
//  C7  [MED]   Added diagnostics per month and region: signed volume, negative-part
//              volume (ERA5-Land can be negative per the catalog), and valid-pixel area,
//              so negatives, masking and coverage can be audited after export.
//  C8  [LOW]   Nulls removed: v1 wrote runoff_km3=null for incomplete years. v2 emits
//              only months that exist; completeness is judged in Python.
//  C9  [LOW]   Exports are only defined when CONFIG.defineExports is true; extra export
//              of the selected HydroBASINS polygons and a run-metadata row for provenance.
//  C10 [LOW]   Outlet checks: prints the polygon's ORDER (1 = main stem), UP_AREA, the
//              ratio to a reference gauge catchment area (GRDC lists 309,000 km2 for
//              Kerki), and warns on mismatch. includeOutletPolygon switch added because
//              the outlet polygon extends downstream of the gauge.
//  C11 [INFO]  Unit logic kept (and re-documented): ERA5-Land runoff_sum is metres;
//              TerraClimate `ro` is millimetres with NO scale factor in the catalog
//              (the 0.1 scale applies to aet, def, pet, soil, srad, not to ro), so
//              0.001 converts mm to m. A pilot-year print lets you confirm magnitudes.
//  C12 [SYNC 2026-12-06] Kept in step with the Python port src/gee_runoff_screening.py (which WAS run):
//              reduceRegions now passes the native Projection object as crs (no separate scale),
//              and a positive_km3 band was added. The Python port also delineates domain A and
//              tributary subtrees and adds whole-domain rows; this JS file still does Kerki only.
//              This JS file itself has still NOT been run.
//  UNCHANGED: default outlet is still the approximate Kerki point (65.22, 37.84).
//             Move it to the agreed gauge and re-check the printed polygon.
// =============================================================================

var CONFIG = {
  outlet: [65.22, 37.84],          // [lon, lat]; approximate Kerki (Atamurat) - verify
  expectedGaugeAreaKm2: 309000,    // GRDC/NEESPI catchment area listed for Kerki; set to null to skip the check
  startYear: 1991,                 // first water year wanted (needs Oct of startYear-1)
  endYear: 2025,                   // last calendar year wanted; clipped to data availability
  includeOutletPolygon: true,      // outlet polygon (~1,160 km2 for Kerki) extends beyond the gauge
  maxErrorM: 100,                  // geometry operation tolerance, metres
  minRegionAreaKm2: 1,             // drop numeric slivers smaller than this
  pilotYear: 2000,                 // year used only for the magnitude sanity print
  defineExports: false,            // flip to true only after inspecting the checks
  driveFolder: 'AMU_2026',
  scriptVersion: 'amu_runoff_screening_v2 (not yet executed)'
};

var outlet = ee.Geometry.Point(CONFIG.outlet);
var basins = ee.FeatureCollection('WWF/HydroSHEDS/v1/Basins/hybas_8');
var countries = ee.FeatureCollection('USDOS/LSIB_SIMPLE/2017');

// toMetres: factor converting the band's stored unit to metres of water depth.
var SOURCES = [
  {name: 'ERA5-Land', ic: ee.ImageCollection('ECMWF/ERA5_LAND/MONTHLY_AGGR').select('runoff_sum'), toMetres: 1.0},
  {name: 'TerraClimate', ic: ee.ImageCollection('IDAHO_EPSCOR/TERRACLIMATE').select('ro'), toMetres: 0.001}
];

// ---- Step 1: outlet polygon -------------------------------------------------
var candidates = basins.filterBounds(outlet);
Map.centerObject(outlet, 7);
Map.addLayer(outlet, {color: 'red'}, 'Outlet point');
Map.addLayer(candidates, {color: 'orange'}, 'Outlet polygon candidate');
var PROPS = ['HYBAS_ID', 'NEXT_DOWN', 'NEXT_SINK', 'MAIN_BAS', 'UP_AREA', 'SUB_AREA', 'ORDER', 'ENDO'];
print('Outlet polygon candidates (expect exactly 1)', candidates.select(PROPS, null, false));

candidates.select(PROPS, null, false).evaluate(function(fc, err) {
  if (err || !fc || fc.features.length !== 1) {
    print('STOP: need exactly one outlet polygon (point on a boundary or off-grid?)', err, fc);
    return;
  }
  var o = fc.features[0].properties;
  if (o.ORDER !== 1) {
    print('WARNING: outlet polygon ORDER = ' + o.ORDER + ' (not a main-stem polygon). Fine only if a tributary gauge is intended; otherwise move the point onto the river.');
  }
  if (o.ENDO === 2) { print('WARNING: outlet polygon is an endorheic sink.'); }

  // ---- Step 2: upstream traversal restricted to the outlet's own sink -------
  var topo = basins.filter(ee.Filter.eq('NEXT_SINK', o.NEXT_SINK))
                   .select(['HYBAS_ID', 'NEXT_DOWN', 'SUB_AREA'], null, false);
  topo.evaluate(function(t, err2) {
    if (err2 || !t) { print('STOP: topology fetch failed', err2); return; }
    if (t.features.length >= 5000) {
      print('STOP: topology hit the 5,000-element evaluate limit; result would be truncated.');
      return;
    }
    var children = {}, subArea = {};
    t.features.forEach(function(f) {
      var p = f.properties;
      subArea[p.HYBAS_ID] = p.SUB_AREA;
      if (!children[p.NEXT_DOWN]) { children[p.NEXT_DOWN] = []; }
      children[p.NEXT_DOWN].push(p.HYBAS_ID);
    });
    var seen = {}, todo = [o.HYBAS_ID];
    while (todo.length) {
      var id = todo.pop();
      if (seen[id]) { continue; }
      seen[id] = true;
      (children[id] || []).forEach(function(c) { todo.push(c); });
    }
    var fullIds = Object.keys(seen).map(Number);
    var traversedArea = 0;
    fullIds.forEach(function(i) { traversedArea += subArea[i]; });
    var closure = traversedArea / o.UP_AREA;
    print('Upstream polygons: ' + fullIds.length + '; traversed SUB_AREA sum km2: ' + traversedArea.toFixed(1) +
          '; outlet UP_AREA km2: ' + o.UP_AREA + '; closure ratio: ' + closure.toFixed(4));
    if (Math.abs(closure - 1) > 0.01) {
      print('WARNING: traversed area differs from UP_AREA by more than 1% - inspect the cyan layer for stray branches or gaps.');
    }
    if (CONFIG.expectedGaugeAreaKm2) {
      var r = o.UP_AREA / CONFIG.expectedGaugeAreaKm2;
      print('UP_AREA / reference gauge catchment area = ' + r.toFixed(3) + ' (reference ' + CONFIG.expectedGaugeAreaKm2 + ' km2)');
      if (r < 0.8 || r > 1.2) { print('WARNING: outlet polygon is not consistent with the reference gauge area; wrong polygon or wrong outlet.'); }
    }
    var keys = fullIds.filter(function(i) { return CONFIG.includeOutletPolygon || i !== o.HYBAS_ID; });

    var selected = basins.filter(ee.Filter.inList('HYBAS_ID', keys));
    var basinGeom = selected.geometry(CONFIG.maxErrorM);
    var basinAreaKm2 = basinGeom.area(CONFIG.maxErrorM).divide(1e6);
    Map.addLayer(selected, {color: 'cyan'}, 'Upstream catchment (verify)');
    print('Dissolved catchment geometry area km2 (geodesic)', basinAreaKm2);

    // ---- Step 3: country parts, merged by name ------------------------------
    countries.filterBounds(basinGeom).aggregate_array('country_na').distinct().evaluate(function(names, err3) {
      if (err3 || !names || !names.length) { print('STOP: no countries found', err3); return; }
      print('Countries intersecting the catchment (LSIB 2017 names)', names);
      var regionsRaw = ee.FeatureCollection(names.map(function(n) {
        var cg = countries.filter(ee.Filter.eq('country_na', n)).geometry(CONFIG.maxErrorM);
        var g = cg.intersection(basinGeom, CONFIG.maxErrorM);
        return ee.Feature(g, {country_na: n, area_km2: g.area(CONFIG.maxErrorM).divide(1e6)});
      }));
      var regions = regionsRaw.filter(ee.Filter.gt('area_km2', CONFIG.minRegionAreaKm2));
      Map.addLayer(regions, {color: 'green'}, 'Country parts');
      var partsSum = regions.aggregate_sum('area_km2');
      print('Country parts (area_km2)', regions.select(['country_na', 'area_km2'], null, false));
      print('Area closure: sum of country parts / catchment area (expect ~1.00)', ee.Number(partsSum).divide(basinAreaKm2));
      print('Area dropped as slivers km2', ee.Number(regionsRaw.aggregate_sum('area_km2')).subtract(partsSum));

      // ---- Step 4: data availability and monthly rows -----------------------
      var d0 = ee.Date.fromYMD(CONFIG.startYear - 1, 10, 1);
      var dEndMax = ee.Date.fromYMD(CONFIG.endYear + 1, 1, 1);
      var allRows = ee.FeatureCollection([]);
      SOURCES.forEach(function(src) {
        var first = ee.Date(src.ic.aggregate_min('system:time_start'));
        var last = ee.Date(src.ic.aggregate_max('system:time_start'));
        print(src.name + ' coverage in this asset: first month / last month', first, last);
        var endEx = ee.Date(ee.Number(dEndMax.millis()).min(last.advance(1, 'month').millis()));
        var sub = src.ic.filterDate(d0, endEx);
        print(src.name + ' months used (expect up to ' + ((CONFIG.endYear - CONFIG.startYear + 1) * 12 + 3) + ')', sub.size());
        var proj = ee.Image(src.ic.first()).projection();
        var scale = proj.nominalScale();
        var rows = ee.FeatureCollection(sub.map(function(img) {
          var d = ee.Date(img.get('system:time_start'));
          var y = d.get('year'), m = d.get('month');
          var depth = img.multiply(src.toMetres);                       // metres of water
          var area = ee.Image.pixelArea();                              // m2
          var stack = ee.Image.cat([
            depth.multiply(area).divide(1e9).rename('runoff_km3'),
            depth.min(0).multiply(area).divide(1e9).rename('negative_km3'),
            depth.max(0).multiply(area).divide(1e9).rename('positive_km3'),
            area.updateMask(depth.mask()).divide(1e6).rename('valid_area_km2')
          ]);
          // Reducer.sum() weights each pixel by its covered fraction, so partially covered
          // pixels contribute proportionally (depth x covered area).
          var red = stack.reduceRegions({
            collection: regions, reducer: ee.Reducer.sum(),
            crs: proj, tileScale: 4   // Projection object = native CRS + transform (synced with src/gee_runoff_screening.py)
          });
          return red.map(function(f) {
            return ee.Feature(null, {
              country: f.get('country_na'),
              region_area_km2: f.get('area_km2'),
              dataset: src.name,
              year: y, month: m,
              water_year: ee.Number(y).add(ee.Number(m).gte(10)),
              runoff_km3: f.get('runoff_km3'),
              negative_km3: f.get('negative_km3'),
              positive_km3: f.get('positive_km3'),
              valid_area_km2: f.get('valid_area_km2'),
              native_scale_m: scale
            });
          });
        })).flatten();
        allRows = allRows.merge(rows);

        // Pilot-year magnitude check: mean depth over the catchment, mm (sanity only).
        var yr = CONFIG.pilotYear;
        var pm = src.ic.filterDate(ee.Date.fromYMD(yr, 1, 1), ee.Date.fromYMD(yr + 1, 1, 1));
        var depthMm = pm.sum().multiply(src.toMetres * 1000).rename('annual_runoff_mm');
        print(src.name + ' pilot ' + yr + ': months, mean runoff depth over catchment (mm; compare, do not trust)',
              pm.size(),
              depthMm.reduceRegion({reducer: ee.Reducer.mean(), geometry: basinGeom, crs: proj, scale: scale,
                                    maxPixels: 1e9, tileScale: 4}));
      });

      // ---- Step 5: exports (only when explicitly enabled) --------------------
      var meta = ee.FeatureCollection([ee.Feature(null, {
        script_version: CONFIG.scriptVersion,
        client_time_iso: new Date().toISOString(),
        outlet_lon: CONFIG.outlet[0], outlet_lat: CONFIG.outlet[1],
        outlet_hybas_id: o.HYBAS_ID, outlet_up_area_km2: o.UP_AREA,
        selected_polygons: keys.length, include_outlet_polygon: CONFIG.includeOutletPolygon,
        traversed_subarea_km2: traversedArea, closure_ratio: closure,
        geometry_area_km2: basinAreaKm2, start_year: CONFIG.startYear, end_year: CONFIG.endYear,
        era5_last_month: ee.Date(SOURCES[0].ic.aggregate_max('system:time_start')).format('YYYY-MM'),
        tc_last_month: ee.Date(SOURCES[1].ic.aggregate_max('system:time_start')).format('YYYY-MM')
      })]);
      if (CONFIG.defineExports) {
        Export.table.toDrive({
          collection: allRows, description: 'AMU2026_runoff_monthly_screening', folder: CONFIG.driveFolder,
          fileFormat: 'CSV',
          selectors: ['country', 'region_area_km2', 'dataset', 'year', 'month', 'water_year',
                      'runoff_km3', 'negative_km3', 'positive_km3', 'valid_area_km2', 'native_scale_m']
        });
        Export.table.toDrive({collection: regions, description: 'AMU2026_country_basin_boundaries',
                              folder: CONFIG.driveFolder, fileFormat: 'GeoJSON'});
        Export.table.toDrive({collection: selected.select(['HYBAS_ID', 'NEXT_DOWN', 'NEXT_SINK', 'SUB_AREA', 'UP_AREA', 'ORDER'], null, true),
                              description: 'AMU2026_hybas8_selected_polygons', folder: CONFIG.driveFolder, fileFormat: 'GeoJSON'});
        Export.table.toDrive({collection: meta, description: 'AMU2026_run_metadata', folder: CONFIG.driveFolder, fileFormat: 'CSV'});
        print('Export tasks defined (4). Open the Tasks tab and press Run on each after checking the numbers above.');
      } else {
        print('CONFIG.defineExports is false: nothing exported. Inspect checks, then set it to true and re-run.');
      }
      // After export, in Python: confirm 12 months per water/calendar year per dataset and country,
      // inspect negative_km3, compare valid_area_km2 with region_area_km2, aggregate to Oct-Sep water years,
      // and validate against independent gauges before drawing any attribution conclusion.
    });
  });
});
