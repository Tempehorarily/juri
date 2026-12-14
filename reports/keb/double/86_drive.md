### Akatsuki (folder 86_drive)
Type: drive/zip   Parts: Go backend, Next.js frontend (server), Flutter Android, deploy (compose/nginx/Cloudflare Worker)   Stack: Go + SQLite, Next.js 16, Flutter   Commit: drive/zip (REVISION.txt: 63472e96)
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S3,S5 | 8 | S1 deploy/docker-compose.yml:2-41 (api + next, SQLite on volume :15-18); S3 backend/internal/config/config.go:39-47,78-90 + cmd/server/main.go:35-38 log.Fatalf; S5 .github/workflows/ci.yml:107-113 APK build + upload-artifact |

Mistakes checked: K1 no (SAR records in SQLite on compose volume, deploy/vps/compose.yaml:19,25-26); K2 no (CREATE TABLE for all tables, backend/internal/db/sqlite.go:14-76); K3 no (backend presets badge always replaced by live status or "Menunggu Sync" label, geo/presets.go:144-164; frontend level literals only in NEXT_PUBLIC_USE_MOCK mode, lib/api/http.ts:1,8-11); K4 no (CPD dup_pct 0.2); K5 N/A (MapLibre/flutter_map + OpenFreeMap, Valhalla, Open-Meteo, AWS open terrain tiles; Cloudflare tunnel/worker = hosting).
Practices not earned: S2 no (one embedded schema run at startup; BORDERLINE-S2-SINGLE); S4 no (geo/mylocation.go:103-104 calls MAGMA my-location outside backend/internal/magma); S6 no (no dependabot/renovate); S7 no (no metrics/tracing/error tracking).

Flags: none (no proprietary components)
Strength: Clean deployable stack: compose with persistent SQLite volume, fail-fast config validation, CI building a release APK artefact.   Weakness: MAGMA access split between the magma package and the geo module; no versioned migrations, dependency bot or monitoring.
Confidence: high   Not verified: whether the live VPS volume actually persists on the host (compose named volume assumed); git history (zip export of private repo).
