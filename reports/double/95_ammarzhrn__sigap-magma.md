### Tim Hore (folder 95_ammarzhrn__sigap-magma)
Type: git   Parts: fullstack (single Next.js 16 app, Vercel)   Stack: Node/TypeScript, Next.js App Router, React 19, Leaflet, Turf   Commit: 0568ac8 2026-12-14 00:29:02 +0700
Aspect: Kualitas implementasi teknis (Implementasi)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I16 | P3 | 4 | I13: src/app/api/magma/archives/route.ts:80-93 rejected MAGMA calls dropped with no log, returns `{items: []}` 200 at :155 -> LaporanHubClient.tsx:317-319 "Tidak ada arsip..." (same in press-release/route.ts:149-150, dashboard/route.ts:43-57). I16: FloatingCard.tsx 2897 scc code lines, TS ~99% of own code. P3: my-location/route.ts:28 lat/lng bounds -> 400; route/route.ts:14-34,117-125 coord bounds; volcano-detail/route.ts:190 regex. |

Score: M = 2, P = 1 -> 5 + 1 - 2 = **4**.

Flags: PROPRIETARY (Esri ArcGIS tiles in og/route.tsx:138 with OSM fallback; Google Maps link FloatingCard.tsx:159; no approval documented)
Strength: Clean server-only MAGMA client (magmaClient.ts) with token cache, 1-login/hour guard, timeouts on every outbound call, 401 retry, thorough shape checks; npm audit report attached; lockfile and .env.example present.
Weakness: No tests, no CI, no rate limit, no security headers, no central error handling/logging; several MAGMA proxy routes turn upstream failures into empty 200 lists; 3132-line FloatingCard component.
UNLISTED: MAGMA secret sent as URL query (magmaClient.ts:152-154); public WMS proxy attaches team bearer token for anonymous callers with ACAO *; OG image route renders arbitrary status/severity text from query params; timestamp fallback to now() when upstream date missing.
Confidence: high   Not verified: live deploy config (no vercel.json; Vercel inferred from AGENTS.md); runtime behaviour of Next.js `use cache` with failed MAGMA calls.
