### IsoTuruSangar (folder 34_Kafiii0__Geonerva)
Type: git (shallow)   Parts: backend (FastAPI) + frontend (React/Vite)   Stack: Python 3.12, FastAPI, NetworkX, SQLite / React 19, TypeScript, MapLibre   Commit: 04a0c04 2026-12-13 23:41:02 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I5,I8,I13,I16 | P3,P5,P7 | 4 | see below |

Mistakes:
- I5: `backend/app/api/routes.py:112` `volcano_code` is a free query string (no pattern or length) and goes into the authenticated MAGMA URL at `backend/app/services/magma_client.py:750` (`f"{base}{path}/{code}"`). `routes.py:147-148` `bbox`/`layers` are free strings sent on to the MAGMA WMS.
- I8: osv (runtime, transitive via `backend/requirements.txt`): starlette 0.41.3 (3 HIGH), anyio 4.9.0 (CRITICAL), certifi 2026.7.22 (CRITICAL).
- I13: `backend/app/api/routes.py:286-287` `except Exception: pass`. Also `magma_client.py:623-624`, `shelter_recommender.py:80-81,117-118` and `volcano_network.py:139-140`. The backend has no logging at all.
- I16: `frontend/src/App.tsx` has 1643 lines (about 1559 code lines), about 46% of the 3383 TS code lines. `MerapiMap.tsx` has about 995 code lines.

Practices:
- P3: pydantic request models with bounds are used by the handlers (`models/nerva.py:10-17`, `services/live_route.py:19-26`, `routes.py:138-139`).
- P5: 11 test cases, about 61 assert lines in `backend/tests/` (3 files). They import `app.main` and `app.services.*`.
- P7: `routes.py:104` `GET /api/health`.

Not present: P1 (no inbound rate limit), P2 (no headers in app or `vercel.json`), P4 (no logging, no exception handler), P6 (no CI).

Flags:
- DISQUALIFY-REVIEW: the backend scrapes the MAGMA public website, outside the API docs, and this is on by default (`magma_client.py:22,599`, plus per-volcano report pages at `:618` with Semaphore(12); `magma_public_web_enabled=True`).
- PROPRIETARY: Esri World Imagery (`MerapiMap.tsx:140`; the README documents OSM as the alternative) and Google Fonts.
- NO-HISTORY: shallow clone.

UNLISTED:
- The README component versions (FastAPI 0.168.0, Starlette 1.10.0) do not match `requirements.txt` (fastapi 0.115.6).
- CORS regex `https://.*\.vercel\.app` admits any Vercel origin (credentials are off).
- The frontend has 18 inline `fetch` calls in `App.tsx` and no API module.
- List fields in the request models have no size limit.

Strength: a clean backend layering (routes → services → storage), a timeout on every outbound call, a cache with stale or fallback on every failure, and real tests.
Weakness: failures are dropped silently (no logging anywhere), there is a monolithic 1600-line `App.tsx`, and transitive runtime dependencies are vulnerable.
Confidence: medium. Not verified: tests not run, and the deployed app was not checked. I15 was judged on the backend layering; the frontend inline fetches were noted only, for the juror to decide. Whether httpx normalizes `..` in the `volcano_code` path was not checked (I5 holds either way, since the input is not checked).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 4 -> 4.** Mistakes now: I5,I8,I13,I16. Practices now: P3,P5,P7. Flags: DISQUALIFY-REVIEW,PROPRIETARY,NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Both parts on Vercel via root vercel.json: services.frontend (root frontend, vite) and services.backend (root backend, framework fastapi, entrypoint app/main.py); rewrite /api/(.*) -> backend. Backend (FastAPI) is the deployed API part for P1/P2/P4.

- I1: no -> no (same). reports/tool_output/34_Kafiii0__Geonerva/gitleaks.json = [] (0 hits); backend/.env.example MAGMA credentials blank; README.md:59 MAGMA_PASSWORD=secr... is an obvious placeholder; no demo login (email+password) in README or frontend/src
- I13: yes -> yes (same). Catch: backend/app/api/routes.py:282-287 try { external_service.get_weather(...) } except Exception: pass. ExternalHazardService has no get_weather method (services/external_hazards.py defines only get_bmkg_earthquakes:148, get_merapi_weather:205, get_firms_hotspots:271), so this always raises AttributeError and is silently discarded. Reaches user: routes.py:288-296 returns get_summary_for_volcano(wind_direction_deg=None, precipitation_mm=None) -> services/nerva_risk.py:197 rain_factor from 0, :208 default wind_exposure 0.35, while the response claims :239 is_missing=False, :250 data_completeness=1.0, :251 missing_factors=[]; served at /api/risk/summary (frontend/src/App.tsx:241,253). Default weather inputs are presented as complete real data. Other old sites not I13: magma_client.py:623 (optional coordinate enrichment), shelter_recommender.py:80 (falls back to original coords, optional snap), :117 (travel_min left None = shown as unknown), frontend App.tsx:361 (returns null; caller handles absence). volcano_network.py:139 (returns default Merapi network for another volcano) is borderline, not needed.
- P1: no -> no (same). backend/app/main.py read in full: only CORSMiddleware; grep for slowapi/limiter/RateLimit in backend/app: none; vercel.json has no rate limit
- P2: no -> no (same). main.py adds only CORS; no security header/CSRF middleware in backend/app (grep X-Frame/CSP/HSTS/nosniff/csrf: none); vercel.json has no headers block
- P4: no -> no (same). grep logging/logger/exception_handler in backend/app: none; main.py has no add_exception_handler or error middleware
