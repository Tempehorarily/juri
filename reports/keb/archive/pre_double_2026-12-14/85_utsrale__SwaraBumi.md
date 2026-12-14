### Kenapa Bandung? (folder 85_utsrale__SwaraBumi)
Type: git   Parts: backend (FastAPI, Render) + frontend (React/Vite, Vercel)   Stack: Python, JavaScript   Commit: f676c24 2026-12-13 23:53:27 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S4 | 6 | S4: all MAGMA calls in backend/app/magma_client.py:374-376,433-435,452-454,647-649,689-691; main.py and frontend/src/services/api.js call only that module / own /api. K1 no (user data only in browser localStorage, DiskusiView.jsx:135); K2 N/A (database_url config.py:22 unused); K3 no (mock levels magma_client.py:814 only with USE_MOCK_DATA, render.yaml:17-18 sets false, labelled "Data contoh" ComplianceBanner.jsx:51); K4 no (CPD dup_pct 0.0); K5 N/A (OSM + MAGMA WMS, no proprietary service). |

Flags: none (no proprietary families)
Strength: clean single MAGMA client module with zero code duplication.   Weakness: no compose, no startup config validation, no CI build/deploy, dependency bot or monitoring.
Confidence: high   Not verified: whether the Render deployment actually sets USE_MOCK_DATA=false at runtime (render.yaml says so).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
