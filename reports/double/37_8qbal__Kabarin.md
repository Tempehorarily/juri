### Mecara (folder 37_8qbal__Kabarin)
Type: git (shallow)   Parts: backend (Rust axum) + frontend (React/TS Vite PWA) + tools (Python data scripts)   Stack: Rust, TypeScript, Python   Commit: b374738 2026-12-13 20:22:47 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I2,I9,I13 | P3,P4,P5,P7 | 6 | I2: no `.env.example` (vars only in README.md:245-269); I9: no dependency scan result in README/DEPENDENCIES.md/docs; I13: frontend/src/lib/usePending.ts:21,23 `flush().catch(() => undefined)`, also backend/src/magma.rs:612 `let _ = tokio::time::timeout(...)`. P3: typed serde bodies + checks people.rs:154-196, reports.rs:551-560; P4: tracing main.rs:5-9 + shared ApiError/internal() reports.rs:477-486; P5: backend 171 tests / 589 asserts, frontend 136 tests / 350 expects; P7: /api/health api.rs:294 |

Flags: NO-HISTORY
Strength: Careful MAGMA client: server-side only, token persisted with one login per hour, 429 Retry-After, timeouts on all outbound calls, typed parsing, fallback to the previous snapshot with logging, and a large real test suite.
Weakness: No CI and no security headers. No env template or dependency-scan result. Offline-queue flush errors are swallowed in usePending.ts. The rate limit covers only the public write routes.
Confidence: medium   Not verified: history (shallow clone); P1 is borderline (limiter at api.rs:284-291 covers only checkin/checkout/reports, not the general API; counting it would give 7); I2 strict reading (README documents every variable, but there is no template file); scc per-file code lines not in scc.json (reports.rs ~807 code lines estimated, ~21% of Rust src, so I16 no either way).
Unlisted: unauthenticated hiker checkout (documented); /api/sms/inbound is open without KABARIN_SMS_SECRET; the rate limiter trusts X-Forwarded-For when called directly; CSV fetch without timeout (api.ts:274); .agents/.claude AI folders committed.
