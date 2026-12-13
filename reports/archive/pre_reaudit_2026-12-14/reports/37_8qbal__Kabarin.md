### Mecara (folder 37_8qbal__Kabarin)
Type: git   Parts: backend (Rust/axum/SQLite), frontend (React/TS/Vite PWA), tools (Python data prep)   Stack: Rust + TypeScript   Commit: b374738 2026-12-13 20:22:47 +0700
Aspect: Implementasi (row 37, live row 36)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I2,I9,I13 | P3,P4,P5,P7 | 6 | I2: no .env.example (only README.md:245-269 table); I9: no dependency scan in README/DEPENDENCIES/docs; I13: frontend/src/lib/usePending.ts:21,23 `.catch(() => undefined)`, frontend/src/lib/cache.ts:14 ignore, backend/src/magma.rs:612 `let _ = tokio::time::timeout(..)`; P3 people.rs:140-196,258-312 typed bodies + bounds; P4 main.rs:5-9 tracing + reports.rs:477-486 shared ApiError/err/internal; P5 171 Rust tests/588 asserts + 136 vitest/350 expects; P7 api.rs:35 /api/health |

Flags: none
Strength: Solid MAGMA client (server-side only, persisted 1-login/hour token, 401/429 handling, timeouts on every outbound call, typed parsing with fallbacks) and a large real test suite.
Weakness: No config template file, no dependency scan in docs, no CI/lint, no security headers, and a few silent catches in the frontend queue/cache and USGS timeout.
Confidence: medium   Not verified: runtime behaviour (static only); whether production sets KABARIN_SMS_SECRET. Judgement calls: I2 (README env table but no template file) and P1 (rate limit covers only the 3 public write routes, not the general API). If the juror accepts P1, score becomes 7; if the juror accepts the README table for I2, score +1.
UNLISTED: AI-tool folder .agents/ + skills-lock.json; /api/sms/inbound open when secret unset (warned); unauthenticated checkout by predictable id (documented); limiter trusts forwarded headers (documented); vercel.json:3 hard-codes Railway backend URL in deploy config; no length bounds on checkin name/trail.
