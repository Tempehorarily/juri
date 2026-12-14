### kijangbuana (folder 26_irfanferdynansyah__volcanex-kijangbuana)
Type: git   Parts: backend (Express proxy, server.js), frontend (single index.html served by Express)   Stack: Node.js/Express, Leaflet, Chart.js   Commit: 5aaee6f 2026-12-13 17:51:21 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K3,K5 | S4 | 4 | K3: index.html:1683-1684 etc. statusLevel literals drive the dashboard (2210-2211, 2271-2273); hard-coded Level IV/III counts 2217-2223 and timeline 'Lewotobi Level IV', 'Merapi Level III' 2235-2251; the MAGMA fetch replaces only statusLabel (3057-3064) yet relabels the UI 'LIVE MAGMA' (3075-3088). K5: Esri World Imagery is the only basemap (index.html:2460, 2754, 2899), no open alternative in code or docs. S4: all MAGMA calls in server.js (75, 116, 203); the frontend calls only the proxy (index.html:3049). K1 N/A (caches only), K2 N/A (no DB), K4 no (CPD dup_pct=0.0). |

Flags: PROPRIETARY (Esri/ArcGIS basemap tiles, counted)
Strength: A single backend module owns every MAGMA call (token cache, data, WMS proxy), and the frontend reaches MAGMA only through it.
Weakness: Volcano levels, counters and the activity timeline are literals that stay on the dashboard even when it says "LIVE MAGMA"; the only basemap is Esri; no compose, CI, dependency bot, startup config check or monitoring.
Confidence: medium   Not verified: deploy target (no deploy config; README URL is a placeholder); K4 covers only server.js (the ~1,540-line inline script in index.html is outside CPD); docs/ and .env.example listed in README are not in the repo.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **4** (M: K3,K5; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
