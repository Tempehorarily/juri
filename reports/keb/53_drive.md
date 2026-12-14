### tahu bulat dadakan (folder 53_drive)
Type: drive/zip   Parts: backend (Fastify, Vercel + Dockerfile/compose), web (React/Vite PWA, Vercel static)   Stack: Node 22 / TypeScript / PostgreSQL   Commit: drive/zip
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S2,S3,S4 | 9 | S1 compose.yaml:2-29 (backend + postgres:17; db behind profile, BORDERLINE-S1-ONE); S2 backend/migrations/001..007 (001_magma_auth.sql:1, 004_geolearn_admin.sql:6-27), run by magma-auth-cli.ts:22-30 and geolearn-cli.ts:41-44; S3 backend/src/server.ts:14-23 throws on bad mode/port and missing DATABASE_URL/MAGMA_APP_ID in live mode (Dockerfile:19, package.json:10); S4 all MAGMA calls in backend/src/magma/ (auth.ts:92-98, reports.ts:378-396, geoprofile.ts:262-273) |

K1 no: CMS entries, images and admin accounts are in PostgreSQL (geolearn-store.ts:88-90, geolearn-auth.ts:28); resident accounts in Supabase Auth; browser state per-device. K2 no: all queried tables have CREATE TABLE in migrations. K3 no: displayed level comes from the fetched proxy payload (LiveHazardStatusCard.tsx:311-312); fixtures are labelled SIMULASI and dated (fixtures.ts:1-11). K4 no: dup_pct=0.2 (top: apps/web/src/utils/geolearnCsv.ts:204/:321). K5 N/A: OSM tiles, standard Web Push (VAPID), BMKG public feed, Supabase; no proprietary runtime component in own code.
S5 no: ci.yml has workflow_dispatch only, build/test/audit, no artifact or deploy step. S6 no: no Dependabot/Renovate. S7 no: no metrics/tracing/error tracking.

Flags: none (no proprietary component families; Google sign-in runs through Supabase Auth and is optional, resident-auth.ts:10)
Strength: database fully reproducible from seven numbered SQL migrations, and a single MAGMA client folder.
Weakness: no build/deploy pipeline, no dependency bot and no monitoring; compose does not wire the backend to its database by default.
Confidence: medium (S1 is borderline: the db service sits behind a compose profile and is not connected to the backend)
Not verified: whether migrations 006/007 are applied in production (by hand per .env.example); runtime behaviour (static review only).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S1:yes>no.
- Score now: **8** (M: -; P: S2,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
