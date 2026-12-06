# Gate 1 - computational environment and network capabilities

Recorded 2026-12-06 ~21:25-21:35 (Europe/London = UTC+0) by Remi on the user's box. All values below come from commands run this session
(raw outputs: `logs/gate1_network_raw.txt`, `logs/gate1_network_defaultUA.txt`, `logs/requirements_freeze.txt`).

## Host
| item | value |
|---|---|
| OS | Debian GNU/Linux 13 (trixie), kernel 6.18.66+ x86_64 |
| CPU | 8 vCPU, Intel Xeon (virtualised) |
| RAM | 15 GiB total; at test time ~11 GiB used by other processes on the shared box, ~4 GiB available |
| Disk | /workspace (/dev/vdb) 125 GB, 118 GB free after downloads; / 128 GB, 122 GB free |
| Python | 3.13.5 system; venv at `.venv/` created with `uv 0.13.8` (system `pip` module not in venv; use `uv pip`) |
| Node / npm | v24.22.1 / 11.21.1 (Claude Code npm package needs Node 22+ per docs) |
| git / gh | git 2.47.3 / gh 2.103.0; **gh not logged in** |
| GDAL CLI | not installed; GDAL comes bundled in pyogrio (3.12.4) and fiona (3.9.2) wheels |
| Browser / desktop | none on this box (cannot drive signed-in websites) |
| Credentials present | none (no ~/.cdsapirc, ~/.netrc, earthengine config, ANTHROPIC key, gh login) |

## Python venv (`.venv`)
geopandas 1.2.1, pyogrio 0.13.0, fiona 1.10.1, pandas 3.1.2, numpy 2.5.5, xarray 2026.12.0, shapely 2.2.0, pyproj 3.8.0, remotezip (used to list remote zip members).
All installed cleanly with `uv pip install`; full freeze in `logs/requirements_freeze.txt`.

## Network test (HTTP status with curl, 20 s timeout; Mozilla user agent unless noted)
| endpoint | result | note |
|---|---|---|
| zenodo.org/api/records/8147591 | 200 with default curl UA (403 with a "Mozilla/5.0" UA) | API and file downloads work; HTTP Range works on zip content |
| data.hydrosheds.org | 301 then 200 download | public file downloaded |
| github.com | 200 | web reachable |
| api.github.com | 403 | unauthenticated rate limit already exhausted for this shared IP (rate_limit showed 0/60) - not a block on authenticated use |
| claude.ai/code | **403 Cloudflare "Just a moment..." challenge** | needs a real browser session; not bypassed |
| claude.com/pricing | 200 | |
| registry.npmjs.org | 200 | `npm view` works |
| pypi.org | 200 | |
| code.earthengine.google.com | 302 (to sign-in) | needs Google login |
| earthengine.googleapis.com | 404 on root | reachable |
| colab.research.google.com | 200 | |
| cds.climate.copernicus.eu/api | 202 | reachable |
| urs.earthdata.nasa.gov | 200 | |
| developers.google.com | 200 | |
| api.anthropic.com | 404 on root | reachable (no key used) |

## Verdict
Terminal, outbound HTTPS, Python and large-file download all work. No browser, so anything behind a login or bot challenge needs the user's own signed-in session.
Gate 1 evidence is complete for terminal/network. "Browser capability" cannot be verified because the box has none.
