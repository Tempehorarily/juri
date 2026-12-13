### tempest (folder 23_ArchepikaXd__possiaga)
Type: git   Parts: fullstack (Node server + static frontend)   Stack: Node.js 22, node:http (no framework), Leaflet 1.9.4 vendored, JSON file store, Docker   Commit: 719eca8 2026-12-13 19:30:54 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I14,I18 | P1,P2,P3,P4,P7 | 7 (5 + 5 - 3) | I13: src/magma.mjs:265-266 `refreshCap().catch(() => {})`, magma.mjs:259 catch drops network/timeout errors (never set in state), hazard.mjs:100, server.mjs:170. I14: src/magma.mjs:70-71 iterates `status.body.latest` / `daftar_gunungapi` from the stored MAGMA response with no shape check (called unguarded at start, server.mjs:214). I18: src/config.mjs:16 MAGMA base URL hard-coded, no env override. P1: server.mjs:61 global per-IP limit + login/hazard limits. P2: server.mjs:13-20,24 CSP/XFO/nosniff/HSTS + CSRF header check :67. P3: server.mjs:26-27,106-108,161-166 validators and bounds. P4: server.mjs:206-209 central catch, console.error and JSON 500. P7: Dockerfile:12 HEALTHCHECK on /api/state (server.mjs:79). |

Flags: PROPRIETARY (src/server.mjs:94 Esri ArcGIS fallback tiles, not in docs/KOMPONEN.md)
UNLISTED: browser loads public no-auth PVMBG WMS tiles from vsi.esdm.go.id (public/app.js:75-81), so the juror should decide whether this counts for I7; cli.mjs:16 login fetch has no timeout and :19 `j.token` unchecked (operator CLI); leftover patch2.mjs; mojibake in attribution (public/app.js:86,91), which also names CARTO while the fallback is Esri; in-memory sessions/limits.
Strength: Small, careful server. Every route is checked, outbound calls have timeouts, MAGMA is called server-side only with 401/403/429 backoff, and security headers, CSRF, rate limits and input checks are all wired in.   Weakness: No tests or CI. Background fetch errors are dropped without a trace, and the MAGMA base URL is fixed in config.
Confidence: medium (I14 and I13 are judgment calls on a mostly defensive codebase; the I7 reading of public WMS is open)   Not verified: runtime behaviour, deployed app, git history (shallow clone).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 7 -> 8.** Mistakes now: I14,I18. Practices now: P1,P2,P3,P4,P7. Flags: PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Single Node part (root). Live app is on Railway (docs/DOKUMENTASI.md:3 https://possiaga-production.up.railway.app). There is no railway.json, so Railway builds the root Dockerfile: Dockerfile:13 CMD node src/server.mjs. docker-compose.yml runs the same image. All three practices are checked in src/server.mjs.

- I1: no -> no (same). gitleaks.json shows 0 hits. .env.example:2,6,7 ADMIN_PASSWORD/APP_SECRET/MAGMA_TOKEN are empty. src/auth.mjs:9-13 reads the admin password from env or generates a random one at startup. README.md:7 points to the log or env, with no demo login published. cli.mjs:13-15 reads APP_ID/APP_SECRET from env. No hard-coded login in public/*.js.
- I13: yes -> no (changed). None of the old sites hides a failure from the user. (1) magma.mjs:259: refreshOnce catch. A failed refresh leaves the old snapshot, which keeps its fetched_at. volcanoDetail marks it stale with its age (magma.mjs:115-131), and the UI shows 'DATA ARSIP: diambil N jam lalu' (public/common.js:24), the fetch times (common.js:51-52) and 'Mode arsip ... Bukan kondisi terkini' once lastRefresh is older than 30 min (public/app.js:9-14). (2) magma.mjs:265-266: refreshCap .catch. The old CAP snapshot is shown with 'Diambil <fetchedAt>' (public/app.js:120). (3) magma.mjs:27 and hazard.mjs:16: readSnap tries data dir, then seed. Seed files carry their own fetched_at, so they are labelled stale/archive. If both are missing, it returns null and the stale empty state (magma.mjs:67). (4) hazard.mjs:100 and server.mjs:170/215: village hazard profile is optional enrichment. When missing, profileLine returns '' (hazard.mjs:106), with no fake value. (5) public/common.js:17: JSON parse of the error body. A non-OK response still throws at :18. (6) server.mjs:100: returns 502, which is an error status.
- P1: yes -> yes (same). src/server.mjs:61 limited('g:'+ip, 400, 60_000) runs on every inbound request before routing (all /api/* and static). Further limits are at :105 (hazard 20/min), :113 and :126 (volunteer links 60/min) and :139 (login 8/10 min). The limiter is in src/auth.mjs:38-45. This is the deployed part.
- P2: yes -> yes (same). src/server.mjs:13-20 SEC headers: CSP, X-Content-Type-Options, X-Frame-Options DENY, Referrer-Policy, Permissions-Policy, plus HSTS when secureCookie. They are applied to every response by send() at :24, which json() uses at :25. CSRF guard at :66-68 requires the X-PS: 1 header and a JSON content type on every POST. The client sends it at public/common.js:14. The cookie is SameSite=Strict at :142. All of this is app code of the deployed part.
- P4: yes -> yes (same). Central handler: src/server.mjs:56-57 wraps the whole request handler in try, and :206-208 catches with console.error('[error]', e.message) and a consistent JSON 500 via the json() helper. All error responses use json(res, code, {error}) (:25). Startup logs are at :213 and :216. Deliberate console logging plus a real central handler meets the rule.


## I12 strict re-audit (14 Dec 2026)
I12 changed no -> yes: yes: cli.mjs:16 fetch(url,{method:'POST'}) to MAGMA ${cfg.base}/api/login/stakeholder with no signal/timeout (Node fetch has no default timeout). The README (README.md:11) tells operators to run `node cli.mjs login` and package.json:11 exposes it as `npm run login`, so it is an operator CLI of the product. All other external calls are timed: src/server.mjs:93-94 (OSM/ArcGIS tiles, AbortSignal.timeout(5000)), src/hazard.mjs:73-74 and src/magma.mjs:218-220, 233 (AbortSignal.timeout(15000)). public/common.js:15 is own-backend only.
**Nilai Implementasi: 8 -> 7.**


## I12 strict re-audit (14 Dec 2026)
I12 changed yes -> no: no: only untimed call is cli.mjs:16, the manual MAGMA login helper (`node cli.mjs login`, README.md:11), excluded like row 59. Runtime external calls timed: src/server.mjs:93-94 AbortSignal.timeout(5000); src/hazard.mjs:73-74 and src/magma.mjs:218-220,233 AbortSignal.timeout(15000).
**Nilai Implementasi: 7 -> 8.**
