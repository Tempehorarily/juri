### Hamba Allah (folder 102_aditadji21-sudo__siagaku-magma)
Type: git   Parts: backend (Python FastAPI, local uvicorn or Cloudflare Python Worker) + frontend (vanilla JS, Leaflet, PWA)   Stack: Python/FastAPI, JS   Commit: e35d9e4 2026-12-13 18:25:20 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S4 | 6 | S4: all MAGMA API calls in backend/magma.py:83,104,126 (configured base magma.py:34-36), callers sync.py:39, domain.py:240. K1 N/A (no user data; store.py:298-299). K2 no (store.py:337-339 CREATE TABLE). K3 no (domain.py:84-99, status only from MAGMA cache; fixtures test-only). K4 no (CPD dup_pct 0.0). K5 no (Cloudflare KV/Cache/Cron replaced by SQLite/file cache/asyncio path via runtime.py:33, store.py:334-361, sync.py:94-106). |

Flags: PROPRIETARY (Cloudflare Workers services: KV, Cache API, Cron Triggers; not counted, alternative wired in code)
Strength: One codebase with a clean runtime abstraction (runtime.py) that runs on Cloudflare or as a portable Docker/uvicorn app, and a single MAGMA client module.
Weakness: No compose, migrations, startup config validation, build/deploy pipeline, dependency bot or monitoring.
Confidence: high   Not verified: BORDERLINE-S4-ASSET (frontend loads KRB images directly from magma.esdm.go.id/storage, papan.js:41, app.js:266); Vue/inline scripts not relevant (no CPD gaps).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: -; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
