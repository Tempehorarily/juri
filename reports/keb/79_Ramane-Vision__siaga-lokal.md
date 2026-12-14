### ceo antropic (folder 79_Ramane-Vision__siaga-lokal)
Type: git   Parts: backend (Node/TS Fastify), safepoints (C# ASP.NET Core 8), app (Flutter web + Android)   Stack: TypeScript, C#, Dart   Commit: 4681586 2026-12-13 23:41:35 +0700
Aspect: Keberlanjutan (row 79, live row 78)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S3,S4,S5 | 9 | S1 docker-compose.yml:4,21,35 (backend, safepoints, caddy web); S3 backend/src/config.ts:6-7,30-33 + server.ts:17,55-57 (zod, exit on missing MAGMA keys), safepoints Options.cs:25-29 + Program.cs:33; S4 backend/src/magma/auth.ts:93-96 + client.ts:32-37, routes use magma.getJson (routes/api.ts:57, geofence.ts:126); S5 .github/workflows/deploy.yml:55-57,80-84,89 (web build, rsync, compose up on VPS) |

Mistakes: K1 N/A (no server-side user data; only caches/token; user places per-device, local_store.dart:22-31). K2 N/A (no database). K3 no (status from MAGMA; bundled snapshot is a failure-only fallback labelled "DATA ARSIP" with date, source_stamp.dart:33; mock only when API_BASE empty, labelled "DATA TIRUAN"). K4 no (CPD dup_pct 0.2; one 11-line duplicate in geofence.ts:50/80). K5 N/A (no proprietary runtime component: OSM/OpenTopoMap, MAGMA WMS, BNPB InaRISK, BMKG, Open-Meteo, Overpass/OSRM configurable).
Practices not earned: S2 (no database), S6 (no Dependabot/Renovate), S7 (no metrics/tracing/error tracking).

Flags: none (PROPRIETARY: no components found)
Strength: Clean separation of a single MAGMA client folder, startup config validation in both services, and a compose + CI deploy pipeline to a VPS.   Weakness: No automated dependency updates and no monitoring beyond logs.
Confidence: high   Not verified: 6 Dart files skipped by CPD and C# outside the CPD language set; BORDERLINE-S4-ASSET (photo.ts fetches MAGMA /img/ files outside the magma module; decided as asset, S4 yes).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **9** (M: -; P: S1,S3,S4,S5). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
