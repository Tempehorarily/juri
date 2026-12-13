### Lihat Kebunku Telyu (folder 47_RanzyahAdinata__ESDM-TaniLereng)
Type: git   Parts: FE (React/Vite) + BE (Express, Vercel serverless)   Stack: node   Commit: ea3bea5 2026-12-13 18:52:34 +0700
Aspect: Implementasi (double-scoring run)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I9,I12,I13,I16 | P1,P2,P3,P7 | 5 + 4 - 5 = **4** | I1 README.md:192 working demo login for live app; I9 docs/COMPLIANCE_CHECKLIST.md:17 npm audit result not attached; I12 magmaService.js:122/:214, magma.js:109/:915/:1035 fetch without timeout; I13 magma.js:800 swallowed MAGMA errors -> magma.js:805-814 returns 200 empty reports labelled MAGMA/now; I16 BerandaPage.jsx ~1450 code lines, JSX ~77% of own code. P1 app.js:49 apiRateLimiter on /api; P2 app.js:19 helmet; P3 zod safeParse (workspace.js:134, auth.js:125, magma.js:189); P7 health.js:7 /api/health. Deploy config: vercel.json (backend entrypoint src/app.js). |

Flags: CRITICAL-SECURITY (demo login published in README.md:192), NO-HISTORY
Strength: Clean backend proxy for MAGMA with token reuse, two-level cache with stale marking, zod validation everywhere, helmet + global rate limit, WMS allowlist.
Weakness: Large page components, no tests/CI, no outbound timeouts on MAGMA calls, and /api/laporan hides MAGMA failures as an empty report list.
Confidence: medium (I13 and I16 are clear; I15 borderline, judged no because service layers exist)
Not verified: git history (shallow); DB constraints/RLS for the possible upsert IDOR (UNLISTED); whether the README demo login still works.
UNLISTED: possible cross-user overwrite via upsert onConflict id with service-role client (workspace.js:181, :351); MAGMA secret sent in URL query (magmaService.js:117-122); README env names MAGMA_EMAIL/MAGMA_PASSWORD do not match code; frontend sync failures silently ignored (WorkspaceContext.jsx:453 etc.).
