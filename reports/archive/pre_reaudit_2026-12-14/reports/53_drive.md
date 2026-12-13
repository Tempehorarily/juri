### tahu bulat dadakan (folder 53_drive)
Type: zip (Drive)   Parts: backend (Fastify/TypeScript, Postgres) + frontend PWA (React/Vite/Leaflet)   Stack: node   Commit: drive/zip (no history)
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13, I18, I20 | P2, P3, P5, P6, P7 | 5 + 5 - 3 = **7** | I13: backend/app.ts:17 `.catch(() => undefined)` drops a failed pack-catalog load with no log (also magma/reports.ts:479, resident-auth.ts:43, :94, packs.ts:105). I18: magma/types.ts:59 and magma/auth.ts:92 hard-code the MAGMA base/login URL. The adapter `baseUrl` option is never wired from env (magma/services.ts). I20: backend/README.md:16 `docker compose up --build backend`. Dockerfile:5 copies only tsconfig.json, but Dockerfile:7 `npm run build` = `tsc -p tsconfig.build.json` (package.json:10), so the build fails and CMD dist/server.js cannot start. P2: app.ts:124-133 security headers + apps/web/vercel.json:17-28 + origin check geolearn-admin.ts:35-37. P3: Fastify JSON schemas app.ts:149-223, geolearn-admin.ts:47-136. P5: 11 test files, 51 cases, about 389 asserts on own dist modules. P6: ci.yml:23-42 runs npm test/build/audit (manual trigger only). P7: app.ts:142 /health. |

Not counted: I6 is UNVERIFIABLE (APP_URL has no scheme). P1 = no (only the push-test throttle, a login-only limit, and an outbound MAGMA budget). P4 = no (central handler app.ts:134-140 logs nothing and the Fastify logger is off).

Flags: PROPRIETARY (Google OAuth via Supabase Auth, Google Fonts, Vercel hosting. Record only.)
UNLISTED: CI auto-trigger is disabled (workflow_dispatch only). The error handler does not log. The Dockerfile also leaves out data/packs. Some same-origin browser fetches have no timeout (packStore.ts:163, App.tsx:202). Non-null `!` in geolearn-admin.ts. The `.agents/` folder is committed. The docs are duplicated.
Strength: Careful backend. MAGMA access is server-side only, with a token store, outbound budget, cache with stale fallback, timeouts and shape-checked parsing. Admin uses scrypt and sessions. Strict input schemas and a solid test suite.
Weakness: The documented Docker run path is broken. The MAGMA URL is not configurable. Some silent catches, and there is no error logging in the central handler.
Confidence: medium-high   Not verified: whether the Docker build really fails (static reading only; tsconfig.build.json is missing from the image context), the deployed app's scheme, and git history (zip).
