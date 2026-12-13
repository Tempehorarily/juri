### Tim Mundur (folder 9_Maetrea-Hub__Geo-Sentinel)
Type: git   Parts: BE (server, Node/Fastify/SQLite) + FE (web, React/Vite/Leaflet PWA)   Stack: node   Commit: d8db0f8 2026-12-13 17:21:35 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | none | P1,P2,P3,P4,P5,P7 (6, capped 5) | 10 | P1 server/src/index.js:57-73 per-IP limiter 429; P2 index.js:36-55 CSP/XFO/nosniff/HSTS; P3 Fastify schemas index.js:200-216, 254-256, 297-309; P4 setErrorHandler index.js:79-92 + logger index.js:31; P5 server/test 68 cases / ~231 asserts on own modules; P7 GET /api/health index.js:117-125 |

Mistake checks (all "no"): gitleaks 0, osv 0, semgrep 0; .env.example present; no admin/upload routes; HTTPS app URL; MAGMA only server side (magma.js, config.js); npm audit result in README.md:283-288; all outbound calls use AbortSignal.timeout and stale-cache fallback (magma.js:110,187,265-269; external.js:36-50); largest file 758 lines; lockfiles present; scripts and imports resolve.

Flags: none
Strength: Careful MAGMA client (shared login at most once per hour, quota guard, Retry-After, stale-cache labels), schema validation on every route, security headers, rate limit, and 68 real tests.
Weakness: No CI. The fallback Overpass fetch in server/src/places.js:26 has no timeout (UNLISTED, because the committed asset makes it a fallback path). The migration catches in db.js:95-141 swallow every error (UNLISTED).
Confidence: high   Not verified: runtime behaviour (static review only); git history (shallow clone); semgrep could not parse 3 JSX files (AnalysisPage, Dashboard, VolcanoPage).


**Ruling 14 Dec:** I13 is strict; a silent discard in data/API code counts even when deliberate. Mistakes I13; practices P1,P2,P3,P4,P5,P7. **Score 9** (was 10).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 9 -> 9.** Mistakes now: I13. Practices now: P1,P2,P3,P4,P5,P7. Flags: none. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: No deploy config file (no Dockerfile/compose/Procfile/railway/vercel/etc.). README.md:154-170 deploy/run steps: build web (npm run build), then 'npm start' in server; server/src/index.js:419-423 serves web/dist via @fastify/static. So the Fastify server (server/) runs the live app and also serves the frontend; README.md:281,310 mention Caddy for HTTPS (config not in repo).

- I1: no -> no (same). gitleaks.json is []; server/.env.example:3-4 MAGMA_APP_ID/MAGMA_SECRET_KEY empty; server/test/env.js:9 dummy 'uji' (test fixture); grep for password/secret/private key across js/jsx/json/md/.env found only placeholders and docs text; no accounts or demo logins (anonymous random UUID users, README.md:279).
- I13: yes -> yes (same). server/src/routes-analysis.js:181-183 'catch { /* lewati */ }' inside the GET /api/cap/feed.atom loop: when getCapDoc (cap.js:114-131 -> magma.js cached/refresh, which re-throws without logging when there is no cached copy, magma.js:265-271) fails, the CAP document is dropped with no log, no count and no marker. The result reaches the API client at routes-analysis.js:184-208: a 200 Atom feed (Cache-Control public max-age=60) listing only the documents that loaded, presented as the complete set of official CAP warnings for the area (feed advertised for other systems in README.md:252, docs/api-magma.md:62). Contrast cap.js:189-193 where the same failure is counted as 'failed'. Other old sites not I13: alerts.js:736 warm-up retried next poll (best-effort); magma.js:252 failure already logged/propagated via refresh()+race; db.js:95,112,130,141 idempotent migrations (not data shown to user); routes-analysis.js:91-92 countRange -> null rendered as '–' (Dashboard.jsx:41), a visible no-data state.
- P1: yes -> yes (same). server/src/index.js:57-73 onRequest hook on every /api/* route: per-IP 240/min for general API, 900/min for tiles/media, returns 429; plus index.js new-user limit 30/hour. Applies to the deployed server part.
- P2: yes -> yes (same). server/src/index.js:36-55 onSend hook in the deployed server sets Content-Security-Policy, X-Content-Type-Options, X-Frame-Options DENY, Referrer-Policy, Permissions-Policy, and HSTS on https; covers API and the served web/dist.
- P4: yes -> yes (same). server/src/index.js:79-92 app.setErrorHandler gives consistent {error} JSON responses (400/502/503/4xx/500) and req.log.error(err) for 500s; Fastify logger configured index.js:31 (level warn); deliberate console.warn on upstream failure magma.js:268.


## I12 strict re-audit (14 Dec 2026)
I12 changed no -> yes: server/src/places.js:26 fetch() POST to Overpass mirrors (overpass-api.de, overpass.kumi.systems, places.js:10) with no signal/AbortSignal; Node fetch has no default timeout (the [timeout:120] in the query is a server-side Overpass setting, not a client timeout). Reached from getPlaces() (places.js:53) when assets/places-id.json is missing, and used by the operator script npm run build:places (package.json:12). Other external calls are timed: magma.js:110,187 AbortSignal.timeout(60000); external.js:36; ntfy.js:65; exposure.js:84; wms.js:53,98,251; media.js:64.
**Nilai Implementasi: 9 -> 8.**
