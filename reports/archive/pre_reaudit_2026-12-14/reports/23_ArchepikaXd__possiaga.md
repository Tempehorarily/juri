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
