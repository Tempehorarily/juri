### Tim Hore (folder 95_ammarzhrn__sigap-magma)
Type: git   Parts: fullstack (single Next.js app)   Stack: Next.js 16 / React 19 / TypeScript, Leaflet, Turf   Commit: 0568ac8 2026-12-14 00:29:02 +0700
Aspect: Implementasi   Row: 95 (live 94)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I16 | P3 | 4 | I13: src/app/api/magma/press-release/route.ts:149-150 (silent catch -> `{items:[]}` 200) shown as "Belum ada rilis ... tersinkronisasi" at src/components/ui/EducationDrawer.tsx:252; same in areas/route.ts:50, volcano-live/route.ts:204. I16: src/components/ui/FloatingCard.tsx 3132 lines (~2897 code), TS 12650/13545 scc code lines. P3: src/app/api/route/route.ts:14-31 coordinate bounds, my-location/route.ts:28, volcano-live/route.ts:143 regex, wms/route.ts:34-36 allowlist. |

Flags: PROPRIETARY (Esri ArcGIS tiles in src/app/api/og/route.tsx:138, Google Fonts via next/font), NO-HISTORY (shallow clone)
Strength: Clean server-side MAGMA proxy with token cache + 65-min login cooldown, timeouts on every outbound call, shape-guarded parsing, per-source status in /api/hazards, 0 osv/gitleaks/semgrep hits, npm audit attached.
Weakness: Several MAGMA proxy routes swallow upstream failures and return empty 200 payloads; one 3k-line UI component; no tests, CI, rate limit, security headers, central error handler or health endpoint.
Confidence: high   Not verified: exact scc code lines per file (scc.json has no per-file data; estimated by counting non-blank non-comment lines); live Vercel settings (no vercel.json in repo); history (shallow).
Unlisted: MAGMA secret sent as login URL query params (magmaClient.ts:152-154); README clone URL owner mismatch; token cache in os.tmpdir() file.


## I12 strict re-audit (14 Dec 2026)
I12 changed no -> yes: public/sw.js:92 service worker explicitly fetch(request) for external map tiles (openstreetmap.org, opentopomap.org, eox.at, arcgisonline.com per isMapTileRequest at :24-31) with no AbortController/timeout; the SW is registered in src/app/layout.tsx:64. Timed server calls: magmaClient.ts:116 fetchWithTimeout, hazardsServer.ts:69, api/route/route.ts:157 AbortSignal.timeout, api/magma/wms/route.ts:79, api/og/route.tsx:144.
**Nilai Implementasi: 4 -> 3.**


## I12 strict re-audit (14 Dec 2026)
I12 changed yes -> no: no: only untimed external call is a tile/asset pass-through (service worker or per-tile map protocol), excluded by the tile ruling; see notes. All other external calls are timed (see the sweep evidence in notes).
**Nilai Implementasi: 3 -> 4.**
