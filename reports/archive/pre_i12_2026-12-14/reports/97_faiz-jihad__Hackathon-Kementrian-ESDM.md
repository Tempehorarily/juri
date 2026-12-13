### TIM YANG PRODINYA GREEN FLAG ABISSS (folder 97_faiz-jihad__Hackathon-Kementrian-ESDM)
Type: git (shallow)   Parts: fullstack (Nuxt 4 app + Nitro server routes, deployed on Vercel)   Stack: Node / TypeScript / Vue   Commit: 80929af 2026-12-13 23:43:37 +0700
Aspect: Implementasi (row 97, live row 96)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I9,I16 | P3,P5 | 4 | I8: osv zod 4.1.11 GHSA-mrhx-c7xc-m3w5 HIGH, runtime transitive via @vercel/blob -> @vercel/oidc -> @vercel/cli-config (package-lock.json:2889,2963,8660). I9: no dependency scan result in README.md/AGENTS.md. I16: server/utils/aiSimplifier.ts ~1312 code lines, TypeScript >50% of own code. P3: report.get.ts:15, wmsHttp.ts:10 + wms/tile.get.ts:10, telemetry.ts:29-61, edgeTts.ts:177-200. P5: 10 test files, 76 cases, ~753 assertions that import own modules (tests/magma-normalizer.test.mjs:3-11). |

Flags: PROPRIETARY (Microsoft Edge TTS via node-edge-tts, server/utils/edgeTts.ts:2; Esri ArcGIS basemap fallback, server/utils/wmsCache.ts:236; Vercel Blob, server/utils/magmaTokenStore.ts:2), NO-HISTORY (shallow clone)
Strength: a solid server-side MAGMA client: token reuse and a cron refresh guarded by a timing-safe secret, timeouts on every outbound call, schema checks on the MAGMA response, structured redacting logs, a labelled offline/simulation fallback and a large real test suite.
Weakness: no CI, no app-wide security headers, no central error handler, no health route, and an inbound rate limit only on the TTS route. One HIGH transitive vulnerability. A 1.4k-line AI simplifier file. The README is the unchanged Nuxt template.
Confidence: medium (P2 is borderline: nosniff is set only on WMS tile responses, counted as no; the I16 line count was estimated with a non-blank, non-comment filter because scc.json has no per-file data)
Not verified: the live Vercel deployment's headers; whether Vercel project settings add headers or firewall rate limits; that the tests actually pass (not run).
