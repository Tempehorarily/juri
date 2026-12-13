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
