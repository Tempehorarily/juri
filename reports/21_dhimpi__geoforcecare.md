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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 10 -> 10.** Mistakes now: none. Practices now: P1,P3,P5,P6,P7. Flags: PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: apps/web (Rust Laravel-style Axum server + Inertia React) served via Cloudflare Tunnel: deploy/cloudflare-tunnel.md:5-6 (cloudflared forwards HTTPS to 127.0.0.1:8000), :28-29 (./target/release/backend-rust serve --port 8000 from apps/web), ADR-0009. Caddy profile (deploy/compose.yml caddy profiles:[https], deploy/Caddyfile:1 'TEMPLAT - belum diuji') is not the live path.

- I1: no -> no (same). reports/tool_output gitleaks.json = []; README.md:130-134 says no demo accounts (operator uses GFC_ADMIN_TOKEN from env); apps/web/src/models/user.rs:30 password "pass..." is a test factory fixture; deploy/compose.yml uses ${VAR:?} placeholders only; no hard-coded client credential found in apps/web/resources or android
- I13: no -> no (same). TS catches set visible error state: Posko/Index.tsx:128-129 setError, Booking/Index.tsx:91-92 setError, OperatorPanel.tsx:135-136 returns ok:false+error. Rust: gfc.rs:393/402/737/955 Err(_) => -1 is an impossible-count sentinel, not data presented as real; gfc.rs:452/486 return 500 err_json; pages.rs:23/203 checks status and shows status_note/audit_error; ml_battery.rs:255/262 log warn and labelled linear-fallback; hub.rs:1042-1051 .ok() on optional CAP/VEN enrichment of an eruption notice. Kotlin catches log (Log.w) and return failure/null (GfcApi.kt:189, DeviceKeyStore.kt:19, TripKeyStore.kt:41, BeaconEncoder.kt:57/86 -> DisabledBeaconEncoder with reason). Python catches log (server.py:154) or handle expected cases (server.py:91 FileNotFoundError on stale-socket cleanup). let _ = remove_dir_all sites are test cleanup.
- P1: yes -> yes (same). apps/web/src/routes/api.rs:16-91 Throttle::per_minute(..) applied to every API route (status, booking/check, headcount, bundles, sync, live/status, alerts, audit/log, battery/forecast ...); app.rs:56-59 trusts GFC_TRUSTED_PROXIES so per-IP limits work behind cloudflared (cloudflare-tunnel.md:28-29)
- P2: no -> no (same). No security headers or CSRF set in apps/web app code (app.rs:52-64 middleware: trust_proxies, Inertia, example_middleware passthrough; grep for csrf/nosniff/CSP/HSTS in apps/web/src empty). Headers only in deploy/Caddyfile:13-18, which is an untested optional template not used by the live Cloudflare Tunnel deploy.
- P4: no -> no (same). Logging exists (tracing::warn/error at gfc.rs:1636,1719, pages.rs:282,289, ml_battery.rs:255,262), but no own central error handler: err_json (gfc.rs:49) is a per-file response helper called inline, errors propagating via laravel::Result go to the framework default; HandleInertiaRequests error_page (handle_inertia_requests.rs:14-16) is the template default; middleware/mod.rs:25-28 example_middleware is a passthrough.


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. crates/gfc-magma/src/hub.rs has 1797 code lines and Rust is 69% of own code, so I16 = yes. **Nilai Implementasi: 10 -> 9.**
