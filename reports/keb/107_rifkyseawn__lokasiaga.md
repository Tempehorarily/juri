### Asli Ini Ijazahnya (folder 107_rifkyseawn__lokasiaga)
Type: git   Parts: fullstack (Next.js + Postgres)   Stack: Next.js 16 / TypeScript, Drizzle ORM, PostgreSQL, MapLibre GL   Commit: fc2a5c4 2026-12-13 23:54:17 +0700
Aspect: Keberlanjutan (row 107, live row 106)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none (K4 UNVERIFIABLE, K5 N/A) | S1 | 6 | S1: docker-compose.yml:2,17,28 (db + seed + web). K1 no: data in Postgres (shelter-store.ts:276-299), photos on compose volume (docker-compose.yml:44) or Supabase Storage. K2 no: src/db/schema.ts:3-101. K3 no: static levels replaced by MAGMA snapshot (national-facilities.ts:226-230), defaults are fallback only. K4: dup_pct 0.6, vendored public/maplibre-gl-worker.js in top, rerun needed (cannot reach 2%). K5 N/A: OSM tiles, MapLibre, Supabase, OSRM, Open-Meteo only. |

Flags: none (no proprietary component; CARTO appears only in the CSP, next.config.ts:16-17)
Strength: one-command compose with Postgres, seed and web, plus a full Drizzle schema.
Weakness: no migrations, no startup config check, MAGMA calls spread over three modules, no CI, dependency bot or monitoring.
Confidence: high   Not verified: K4 rerun without the vendored MapLibre worker (main session); Vercel deploy has no in-repo config (docs only).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Main session 14 Dec 2026: K4 UNVERIFIABLE resolved by rerun without the vendored MapLibre worker; K4 = no.
- Score now: **7** (M: -; P: S1,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.

## Update 14 Dec 2026: Toni's answers Q-A/Q-B
- Main session: S4 no under Toni ruling Q-A.
- Score now: **6** (M: -; P: S1).

## Update 14 Dec 2026: double-scoring reconciliation
- K3 yes: the header shows the hard-coded "Level III Siaga" when the overview fetch fails, and the stale banner stays hidden (page.tsx:2640, ComplianceBanner.tsx:41-44).
- Score now: **5** (M: K3; P: S1).
