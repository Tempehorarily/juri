### Asli Ini Ijazahnya (folder 107_rifkyseawn__lokasiaga)
Type: git   Parts: fullstack (Next.js app + API routes)   Stack: Next.js 16 / TypeScript, PostgreSQL via Drizzle, MapLibre + OSM   Commit: fc2a5c4 2026-12-13 23:54:17 +0700
Aspect: Keberlanjutan (double scoring, independent run)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K3 | S1 | 5 | K3: src/app/page.tsx:2640 and :2825 `officialSummary.statusText ?? "Level III Siaga"` shown when overview data is absent, no sample/offline label (banner off, page.tsx:470-478, ComplianceBanner.tsx:41-44; only error alert page.tsx:3023-3029). S1: docker-compose.yml:2/15/27 db+seed+web, web DATABASE_URL -> db (:37). |

No: K1 (records in Postgres; photos in object store or compose volume), K2 (src/db/schema.ts:3-101), K4 (CPD dup_pct 0.6, MapLibre worker excluded), K5 N/A (OSM tiles only; CARTO only in CSP; Supabase is open source). S2 (drizzle-kit push, no migration files), S3 (env checked lazily per request, auth.ts:20-25), S4 (src/lib/national-location.ts:12,281 calls MAGMA my-location outside magma-client/magma-extended), S5/S6/S7 (no CI, no dependency bot, no monitoring).

Flags: none (no proprietary runtime components)
Strength: Compose brings up Postgres, schema push + seed and the app in one command; schema in Drizzle; MAGMA cached in DB with labelled simulation mode.
Weakness: Hard-coded Semeru "Level III Siaga" fallback in the main dashboard; no migrations, no startup config check, no CI/dependency bot/monitoring; one MAGMA call outside the client modules.
Confidence: medium   Not verified: live Vercel env (STORAGE_MODE, USE_FIXTURES_FALLBACK); K3 rests on the reading that the red "Gagal memuat data prioritas" alert is not a sample/offline label (if it is, K3 no, score 6). Notes: BORDERLINE-S2-SINGLE.
