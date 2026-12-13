### Trio Unyu (folder 43_phineasoy__Siaga-Geologi-MAGMA-API)
Type: git (shallow, 1 commit)   Parts: static FE (index.html/script.js), second FE (index1.html/index1.js), small Express shim (server.js)   Stack: vanilla JS + Express 5   Commit: ec4bd3b 2026-12-13 21:57 +0700
Aspect: Implementasi
Row: 43 (live 42)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I7,I9,I13,I18,I20 | none | 1 (5+0-5=0, limited to 1) | I7: script.js:4,51 browser calls MAGMA API v2 (vsi.esdm.go.id/data/api/v2), no credentials; I9: no README/docs, no scan result; I13: script.js:120 `catch (e) { /* VONA opsional */ }` drops the error, and the VONA file datavona.js (script.js:6) does not exist; I18: script.js:4 MAGMA base URL hard-coded with no override; I20: index1.html:100 loads app.js, which is not in the source |

Not counted: semgrep found 28 innerHTML hits (script.js, index1.js). All were read, and each one uses esc() or constants, so they are not I10. osv: 0 vulns. gitleaks: 0. Fetch has a timeout (script.js:49, 9 s). Responses are normalised defensively (toArr/pick).
Unlisted: server.js:27 require()s *_node.js files that hold raw JSON, which gives a SyntaxError or `{}`, so every /api route returns 500; cors is used but not in package.json; the committed snapshot fallback shows no data time; apaaja.json is unused; package name is "coba2"; the client has no MAGMA login/Bearer flow.
Flags: CRITICAL-SECURITY (from the I7 rule only: MAGMA API is called from the browser, but no credentials are exposed), NO-HISTORY
Strength: The client fetch layer is sound: timeout, fallback chain, shape normalisation, and output escaping everywhere.
Weakness: No docs, tests, CI, or server hardening. The MAGMA API is called straight from the browser. There are dead or broken parallel pages and a server shim.
Confidence: medium. The score stays at 1 even if I20 is dropped (5+0-4=1).
Not verified: whether the MAGMA v2 endpoints answer unauthenticated browser calls (no network). History not verifiable (shallow clone).
