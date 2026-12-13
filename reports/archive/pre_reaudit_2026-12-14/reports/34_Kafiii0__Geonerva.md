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
