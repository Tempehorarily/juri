### DOA IBU (folder 21_dhimpi__geoforcecare)
Type: git   Parts: web (apps/web, Laravel Rust: Axum + Inertia React), core crates (Rust), ML service (Python gRPC), Android (Kotlin), static site   Stack: Rust / TypeScript / Kotlin / Python   Commit: b8b7f37 2026-12-13 20:37:19 +0700 (shallow, history not verifiable)
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I16 | P1,P3,P5,P6,P7 | 9 | I16: apps/web/src/http/handlers/gfc.rs 1607 scc code lines (tests only from :1780), crates/gfc-magma/src/hub.rs 1797 code lines; Rust is ~65% of own code. P1: apps/web/src/routes/api.rs:153-225 Throttle on every API route (live = apps/web via deploy/cloudflare-tunnel.md). P3: gfc.rs:153-198 typed #[laravel::input] structs + bounds. P5: 253 Rust test cases / ~1018 asserts + ml/tests + android tests. P6: .github/workflows/ci.yml (just check, just test). P7: src/app.rs:59 health("/up") used by web.Dockerfile HEALTHCHECK. |

Not counted: P2 (no headers/CSRF in app code; deploy/Caddyfile is marked "TEMPLAT - belum diuji" and the live demo runs through Cloudflare tunnel, not Caddy). P4 (tracing in only 8 places; no team-written central error handler: err_json is a per-handler helper, the Error page is the starter default).
Semgrep innerHTML at VolcanoMap.tsx:235 is a false positive (escapeHtml applied). osv: 1 non-high advisory (basic-toml).

Flags: PROPRIETARY (Cloudflare Tunnel for the live demo, documented in docs/adr/0009 as committee direction)
UNLISTED: GfcRepository.kt:639-646 silently returns empty alerts on corrupt local prefs; browser fetches to own API without timeout; wildcard CORS on api/* (no credentials); `just demo` deliberately exits 1.
Strength: Server-only MAGMA adapter with timeouts, backoff, stale-if-error and documented-endpoint allowlist; per-route throttles and body limits; very extensive tests and CI.   Weakness: Two very large Rust files (gfc.rs handlers, hub.rs); no security headers in the live part; thin logging.
Confidence: high   Not verified: git history (shallow clone); whether Cloudflare adds headers at the edge (no config in repo); runtime behaviour (static review only).
