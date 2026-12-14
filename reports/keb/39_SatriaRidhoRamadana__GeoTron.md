### AMBATRON (folder 39_SatriaRidhoRamadana__GeoTron)
Type: git   Parts: backend (Express + SQLite cache), frontend (React/Vite/Cesium), 3d-visualization (prototype)   Stack: Node 22, React 19, Vite, Cesium   Commit: 2f23bce 2026-12-13 22:32:56 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S4 | 6 | S4: all MAGMA calls in backend/src/services/magmaService.js:76,126,149,168; other services import it (eventService.js:3, syncService.js:2, wrappedCollector.js:10); frontend calls only own backend (apiClient.js:12-13). K1 no: server keeps only caches/token (cacheStore.js:10-23, magmaService.js:60-62). K2 no: CREATE TABLE at cacheStore.js:10-23. K3 no: no status literals on main path; prototype locations.ts 'Aktif' is a type label. K4 no: CPD dup_pct=0.0. K5 no: Cesium ion (CesiumMap.jsx:65-68) has the own Natural Earth GlobeMap fallback wired (MapPanel.jsx:29,113-125). |

Flags: PROPRIETARY (Cesium ion: not counted, open fallback wired in code)
Strength: one clean MAGMA client module with rate limiting and timeout; schema created in code.
Weakness: no deploy config, compose, CI, dependency bot, monitoring or startup config validation.
Confidence: high   Not verified: deploy target (no deploy config); whether the Cesium fallback triggers when the ion token is absent (static review). Note BORDERLINE-S2-SINGLE (single schema run at start).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
