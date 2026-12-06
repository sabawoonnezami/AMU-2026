# Platform access research (AMU-2026, gate 2 prep)

Researched 2026-12-06 (Europe/London) from official pages fetched this session. Nothing was installed, signed in to, or paid for.
Items I could not verify from an official source are marked **UNVERIFIED**.

## 1. Claude Code

### 1a. Claude Code on the web / cloud sessions (claude.ai/code)
Source: https://code.claude.com/docs/en/claude-code-on-the-web
* Plans: "Cloud sessions are available on Pro, Max, Ultra, and Team plans, and for Enterprise users with premium seats or Chat + Claude Code seats." The pricing table at https://claude.com/pricing shows Claude Code = **No on Free**, Yes on Pro/Max/Ultra/Team/Enterprise.
* Usage counts against the plan's limits; "no separate charge for the cloud VM".
* GitHub: needed to clone repos and push branches ("repository cloning in Anthropic-hosted environments and pull request creation require GitHub"). Non-GitHub repos can only be sent as a local bundle (`CCR_FORCE_BUNDLE=1`) and cannot push back. Connection by Claude GitHub App or another documented method.
* Can be started from the browser (claude.ai/code), mobile app, desktop app, or terminal (`claude --cloud`).
* **From this box**: `https://claude.ai/code` answers curl with a Cloudflare "Just a moment..." challenge (HTTP 403). The box has no browser, and I will not bypass the challenge. So the browser UI cannot be driven from here; a person signs in, or the CLI route below is used.

### 1b. Claude Code CLI (terminal / headless)
Sources: https://code.claude.com/docs/en/setup , /headless , /authentication
* Install options: native installer `curl -fsSL https://claude.ai/install.sh | bash`, or `npm install -g @anthropic-ai/claude-code@latest` (needs Node 22+; box has Node v24.22.1). `npm view @anthropic-ai/claude-code` run today: version 2.1.337, last modified 2026-12-04T19:24Z (read-only query; not installed).
* Headless: `claude -p "prompt" --allowedTools "Read,Edit,Bash" --output-format json`; `--continue` / `--resume <session_id>`; exit code 0 on success. `--bare` skips hooks/skills/MCP/CLAUDE.md for faster start but **does not use subscription login**: it needs `ANTHROPIC_API_KEY` (or an apiKeyHelper).
* Auth options (docs): (1) browser login with a Pro/Max/Ultra/Team/Enterprise claude.ai account (URL printed, code pasted back); (2) `claude setup-token` creates a one-year OAuth token for scripts/CI, used as `CLAUDE_CODE_OAUTH_TOKEN` (needs a paid subscription; "does not read" under `--bare`); (3) `ANTHROPIC_API_KEY` from the Claude Console (pay per token); (4) Bedrock / Google / Foundry credentials.
* Does the CLI need GitHub? No for local headless use; GitHub is needed only for cloud sessions/PR creation.

### 1c. Prices (official pages)
USD, from https://claude.com/pricing (fetched from this box, US view, "Prices shown don't include applicable tax"):
| Plan | USD | Notes |
|---|---|---|
| Free | $0 | no Claude Code |
| Pro | $17/month billed annually ($200 up front) or $20 billed monthly | Claude Code, 1x usage |
| Max | $100/month | 5x Pro usage per 5 h and per week; includes $100/month of API credits |
| Ultra | $200/month | no 5-hour limit for verified accounts, 10x Pro weekly usage; $200/month API credits |
**GBP: UNVERIFIED from an official page.** The page fetched from this box shows USD only and `claude.com/en-gb/pricing` returns 404. Third-party sites claim Anthropic shows UK visitors £18 (Pro monthly) / £180 per year, Max £90, Ultra £180 including 20% VAT (aiagents.org.uk, agentaccelerator.ai, theaiconsultancy.ai), while augustova.co.uk says no sterling list exists and charges are in USD. These conflict; the user should read the price on their own account's pricing/checkout page. No GBP figure should be quoted as fact.

API pay-as-you-go (USD only; https://platform.claude.com/docs/en/about-claude/pricing), per million tokens input/output: Haiku 5.5 $0.10/$0.50 (prompts up to 100k); Sonnet 5.5 $2/$10; Opus 5.5 $4/$20; Opus 5 and 4.x $5/$25; Fable 5.2 $8/$40. "The Claude API has no free tier"; minimum credit purchase $5; billing in USD; Max/Ultra/Team plans can claim included monthly API credits.

### 1d. Options for AMU-2026 (a recommendation, not a decision; any payment needs the user's approval)
1. **Claude Pro, monthly billing** (no annual lock-in) and run `claude -p` from this box after the user completes the login/`setup-token` step: simplest, shares limits with the user's chat usage.
2. **API key with pre-paid credit** (minimum $5): pay only for what is used, works with `--bare`, no subscription; cost is open-ended with heavy agent use, so set a spend limit in the Console.
3. Max only if Pro limits are exhausted. Cloud sessions (1a) add GitHub App access and parallel runs but cannot be driven from this box.

## 2. Google Gemini CLI (requested add-on) - free tier is gone for personal accounts
Sources: https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals (last updated 2026-12-05) ; https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ (19 May 2026) ; https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/resources/quota-and-pricing.md ; https://ai.google.dev/gemini-api/docs/rate-limits ; https://antigravity.google/docs/plans/
* npm package `@google/gemini-cli`: version 0.72.0, modified 2026-12-06T01:23Z, Node >= 20 (`npm view`, not installed).
* **"Login with Google" with a personal Google account no longer works**: Google's page says that since 18 June 2026 Gemini Code Assist for individuals, Google AI Pro and Ultra tiers stopped being served, "This also applies to usage of Gemini CLI ... you can no longer use the Login with Google option". The Gemini CLI repo's quota doc still lists "1,000 requests/day" for that login, so it is stale relative to Google's own notice (the notice is the more recent and authoritative).
* Still possible: Gemini CLI with a **Gemini API key** (the repo doc says free tier: 250 requests/user/day, Flash model only; paid pay-as-you-go otherwise). The current official rate-limits page does not publish per-model free numbers (they are shown in AI Studio), so **the 250/day figure is UNVERIFIED as current**. Google's blog says Gemini CLI "will remain accessible via paid ... API keys" and for Code Assist Standard/Enterprise licences.
* Google's successor: **Antigravity CLI** (free for personal Google accounts). Plans page: free and AI Plus users get "a meaningful quota, refreshed weekly" and a weekly rate limit, with Gemini 4 Hydrogen as core model; no published request count (limits "determined by available capacity"). AI Pro/Ultra refresh every five hours. Install and sign-in details for Antigravity CLI were not verified here (migration guide not read).
* Conclusion: as a free independent audit engine, Gemini CLI via personal login is **not available**; the free candidates are Antigravity CLI (personal Google sign-in, quota unpublished) or a free-tier Gemini API key (limits to confirm in AI Studio). Human step: sign in with a Google account (or create an API key in AI Studio) and check the shown quota.

## 3. Google Earth Engine
Sources: https://developers.google.com/earth-engine/guides/access ; https://earthengine.google.com/noncommercial/ ; https://developers.google.com/earth-engine/guides/noncommercial_tiers ; https://developers.google.com/earth-engine/guides/python_install
* Needs a Google Cloud project that has the Earth Engine API enabled, is **registered for noncommercial or commercial use** at `https://code.earthengine.google.com/register?project=<PROJECT_ID>`, and gives you permissions.
* **Noncommercial use is free** for eligible users (students/faculty/staff for research or teaching, nonprofits, journalists, certain government uses, individuals using it noncommercially). Excluded: fee-for-service work, being compensated for apps/data created with it, work on behalf of commercial/government entities. Google verifies eligibility via a questionnaire in the Cloud console; reverification is periodic. Whether this project qualifies is Google's decision at the questionnaire; answer it truthfully.
* Free quota tiers (since 2026-04-27, rolling out): Community 150 EECU-hours/month (all verified noncommercial projects); Contributor 1,000 EECU-hours/month (needs an active billing account attached, not charged for Earth Engine noncommercial use but other Cloud services could be); Partner up to 100,000 EECU-hours by application (climate/nature impact).
* Python from this box: `pip install earthengine-api`, `ee.Authenticate()` then `ee.Initialize(project='<id>')`; export tasks run server-side. Drive exports need Drive access to retrieve the CSV/GeoJSON.
* Human steps (minimum): (1) sign in to a Google account and create/choose a Cloud project; (2) complete the noncommercial registration questionnaire; (3) approve `ee.Authenticate()` once (paste the verification code or run the Code Editor yourself); (4) run the exports in the Code Editor Tasks tab (or authorise Drive access so I can fetch results).

## 4. Colab
Source: Earth Engine Python install page (Colab preinstalls `earthengine-api` and `geemap`). **Not needed for compute**: this box has 8 vCPU, 15 GiB RAM, 118 GB free disk, working HTTPS, and Earth Engine does the heavy processing server-side. Colab is only a browser-only fallback for EE authentication or a GPU. Requires a Google sign-in; do not set up unless a task needs it.

## 5. Copernicus Climate Data Store (ERA5 / ERA5-Land raw data)
Source: https://cds.climate.copernicus.eu/how-to-api
* Free account (register), then copy the personal access token into `$HOME/.cdsapirc` (`url: https://cds.climate.copernicus.eu/api`, `key: <token>`); `pip install "cdsapi>=0.7.7"`.
* **Terms of use must be accepted manually per dataset** (bottom of each dataset's download form) before API downloads work.
* Human steps: register/login, accept each dataset's licence, give me the token via the secure vault (never in git). For screening, EE's ERA5-Land monthly aggregate avoids CDS entirely.

## 6. NASA Earthdata (GPM IMERG, GRACE, GLDAS/FLDAS, MODIS, etc.)
Sources: https://urs.earthdata.nasa.gov/documentation/what_do_i_need_to_know ; https://urs.earthdata.nasa.gov/documentation/for_users/how_to_preauth_app
* Free Earthdata Login account (username, password, email verification). Credentials via `~/.netrc` or a bearer token (profile > Generate Token) used by `earthaccess`.
* Some data providers need a one-time application authorisation / EULA acceptance (Applications > Authorized Apps > Approve More Applications) or downloads return HTTP 401; ASF (Sentinel-1) needs username/password rather than a token (from a third-party summary of earthaccess behaviour; not an official NASA statement).
* Human steps: register and verify email; approve the specific applications/EULAs; provide the credential through the vault.

## 7. GitHub and Zenodo
* GitHub: `gh` on the box is now logged in (per the parent agent); private repo `sabawoonnezami/AMU-2026` exists. Claude cloud sessions would additionally need the Claude GitHub App installed on that repo (human step).
* Zenodo: public records need no login (used here). Uploading/publishing later needs a Zenodo account and token.

## 8. Minimal human sign-in list
| Platform | What the user must do | Why |
|---|---|---|
| Claude (Code CLI) | Choose a paid plan (Pro suggested) or create an API key + $5 credit; run `claude setup-token` (or login) on a machine with a browser and hand over the token via the vault; approve any spending | headless runs need a credential |
| Claude Code on the web (optional) | Sign in at claude.ai/code, install the Claude GitHub App on the repo | browser-only; box cannot pass the bot challenge |
| Google Earth Engine | Cloud project + noncommercial registration/questionnaire; one `ee.Authenticate()` approval | all EE computation |
| Gemini/Antigravity (optional) | Google sign-in or AI Studio API key; confirm quota | free second-opinion engine |
| Copernicus CDS | Register, accept dataset licences, provide token | raw ERA5 downloads (optional) |
| NASA Earthdata | Register, verify email, approve apps/EULAs, provide token | GPM/GRACE/GLDAS etc. |
| Colab | none unless needed | not required |
