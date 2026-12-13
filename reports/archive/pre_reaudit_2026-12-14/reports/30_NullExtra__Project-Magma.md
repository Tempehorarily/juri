### Innama Syududu (folder 30_NullExtra__Project-Magma)
Type: git (shallow, 1 commit)   Parts: BE (FastAPI) + FE (React/Vite PWA)   Stack: Python 3.12 FastAPI/httpx/SQLite/scikit-learn; React 18 + Vite + Leaflet   Commit: c950c70 2026-12-13 17:37:51 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I9,I10,I12,I13,I19 | P3,P5,P7 | 5 + 3 - 6 = **2** | see below |

Mistakes:
- I8: osv on backend/requirements.txt (and root requirements.txt): anyio 4.9.0 GHSA-82r6-8w77-94w6 CRITICAL, certifi 2026.7.22 GHSA-6q48-6c7w-9gw2 CRITICAL (transitive runtime, resolved from unpinned `>=` ranges). vite HIGH excluded (devDependency).
- I9: docs/OPEN_SOURCE_AUDIT.md:65-108 is a licence audit only; no npm audit / pip-audit / osv result.
- I10: semgrep use-defused-xml (ERROR) backend/app/modules/magma/service.py:3, `ET.fromstring` on CAP XML at :45. Borderline: the XML comes from the fixed MAGMA upstream.
- I12: frontend/src/features/map_view/wms_query_service.js:110 fetch to MAGMA WMS with no timeout (AbortController only cancels on a new click or unmount); shared_api_client.js:104,124 also have no timeout. All backend httpx calls do have timeouts.
- I13: backend/app/modules/fact_check/service.py:425 `except Exception: return None, "mock", 0`; backend/app/core/cache_manager.py:137 falls back without logging (the backend has no logging at all); frontend geo_search_service.js:168 `.catch(() => null)`, :99 `catch {}`; shared_api_client.js:113 discards the error and returns mock data.
- I19: backend/requirements.txt:1-9 only `>=` ranges, no lockfile, for the Python runtime part (the frontend has package-lock.json).

Practices:
- P3: Pydantic request models with bounds (family_forum/schemas.py:9-19, fact_check/schemas.py FactCheckRequest) and Query ge/le bounds (magma/router.py:153-154, analytics/router.py:25-26).
- P5: 44 test cases and 229 assertions on the team's own code (backend/tests/test_heru_backend.py, fact_check/test_fact_check.py, analytics/test_analytics.py, scripts/test_build_mock_snapshots.py).
- P7: backend/app/main.py:55-65 `/api/health`, used as render.yaml healthCheckPath.

Not present: P1 (no inbound rate limit), P2 (only Cache-Control headers in main.py:41-52 / firebase.json), P4 (no logger, no global exception handler), P6 (no CI).

Flags: PROPRIETARY (Firebase Hosting firebase.json / *.web.app; Google Fonts frontend/index.html:9-13; record only), NO-HISTORY (shallow clone)
UNLISTED: the frontend falls back silently to made-up mock hazard data when the backend fails (shared_api_client.js:14-61,113); CORS allow_credentials with `*` methods/headers but env-driven origins; render.yaml deploys branch `dev`, which is absent; duplicate requirements files, with pytest as a runtime dependency; unauthenticated forum POST with no inbound rate limit.
Strength: Clean modular router/service/schema backend with a token vault (1 login/hour, 429 Retry-After), SQLite TTL cache with stale fallback, timeouts on every server call, and real tests.
Weakness: No logging or central error handler; errors are swallowed into mock fallbacks; the Python dependencies are unpinned and resolve to critical CVEs; there is no dependency scan and no CI.
Confidence: medium   Not verified: I10 and I12 are borderline judgement calls. Without them the score would be 4. I8 depends on how osv resolved the `>=` ranges, and the team's docs list newer installed versions. Runtime behaviour was not checked (static review only).
