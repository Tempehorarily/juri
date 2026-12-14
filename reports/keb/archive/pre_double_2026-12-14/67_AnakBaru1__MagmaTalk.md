### Be Prepared (folder 67_AnakBaru1__MagmaTalk)
Type: git   Parts: backend (FastAPI + PostgreSQL/PostGIS, deploy target unknown), frontend (React/Vite PWA, Vercel)   Stack: Python FastAPI, SQLAlchemy/GeoAlchemy2, React 18, MapLibre GL   Commit: 8eba664 2026-12-13 22:47:42 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3,S4 | 7 | S3: backend/app/core/config.py:21,46 (BaseSettings, required DATABASE_URL), loaded at backend/app/main.py:19; S4: all MAGMA calls in backend/app/services/magma_client.py:391,462,512,2072, no other caller. K1 no (DB; photo uploads to local dir but target unknown, reports.py:336); K2 no (models.py + db/schema.sql); K3 no; K4 no (CPD dup_pct 0.2); K5 no (Gemini optional with Ollama/OpenAI-compatible wired, ai_adapter.py:201-332; Esri only fallback to OpenFreeMap, SiagaMapCanvas.tsx:924-936) |

Flags: PROPRIETARY (Google Gemini API: not counted, optional + open alternative wired; Esri/ArcGIS tiles: not counted, fallback to open OpenFreeMap primary)
Strength: single MAGMA client module and pydantic settings with required DATABASE_URL validated at startup.
Weakness: no migrations (one schema.sql + ad-hoc ALTERs), compose starts only the database, no CI/dependency bot/monitoring.
Confidence: high   Not verified: backend deploy target (no config; Render mentioned in README) — if ephemeral, local photo uploads would be K1. Notes: BORDERLINE-S2-SINGLE, BORDERLINE-S1-ONE.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
