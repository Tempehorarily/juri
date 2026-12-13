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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 8 -> 8.** Mistakes now: I13. Practices now: P3,P4,P5,P7. Flags: none. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: docker-compose.yml (README.md:62 'docker compose up -d --build --wait'): service frontend = nginx (frontend/Dockerfile, frontend/nginx.conf) proxying /bff and /packs to service backend = Rust Axum (backend/Dockerfile:44 ENTRYPOINT sigap-rute-bff). Both parts serve the live app; the team's own API is the backend behind nginx.

- I1: no -> no (same). reports/tool_output/5_Mesosfer-AI__SIGAP/gitleaks.json = []; backend/.env.example:9-10,14,19 MAGMA_APP_ID/MAGMA_SECRET_KEY/DATABASE_URL/REPORT_ADMIN_TOKEN empty; grep of tracked non-data files for password/secret/api key/private key/demo login: only test fixtures (settings.rs:170,218, auth.rs:696, client.rs:959, test_mock.rs:52, scheduler.rs:178 inside tests) and docs prose; no demo login in README/docs; no hard-coded login in frontend
- I13: yes -> yes (same). frontend/src/api/bffClient.ts:570-573 empty catch ('Ignore IndexedDB error') on the outbox write after the POST fails with a network/5xx error, then :575-579 returns queuedOffline:true; same pattern :504-507 then :509-514 when offline. This reaches the user at frontend/src/App.tsx:1441-1444: a 'success' banner 'Laporan disimpan ke antrean offline IndexedDB' although the report was neither sent nor stored, so the volunteer report is lost silently with a fake success state. Not I13: bffClient.ts:295-298 and :537-540 (cache/outbox write after success, best-effort, result unchanged), :556-559 (followed by throw err), App.tsx:473/479/503/611, volcanoCatalog.ts:31/45/93/111 (cache reads/writes), disasterAlert.ts:145 and posko/lan.ts:48 (closing streams), App.tsx:1370 (fresh snapshot optional during pack download, existing snapshot kept), backend volcanoes.rs:144 let _ cache write.
- P1: no -> no (same). backend/src/routes/mod.rs:26-94 router layers only CompressionLayer, CorsLayer::permissive, TraceLayer; no governor/tower limiter in backend/src or Cargo.toml; frontend/nginx.conf:1-54 (the deployed proxy) has no limit_req. routes/roads.rs:196-215 Overpass lock/pending key is outbound throttling for OSM imports, not an inbound limit. Public POST /bff/v1/reports and /bff/v1/sites unlimited.
- P2: no -> no (same). frontend/nginx.conf:20-53 sets only Cache-Control (:40,46,51) and server_tokens off (:11), no X-Frame-Options/CSP/nosniff/HSTS; backend routes/mod.rs adds no header layer; only routes/swagger.rs sets CSP on the Swagger UI page, not on the app's own responses; no CSRF guard.
- P4: yes -> yes (same). deployed backend: central handler backend/src/core/error.rs:113-136 impl IntoResponse for AppError logs every error via tracing (error!/warn! :118-130) and returns a consistent ErrorBody {error, code, retry_after_secs}; tracing subscriber backend/src/main.rs:55-62 init_tracing; request logging TraceLayer backend/src/routes/mod.rs:94.


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. backend/src/hazard/snapshot.rs has 3104 code lines and Rust is 55% of own code, so I16 = yes. **Nilai Implementasi: 8 -> 7.**
