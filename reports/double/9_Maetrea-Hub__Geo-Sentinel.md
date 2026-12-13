### Tim Mundur (folder 9_Maetrea-Hub__Geo-Sentinel)
Type: git   Parts: server (Node/Fastify + SQLite), web (React/Vite PWA)   Stack: node   Commit: d8db0f8 2026-12-13 17:21:35 +0700
Aspect: Kualitas implementasi teknis (Implementasi), double-scoring run

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | none | P1,P2,P3,P4,P5,P7 | 10 (5 + 5 - 0) | P1 server/src/index.js:57-72 (per-IP limit on all /api/); P2 index.js:36-55 (CSP, XFO, nosniff, HSTS); P3 index.js:110-114, 200-217 (Fastify schemas with bounds); P4 index.js:31 logger + index.js:79-92 setErrorHandler; P5 server/test/*.test.js 68 cases / ~231 asserts on own modules; P7 index.js:117 /api/health |

Deploy: no deploy config file committed. docs/menjalankan.md documents `npm start` in server (index.js also serves web/dist, index.js:419-431) behind Caddy, so the server part is the live part for P1/P2/P4.

Checked and clear: gitleaks 0, osv 0, semgrep 0 ERROR; .env.example present; HTTPS demo; README holds npm audit result; MAGMA only server-side (magma.js: login <=1/h, persisted token, local quota, 401/403/429 handling, labelled stale cache); timeouts on all main outbound calls; catches read for I13 all lead to explicit "unchecked"/"–" states or are best-effort; lockfiles in both parts; no file >800 lines; no junk committed.

Flags: none
Unlisted: no client timeout on places.js:26 (fallback Overpass fetch, only if committed asset missing) and web-push sendNotification (alerts.js:120); semgrep could not parse 3 JSX files; no CI (P6 not met).
Strength: careful MAGMA client (quota, token reuse, stale-cache labelling) and failures surfaced as "unchecked" rather than hidden, with real unit tests.   Weakness: no CI; two minor outbound calls lack a client timeout.
Confidence: high   Not verified: live deployment matches documented `npm start` + Caddy setup (no deploy config in repo); semgrep coverage of 3 unparsed JSX files; history (shallow clone).
