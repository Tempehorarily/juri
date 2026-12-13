### PECUT EAI (folder 54_wholabs__HACKATHON_TIMPECUTEAI)
Type: git (shallow)   Parts: fullstack (Next.js app + API routes)   Stack: Next.js 16, React 19, TypeScript, Prisma/PostgreSQL+PostGIS, zod, Leaflet, FCM   Commit: 8ef7c49 2026-12-13 22:54:29 +0700
Aspect: Implementasi (row 54, live row 53)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I9,I15,I16,I17 | P2,P3,P5 | 3 (5 + 3 - 5) | see below |

Mistakes:
- I1: `.env` is git-tracked: `.env:3-4` real MAGMA App ID / Secret Key (JWT), `.env:18` FCM service-account private key, `.env:19` Firebase API key, `.env:5,6,11` secrets, `.env:27,29` demo passwords (values not copied). Root cause: `.gitignore` ignores `/env`, not `.env`.
- I9: README.md and docs/DEPENDENCIES.md give a licence inventory but no dependency scan result.
- I15: lib/kentong-api.ts (2592 lines) is the route dispatcher (`handleGet` :933, `handlePost` :1504, `handlePatch` :2113) with Prisma CRUD and business rules inline in each path branch (e.g. :1669-1725, :1780-1822). Separate services exist only for MAGMA, auth and notifications.
- I16: app/components/kentong/agency-feature-screen.tsx has 5369 lines (about 5218 code lines), about 32% of 16260 TypeScript code lines.
- I17: `.vscode/mcp.json` is committed (an IDE folder that holds a Figma MCP config; borderline). `loading screen.mp4` is not junk: it is read by app/api/startup-loading-video/route.ts:5.

Practices:
- P2: next.config.ts:4-22 sets nosniff, X-Frame-Options DENY, Referrer-Policy, Permissions-Policy and HSTS. A same-origin CSRF guard runs on non-GET requests at lib/kentong-api.ts:2568.
- P3: zod `parseJson` (lib/api-utils.ts:3-80, 1 MB cap) is used by all write handlers.
- P5: 5 test files with 25 node:test cases and 86 asserts against own modules (magma, auth register route, api-utils, warehouse, report-upload).
- Not met: P1 (login-only limit, lib/auth.ts:145), P4 (no central error handler), P6 (no CI), P7 (no health route).

Flags: CRITICAL-SECURITY (committed real MAGMA secret and FCM private key in `.env`); PROPRIETARY (Firebase Cloud Messaging, optional, acknowledged in docs/DEPENDENCIES.md, no approval documented)
Unlisted:
- semgrep gcm-no-tag-length at lib/magma/crypto.ts:38.
- Unauthenticated GET /api/v1/magma/location (lib/kentong-api.ts:937) proxies MAGMA per request and uses up the app's MAGMA budget.
- Unused Stitch HTML mockups are committed (app/stitch_design_prompt_kentong_mobile/, 4580 lines).
- AGENTS.md is the Next.js auto-generated agent block, not aimed at graders, so no PROMPT-INJECTION flag.

Strength: Server-side MAGMA client is solid: encrypted cached token with a 1-hour login cooldown, a request reservation throttle, 15 s timeouts, zod-checked responses, per-endpoint failure recording and a sync lock. All mutating routes have role checks and zod validation, and uploads are checked by magic bytes and size.
Weakness: The real MAGMA credentials and the FCM private key are committed in `.env`. There is a 5.4k-line UI component and a 2.6k-line route dispatcher with inline data logic, and no CI, health route or central error handler.
Confidence: medium. I15 is a judgement call, because partial service modules exist. I17 rests only on `.vscode/mcp.json`; if the juror treats it as AI-tool config, the score becomes 4.
Not verified: git history (shallow clone). Per-file scc code lines (scc.json has no per-file data, so I counted non-blank, non-comment lines). Runtime behaviour (static review only).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 3 -> 3.** Mistakes now: I1,I9,I15,I16,I17. Practices now: P2,P3,P5. Flags: CRITICAL-SECURITY,PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: no deploy config (no vercel.json/railway.json/render.yaml/netlify.toml/fly.toml/Procfile/Dockerfile/compose tracked; README only covers 'npm run db:deploy' and a scheduler note at README.md:130). Single Next.js fullstack app at repo root, so that part counts.

- I1: yes -> yes (same). .env is git-tracked (git ls-files lists .env). .env:4 MAGMA secret key (eyJh...), .env:5 token encryption key, .env:6 and .env:11 sync secrets, .env:18 FCM service-account private key (---...), .env:27/.env:29 demo account passwords (demo...). Server secrets and a private key, not public-by-design keys. (.env:19 Firebase web API key alone would not count.)
- I13: no -> no (same). Read every catch in app/ and lib/. Server: lib/kentong-api.ts:809 and :986 return 503 with message; :1813 conflict or rethrow; :124 and lib/api-utils.ts:87 are URL validation returning false (reject); lib/ai-assistant.ts:68/188/206 return 503/502; lib/magma/sync.ts:221/284 record error in DB; app/api/cron/magma/route.ts:36 and cron/notifications/route.ts:25 return 502; app/api/dashboard/route.ts:78 console.error + error response; lib/magma/client.ts:141 token-format fallback (uses configured token, not data). Client: fetchJson JSON-parse catches rethrow (citizen-feature-screen.tsx:169, agency-feature-screen.tsx:305, auth-screen.tsx:88); data loaders set visible error state (home-screen.tsx:384/404, citizen-feature-screen.tsx:220, agency-feature-screen.tsx:336, dashboard.tsx:297); map load catches show error (disaster-map.tsx:196, agency-feature-screen.tsx:557); home-screen.tsx:295 .json().catch(()=>({})) only on an already-failed logout, then throws visible error; startup-loading-screen.tsx:31 is video autoplay (best-effort). No swallow that serves empty/fake data.
- P1: no -> no (same). Only login limit: lib/auth.ts:145 checkLoginRateLimit used at app/api/v1/auth/login/route.ts:29. lib/magma/rate-limit.ts is outbound MAGMA throttling. General API dispatcher app/api/v1/[...path]/route.ts -> lib/kentong-api.ts:2564 has no limit.
- P2: yes -> yes (same). next.config.ts:4-22 headers() sets X-Content-Type-Options, X-Frame-Options DENY, Referrer-Policy, Permissions-Policy (+HSTS in production) for '/:path*' in the deployed Next app; CSRF same-origin guard on non-GET at lib/kentong-api.ts:2568-2570 (isSameOriginRequest lib/api-utils.ts:82-90).
- P4: no -> no (same). No central error handler: app/api/v1/[...path]/route.ts:6-10 dispatch and lib/kentong-api.ts:2564-2576 handleKentongApi have no try/catch; no app/error or instrumentation file; only logging is a single console.error at app/api/dashboard/route.ts:79; no logger.
