### Lihat Kebunku Telyu (folder 47_RanzyahAdinata__ESDM-TaniLereng)
Type: git   Parts: FE (React/Vite) + BE (Express, Vercel serverless)   Stack: JS, Supabase Postgres   Commit: ea3bea5 2026-12-13 18:52:34 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K5 | S2,S4 | 6 | K5: frontend/src/components/SlopeTerrain3D.jsx:24 (Esri World Imagery, unconditional at :171, no alt); S2: supabase/migrations/001_create_users.sql:10, 002_create_tanilereng_tables.sql:12-98, 003_add_avatar_to_users.sql:2; S4: backend/src/services/magmaService.js:122,214 (all MAGMA API calls; routes/magma.js:3 imports it) |

Not mistakes: K1 no (user data in Supabase, workspace.js:143,180,311,350; in-memory Map is a cache only), K2 no (all queried tables in migrations), K3 no (no volcano status literals), K4 no (CPD dup_pct 0.2).
Not practices: S1 (no compose), S3 (env.js defaults, no startup check), S5 (no CI), S6 (no Dependabot/Renovate), S7 (no monitoring).

Flags: PROPRIETARY (Esri/ArcGIS World Imagery: counted)
Strength: versioned SQL migrations for every table and one server-side MAGMA client module.   Weakness: 3D preview hard-wired to Esri imagery with no open alternative; no compose, CI or startup config check.
Confidence: high   Not verified: whether the WMS proxy at backend/src/routes/magma.js:915 (direct fetch via MAGMA_API_BASE, not via fetchMagmaEndpoint) should count against S4; treated as public WMS tiles (ignored).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K5:yes>no.
- Score now: **7** (M: -; P: S2,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
