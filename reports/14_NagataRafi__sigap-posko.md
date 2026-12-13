### Sigap-Posko (folder 14_NagataRafi__sigap-posko)
Type: git (shallow)   Parts: server (FastAPI) + app (Flutter web/Android/iOS)   Stack: Python 3.12 FastAPI + SQLAlchemy/PostGIS; Flutter/Dart (Riverpod, Dio)   Commit: 7baeb95 2026-12-13 14:12:30 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I7,I8,I16,I18 | P1,P3,P4,P5,P6,P7 | 6 (5 + 5 - 4) | I7 app/lib/core/config/app_config.dart:14-15 (client hits the WMS on the MAGMA host directly by default); I8 osv server/requirements.txt anyio GHSA-82r6-8w77-94w6 CRITICAL, certifi GHSA-6q48-6c7w-9gw2 CRITICAL (transitive); I16 validator_screen.dart 929 code lines, Dart ~67% of own code; I18 server/app/services/magma_client.py:403 MAGMA host URL hard-coded outside settings. P1 auth.py:87,150, points.py:449; P3 pydantic + Query bounds points.py:203-207; P4 core/errors.py:26-77 + logger in magma_client.py; P5 server 29 cases/~192 asserts, Flutter 38 cases/~162 expects; P6 server-ci.yml (ruff, pytest, pip-audit), app-ci.yml (analyze, test); P7 health.py:12 |

Flags: CRITICAL-SECURITY (I7: client calls the public MAGMA WMS directly, with no credentials), DISQUALIFY-REVIEW (magma_client.py:403-426 fakes a Chrome User-Agent and fetches WAF cookies from vsi.esdm.go.id/portalmbg before the MAGMA login; the committee decides whether this counts as evading protections), NO-HISTORY
Unlisted: token prefix and response body logged at INFO (magma_client.py:617-638); fixed demo password in server/scripts/seed.py:56; the rate-limit key trusts X-Forwarded-For (deps.py:349); SQL queries inside route handlers; stray test_tsunami.png; the dependency-audit summary in docs/SUBMISSION.md:113 is left as a TODO.
Strength: Clean layered FastAPI backend: role-guarded admin/validator routes, upload checks with re-encoding, MAGMA token cache/stale fallback with timeouts, real tests in both parts and CI that runs them.
Weakness: Transitive CRITICAL vulnerabilities in the runtime Python deps, oversized Flutter screen files, and MAGMA-host URLs hard-coded or called from the client.
Confidence: medium   Not verified: I7 and I18 are judgement calls on MAGMA-host URLs (public WMS with no credentials; WAF warmup URL). I16 line count is my own count of non-blank, non-comment lines, because scc.json has no per-file data. I9 counted as present on a thin "pass" statement. Nothing was run.


**Ruling 14 Dec:** public MAGMA WMS tiles in the client are not I7 (CRITICAL-SECURITY flag for that removed). Mistakes I8,I16,I18; practices P1,P3,P4,P5,P6,P7. **Score 7** (was 6).


**Ruling 14 Dec:** P1 needs a rate limit on the general API; this team limits only some endpoints. Practices P3,P4,P5,P6,P7. **Score 7** (was 7).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 7 -> 7.** Mistakes now: I8,I16,I18. Practices now: P3,P4,P5,P6,P7. Flags: DISQUALIFY-REVIEW,NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Live app (Netlify, https) is the static Flutter web build of app/ (built by .github/workflows/deploy-web.yml:64-75 with --dart-define=API_BASE_URL; app/web/_redirects SPA rule; no netlify.toml). The only runtime API part with deploy config is server/ (server/Dockerfile:38 CMD uvicorn app.main:app; docker-compose.yml:21-24 builds ./server), which the web app calls via API_BASE_URL. P1/P2/P4 judged on server/ (FastAPI), the only part serving the team's own responses; the static Netlify host has no header config.

- I1: no -> no (same). gitleaks.json 0 hits; .env.example placeholders only; docker-compose.yml:8 POSTGRES_PASSWORD default 'chan***' is a local-dev placeholder; client app/lib/features/auth/presentation/auth_screen.dart:312-313 is a mock-mode hint (emails only, 'kata sandi bebas', shown only when USE_MOCK). server/scripts/seed.py:56 fixed demo password constant (redacted 'Demo') used for seeded warga/validator accounts (seed.py:73-83) and as admin default (seed.py:67, overridable by SEED_ADMIN_PASSWORD): server-side seed script, not client code, and not published as a login for the live app in README/docs; cannot confirm statically that the live DB was seeded with it.
- I13: no -> no (same). Old sites map_screen.dart:79,246,313 are UI-only catches around _mapController.move (no data). offline_home_cache.dart:125,221,310 return null on cache parse failure = cache miss; callers (remote_magma_repository.dart:56-62, remote_points_repository.dart:72-78,91-97) then rethrow ApiException, and cached results are marked isFromCache:true + clientFreshness (offline_home_cache.dart:121-123). Server: magma_client.py:642-653 logs (logger.exception) and serves stale marked MagmaFreshness.STALE or raises 502; magma_client.py:728-735 serves stale layer marked STALE or raises; magma_store.py:59,132 return None = token/snapshot cache miss (snapshot client raises MagmaUpstreamError at magma_client.py:301-303). All API excepts in api/v1 map to AppError status codes. No swallow that hides a failure.
- P1: no -> no (same). server/app/services/endpoint_rate_limiter.py:96-100 rules only for login, register, upload_photo, report; applied at auth.py:82 (register/login), points.py:441-447 (photo upload) and points.py:518-524 (report). No middleware/global limit on general API routes (main.py:11-35). MagmaRatePolicy is outbound throttling, does not count.
- P2: no -> no (same). server/app/main.py:23-29 only CORSMiddleware; no security headers, TrustedHost or CSRF anywhere in server/app; no _headers/netlify.toml for the Netlify host (app/web/_redirects only has the SPA rewrite).
- P4: yes -> yes (same). Central handler: server/app/core/errors.py:23-77 (AppError, HTTPException, RequestValidationError, catch-all Exception -> uniform {error:{code,message}}), registered server/app/main.py:31. Logging: server/app/services/magma_client.py:34 logging.getLogger, logger.error/exception at :463,:474,:643 in the deployed server part.
