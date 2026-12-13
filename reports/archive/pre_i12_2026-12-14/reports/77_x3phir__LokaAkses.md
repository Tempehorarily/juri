### kidwuzhere (folder 77_x3phir__LokaAkses)
Type: git   Parts: fullstack (Next.js App Router + Supabase, Vercel)   Stack: node/TypeScript   Commit: 6d1c545 2026-12-13 23:37:23 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I16,I20 | P2,P3,P5,P7 | 6 | I13 lib/inspections.ts:80 silent catch -> return [] :93 -> app/api/inspections/route.ts:26 200 with empty rows; I16 components/map-view.tsx 1335 scc code lines (TS 77% of own code); I20 package.json check:ui/build:ui -> ui-kit/check.mjs:7, ui-kit/build.mjs:43 read index.html that is not in the repo; P2 CSRF origin guard lib/api.ts:20-23 applied via authorize(request) in mutating routes; P3 zod lib/validation.ts used in app/api/reports/route.ts:79 etc.; P5 tests/logic.test.ts 11 cases / 52 asserts on own lib code; P7 app/api/health/route.ts:7 |

Flags: PROPRIETARY (Esri ArcGIS Online basemaps, opt-in, documented in docs/COMPONENTS.md:97), NO-HISTORY
Strength: Careful server-only MAGMA integration (token reuse, 1 login/h floor, >=3 s gap, 401/429 handling, timeouts everywhere, shape-checked normalisation), auth/role checks and zod validation on every route, Supabase RLS.
Weakness: No server-side logging at all (central handler hides unknown errors), inspection storage silently falls back to empty data, one 1335-line map component, broken prototype scripts.
Confidence: medium   Not verified: runtime behaviour; history (shallow clone); I20 is borderline (only prototype tooling scripts break, the app's dev/build/start resolve); Supabase RLS policies only skimmed.
UNLISTED: central handler lib/api.ts:15-16 returns 500 without logging; JSON-blob read-modify-write storage for inspections (race-prone); 2.4 MB "public/download (1).png".
