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
