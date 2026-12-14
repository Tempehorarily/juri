### E-BANK (folder 103_geosense-app__geosense-app;103_geosense-app__geosense-backend)
Type: git   Parts: mobile (Flutter) + backend (NestJS)   Stack: Flutter/Dart, NestJS/TypeScript   Commit: app 1fa6456 2026-12-14; backend b9dbe50 2026-12-14
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3,S4 | 7 | S3: backend src/config/configuration.ts:6-18 (throws at :11) run via src/app.module.ts:16-20; S4: all MAGMA calls in backend src/magma/ (auth/magma-auth.service.ts:111, http/magma-http.service.ts:104) |

K1 no (keluarga data written to a local JSON file, json-keluarga.repository.ts:114-123; deploy target unknown). K2 N/A (no database). K3 no (no status literals; status label map only, hazard_guidance.dart:224-235). K4 no (CPD dup_pct 0.0). K5 N/A (OSM tiles, Open-Meteo, Overpass only).

Flags: none (no proprietary components)
Strength: Clean MAGMA client module with startup env validation and a repository interface for storage.   Weakness: No compose, CI, dependency bot or monitoring; family-group data kept in a local JSON file.
Confidence: high   Not verified: deploy target (no deploy config), so whether the JSON data file sits on persistent disk.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
