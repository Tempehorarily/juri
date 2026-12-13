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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 6 -> 7.** Mistakes now: I2,I9. Practices now: P3,P4,P5,P7. Flags: none. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Backend (Rust/axum) on Railway via root Dockerfile (Dockerfile:5 cargo build, CMD ["kabarin"]; .railwayignore present) serves the /api; frontend (React/Vite) on Vercel, frontend/vercel.json:3 rewrites /api/* to the Railway backend. Both parts serve the live app; P1/P2/P4 judged on the backend API (team's own responses) plus vercel.json for headers.

- I1: no -> no (same). gitleaks.json: 0 hits. README.md:126,149,158,180,196 and docs/demo-script.md:11 use KABARIN_PETUGAS_TOKEN=de** for local cargo run (local dev value, README.md:188 tells deployers to choose a secret token); no evidence it is the live token. No password/login hard-coded in frontend/src; no demo email+password in README/docs.
- I13: yes -> no (changed). Old sites re-checked: frontend/src/lib/usePending.ts:21,23 flush().catch(() => undefined) is a best-effort retry; failed items stay in the queue and the pending count is still re-read and shown via .then(upd) (usePending.ts:15-19), and the auto-flush path logs (offlineQueue.ts:138 console.warn). frontend/src/lib/cache.ts:14 swallows a localStorage write failure (best-effort cache write, excluded). cache.ts:22-26 loadSnapshot returns null on parse error, but when stale data is used the Dashboard shows a visible stale banner (pages/Dashboard.tsx:104-106, i18n.ts:48 'Tidak bisa terhubung ke server...'). backend/src/magma.rs:612 let _ = tokio::time::timeout(USGS refresh) is optional enrichment, commented best-effort (magma.rs:611), MAGMA snapshot still stored/served. No swallow hides a failure behind fake/empty data.
- P1: no -> no (same). backend/src/api.rs:25-32 crate::limit::enforce applied via route_layer only to 3 public write routes (/api/hikers/checkin, /api/hikers/{id}/checkout, /api/reports). The rest of the general API (api.rs:35-50: /api/zones, /api/volcanoes, /api/replay, /api/households, /api/sms/inbound, /api/hikers/overdue, etc.) has no limiter; no limit in vercel.json.
- P2: no -> no (same). grep for x-frame/CSP/nosniff/HSTS/referrer-policy/csrf/tower_http/SetResponseHeader in backend/src, backend/Cargo.toml, frontend/vercel.json, frontend/index.html: none. vercel.json has only rewrites (lines 2-5), no headers block.
- P4: yes -> yes (same). Logging: tracing_subscriber initialised backend/src/main.rs:5-9, tracing::info/warn/error used across modules (main.rs:25-29, magma.rs:608). Central error shape: shared ApiError type + err()/internal() helpers backend/src/reports.rs:477-486 (internal() logs via tracing::error! and returns {"error":"internal error"} 500), imported by api.rs:4 and used via map_err(internal) (api.rs 5x, reports.rs 12x); people.rs:110-122 same shape (8x). Consistent {error} JSON responses from the deployed backend.


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. backend/src/reports.rs has 807 code lines and Rust is 54% of own code, so I16 = yes. **Nilai Implementasi: 7 -> 6.**
