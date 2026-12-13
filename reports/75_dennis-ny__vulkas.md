### Nomor Model: BS154 (folder 75_dennis-ny__vulkas)
Type: git   Parts: api (Bun/Hono/Prisma), web (Astro/React), shared, mobile (Capacitor wrapper)   Stack: node/TypeScript   Commit: db974d7 2026-12-13 23:32:46 +0700
Aspect: Implementasi (row 75, live row 74)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I9,I12,I16,I17 | P1,P2,P3,P5,P7 | 5 | see below |

Mistakes:
- I8: osv on bun.lock: astro 5.18.2 has GHSA-26w7-cxv4-gfx2 (CRITICAL; a direct dependency in apps/web) and zod 3.25.76 has a high-severity issue (direct in apps/api). sharp, effect and deepmerge-ts have high-severity issues (transitive).
- I9: docs/tech_stack_dan_container.md:209-210 only says that an audit will be run. No scan result is attached.
- I12: push/fcm.ts:113 and :176 (FCM OAuth and send) call fetch with no timeout. The web-push call at push/vapid.ts:346 has no timeout either. The MAGMA, LLM, DEM and Open-Meteo calls all have timeouts.
- I16: apps/api/src/routes/operator/pic-store.ts has 2088 lines (about 1956 code lines). TypeScript makes up about 85% of the code.
- I17: a built APK is committed at apps/web/public/vulkas.apk (about 4.9 MB). The .gitignore deliberately un-ignores it.

Practices (deploy = .github/workflows/deploy-dev.yml, which runs compose.prod.yaml and compose.traefik.yaml):
- P1: createRateLimiter is applied in public/risk.ts:125, circles/routes.ts:193-210, operator/pic.ts:186, pic-ops.ts:351 and public/recommendations.ts:36.
- P2: app.ts:43 applies securityHeaders() and app.ts:44 applies the CSRF origin guard. The Caddyfile:9-13 headers are in the prod gateway image.
- P3: zod validation at circles/state-routes.ts:496 (zValidator) and public/risk.ts:156.
- P5: 33 test files with 184 cases and 1601 expect() calls on the team's own modules.
- P7: app.ts:46 /api/health, used by the compose healthcheck and the deploy workflow.

Not counted:
- P4: there is no app-level onError. Only the volcano3d sub-router has one (volcano3d/routes.ts:25).
- P6: the CI only deploys. It has no test or lint step.

Flags: PROPRIETARY (Firebase Cloud Messaging for the Android push, which is optional with VAPID as the alternative; the optional Gemini LLM; Esri imagery tiles)
Strength: Hardened MAGMA client: server-only, timeouts, 429/401 handling, login cooldown, budget. Also rate limiting, CSRF guard, zod validation and a large real test suite.
Weakness: Committed APK, vulnerable astro/zod versions with no scan in the docs, very large store files, no central error handler, push calls with no timeout.
Confidence: medium. I12 rests only on the optional FCM/web-push calls. The I13 "no" for use-volcano-catalog.ts:17 treats the summit markers as optional enrichment, which is borderline.
Not verified: exact per-file scc code lines (scc.json has no per-file data, so this is a grep estimate). Runtime behaviour and the live deployment were not checked.
