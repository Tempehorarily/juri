### Asli Ini Ijazahnya (folder 107_rifkyseawn__lokasiaga)
Type: git (shallow)   Parts: fullstack (Next.js 16 App Router + Postgres/Drizzle)   Stack: node/TypeScript   Commit: fc2a5c4 2026-12-13 23:54:17 +0700
Aspect: Implementasi   Row 107 / live row 106

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I16,I18 | P2,P3,P5,P7 | 6 | I13 src/app/api/media/wms/route.ts:201 -> :212-214 (unreadable PVMBG GetFeatureInfo becomes "no zonation polygon", available:true); also shelters/route.ts:18 -> :37. I16 src/app/page.tsx ~3985 code lines, TS ~92% of own code. I18 src/lib/magma-client.ts:11, magma-extended.ts:17 hard-coded MAGMA base URL; .env.example:5 MAGMA_BASE_URL never read. P2 next.config.ts:5-29 (Vercel deploy) + CSRF auth.ts:238. P3 api-input.ts:94-155 zod in every route. P5 11 vitest files, ~111 cases, ~601 asserts. P7 api/health/route.ts:4. |

Not counted: P1 (rate-limit.ts:7 covers only login, road-signal and zone lookup), P4 (api-input.ts:77 handle() central handler but no logging), P6 (no CI).
Flags: none
UNLISTED: MAGMA_BASE_URL is unused config; prebuild script build_data.py has no Python requirements; one shared rate-limit bucket outside Vercel; filter fallback stamps fetched_at=now.
Strength: Hardened server-side design: zod on every route, size-capped bodies, auth+CSRF+origin on mutations, SSRF allowlist with timeouts, sharp re-encode for uploads, real test suite, security headers, dependency audit in docs.
Weakness: Very large UI files (page.tsx ~4.2k lines), MAGMA base URL hard-coded, no logging in the central handler, and a few silent fallbacks that present a failure as "no data".
Confidence: medium (I18 and I13 are rule applications on borderline items; I16 estimated from non-blank/non-comment count since scc.json has no per-file data)
Not verified: git history (shallow clone); the live Vercel config beyond the repo (no vercel.json); exact scc per-file code count for page.tsx.
