# BLOCKERS
| id | opened | blocker | needs | status |
|---|---|---|---|---|
| B-001 | 2026-12-06 | claude.ai/code returns a Cloudflare bot challenge (HTTP 403) to the box; no browser available | user signs in in a real browser, or the CLI route (B-002) | open |
| B-002 | 2026-12-06 | No Claude credential on the box; Claude Code needs a paid plan or an API key | user decision on plan/API credit (config/platform_access.md 1d) and one-time login/`claude setup-token` | open |
| B-003 | 2026-12-06 | No Earth Engine access (no Cloud project registered, no auth) | noncommercial registration + `ee.Authenticate()` approval | open |
| B-004 | 2026-12-06 | No CDS and Earthdata credentials | registration, licence acceptance, tokens via vault | open (not urgent) |
| B-005 | 2026-12-06 | Kerki/Kelif/Termez gauge series are not in CA-discharge.gpkg (nearest gauge to the script outlet is 126 km away) | other data source (GRDC request, ICWC/BWO publications) | open | PARTLY RESOLVED 2026-12-06: Kerki monthly 1936-1985 obtained from UNH/NEESPI (public CSV). Still missing: Termez, Kelif, Kerki after 1985 -> GRDC portal request (draft config/grdc_request_draft.md) or CAREWIB registration; both need the owner |
| B-006 | 2026-12-06 | Official GBP prices for Claude plans not verifiable from the box (USD page only; en-gb page 404) | user reads own pricing page | open |
| B-007 | 2026-12-06 | Gemini CLI free personal-Google login discontinued 2026-06-18 (Google notice) | choose Antigravity CLI or API key | open |
| B-008 | 2026-12-06 | Unauthenticated api.github.com rate limit exhausted on the shared IP | not a blocker now that `gh` is logged in | resolved by login (not re-tested) |

| B-007 | 2026-12-06 | NCAR/GDEX Bodo (2000) FSU monthly discharge (CC-BY-4.0) download requires a UCAR login | owner creates a free account, or skip (NEESPI covers Kerki) | open |
