### Cyb0x1 - Terbaik (folder 104_midasautos__selamat-api; 104_najwayogi__PANDU)
Type: git (shallow, two owners)   Parts: BE selamat-api (NestJS/TypeORM), FE PANDU (SvelteKit PWA)   Stack: node   Commit: BE 368fc10 2026-12-13 23:51 +0700; FE af93e13 2026-12-13 23:28 +0700
Aspect: Implementasi (row 104, live row 103)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I9,I12 | P3,P5,P7 | 5 | see below |

Mistakes:
- I8: osv (BE package-lock): multer 2.0.2 (GHSA-535w-7cp7-47q4 + 4 more, HIGH) and body-parser 1.20.4 (GHSA-27r3-jxmh-p828, HIGH). Both are runtime transitive dependencies via @nestjs/platform-express/express. glob is dev-only and excluded.
- I9: no dependency scan result in the READMEs or docs/. selamat-api/docs/DAFTAR-DEPENDENSI.md:85-97 only lists `npm ls` and license-checker commands.
- I12: selamat-api/src/magma/magma.service.ts:225 calls `fetch` with no timeout or signal. It is used directly by magma.controller.ts:20-53 (geohazard, ven, vona, var, magma/*). The login fetch at :187 has no timeout either. Only status.service.ts:31 and krb.service.ts:27 wrap it in a Promise.race timeout.

Practices:
- P3: selamat-api/src/main.ts:9 sets a global ValidationPipe (whitelist, 422). Handlers use class-validator DTOs, e.g. magma.controller.ts:41 LocationQueryDto and points.controller.ts:64 CitizenReportDto.
- P5: FE has 11 vitest files with 31 `it` cases and 91 `expect` calls on its own utils and api (e.g. sms.test.ts:8-37). BE test/api.check.ts boots AppModule with a fake MAGMA: about 15 scenarios and 65 assert lines.
- P7: selamat-api/src/app.controller.ts:45 serves GET /api/health.

Neither repo has a deploy config, so P1, P2 and P4 were judged on the runnable backend that is wired up.
- P1 no: only a login lockout (auth.service.ts:251) and a per-IP limit on citizen reports (points.service.ts:256).
- P2 no: no headers, helmet or CSRF guard. There is only a SameSite=strict cookie (auth.controller.ts:120).
- P4 no: the Nest Logger is used, but there is no global exception filter of the team's own.
- P6 no: no CI.

Checked and clean:
- I1: gitleaks 0, and no demo login in the READMEs.
- I3: operator routes use `@Auth('operator')`.
- I4: N/A (no upload route).
- I5: DTO validation.
- I7: the FE calls only its own /api.
- I10: semgrep 0.
- I13: the empty catches are best-effort token/cache I/O. The stale status fallback is shown as "Data kedaluwarsa" in StatusCard.svelte:30.
- I16: largest own file is mock-lapangan.ts at 779 scc code lines.
- I17, I18, I19, I20: clean.

Unlisted:
- GET /api/magma/* (magma.controller.ts:49-53) is an unauthenticated generic proxy to any MAGMA path using the team token. The README admits it has no global 3 s throttle.
- /api/health returns a static `db:true` without checking the database.

Flags: NO-HISTORY
Strength: clean NestJS layering, with DTO validation, cookie sessions, role guards and an end-to-end contract test against a fake MAGMA. The FE has a timeout-wrapped API client and real unit tests.
Weakness: MAGMA proxy calls have no timeout, there are runtime HIGH vulnerabilities (multer, body-parser), and no dependency scan, CI, security headers or general rate limit.
Confidence: high   Not verified: history (shallow clone), I6 (APP_URL written without a scheme), the live deployment setup (no deploy config in the repos).
