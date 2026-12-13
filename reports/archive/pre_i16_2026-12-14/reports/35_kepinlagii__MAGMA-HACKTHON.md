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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 3 -> 3.** Mistakes now: I9,I12,I15,I16. Practices now: P3,P5. Flags: MOCK-DATA;PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Single Next.js part at repo root deployed on Vercel (DEPLOY.md:26 'Deploy ke Vercel', DEPLOY.md:33 import repo into Vercel; .vercelignore present; app URL magma-loka.vercel.app). No vercel.json.

- I1: no -> no (same). gitleaks.json []; .env.example has empty MAGMA_* values; grep password/demo/email in *.md and src: no credentials or demo login (only .env.example:9 comment mentioning 'email panitia'); no hard-coded login in client code
- I13: no -> no (same). client.ts:41,69 catch -> re-throw ApiFailure (502); route catches (ven/route.ts:32-39, [id]/route.ts:66-75, nearby/route.ts:54-58) fall back to mock data but label it source:'MOCK' with note 'API MAGMA gagal (code); data contoh ditampilkan' - visible, not hidden; outer catches return fail() error status (http.ts:9-20); MagmaApp.tsx:1483 shows error state 'Alamat belum bisa dimuat'; PwaRegister.tsx:11 SW registration and MagmaApp.tsx:1543 audio beep are best-effort UI side work
- P1: no -> no (same). no middleware.ts, no vercel.json, no rate-limit code in src/app/api/* or src/lib
- P2: no -> no (same). next.config.ts:3-8 sets no headers(); no middleware; no vercel.json headers; no CSRF (GET-only routes)
- P4: no -> no (same). central error helper fail() at src/lib/magma/http.ts:9-20 used by all routes, but no logging at all: grep console./logger in src returns nothing
