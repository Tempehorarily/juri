# Smoke test: Implementasi, first 10 teams (original rows 2-11)

Pipeline run: `tools/run_tools.sh` (gitleaks, semgrep ERROR-only with pinned `tools/semgrep-rules` @ 42b26ef, scc, osv-scanner offline) + `tools/survey.sh` + targeted reads. Scores in `reports/scores.csv`. Draft: the 20 items were not all checked deeply for every team (see "Coverage").

## Mistakes found (with evidence)
- **Row 2**: I3 `web/routes/api.php` `/security-audit` POST -> `SecurityVaultController::handlePost` `save_vault` (line ~25-41) overwrites MAGMA App ID / Secret Key with no auth; no auth middleware on the `api` group (`bootstrap/app.php`). I9 no dependency scan in docs. I16 `apk/.../GeoSigapMobileApp.kt` 2481 lines. I17 `apk/GEO-SIGAP.apk`, `packages/*.zip`, demo `.mp4` committed.
- **Row 4**: I16 `public/scene.js` 2542 lines. **Row 5**: I16 `frontend/src/App.tsx` 2108. **Row 7**: I16 `services/api/app/api/v1/sos.py` 963. **Row 8**: I16 `src/pages/Peta.jsx` 1692. **Row 11**: I16 `mobile/lib/core/app_data.dart` 1634.
- Rows 3, 6, 9, 10: no listed mistake found.

## Tool hits judged not to be mistakes
- gitleaks row 11 (`ranker*.json`, `.env.example`), row 8 (`localStorage` key names), row 6 (`tests/api/conftest.py`): placeholders/fixtures.
- semgrep `insecure-innerhtml` in vendored `leaflet.js` (row 2); `innerHTML` with static region data (row 5); `PRAGMA/ALTER` built from internal constants (row 11); `weak-crypto` md5 used for a cache file name (row 2).
- osv: critical `certifi`/`anyio` are **transitive** (rows 3, 5). I8 says direct, so no point. Row 3 docs claim `pip-audit` clean while osv flags them: `UNLISTED`.

## Findings about the method (for calibration)
1. **Ceiling effect**: 7 of 10 teams score 10. The checklist finds the clear errors (row 2) but cannot tell a careful team from an excellent one. Scores of 9-10 are not separating.
2. I16 (800 lines) is the most common hit (6 of 10) and is the only thing separating 9 from 10. It says little about quality (e.g. data tables, one-file scenes).
3. I8 (direct dependency only) misses transitive criticals that osv reports. Decide: count transitive?
4. B1 test bonus goes to nearly everyone who has tests; Laravel boilerplate tests (row 2) must not count. Row 10 has no tests/CI and still scores 10.
5. No discrimination on engineering depth (error handling, timeouts, architecture): all 10 teams had token reuse, caching and timeouts, so I11-I14 never fired.
6. Cost: ~4 min of tool time per team (gitleaks on large repos is the slowest; `--max-target-megabytes 2` added) plus manual reading. Reading is the real cost; 106 teams needs one subagent per team.

## Coverage (honest)
Checked by tool or survey for all 10: I1, I2, I6 (from sheet URLs), I7, I8, I9, I10, I16, I17, I19, B1, B2. Spot-read only: I3, I4, I5, I11-I15, I18, I20. Row 8 docs are a PDF (not read): I9 unverified. Treat 10s as upper bounds.

## Suggestions
- Add positive maturity items (rate limiting, security headers, schema validation, structured logging, health check, CI that runs tests, typed code) so strong teams separate; or lower the start score.
- Make I16 relative (largest own-code file vs. total) or drop it.
- Count transitive criticals in I8, or keep direct only and say so.
- Define "real tests" (assertions on own logic) for B1.

## Re-score with draft 2 (practices instead of bonus)
Formula `5 + min(P,5) - M`; I8 counts transitive runtime vulnerabilities; I16 needs >800 lines and >=25% of the language's own code; P5 uses the real-test definition. Result in `reports/scores.csv`:
3, 8, 4, 10, 10, 10, 6, 8, 9, 10 (rows 2-11). Rows 5, 6, 7, 11 still reach 10. The spread is better, but **practice evidence is partly from grep and not read line by line** (rate limiting, headers, central error handler). Confirm with a human-checked `file:line` per practice before trusting the scores.
- Row 3 now loses a point on I8 (runtime `anyio`/`certifi` critical in `backend/requirements.txt`).
- Row 4 loses a point on I16 (scene.js is 73% of the JavaScript) and has no practice that applies.
- Row 2 falls from 6 to 3: four mistakes, two practices.

## Evidence check of the practices (read line by line, 14 Dec 2026)
Changes from the grep-based first pass:
- **Row 5**: P1 removed (`AppError::RateLimited` in `backend/src/routes/roads.rs:199,213` is a lock/retry for outgoing OSM requests, not a limit on its own API); P2 not met (a CSP only in `swagger.rs:160`, a test line). Kept P3 (`regions.rs:277`, typed `Deserialize`), P4 (`core/error.rs:113` + `tracing`), P5 (219 Rust + 63 TS tests), P7 (`routes/mod.rs:32` `/bff/v1/health`). **Score 10 -> 9.**
- **Row 6**: P4 removed (logger exists, `main.py` has no exception handler). Kept P1 (`api/security.py:56-78`, used in `routes_public.py`), P2 (`main.py:70` headers + `csrf_guard`), P3, P5 (514 assertions), P7 (`routes_public.py:44` `/healthz`). Still **10** (5 practices).
- **Row 7**: P1 removed (`app_rate_limit_per_minute` in `core/config.py:50` is defined but never used). Kept P2 (`core/middleware.py:40-45`), P3, P4 (`core/errors.py:38-54`), P5 (13 cases, 101 asserts), P7 (`main.py:90`). Still **10**.
- **Row 9**: P4 confirmed (`index.js:31` logger, `:79` error handler); P3 (fastify `schema:` on 10 routes), P5 (68 cases, 239 asserts), P7 (`index.js:117`). **Score 8 -> 9.**
- **Row 11**: P1 (`routes/api.go:76,84`), P2 (`httpx.go:71`), P4 (`slog` + `httpx.go:63` recover), P5 (234 Go tests), P6 (`ci.yml:32,52`), P7 (`api.go:102`). **10**.
- **Rows 2, 3, 4, 8, 10**: unchanged (3, 8, 4, 6, 9). Row 3 lacks a central error handler (P4 not met).
Final: 3, 8, 4, 9, 10, 10, 6, 9, 9, 10.
Lessons for the method: grep patterns alone gave 3 wrong practice claims out of 6 for the top teams (rate-limit names are reused for outbound limits; a config setting is not a wired limiter). Every practice needs a read `file:line`; the facts file must hold that line.

## Calibration round (rows 2-6), 14 Dec 2026
Facts + evidence per team in `reports/facts/*.json` and `reports/<folder>.md`. Scores: row 2 = 3, row 3 = 8, row 4 = 4, row 5 = 9, row 6 = 10.
Rule refinements made while checking (applied to the aspect file, draft 2):
- I17: demo videos, documentation PDFs and data the app reads are not junk (row 6 would otherwise lose a point for a demo mp4 that the regulation asks for). A built APK and zips duplicating the source (row 2) still count.
- I18: default listening host/port and overridable values are not mistakes.
- I20: only scripts, Docker CMD and documented run commands count, not unused metadata like npm `main`.
Open for the juror: `unwrap()` use in Rust (row 5, 128 sites) and the committed `.claude/` folder (row 4) are UNLISTED. Add an item or leave?
