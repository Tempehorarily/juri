### Let Lumpoe (folder 8_drive)
Type: drive/zip   Parts: backend (Express, Vercel function), frontend (React+Vite, Vercel static)   Stack: Node.js / React / Leaflet   Commit: drive/zip
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1 | S4 | 5 + 1 - 1 = 5 | K1: magma-backend/src/services/store.js:7-10,76 (store.json in /tmp on Vercel) written by systemRoutes.js:204-220 (watchlist), 243-253 (push subscriptions), 163-188 (location history); deploy magma-backend/vercel.json:2 + api/index.js:1-3. S4: all MAGMA calls in magma-backend/src/services/upstream.js:73-77,179-198. |

Other items: K2 N/A (no database). K3 no (volcano level literals in volcano38Data.js are fallback only; FamilyRadarSection.jsx not imported; demo scenarios labelled). K4 no (CPD dup_pct 0.0). K5 no (Google satellite tiles have an OSM basemap in the same layer switcher, Peta.jsx:951-964, Beranda.jsx:708-722). S1, S2, S3, S5, S6, S7 no.

Flags: PROPRIETARY (Google Maps Platform tiles: 1 component, not counted, OSM alternative wired)
Strength: one MAGMA client module (upstream.js) with configurable base URL; OSM fallback basemap.   Weakness: user watchlists and push subscriptions are kept in a JSON file in Vercel /tmp, lost when the instance changes; no compose, CI, config validation or monitoring.
Confidence: high   Not verified: whether the deployed backend actually runs on Vercel (inferred from vercel.json and api/index.js); PDF/docx docs not read.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K3:no>yes.
- Score now: **4** (M: K1,K3; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
