### kemarin kita gagal di gdgoc itb jadi kita coba daftar disini (folder 17_rayysss__kabarin)
Type: git   Parts: BE (Node http server) + FE (static PWA served by it)   Stack: Node.js 22, web-push, Leaflet, plain JS   Commit: 928a913 2026-12-13 19:17:51 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S4 | 6 | S4: all MAGMA calls in lib/magma.js (api() lib/magma.js:17-21, login :30, data :79-82, geohazard :95); no other own file calls the MAGMA host; server.js:30 imports it. K1 no: subscriptions persisted to JSON file (server.js:57,148-149), target unknown. K3 no: data/sample.json levels used only without MAGMA_BASE_URL (lib/magma.js:75), banner "DATA CONTOH ... bukan status resmi" (public/app.js:64). K4 no: CPD dup_pct=0.0. K2/K5 N/A (no DB, no proprietary component). |

Flags: none (no proprietary components: OSM tiles, Nominatim, standard Web Push/VAPID, Leaflet)
Strength: one clean MAGMA client module with a clearly labelled sample mode.   Weakness: no compose, CI build/deploy, startup config check, dependency bot or monitoring.
Confidence: high   Not verified: real deploy target (no deploy config in repo), so persistence of the var/ subscriptions file on the live host is unknown.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: -; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
