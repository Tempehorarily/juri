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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 2 -> 2.** Mistakes now: I8,I9,I10,I12,I13,I19. Practices now: P3,P5,P7. Flags: PROPRIETARY;NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Both parts serve the live app: frontend/ on Firebase Hosting (firebase.json:3 public frontend/dist; APP_URL genting-siaga-2026.web.app), backend/ FastAPI on Render (render.yaml:8 startCommand uvicorn app.main:app --app-dir backend; also Dockerfile:22 and vercel.json/index.py:12). P1/P2/P4 checked in backend/app (the team's own API) and in firebase.json.

- I1: no -> no (same). gitleaks.json empty (0 hits); backend/app/core/config.py:24-25 and .env.example:13-14 are placeholders (zero UUID / REPLACE_WITH_...); render.yaml:22-25 secrets sync:false; grep of README/docs/*.md and frontend/src found no demo login or password
- I13: yes -> yes (same). catch: frontend/src/shared_api_client.js:113-116 catch (error) { if (allow_mock_fallback) return resolve_mock_fallback(endpoint_path) } with no log; for /api/location-risk this returns hard-coded hazard data (shared_api_client.js:22-61, MERAPI KRB 3, ZKGT Tinggi). Called with allow_mock_fallback:true at frontend/src/features/map_view/geo_search_service.js:163-165; coordinates are rewritten to the user's own lat/lng (:173-180). Reaches user: MapViewPanel.jsx:169 set_location_risk, :314-317 hazard_summary, rendered at :622-623 headline 'KRB-3 MERAPI' and :638-643, under a 'Resmi PVMBG' badge (:610-611). data_origin is set (:171) but never rendered, so a backend failure shows invented official hazard data for any location as if real. Other old sites not needed for the yes: cache_manager.py:137 serves stale/fallback (labelled source); fact_check/service.py:425 returns source 'mock' which FactCheckPanel.jsx:370 displays.
- P1: no -> no (same). no slowapi/limiter or rate-limit middleware in backend/app/main.py:32-52 or any router (grep backend/ for limiter|slowapi|rate.?limit: nothing); cache_manager.py:94-101 can_call_upstream throttles OUTBOUND calls only
- P2: no -> no (same). backend/app/main.py:41-52 middleware sets only Cache-Control; firebase.json:12-38 headers only Cache-Control; no CSP/HSTS/X-Frame-Options/nosniff/CSRF anywhere (grep)
- P4: no -> no (same). no logging import/getLogger/logger use in backend (grep empty) and no app.exception_handler in backend/app/main.py; errors raised per route


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. backend/app/modules/fact_check/service.py has 1097 code lines and Python is 38% of own code, so I16 = yes. **Nilai Implementasi: 2 -> 1.**
