### Rintis Kode (folder 3_akhdansh1__siagamagma)
Type: git   Parts: backend (FastAPI) + android (Kotlin/Compose)   Stack: Python, Kotlin   Commit: 042f769 2026-12-13 08:17:15 +0700
Aspect: Implementasi (double-scoring run)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8 | P1,P2,P3,P5,P7 | 9 | I8: osv.json backend/requirements.txt anyio 4.9.0 GHSA-82r6-8w77-94w6 CRITICAL, certifi 2026.7.22 GHSA-6q48-6c7w-9gw2 CRITICAL (transitive runtime). P1: backend/app/main.py:68-79 per-IP limit on all routes; P2: main.py:81-83 security headers; P3: routers/disaster.py:21 path regex, :95-96 lat/lon bounds; P5: backend/tests/test_api.py 30 tests / 75 assertions; P7: main.py:86 /health. Deployed part: backend/Dockerfile CMD app.main:create_app (also README Tailscale Funnel run of the same app). |

M = 1, P = 5, score = 5 + 5 - 1 = 9.

Not P4: logging present but no global exception handler (error mapping only in route helper `_cached`, disaster.py:46-59). Not P6: no CI.

Flags: none
Strength: Clean server-side MAGMA client (token reuse, login throttle, upstream limiter, 429 Retry-After, timeouts, stale-flagged cache) with defensive adapters and 30 real backend tests.
Weakness: Transitive runtime deps with critical advisories (anyio, certifi) despite a docs claim of a clean scan; no CI; no global error handler.
Unlisted: release build falls back to debug signing (android/app/build.gradle.kts:44-45).
Confidence: high   Not verified: history (shallow clone); runtime behaviour; live deployment config beyond Dockerfile/README.
