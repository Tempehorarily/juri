### Sarmintong (folder 27_dexpie__sambungdesa)
Type: git   Parts: Node backend (server.mjs + Vercel adapter api/handler.mjs) + vanilla JS frontend (public/)   Stack: Node 20+ ESM, node:http, Leaflet, Three.js, Supabase PostgREST (optional)   Commit: 0c1eaa8 2026-12-13 16:49:31 +0700
Aspect: Implementasi (row 27, live row 26)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I16,I18 | P2,P3,P5 | 5 (5 + 3 - 3) | I13 server.mjs:109-111 (write failure dropped, no log), magma-public.mjs:499-501, magma.mjs:534; I16 public/app.mjs 2223 scc code lines = 38.7% of 5739 own JS; I18 magma.mjs:7 / magma-public.mjs:2 hard-coded MAGMA base URL, no override; P2 server.mjs:49-53 + vercel.json headers (CSP, nosniff); P3 parseCoordinate/parseWmsParams/parseCapDetailId/parseImpactInput used at server.mjs:230,251,358,521,554; P5 8 files, 35 tests, ~256 asserts on own modules |

Flags: PROPRIETARY (Vercel hosting, Supabase-hosted PostgREST; local Node alternative is documented)
Strength: Careful server-side MAGMA client: every outbound call has a timeout, size limit, redirect:'error' and shape validation; there is a token-reuse ledger, cache and 429/Retry-After handling; HMAC QR tokens; 0 osv vulns, and an npm audit is in docs.
Weakness: Errors are never logged by design. Several fallbacks discard errors silently, there is no central logger, no CI and no health endpoint, and one 2450-line frontend module holds most of the UI.
Confidence: high   Not verified: runtime behaviour of the hosted Vercel/Supabase mode (static review only); git history (shallow clone).

Unlisted: no server error logging at all (magma.mjs:190 policy); AES-GCM without authTagLength (semgrep magma.mjs:208); own-API client fetches without timeout (public/app.mjs:2345,2365,2373).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 5 -> 6.** Mistakes now: I16,I18. Practices now: P2,P3,P5. Flags: PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Vercel: vercel.json:3-6 serves public/ as static output and rewrites /api/:route* to api/handler.mjs, which calls createApp from server.mjs (api/handler.mjs:1,63-65). So the live app = public/ frontend + server.mjs createApp via api/handler.mjs (hosted mode, no stateFile).

- I1: no -> no (same). gitleaks.json empty ([]); .env.example:2-5 MAGMA_* empty; docs/VERCEL.md:8-9 only describe SUPABASE_SERVICE_ROLE_KEY/SD_STAFF_KEY env vars, no values; README/docs have no demo email+password; client staff key typed by user (public/app.mjs:2362-2367)
- I13: yes -> no (changed). Old sites re-checked: server.mjs:109-111 writeSavedState swallow is best-effort disk persistence (in-memory state still served; and in hosted mode stateFile is not passed so it returns at server.mjs:103). server.mjs:97 readSavedState is local-only startup (not used by api/handler.mjs). magma.mjs:534 token-gate failure falls back to unauthenticated fetch whose failure returns an error status (magma.mjs:540-560). magma.mjs:365,372 best-effort state save, caller still returns {ok:false, reason} (magma.mjs:366,373). public/app.mjs:1074 optional CAP detail enrichment, summary already rendered; public/app.mjs:1249 optional capability check. magma-public.mjs:499-501 getWmsLayers returns fallback layer list served 200 at server.mjs:351-352: borderline, but the fallback is the static known-real layer set that the success path always includes too (magma-public.mjs:474-477,495), so it is optional discovery enrichment, not fake data; real tile failures surface via /api/magma/wms. Other catches (body.cancel, localStorage, URL parse rejections) are cleanup/validation.
- P1: no -> no (same). No inbound rate limiter in api/handler.mjs or server.mjs createApp (no 429 emitted by own API); magma.mjs:369-373 handles MAGMA's 429 (outbound only); vercel.json has no rate-limit config.
- P2: yes -> yes (same). vercel.json:7-11 headers (Referrer-Policy, X-Content-Type-Options nosniff, CSP with frame-ancestors 'none') on /(.*) in the used Vercel deploy; also server.mjs:49-53 headers applied by json() at server.mjs:55-58 to every API response through api/handler.mjs.
- P4: no -> no (same). Central handler exists (server.mjs:659-664 catch -> consistent JSON 400/500; api/handler.mjs:69 catch -> 503) but no logging at all in the deployed part: only console.log on local listen (server.mjs:686) and build script (scripts/build.mjs:92); grep finds no console.error/logger in server.mjs, api/handler.mjs, magma*.mjs.
