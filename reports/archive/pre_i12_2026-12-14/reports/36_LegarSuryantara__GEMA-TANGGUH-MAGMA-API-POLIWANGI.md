### PijarPoliwangi (folder 36_LegarSuryantara__GEMA-TANGGUH-MAGMA-API-POLIWANGI)
Type: git   Parts: FE (React/Vite PWA, root) + BE (Express 5/Knex/MySQL, backend/)   Stack: node   Commit: 8597ce1 2026-12-13 21:10:04 +0700
Aspect: Implementasi (row 36, live row 35)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I13 | P2,P3,P4,P5,P7 | 8 (5 + 5 - 2) | I1: src/components/auth/AuthForm.jsx:33-34 sets the real demo email and password (value redacted, "rela...") for the verified relawan account seeded in backend/database/seeds/01_demo_users.js:7-8. The button is not gated (AuthForm.jsx:110,117). I13: backend/api/controller/report.controller.js:129 `.catch(() => {})`; backend/api/service/destana.service.js:70 and backend/api/controller/resident.controller.js:65 return a fallback with no log; src/state/AppContext.jsx:273 `.catch(() => {})`. P2: backend/app.js:32 helmet(). P3: Joi schemas in the controllers (report.controller.js:47-73, sos.controller.js:28-48). P4: backend/api/middleware/error.middleware.js:14-35, mounted at app.js:55. P5: backend has 302 test cases and 917 assertions, and the frontend has 40 cases and 243 assertions, all on the team's own code. P7: backend/app.js:38 /api/health. |

Not counted: P1 has rate limits only on the auth, report, SOS POST and subscribe routes, with no general limiter. P6 has no CI. I8 has only moderate osv hits (glob and minimatch, dev tooling). I9 is covered by npm-audit-report.txt. All backend MAGMA and push calls have timeouts and typed errors. The upload sits behind verifyToken with MIME and size limits and a sharp re-encode.

Unlisted:
- render.yaml:25 sets DATABASE_SSL_REJECT_UNAUTHORIZED=0 for the deployed DB. Semgrep did not report it, so it is not I10.
- Semgrep reports gcm-no-tag-length at backend/api/helpers/crypto.helper.js:16.
- morgan is a dependency but is never used.
- There are duplicate component folders (home/beranda, context/state).
- The frontend fetch to its own backend has no timeout.
- magma.token.service.js:61 returns null on a decrypt failure and logs nothing.

Flags: CRITICAL-SECURITY (demo login with the verified relawan role hard-coded in client code: AuthForm.jsx:33-34)
Strength: Clean layers (routes, controller, service, database). Careful MAGMA token, quota and timeout handling, Joi validation, a hardened upload, and a large real test suite.
Weakness: A real demo login is hard-coded in the client. Several catches discard errors silently. There is no general API rate limit and no CI.
Confidence: high   Not verified: Whether the demo seed runs in the deployed database (render.yaml does not run the seed). Git history (shallow clone). Runtime behaviour (static review only).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 8 -> 8.** Mistakes now: I1,I13. Practices now: P2,P3,P4,P5,P7. Flags: CRITICAL-SECURITY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Backend (backend/) on Render: render.yaml:5-10 (rootDir: backend, startCommand node app.js). Frontend (/) is static: APP_URL is *.vercel.app, so vercel.json is the frontend deploy config actually used (render.yaml:44-48 also defines a static frontend). P1/P4 judged on backend/app.js; P2 on backend app code and vercel.json.

- I1: yes -> yes (same). src/components/auth/AuthForm.jsx:33-34 fillDemo() hard-codes demo email + password (value 'rela...') for the verified relawan account seeded in backend/database/seeds/01_demo_users.js:7-8 (is_verified true, line ~18). The same working demo logins are also published in README.md:128-129 and backend/README.MD:26-27. gitleaks hits in backend/tests are test fixtures (not I1).
- I13: yes -> yes (same). backend/api/controller/resident.controller.js:65-66 readCachedVolcanoes catch {} returns [] on a DB error with no log; result reaches the API client at resident.controller.js:73-76 (rankResidents(residents, []) -> priority.helper.js:47 falls back to DEFAULT_HAZARD_POINT, so distance/priorityScore are computed against the default Raung point and returned via res.json({ items }) as if real; same at :132-133 and :149-150). Other old sites are not I13: report.controller.js:129 is cleanup of a duplicate upload file; AppContext.jsx:273 is a best-effort cache write (error state shown at :276-277 otherwise); magma.token.service.js:61 tryDecrypt null just triggers a fresh MAGMA login; destana.service.js:70 lookupLocationZones is never called outside its export (dead code).
- P1: no -> no (same). express-rate-limit only on selected routes: auth.routes.js:11, report.routes.js:12, sos.routes.js:11, notification.routes.js:14. No global limiter in backend/app.js:32-55; /api/magma, /api/shelters, /api/residents, /api/logistics, /api/dasbor/summary are unlimited.
- P2: yes -> yes (same). backend/app.js:32 app.use(helmet()) in the Render-deployed backend; vercel.json:10-17 sets X-Content-Type-Options, X-Frame-Options, Referrer-Policy for the Vercel-deployed frontend.
- P4: yes -> yes (same). backend/api/middleware/error.middleware.js:14-35 central errorHandler (consistent {message} JSON, console.error stack at :34) mounted at backend/app.js:55, plus 404 handler at :54; Express ^5.1.0 (backend/package.json:25) forwards async controller errors to it.


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. src/state/AppContext.jsx has 1040 code lines and JSX is 31% of own code, so I16 = yes. **Nilai Implementasi: 8 -> 7.**
