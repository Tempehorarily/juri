### DOA IBU (folder 21_dhimpi__geoforcecare)
Type: git   Parts: Rust crates (core) + apps/web (Laravel Rust: Axum + Inertia React) + Android (Kotlin) + ml (Python gRPC) + apps/site   Stack: Rust, TypeScript, Kotlin, Python   Commit: b8b7f37 2026-12-13 20:37:19 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | none | P1,P2,P3,P5,P6,P7 (6, capped 5) | 10 | P1 apps/web/src/routes/api.rs:18-91 (Throttle on every route); P2 deploy/Caddyfile:13-18; P3 handlers/gfc.rs:153-198; P5 253 Rust tests / 1018 asserts + 14 pytest + 17 Kotlin; P6 .github/workflows/ci.yml (just check + just test); P7 apps/web/src/app.rs:57 health("/up") |

Mistake checks (all "no"/N/A): gitleaks 0 hits; .env templates x3; admin routes guarded by admin_authorized (gfc.rs:111, used :512/:806/:1497); MAGMA only server-side (crates/gfc-magma/src/client.rs, reqwest timeout 30 s :21/:80, typed serde parsing, non-2xx -> MagmaError); osv: only RUSTSEC-2026-0374 (basic-toml) without high/critical severity; docs/audits/ holds npm/cargo/pip audit output; semgrep innerHTML hit VolcanoMap.tsx:235 is escaped via escapeHtml (:276), false positive; CORS wildcard with credentials=false; repositories layer + domain crates; I16 not met (gfc.rs 1607, hub.rs 1797 scc code lines, each about 8-9% of 19540 Rust lines); no junk; lockfiles for all parts; I4 N/A (no file upload; bundle ingest needs activated device cert).

Flags: PROPRIETARY (Cloudflare Tunnel for the online demo, docs/adr/0009; Caddy alternative in deploy/)
UNLISTED: /posko page (handlers/pages.rs:227-264) shows the SAR non-responder list without auth, while the same ledger data via API needs the admin token (gfc.rs:1648); admin token kept in sessionStorage (OperatorPanel.tsx:85); browser fetch without timeout (OperatorPanel.tsx:120); apps/web/.agents/ AI folder; nested apps/web/.github CI never runs.
Strength: Layered Rust workspace with very broad tests (1000+ assertions), CI running fmt/clippy/tests/gitleaks, per-route throttling and body limits, careful MAGMA client.   Weakness: Two very large files (handlers/gfc.rs, gfc-magma hub.rs) and a public read-only Posko page exposing operator data.
Confidence: medium-high   Not verified: whether tests pass (not run); whether Caddy headers are on the live demo (Cloudflare tunnel used; Caddyfile marked untested); P4 judged "no" (no own global handler), which does not change the score; Android build needs generated UniFFI bindings (just android-lib), treated as a generated artifact, not missing source.


**Rulings 14 Dec:** P1 needs general API limit; P2 needs live config; allowlist host is not I18. Mistakes ; practices P1,P3,P5,P6,P7. **Score 10** (was 10).
