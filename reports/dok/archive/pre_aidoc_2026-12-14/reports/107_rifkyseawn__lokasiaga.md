### Asli Ini Ijazahnya (folder 107_rifkyseawn__lokasiaga)
Type: git   Parts: fullstack (Next.js + PostgreSQL)   Stack: Next.js 16 / TypeScript / Drizzle / Python pre-build   Commit: fc2a5c4 2026-12-13 23:54:17 +0700
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D10,D11 | Q1,Q3,Q4,Q7 | 6 | D6 LICENSES.md:101-118 (no source column, 0/13 runtime deps complete); D10 README.md:146 claims HSTS in next.config.ts, not in next.config.ts:5-21; D11 AI_USAGE_LOG.md:79 refers to missing src/lib/national-hotspot-facilities.ts; Q1 README.md:62-79; Q3 docs/deploy-sprint7.md:10-18; Q4 README.md:29; Q7 README.md:167-173 |
Flags: none
Strength: Full README covering problem, features, the MAGMA endpoints, an architecture diagram, local + Docker run steps, an env template, and a Vercel/Supabase deploy guide.
Weakness: The component table has no source column. README claims an HSTS header the config does not set. One stale file reference.
Confidence: high   Not verified: the 134-test count (it.each expansions not counted statically); data counts (69 volcanoes, 354 facilities).
