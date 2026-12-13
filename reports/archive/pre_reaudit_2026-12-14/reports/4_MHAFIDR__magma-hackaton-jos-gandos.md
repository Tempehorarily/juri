### Jos Gandos (folder 4_MHAFIDR__magma-hackaton-jos-gandos)
Type: git (shallow, 1 commit)   Parts: BE (server.js Express proxy) + FE (public/, vanilla JS + three.js)   Stack: Node/Express 5, vanilla JS, three.js   Commit: 0388dd6 2026-12-13 07:07 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I16,I18 | P3,P4 | 5 | I16: public/scene.js 2212 scc code lines = 64% of 3474 JS lines. I18: server.js:21 MAGMA login URL hard-coded with no override (BASE_URL :16 overridable but login ignores it). P3: server.js:194-200 allowlist on query `type`. P4: server.js:227-230 central error handler + console.error logging (:61, :176). |

Flags: NO-HISTORY
Strength: Clean MAGMA proxy: token cache with a 1x/hour login guard, AbortSignal timeouts, 401/429 handling, response shape checks, stale-cache fallback via Promise.allSettled; no secrets; osv and semgrep clean.
Weakness: No tests, CI, health endpoint, rate limiting or security headers; one 2.2k-line animation file holds most of the code.
Confidence: medium   Not verified: per-file scc data was missing from the pinned scc.json, so I re-ran scc --by-file for it. I18 depends on counting the hard-coded MAGMA login URL as a "MAGMA base URL". Runtime behaviour was not checked.
