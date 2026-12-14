### Akatsuki (folder 86_drive)
Type: drive/zip (REVISION.txt states commit 63472e9)   Parts: Go backend, Next.js frontend, Flutter mobile, deploy (nginx/compose)   Stack: Go + SQLite, Next.js 16, Flutter
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S5 | 7 | S1: deploy/docker-compose.yml:2,30 (api + SQLite volume :18, next); S5: .github/workflows/ci.yml:107-113 (release APK build + upload-artifact) |

- K1 no: SAR beacons in SQLite (backend/internal/sar/store.go:93) on a named compose volume (deploy/docker-compose.yml:15,18; deploy/vps/compose.yaml:19,26).
- K2 no: CREATE TABLE for all tables in backend/internal/db/sqlite.go:14-76, run at :110.
- K3 no: status literals are a stale-labelled, dated failure fallback (frontend/lib/api/evacuation.ts:96, lib/mocks/compliance.ts:4-12) or overwritten by MAGMA sync (backend/internal/geo/presets.go:149-163).
- K4 no: dup_pct 0.2% (1 duplication, 54 lines).
- K5 N/A: no proprietary runtime component (OpenFreeMap, Valhalla OSM, Open-Meteo, AWS Open Data terrarium tiles; Cloudflare tunnel/worker = hosting).
- S2 no (one embedded schema, BORDERLINE-S2-SINGLE); S3 no (config.go:78-90 Validate only checks defaulted values; SESSION_SECRET/OPERATOR_PASSWORD_HASH not checked); S4 no (MAGMA calls in backend/internal/magma and backend/internal/geo/mylocation.go:104); S6 no; S7 no.

Flags: none
Strength: full compose stack with persistent SQLite volume and CI that builds and uploads a release APK.
Weakness: MAGMA calls split over two backend packages; no versioned migrations or startup check of required secrets.
Confidence: medium   Not verified: whether S3 should credit a startup Validate() that only checks defaulted values (judged no); live deploy uses deploy/vps/compose.yaml with prebuilt images.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes.
- Score now: **8** (M: -; P: S1,S3,S5). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
