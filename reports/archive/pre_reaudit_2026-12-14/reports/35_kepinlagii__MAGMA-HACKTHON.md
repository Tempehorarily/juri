### Cidang (folder 35_kepinlagii__MAGMA-HACKTHON)
Type: git   Parts: fullstack (Next.js UI + BFF route handlers)   Stack: Next.js 16 / React 19 / TypeScript, Leaflet, Vitest   Commit: fbe6a38 2026-12-14 00:20:44 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I12,I15,I16 | P3,P5 | 3 | I9: README/DEPLOY/DEPENDENCIES.md have no dependency scan result. I12: src/lib/magma/client.ts:40,65 fetch to MAGMA has no timeout. I15: src/components/magma/MagmaApp.tsx:71 hard-coded volcano data and :346 proximity logic in the UI; the UI never calls /api/* or src/lib. I16: MagmaApp.tsx 1759 lines (about 1679 code lines, about 64% of 2643 TS code lines). P3: nearby/route.ts:12-18 + geo.ts:17-37 bounds on lat/lng/limit. P5: tests/api.test.ts + tests/geo.test.ts, 7 cases, 20 assertions on own code. |

Flags: MOCK-DATA (hard-coded statuses with invented "35 menit lalu" times; labelled "contoh" in detail/sidebar, not on the home hero card, MagmaApp.tsx:666), PROPRIETARY (Vercel; alternative documented in DEPENDENCIES.md)
UNLISTED: UI does not use the BFF, so the MAGMA integration never reaches the screen; duplicate haversine in UI; no caching of MAGMA responses (2-4 calls per request, no-store); app_id/secret_key sent in the login URL query (client.ts:34-36); README mentions package-lock.json that is absent.
Strength: Clean server-side MAGMA client with token cache, typed defensive parsers, consistent error envelope (http.ts) and labelled mock fallback, plus real route tests.
Weakness: The only page is one 1.7k-line component with its own hard-coded data, disconnected from the BFF; no timeouts, logging, CI, or security headers.
Confidence: medium   Not verified: scc per-file code lines (estimated from non-blank lines); I15 is a judgement call (a lib layer exists but the UI bypasses it; without I15 the score would be 4); history not verifiable (single commit).
