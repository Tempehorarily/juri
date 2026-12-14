### PECUT EAI (folder 54_wholabs__HACKATHON_TIMPECUTEAI)
Type: git   Parts: fullstack (Next.js)   Stack: Next.js 16 / React 19 / TS, Prisma + PostgreSQL/PostGIS   Commit: 8ef7c49 2026-12-13 22:54:29 +0700
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D9,D10 | Q1,Q2,Q4,Q7 | 6 | D6: docs/DEPENDENCIES.md:10-35 has no source column (0/12 runtime deps complete); D9: no scan result in any doc; D10: docs/API.md:3+28-29 lists /dashboard under /api/v1 but the route is app/api/dashboard/route.ts (README.md:137 correct), and docs/API.md:219-220 needs an invite code that is never read (.env.example:40); Q1 README.md:53-60; Q2 docs/API.md:41-195 + docs/openapi.yaml; Q4 README.md:246-265; Q7 README.md:142-155 |
Flags: DOC-OUTSIDE-REPO (README.md:290 video, MAGMA_API_ANALYSIS.md:3, FCM_SETUP.md:3)
Strength: Thorough MAGMA usage (16-endpoint table), full own API reference with OpenAPI, accurate install/config steps.
Weakness: Component list lacks a source field, no dependency-scan result, no deploy guide or structure map.
Confidence: medium   Not verified: Q4 is borderline (short numbered flows); D10 rests on two small inaccuracies.
