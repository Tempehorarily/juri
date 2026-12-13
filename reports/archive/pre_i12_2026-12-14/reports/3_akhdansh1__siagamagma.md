### Rintis Kode (folder 3_akhdansh1__siagamagma)
Type: git   Parts: backend (FastAPI) + mobile (Android Kotlin/Compose)   Stack: python, kotlin   Commit: 042f769 2026-12-13 08:17:15 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8 | P1,P2,P3,P5,P7 | 9 (5 + 5 - 1) | I8: osv.json backend/requirements.txt transitive anyio 4.9.0 GHSA-82r6-8w77-94w6 CRITICAL, certifi 2026.7.22 GHSA-6q48-6c7w-9gw2 CRITICAL. P1: backend/app/main.py:67-79 per-IP 429 middleware. P2: main.py:81-83 security headers. P3: routers/disaster.py:21,95-96 Path regex + bounded Query. P5: backend/tests/test_api.py 30 tests / ~75 asserts against own app with fake MAGMA transport (+ Android ContractTest 7 tests). P7: main.py:86 /health. |

Not counted: P4 (logging yes, no global exception handler; errors mapped in `_cached` helper, routers/disaster.py:46-59), P6 (no CI).

Flags: none
Strength: Clean server-side MAGMA client (token store, login throttle, timeouts, 429/Retry-After, stale-cache fallback, shape-guarded adapters) with real tests using a fake MAGMA transport; Android uses a repository layer and calls only its own backend.
Weakness: Only top-level pins in requirements.txt, so transitive anyio/certifi resolve to critical-vuln versions, while docs claim a clean pip-audit; no CI.
UNLISTED: per-IP rate-limit dict never pruned (main.py:68); catch(Exception) also catches CancellationException (DisasterRepository.kt:28); unguarded r.json() on login (magma_client.py:303); release falls back to debug signing (app/build.gradle.kts:44-45).
Confidence: high   Not verified: history (shallow clone); runtime behaviour (static review only); osv resolution of transitive versions taken as pinned-tool output.


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 9 -> 9.** Mistakes now: I8. Practices now: P1,P2,P3,P5,P7. Flags: none. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: backend (FastAPI) serves the live app: README.md:29 `python -m uvicorn app.main:create_app --factory ...` exposed via README.md:53 `tailscale funnel --bg --https=10000 http://127.0.0.1:18100`; README.md:83 release APK built against that Funnel URL; backend/Dockerfile CMD same entry point. Android app is the client only. No railway/vercel/render/Procfile config.

- I1: no -> no (same). reports/tool_output/3_akhdansh1__siagamagma/gitleaks.json = [] (0 hits); backend/.env.example:9-10 empty MAGMA_APP_ID/MAGMA_SECRET_KEY; README.md and docs/*.md contain no demo email/password (app has no user login); android code calls own backend only, no hard-coded login.
- I13: no -> no (same). backend: magma_client.py:129,174,183,197 re-raise as MagmaError; magma_client.py:53 token-store load logs warning; sources.py:44 and :94 log warning and degrade (status labels / VAR report only); routers/disaster.py:50-56 logs, serves stale cache explicitly marked not current (meta message) or 503; adapters.py:79,105 per-field type conversion to None (not a hidden fetch failure). android: DisasterRepository.kt:14-30 maps every error to Result.failure with user message; Notifier.kt:52 SecurityException on notify = best-effort side work; SettingsStore.kt:57 local DataStore parse fallback (local state, not fetched data); Geo.kt:40-62 date formatting falls back to raw string; VolcanoScreens.kt:195/EventsScreen.kt:148 open-URL intents. No swallow that presents empty/fake data as real.
- P1: yes -> yes (same). backend/app/main.py:68-79 per-IP sliding-window limit in an @app.middleware('http') covering every route of the deployed backend, returns 429 (limit from settings.rate_limit_per_minute).
- P2: yes -> yes (same). backend/app/main.py:81-83 middleware sets X-Content-Type-Options nosniff, X-Frame-Options DENY, Referrer-Policy no-referrer on all responses of the deployed backend (app code).
- P4: no -> no (same). Logging present (main.py:19 basicConfig, routers/disaster.py:18,51, sources.py:14) but no central error handler: no app.exception_handler / custom exception middleware anywhere in backend/app; error mapping only in the _cached helper routers/disaster.py:46-59 (HTTPException 503/404), other exceptions fall to FastAPI default.
