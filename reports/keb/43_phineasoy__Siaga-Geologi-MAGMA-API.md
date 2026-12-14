### Trio Unyu (folder 43_phineasoy__Siaga-Geologi-MAGMA-API)
Type: git   Parts: FE (index.html + script.js), dead second FE (index1.*), local Express server (server.js)   Stack: vanilla JS, Node/Express   Commit: ec4bd3b 2026-12-13 21:57 +0700 (shallow)
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S4 | 6 | S4: all MAGMA API calls in script.js:4, 48-55, 98-112; no other own file calls MAGMA. K3 no: ga_status snapshot (datagunung_node.js) is read only by the failure fallback loadJson (script.js:160-162). K4: CPD dup_pct 0.0. K1/K2/K5 N/A (no user data, no DB, no proprietary component). |

Flags: none (Google Fonts only; fonts are not a proprietary component)
Strength: Live MAGMA data on the main path with a single MAGMA client in script.js; no duplication.
Weakness: No deploy setup, CI, dependency bot, config validation or monitoring; the second page (index1.html) loads a missing app.js.
Confidence: high   Not verified: deploy target (no deploy config); runtime behaviour of server.js require() on JSON-in-.js files is judged statically.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K3:no>yes.
- Score now: **5** (M: K3; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
