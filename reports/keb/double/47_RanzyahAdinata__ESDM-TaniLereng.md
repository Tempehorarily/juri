### Lihat Kebunku Telyu (folder 47_RanzyahAdinata__ESDM-TaniLereng)
Type: git   Parts: FE (React/Vite) + BE (Express, Vercel serverless) + Supabase Postgres   Stack: Node.js, React 19, Leaflet, MapLibre GL, supabase-js   Commit: ea3bea5 2026-12-13 18:52:34 +0700
Aspect: Keberlanjutan (independent double scoring)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2,S4 | 7 | S2: supabase/migrations/001_create_users.sql:10, 002_create_tanilereng_tables.sql:12-98, 003_add_avatar_to_users.sql:1; S4: backend/src/services/magmaService.js:122,214 (fetchMagmaEndpoint), used by backend/src/routes/magma.js:434-834; WMS proxy magma.js:914 ignored (R3) |

Mistakes checked: K1 no (all records in Supabase: routes/workspace.js:143-350, routes/auth.js:142; in-memory Map cacheService.js:9 is a cache). K2 no (every queried table created in supabase/migrations). K3 no (no status/level literals; zone from fetchMagmaZone, WorkspaceContext.jsx:298; presets have last_zona: null). K4 no (CPD dup_pct 0.2, own admin.js:15/auth.js:14). K5 no (Esri World Imagery, SlopeTerrain3D.jsx:24, cleared by OSM tiles in the app, SlopeMap.jsx:63).
Practices not earned: S1 (no compose), S3 (env.js defaults only, checks only at request time), S5 (no CI), S6 (no Dependabot/Renovate), S7 (no metrics/tracing/error tracking).

Flags: PROPRIETARY (Esri/ArcGIS World Imagery: not counted, open OSM layer used in the app)
Strength: Versioned Supabase migrations for every table and one server-side MAGMA client with token persistence and cache.   Weakness: No container setup, CI pipeline, startup config check, dependency bot or monitoring.
Confidence: high   Not verified: whether the live Vercel deploy uses the `services` form of vercel.json or api/index.js (no effect on K1, data is in Supabase); Esri clearing rests on the map-layer reading (open street basemap vs proprietary imagery layer).
