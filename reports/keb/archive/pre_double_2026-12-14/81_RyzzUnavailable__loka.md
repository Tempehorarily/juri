### Velography (folder 81_RyzzUnavailable__loka)
Type: git   Parts: fullstack (Express API + static Leaflet PWA)   Stack: Node.js 26, Express 5, vanilla JS, Leaflet   Commit: fd80961 2026-12-14 02:35:53 +0800
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | - | S4 | 6 | S4: all MAGMA calls in src/magma.js:114, src/magma.js:167; server.js:14 only a configurable default base URL; frontend calls own /api (public/app.js:1219,1248). K1/K2/K5 N/A (no user data, no DB, no proprietary component); K3 no (public/gunung.js:12-17 label map only); K4 no (CPD dup_pct=0.3) |

Flags: none (no proprietary components: OSM tiles, Overpass, configurable KRB WMS)
Strength: one clean MAGMA client module with a server-side cache; fully open-source stack, deployable on Fly with a volume.
Weakness: no compose, no CI build/deploy, no startup config validation (missing credentials only logged, server.js:76-78), no dependency bot, no monitoring.
Confidence: high   Not verified: 2 JS files skipped by CPD (ecmascript:skipped2); history not checked.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: -; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
