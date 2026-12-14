### Kiyotaka (folder 63_rafipramudia14-rgb__lingkar-aman)
Type: git   Parts: Flask backend serving static frontend (one container)   Stack: Python 3.12 / Flask / gunicorn, vanilla JS + Leaflet   Commit: 4440f58 2026-12-13 21:54:18 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | - | S4 | 6 | S4: all MAGMA calls in backend/magma_client.py (MagmaClient: :113-114 login, :152-154 _request, :180, :201, :228), app.py uses only client methods (:97,:123,:132,:169); only other MAGMA host hit is the public WMS tile URL frontend/app.js:5 (ignored). K1/K2/K5 N/A (no server-side user data, no DB, no proprietary component); K3 no (sample_volcanoes.json labelled DATA CONTOH, used only when MAGMA_MODE != live, demo banner index.html:22); K4 no (CPD dup_pct 0.0). |

Flags: none (no proprietary components: Leaflet, OSM tiles, MAGMA WMS, Wikimedia images; Azure Container Apps is hosting only)
Strength: clean single MAGMA client module with caching and no duplication.   Weakness: no compose, CI, dependency bot, startup config check or monitoring.
Confidence: high   Not verified: actual MAGMA_MODE set in the Azure deployment (code default is mock; README says live credentials are Azure secrets).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: -; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
