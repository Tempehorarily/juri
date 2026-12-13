### Mesosfer (folder 5_Mesosfer-AI__SIGAP)
Type: git   Parts: backend (Rust/Axum) + frontend (React/TS PWA) + scripts (Python tooling)   Stack: Rust, TypeScript, Python   Commit: 401461c 2026-12-13 23:35:24 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13 | P3,P4,P5,P7 | 8 | I13: frontend/src/api/bffClient.ts:505,571 empty catch on IndexedDB outbox write, then returns queuedOffline:true (a volunteer report can be lost without notice). P3: reports.rs:266-318, sites.rs:103-133 typed serde + bounds. P4: core/error.rs:113-130 AppError IntoResponse + tracing. P5: 219 Rust tests / 1414 asserts, 63 bun tests / 269 expects. P7: routes/health.rs:60 /bff/v1/health |

Checked and not counted: gitleaks 0; MAGMA only server-side (backend/src/magma/*); admin routes behind constant-time X-Admin-Token (reports.rs:225); timeouts on all outbound calls (magma/client.rs:104,705; roads.rs:260; bffClient.ts:93); semgrep innerHTML hits all go through escapeHtml (EvacuationMap.tsx:144); osv CRITICAL certifi is only in scripts/requirements-tools.txt (optional tooling); dependency scan documented in docs/compliance/AUDIT.md; lockfiles Cargo.lock + bun.lock; no junk committed; largest logic files well under the 25% share for I16.
Missing practices: P1 (no inbound rate limit on public POST /reports, /sites), P2 (CSP only on Swagger UI, none in nginx.conf), P6 (no CI).

Flags: none
Unlisted: CorsLayer::permissive on public write endpoints (no credentials); Swagger UI loads from unpkg without SRI; CLAUDE.md agent file in repo.
Strength: Clean layered Rust backend with typed validation, central error handling, timeouts everywhere, and a large real test suite.   Weakness: No CI, no inbound rate limiting or security headers, and silently swallowed IndexedDB errors in the offline report outbox.
Confidence: high   Not verified: git history (shallow clone); runtime behaviour; exact scc per-file code lines (I16 margin is wide).
