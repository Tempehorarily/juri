### Langganan Kantin Nyai (folder 69_gitraya1400__KAMASI)
Type: git   Parts: fullstack Next.js app (kamasi/) + offline Python data scripts   Stack: Next.js 16 / React 19 / TypeScript, PostgreSQL+PostGIS, zod, Mapbox GL; Docker   Commit: 4d06252 2026-12-13 23:12 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1, I13, I16 | P2, P3, P5 | 5 | I1: kamasi/README.md:65-78 publishes all demo emails (incl. admin) + default password, hard-coded in src/lib/env.ts:37 and seeded in src/lib/db/seed.ts:607-608. I13: src/lib/pipeline/geoBatch.ts:212 `catch { break; }` with no log, then returns ok:true "Berhasil..." (geoBatch.ts:217-221) via 200 in src/app/api/pipeline/status/route.ts:37-38. I16: src/lib/pipeline/jobs.ts 981 scc code lines. P2: next.config.ts:12-27 security headers + same-origin check auth.ts:236. P3: zod in routes (api/laporan/route.ts:17-28,54). P5: tests/unit, 45 cases / 99 assertions on own code. |

Flags: CRITICAL-SECURITY (published demo login, I1); PROPRIETARY (Mapbox GL JS v3 + Mapbox tiles, documented as proprietary in docs/DEPENDENCIES.md:62-75)
Strength: Clean server-side MAGMA client (token reuse, 1 login/hour claim, quota, circuit breaker, timeouts everywhere), role-guarded routes with zod validation, magic-byte upload checks, real unit tests, dependency scans documented.
Weakness: Demo logins with default password in public README, a 981-line pipeline file, no CI, no central error handler, no general rate limit or health endpoint.
Confidence: medium   Not verified: whether the live Vercel deployment really uses the default demo password (I1 judged from the repo); I13 is borderline (the result count is honest, but the failure is reported as success with no log); live behaviour; history (shallow clone).
UNLISTED: AUTH_SECRET/PHONE_PEPPER hard-coded fallbacks (env.ts:35-36); one-click demo login to any role incl. admin when DEMO_QUICK_LOGIN=true (api/auth/demo/route.ts); COOKIE_SECURE defaults false; volcano list iterated without Array.isArray (jobs.ts:572); empty root package-lock.json.
