### Velography (folder 81_RyzzUnavailable__loka)
Type: git   Parts: fullstack (Express API + static client)   Stack: Node 26 / Express 5 / Leaflet   Commit: fd80961 2026-12-14 02:35:53 +0800
Aspect: Implementasi (double-scoring run)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I16 | P1,P2,P4,P5,P7 | 9 | I16: public/app.js 1044 scc code lines (JS ~82% of own code). P1: src/app.js:196 per-IP rate limit on all /api (src/keamanan.js:75-104). P2: src/app.js:189 -> src/keamanan.js:53-71 CSP/XFO/nosniff/HSTS. P4: src/keamanan.js:126-133 central handler wired at src/app.js:262 + prefixed logging src/magma.js:158. P5: 63 test files, ~883 cases, ~4503 asserts on own modules. P7: src/app.js:233 /api/health used by Dockerfile HEALTHCHECK and fly.toml checks. Deploy: fly.toml -> Dockerfile CMD node server.js. |

Flags: none
Strength: Clean server-side MAGMA client (src/magma.js) with timeouts, 401/403/429 handling, token reuse, login throttling, shape checks, cache-only API, strong security middleware, and a very large real test suite.
Weakness: Main client file public/app.js is over 800 code lines; no CI or linter; no schema validation (the API takes no input).
Confidence: high   Not verified: runtime behaviour (static review only); live deploy matches fly.toml; test counts are grep counts of test()/assert.* calls.
