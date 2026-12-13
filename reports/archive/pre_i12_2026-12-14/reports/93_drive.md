### Engineer from Merjosari (folder 93_drive)
Type: drive (zip, extracted to jagra-app-main_extracted)   Parts: fullstack Next.js app (BFF route handlers + React UI)   Stack: Next.js 16 / TypeScript / Supabase   Commit: drive/zip
Aspect: Implementasi (row 93, live row 92)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I2,I12,I13,I16 | P3,P4,P7 | 4 | see below |

Mistakes:
- I2: no `.env.example` in the submitted source; README.md:103 says `cp .env.example .env.local`, and .gitignore:33 (`.env*`) excludes it.
- I12: src/app/api/poster/map-tile/route.ts:35 makes a server-side fetch to OSM/ArcGIS tiles with no timeout. All other server calls use `AbortSignal.timeout`.
- I13: src/server/services/overview.service.ts:267 handles only a fulfilled earthquake fetch. A rejected MAGMA call is dropped with no log and no `errors.magma` entry, so `earthquakesCount` (:472) shows as "Gempa MAGMA 0" in overview-view.tsx:435. The same pattern appears at :271 (ground movement) and poster.service.ts:334-337.
- I16: src/features/poster/components/poster-builder-view.tsx has 843 scc code lines. TypeScript is about 92% of the team's code. components/ui/map.tsx (2280 code lines) was excluded as a vendored registry component.

Practices:
- P3: zod schemas are used in the handlers: reports.service.ts:8-24 with :176, my-location/route.ts:7-23, poster/context/route.ts:7-26.
- P4: there is a central handler, `withApiHandler` (src/server/http/handler.ts:271-302). It wraps every API route and gives consistent `apiError` output plus `console.error`. Services also log errors on purpose. The app is deployed on Vercel (README.md:95); there is no vercel.json, so the single Next app counts.
- P7: health check at src/app/api/health/route.ts:5 → health.service.ts:12, with a Supabase reachability check.

Not present: P1 (no rate limit), P2 (no security headers in next.config.ts or the proxy), P5 (no tests), P6 (no CI).

Flags:
- PROPRIETARY: Gemini API, Vercel hosting and an Esri ArcGIS tile fallback. README.md:94-95 documents alternatives for Gemini and Vercel.
- NO-HISTORY: Drive zip.

UNLISTED (no points):
- `GET /api/accounts`, `/api/reports` and `/api/reports/[id]` are public and read through the service-role client, which bypasses RLS. Phones are masked.
- The public one-click demo login lets anyone take the pic_desa or TRC role.
- magma.repository.ts:348 reads `laporan_terakhir` without checking that it exists.

Strength: clean layering (routes → services → repositories). MAGMA is called only from the server, with a DB-locked token cache, a stale-cache fallback and timeouts. Upload validation is strong (MIME type, 2 MB limit, magic bytes, auth).
Weakness: a failed earthquake or ground-movement fetch is silently shown as zero. There is no env template, no tests and no CI, and one UI file is over 800 lines.
Confidence: medium. Not verified: git history (zip); live deploy config (no vercel.json); whether map.tsx is unmodified vendored code.
