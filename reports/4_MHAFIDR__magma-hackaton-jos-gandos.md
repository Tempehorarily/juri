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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 5 -> 5.** Mistakes now: I16,I18. Practices now: P3,P4. Flags: NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: No deploy config file (no railway.json/Procfile/Dockerfile/nixpacks.toml). Single runnable part wired up: package.json scripts.start 'node server.js' (Railway default start), README.md:13 live URL siagawarga.up.railway.app; server.js serves /api/disasters and public/ static. Counted as the deployed part (no deploy config).

- I1: no -> no (same). gitleaks.json = [] ; .env.example values empty; server.js:17-18 read MAGMA_APP_ID/SECRET_KEY from env with '' default; docs/api-magma.md:4 uses {{app-id}}/{{app-secret}} placeholders; README/docs contain no demo email/password; public/ has no credentials
- I13: no -> no (same). server.js:52 readTokenCache catch returns empty token state -> only triggers a fresh login, nothing reaches user; server.js:60-61 logs; server.js:174-176 upstream failure stored in cache[key].error, logged, and returned to client (503 with error at :215-217 when no data); public/app.js:509 json().catch(null) then :510-511 throws visible error -> :516-520 state.error shown; app.js:312 scene import failure -> :315-318 visible 'Animasi tidak bisa ditampilkan' message; sound.js:12,29,36,146 localStorage/audio resume = best-effort UI side work; scene.js:2390 WebGL unavailable -> null handled by app.js:315
- P1: no -> no (same). server.js read fully (234 lines): no inbound rate limiter; LOGIN_MIN_GAP_MS (server.js:27,81-83) is outbound MAGMA login throttling, which does not count
- P2: no -> no (same). server.js:192 only app.disable('x-powered-by'); no helmet, no security headers, no CSRF; no deploy config with headers
- P4: yes -> yes (same). server.js:227-230 central Express 5 error handler (console.error + consistent JSON 500), server.js:222 consistent JSON 404 for /api; deliberate console logging server.js:61,108,176,228
