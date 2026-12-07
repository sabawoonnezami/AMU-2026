# Qosh Tepa satellite watch - run log (2026-12-06, Europe/London)
Environment: /workspace/gee-venv, earthengine-api 1.7.55, project amu-2026 (no credentials printed). Added venv packages: numpy, pandas, matplotlib, pillow, scikit-image, scipy.
Order of runs (all scripts in src/qosh_tepa_*.py; each re-runnable):
1. OSM Overpass query (way[waterway=canal], bbox 36.85,65.3,37.2,67.9) -> osm_qosh_tepa_canal_ODbL.geojson (4 ways named "Qosh Tepa Canal"; OSM base timestamp 2026-12-06T22:53:13Z). Earlier queries returned 502/406; retried with a User-Agent.
2. Array download (Jun-Sep 2025 S2 median brightness, 30 m, 12 blocks; one block needed splitting after 'User memory limit exceeded') -> qosh_tepa_route.py -> route_traced (228.6 km before smoothing).
3. qosh_tepa_stations.py (458 stations; also NARROW=1 variant) -> qosh_tepa_progress.py (quarterly indices 2017Q1-2026Q4, 10 years x 5 chunks, both variants) -> qosh_tepa_analyze_progress.py (both variants; the wide variant first gave 70 km flagged, the narrow variant 190 km in 2025 - narrow is primary because the western canal is thin) -> qosh_tepa_progress_summary.py, qosh_tepa_firstdetect.py.
   Detector revisions made during the run (disclosed): (a) first used the 99th percentile of placebo |signal| per station -> too high; (b) switched to a 7-station rolling median; (c) added a narrow centre rectangle. Thresholds were set from placebo lines only, not tuned to reproduce published lengths.
4. qosh_tepa_cropland.py (60 band-year jobs; first attempt failed on band names with '.', fixed) -> qosh_tepa_cropland_summary.py; qosh_tepa_landsat.py (2013-2026).
5. qosh_tepa_spill_site.py (monthly), qosh_tepa_seepage.py (A per-scene 144 scenes, B flank strips, C panel scene IDs); pond centroid via a one-off EE reduction (66.965 E, 37.086 N).
6. qosh_tepa_maps.py overview|panels|crop.
Failures/retries: GEE 'User memory limit exceeded' on large computePixels blocks (reduced block size), Overpass 502/406.
Notes: another executor's commit (ce0f4ed) swept early copies of the OSM and traced-route files into the repo; they are identical to the final versions or superseded by this commit. Largest output CSVs ~10 MB (station-quarter indices); all others <3 MB.
