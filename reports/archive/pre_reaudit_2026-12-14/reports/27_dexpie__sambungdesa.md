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
