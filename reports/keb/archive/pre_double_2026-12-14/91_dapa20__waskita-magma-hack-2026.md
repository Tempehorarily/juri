### WASKITA (folder 91_dapa20__waskita-magma-hack-2026)
Type: git   Parts: backend (FastAPI, also Vercel entry api/index.py), frontend (React/Vite)   Stack: Python FastAPI + SQLAlchemy + Postgres/PostGIS; React 18 + Vite   Commit: eb5624f 2026-12-13 19:53:29 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1 | 6 | S1: docker-compose.yml:2-33 (db postgis + backend); K1 N/A (GET-only API, backend/app/main.py:111-646); K2 no (ORM models backend/app/models.py:34-129); K3 no (levels from DB, main.py:136-141); K4 dup_pct=0.0; K5 no (GEE iframe Dampak.jsx:8,109-111 with own interactive map as default Dampak.jsx:29,136) |

Flags: PROPRIETARY (Google Earth Engine WebGIS iframe; not counted, open alternative wired in code)
Strength: Clean, single MAGMA client with stored data and offline mode; compose starts DB and backend; no duplication.
Weakness: No migrations (create_all only), no startup config validation, no CI build/deploy, no dependency bot, no monitoring; one ingest script calls MAGMA outside the client (backend/app/ingest/geo.py:47, BORDERLINE-S4-SCRIPT).
Confidence: high   Not verified: Vercel/Neon deployment state (no network); GEE app content (outside the repo).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes.
- Score now: **7** (M: -; P: S1,S3). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
