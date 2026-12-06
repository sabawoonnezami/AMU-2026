# DECISIONS
| id | date | decision | reason |
|---|---|---|---|
| DEC-001 | 2026-12-06 | Repo scaffolded locally first; remote added only after the scaffold was committed | brief section 26 |
| DEC-002 | 2026-12-06 | Downloaded CA-discharge.gpkg from the Zenodo API content endpoint with resumable curl (`-C -`) rather than the `?download=1` link from the brief | API endpoint is the one the checksum metadata describes; the `?download=1` link was not tested |
| DEC-003 | 2026-12-06 | Treated record 8147591 as the primary record (newer; modified 2025-08-27; includes the thinning-rate warning) and 7743778 as a reference | md5 of CA-discharge.gpkg differs between the two records; content difference not examined |
| DEC-004 | 2026-12-06 | Also downloaded HydroBASINS v1c Asia level 8 (34 MB) to test the EE script's outlet/topology logic offline | cheap, public, gives evidence instead of speculation; equality with the GEE asset is assumed |
| DEC-005 | 2026-12-06 | Did not download the 11.8 GB raw-data zip or the 6.06 GB 7743778 zip | mostly CHELSA climatology, DEM derivatives, RGI; not needed for runoff screening; instruction was not to |
| DEC-006 | 2026-12-06 | Did not install Claude/Gemini CLIs or sign in anywhere | instruction |
| DEC-007 | 2026-12-06 | v2 EE script keeps default outlet = v1 point and ships with `defineExports=false` | outlet must be agreed with the user; exports should follow inspection |
| DEC-008 | 2026-12-06 | git identity for this repo set locally to "Remi (Grok Bot)" with a no-reply placeholder address | no global git identity existed |
