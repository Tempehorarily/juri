### Jawaban Anda (folder 12_cyrzll__jagatara)
Type: git   Parts: api (Bun/Hono/Drizzle MySQL), apps (React/Vite web), apps/android (Capacitor), landing-page (Astro)   Stack: TS/JS   Commit: 7fb541f 2026-12-13 14:26:40 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K5 | S2,S4,S5 | 7 | K5: apps/src/lib/leaflet.js:14-16,24-41 (only CARTO basemaps, used by MapPage.jsx:204, LeafletMap.jsx:17; no open layer, no stated alternative). S2: api/src/db/migrations/0000_silent_angel.sql, 0001, 0002 + migrate.ts:42. S4: api/src/integrations/magma/client.ts:180-188 is the only MAGMA caller (sync.service.ts:273, alerts.route.ts:375 use it). S5: .github/workflows/deploy.yml:220-258 (SSH deploy to VPS + APK build), build-app.yml:153-158 (artifact upload). |

Not mistakes: K1 no (MySQL; avatars on VPS disk; rate-limit Map only), K2 no (Drizzle schema + migrations), K3 no (seed levels overwritten by MAGMA sync, sync.service.ts:432, scheduler index.ts:21), K4 no (CPD dup_pct 0.1).
Not practices: S1 (no compose), S3 (zod env schema has no required field; JWT check at signing time), S6 (no Dependabot/Renovate), S7 (no monitoring).

Flags: PROPRIETARY (CARTO basemaps: counted; Firebase FCM: optional via fcm.ts:39-41 / dispatcher.service.ts:74, not counted)
Strength: single MAGMA client module, versioned Drizzle migrations run in an SSH deploy pipeline.   Weakness: map depends on CARTO tiles only, no compose setup or config validation.
Confidence: medium   Not verified: S3 and K5 borderline (zod schema exists but enforces nothing; docs/TASKS.md:351 names OSM only as task history, later removed per TASKS.md:401); landing-page deploy target unknown.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes, K3:no>yes, K5:yes>no.
- Score now: **8** (M: K3; P: S2,S3,S4,S5). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.

## Update 14 Dec 2026: Toni's answers Q-A/Q-B
- Main session: K3 no under Toni ruling Q-B.
- Score now: **9** (M: -; P: S2,S3,S4,S5).
