### NavigaSiaga (folder 109_drive)
Type: drive/zip   Parts: backend (Express 5), frontend (Next.js 16 + Leaflet)   Stack: Node.js / React   Commit: drive/zip
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | - | S4 | 6 | S4: all MAGMA calls in backend/src/services/magmaService.js:25,153,154 (host only at :9-10), used via backend/src/app.js:7,31,90; frontend calls the backend only (frontend/src/app/page.js:170). K1 no: activeUsers Map (app.js:18) is 3-s presence, expires 30 min. K2 N/A (no DB). K3 no: status literals magmaService.js:98,111,124 are a fallback replaced by live data (:206). K4 no: CPD dup_pct 0.0 (2 files skipped, lex error). K5 N/A: OSM tiles (EvacuationMap.jsx:103), OSRM (routeService.js:4). |

Flags: none (no proprietary components: OSM tiles, OSRM, MAGMA; Google Fonts not counted)
Unlisted: root NavigaSiaga-JalurAman/page.js is an unused byte-identical copy of frontend/src/app/page.js (521 lines); CPD skipped both (U+2022 lex error), so it is outside the K4 measure. semua-kode-jalur-aman.txt is a text dump of the code.
Strength: one MAGMA client module behind the backend; open map stack (Leaflet + OSM + OSRM) with no proprietary lock-in.
Weakness: no deploy config, compose, CI, startup config check, dependency bot or monitoring; fallback status literals are also served when credentials are unset ('sim_' mode) with lastUpdated = now.
Confidence: medium   Not verified: deploy target (no config); K4 for the two page.js files CPD could not tokenise.

Main session update (14 Dec 2026): CPD rerun with the JS lexer fallback (tools/keb_cpd_jsfix.sh) read the files the ecmascript lexer had skipped. New measure: 109_drive: files=11 measured_lines=2025 duplications=1 dup_lines=1042 dup_pct=51.5. K4 = yes, so the score drops by 1.

Main session update 2 (14 Dec 2026): the K4 change above is REVERTED. The typescript lexer counts JS differently (it finds duplicates among files the standard lexer also read), so it is not the same measure. K4 = no under the standard measure; JS-LEXER is a pending ruling for Toni.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K3:no>yes.
- Main session 14 Dec 2026: typescript-lexer K4 change reverted (lexers count differently); pending ruling JS-LEXER.
- Score now: **5** (M: K3; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
