### Jos Gandos (folder 4_MHAFIDR__magma-hackaton-jos-gandos)
Type: git   Parts: BE (Express proxy, server.js) + FE (static public/, vanilla JS + three.js)   Stack: Node.js / Express 5   Commit: 0388dd6 2026-12-13 07:07:13 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S4 | 6 | S4: all MAGMA calls in server.js (login server.js:95, magmaGet server.js:125); client only fetches own proxy app.js:508. K1 N/A (no user data; token file server.js:59 and memory cache server.js:142 only), K2 N/A (no DB), K3 no (status from MAGMA, app.js:152 / util.js:72), K4 no (CPD dup_pct 0.0), K5 N/A (no proprietary components). |

Flags: none (no proprietary components)
Strength: single, well-contained MAGMA client with token caching in server.js; no duplication.   Weakness: no deploy/compose config, no CI, no dependency bot, no startup config validation (server.js:35 only warns), no monitoring.
Confidence: high   Not verified: deploy target (no deploy config in repo); inline scripts in index.html not covered by CPD.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: -; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
