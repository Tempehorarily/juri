### PNL After Sidang (folder 51_Dani461-dev__Magma-ESDM)
Type: git   Parts: backend (FastAPI + SQLite), frontend (React/Vite + Capacitor), lensa (second FastAPI service + data CLI)   Stack: Python 3.12, TypeScript   Commit: 81c23a2 2026-12-13 22:44:38 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1 | S1 | 5 | K1: user/operator data (push subscriptions ikuti.py:115-127, officer accounts admin.py:228, approvals admin.py:317) only in SQLite file config.py:39-40; live target Railway (railway.json:3) has no volume in repo, render.yaml:10 free plan with disk commented out. S1: docker-compose.yml:2-43 starts backend, web, lensa. |

Not deducted: K2 no (db.py:25-250 CREATE TABLE), K3 no (status from MAGMA fetch; seeded archive labelled "Data per ..." config.py:91-94), K4 no (CPD dup_pct 0.2), K5 N/A (Leaflet+OSM, Web Push/VAPID, ntfy; no proprietary runtime component).
Not earned: S2 (one startup schema script, BORDERLINE-S2-SINGLE), S3 (defaults only), S4 (three MAGMA clients: backend/app/gateway.py, lensa/magma_client.py, lensa/gateway.py), S5 (frontend build not uploaded, no deploy step), S6, S7.

Flags: none (no proprietary families)
Strength: full docker compose for all services, schema in code, MAGMA data with dated snapshot labels.   Weakness: accounts and subscriptions live in a SQLite file on a live target with no persistent disk configured; duplicate MAGMA clients across backend and lensa.
Confidence: medium (K1 depends on which deploy target counts: compose paths have a volume, Railway/Render do not; note K1-MULTI-TARGET)
Not verified: whether a Railway volume is configured in the dashboard (not in the repo).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K1:yes>UNVERIFIABLE.
- Score now: **6** (M: -; P: S1). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
