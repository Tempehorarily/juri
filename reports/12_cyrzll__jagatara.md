### Jawaban Anda (folder 12_cyrzll__jagatara)
Type: git   Parts: api (Bun+Hono+Drizzle/MariaDB) / apps (React+Vite+Capacitor, Java Android service) / landing-page (Astro)   Stack: node/TypeScript, JS/JSX, Java   Commit: 7fb541f 2026-12-13 14:26:40 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I3,I9,I12,I13,I17 | P1,P3,P4,P5,P6,P7 | 5 (5 + 5 - 5) | I3: routes/magma.route.ts:85 POST /api/integrations/magma/sync and modules/simulations/route.ts POST/DELETE /api/simulasi have no auth. I9: README/docs have no dependency scan result. I12: modules/notifications/fcm.ts:81,151 and apps/src/lib/api.js:50 fetch with no timeout. I13: family/repository.ts:101, family/service.ts:224,319,363, locations/service.ts:134 `.catch(() => {})`. I17: .vscode/ and landing-page/.vscode/ committed. P1 rate-limit.ts on auth/users routes; P3 zod validate() on routes; P4 logger.ts + error-handler.ts wired in app.ts:69,133; P5 176 cases/~1386 expects; P6 build-app.yml:116-147 test+lint; P7 /api/health with DB check |

Flags: CRITICAL-SECURITY (unauthenticated /api/simulasi can push simulated disaster alerts to any user by email and delete data; unauthenticated MAGMA sync trigger), PROPRIETARY (Firebase FCM optional, CARTO key basemap, Esri tiles, GSAP licence), NO-HISTORY
UNLISTED: CORS reflects any origin with credentials:true by default (middleware/cors.ts:78-88, no cookie auth); sync trigger has no cooldown; WMS proxy forwards raw query; rate limiter trusts X-Forwarded-For.
Strength: Clean layered backend (route/controller/service/repository), server-side MAGMA client with token store, timeouts, retries, Retry-After and zod validation of every upstream response; large real test suite and CI.
Weakness: Admin-like simulation and sync endpoints left open without authentication; several silent `.catch(() => {})` in the family/notification flow.
Confidence: medium (I12 rests on optional FCM calls and the client fetch; I17 is only small .vscode files; I10 CORS judged no)   Not verified: deployed CORS_ORIGIN value, runtime behaviour, git history (shallow).


**Ruling 14 Dec:** P1 needs a rate limit on the general API; this team limits only some endpoints. Practices P3,P4,P5,P6,P7. **Score 5** (was 5).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 5 -> 5.** Mistakes now: I3,I9,I12,I13,I17. Practices now: P3,P4,P5,P6,P7. Flags: CRITICAL-SECURITY,PROPRIETARY,NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: api/ (Bun+Hono, PM2 'api') and apps/ (Vite web, PM2 'vite-app') on a VPS: .github/workflows/deploy.yml:213-214 job 'Pull, Rebuild & Restart PM2 (api & vite-app) on VPS', :321-324 api (bun run db:migrate + pm2 reload), :327-334 apps build + pm2 reload. landing-page/ is not deployed by this workflow. API entry: api/src/app.ts createApp().

- I1: no -> no (same). gitleaks: only 2 hits at api/src/__tests__/ws-notifications.test.ts:85,97 (RFC 6455 sample Sec-WebSocket-Key nonce, test fixture). No .env committed. api/src/db/seed.ts:12-17 has a local seed account (warg...@ / password jaga[REDACTED]) used by `bun run db:seed` in README.md:120 local-setup steps (docs/TASKS.md:161 calls it 'akun user contoh'); deploy.yml:323 runs only db:migrate, never db:seed, and the account is not published as a demo login for the live app -> treated as a local seed fixture, not I1 (borderline, noted). No client-side hard-coded login found in apps/ or Android.
- I13: yes -> yes (same). Catch: apps/src/features/dashboard/HomePage.jsx:110-113 getLocationAwarenessRequest(primaryLocation.lat,lng).catch(() => null) (calls own /api/locations/awareness, which proxies MAGMA via api/src/integrations/magma/sync.service.ts:1374 and throws on MAGMA failure; no log, no error state). Reaches user: HomePage.jsx:148 highDanger = isHighDangerZone(data?.awareness) -> apps/src/features/emergency/emergency.constants.js:41 returns false for null -> HomePage.jsx:337 <EmergencySosCard highDanger={highDanger}/> -> EmergencySosCard.jsx:25-31 the 'Zona Bahaya Tinggi' warning is silently omitted, i.e. a MAGMA hazard-check failure is shown as 'not in a high-danger zone'. Same pattern: HomePage.jsx:93 getLocationsRequest().catch(() => []) -> primaryLocation null -> HomePage.jsx:315-318 shows 'Aktifkan GPS atau pilih lokasi manual' as if the user had no saved location. Old sites are NOT I13 under the new rule: api family/repository.ts:101,246 and map/family-shares.ts:42 purgeExpiredFamilyLocationShares (cleanup); family/service.ts:224,319,363 and locations/service.ts:134 (best-effort family push notifications); locations/service.ts:90-92 and magma.route.ts:132 (optional admin-area name enrichment).
- P1: no -> no (same). api/src/middleware/rate-limit.ts createRateLimiter applied only in api/src/modules/auth/route.ts:34-59 (register/login/refresh/logout) and api/src/modules/users/route.ts:25-53 (sensitive user routes). api/src/app.ts:69-131 mounts no limiter on volcanoes, disasters, map, locations, alerts, dashboard, integrations etc. Login/sensitive-only does not count.
- P2: no -> no (same). No secureHeaders/helmet/CSP/HSTS/X-Frame/CSRF in api/ or apps/ (grep, excluding tests). Only X-Content-Type-Options on the avatar file response api/src/app.ts:101. CORS middleware (app.ts:70) is not a security-header practice. No headers in deploy config (deploy.yml is SSH+PM2 only).
- P4: yes -> yes (same). Logging: api/src/middleware/logger.ts:70-120 request logger (request id, method, path, status, duration; console.error/warn/log by status, captured by PM2) wired api/src/app.ts:69. Central handler: api/src/middleware/error-handler.ts:29-71 globalErrorHandler (AppError/ZodError/HTTPException/SyntaxError -> sendError; unhandled logged with request id at :55-60) and notFoundHandler :73-79, wired api/src/app.ts:133-134. Deployed part = api/.


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. api/src/integrations/magma/sync.service.ts has 1501 code lines and TypeScript is 44% of own code, so I16 = yes. **Nilai Implementasi: 5 -> 4.**
