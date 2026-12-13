### jozzzjizzz (folder 33_drive)
Type: zip (Drive folder; source-code.zip includes .git)   Parts: backend (Node/Express/TS), frontend (React/Vite PWA), packages/contracts, infra (nginx/systemd)   Stack: node   Commit: 3bedfc0 2026-12-13 18:19:55 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I18 | P1,P2,P3,P5,P6,P7 | 8 (5 + 5 - 2) | I13: backend/src/magma/upstream-client.ts:241 `.catch(() => {})` (also :110), storage/response-cache.ts:218 silent `return null`; I18: upstream-client.ts:14-15 MAGMA base URL constant, no override. P1: app.ts:114-120 + middleware/admission.ts (120 req/10 s, 32 concurrent, 429); P2: app.ts:75 helmet(); P3: routes/magma.ts:13-28 zod, safeParse :84/:132; P5: backend 207 cases/427 asserts, frontend 156 cases/348 expects; P6: .github/workflows/ci.yml:41 -> verify-workspace.sh (lint, test, audit); P7: app.ts:88 /api/health. P4 no: central handler errors.ts:40 logs nothing, nginx access_log off. |

Flags: PROPRIETARY (Cloudflare Tunnel hosted ingress; open-source alternative described in docs/third-party-components.md)
Strength: Clean layering (routes / cached / live / upstream clients, zod-validated MAGMA responses, persistent quota gate, timeouts, size cap) with a large real test suite and CI running lint, tests and npm audit.
Weakness: Errors are mostly silent: some catches discard errors, the central handler and nginx do not log, and the MAGMA base URL cannot be configured.
Confidence: high   Not verified: whether tests pass (not run); CI result (link only); the Drive-root gitleaks .log files were treated as scan evidence, not I17 junk (juror may decide otherwise). Unlisted: global (not per-client) rate limit, applied only in live mode; absolute /home paths in systemd units.


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 8 -> 9.** Mistakes now: I18. Practices now: P1,P2,P3,P5,P6,P7. Flags: PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: backend (Express) behind nginx + Cloudflare Tunnel via systemd: infra/systemd/evakuaksi-backend.service:20 Environment=MAGMA_MODE=live, :29 ExecStart node backend/dist/server.js; frontend static served by nginx (infra/nginx/evakuaksi.conf). Paths relative to JOZZZJIZZZ_EvakuAksi_extracted/JOZZZJIZZZ_EvakuAksi/source-code_extracted/evakuaksi

- I1: no -> no (same). gitleaks.json empty; no login in the app (no auth routes); scripts/magma-login.mjs:40-42 reads MAGMA_APP_ID/MAGMA_SECRET_KEY/MAGMA_BASE_URL from env; MAGMA token read from a 0600 file outside the repo; only 'synthetic-*' tokens in tests; no demo email/password in README/docs
- I13: yes -> no (changed). upstream-client.ts:110 reader.cancel().catch and :241 response.body.cancel().catch are stream cleanup (the error path still throws UpstreamError / maps status); storage/response-cache.ts:218 catch returns null = cache miss, cached-client.ts refresh() then loads live and live-client.ts:198/273/342 mapFailure returns an 'unavailable' envelope with error code (frontend shows error, DisastersPage.tsx:266); frontend/src/services/pwa/register.ts:135,139 service-worker update() is best-effort; DashboardPage.tsx:91 sets storageError(true) (visible). No catch hands the user empty/fake data as real
- P1: yes -> yes (same). backend/src/app.ts:112-120 app.use('/api', createAdmissionControl()) when liveMode; live mode set in deploy unit infra/systemd/evakuaksi-backend.service:20; middleware/admission.ts:11-16 120 req/10 s + 32 concurrent, :74 429 response; covers all /api routes (global, not per client)
- P2: yes -> yes (same). backend/src/app.ts:75 app.use(helmet()) (explicit security headers in app code of the deployed backend), :71 disable x-powered-by, :77-85 Cache-Control no-store on /api
- P4: no -> no (same). central handler exists (backend/src/middleware/errors.ts:40-57, registered app.ts:142-143) with consistent envelope, but it discards the error without logging; no request logging (nginx access_log off infra/nginx/evakuaksi.conf:27, error_log /dev/null :7); console use only for lifecycle messages (server.ts:41,146-156) and a few cleanup/quarantine failures (upstream-client.ts:158, live-runtime.ts:234); upstream/request failures are never logged


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. JOZZZJIZZZ_EvakuAksi_extracted/JOZZZJIZZZ_EvakuAksi/source-code_extracted/evakuaksi/frontend/src/features/preparedness/PreparednessPage.tsx has 941 code lines and TypeScript is 85% of own code, so I16 = yes. **Nilai Implementasi: 9 -> 8.**
