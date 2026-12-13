### AMBATRON (folder 39_SatriaRidhoRamadana__GeoTron)
Type: git   Parts: backend (Express 5 + node:sqlite), frontend (React/Vite + Cesium), 3d-visualization (unwired Vite prototype)   Stack: Node/JS   Commit: 2f23bce 2026-12-13 22:32:56 +0700
Aspect: Implementasi (double-scoring run)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I16 | P3,P4,P5,P7 | 7 | I9: no dependency-scan result in any README/docs; I16: backend/src/services/wrappedEngine.js 1219 scc code lines, JS ~40% of code. P3: eventService.js:13-27,168-178, wrappedEngine.js:38-53, spatial.js:5-11; P4: middleware/errors.js:5-17 + app.js:41, console.error errors.js:15; P5: backend/tests 13 cases / 91 assertions; P7: app.js:17 /api/health |

M = 2, P = 4, Score = 5 + 4 - 2 = 7.

No: I1 (gitleaks hit frontend/.env:5 is a Cesium Ion browser token, public by design), I3 (admin sync needs ADMIN_TOKEN, app.js:25-28), I7 (frontend calls only its own backend), I8 (osv 0), I12 (AbortSignal.timeout magmaService.js:78), I13 (backend fallbacks record the error and mark data stale/unavailable; frontend silent catches are best-effort cache writes and prefetch), I18 (all from env with fallbacks), I19 (3 lockfiles). No deploy config found, so P1/P2/P4 were judged on the backend: no inbound rate limit (the limiter in magmaService.js:16-29 is outbound only), no security headers (only x-powered-by disabled).

Flags: PROPRIETARY (Cesium Ion World Terrain, CesiumMap.jsx:65,70; no alternative documented); MOCK-DATA (3d-visualization/src/data/locations.ts static locations with status "Aktif", only one labelled dummy; unwired prototype)
UNLISTED: frontend/.env committed despite .gitignore; frontend .env.example missing VITE_CESIUM_ION_TOKEN; empty data/geotron.sqlite committed; anonymous `?refresh=1` on /api/geofact|wrapped forces multi-page upstream refetch (quota burn risk); template READMEs, no root README.
Strength: Clean layered backend with MAGMA token reuse, timeouts, outbound rate limiting, stale-cache fallback that is labelled, and real integration tests against a fixture upstream.
Weakness: One 1.2k-line engine file; no CI, no inbound rate limit or security headers, no dependency-scan result.
Confidence: high   Not verified: live deployment config (none in repo); 3 JSX files semgrep could not parse; history (shallow clone).
