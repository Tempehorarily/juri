### PECUT EAI (folder 54_wholabs__HACKATHON_TIMPECUTEAI)
Type: git   Parts: fullstack (Next.js app + API routes)   Stack: Next.js 16 / React 19 / TypeScript, Prisma 7 + PostgreSQL/PostGIS   Commit: 8ef7c49 2026-12-13 22:54:29 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2 | 6 | S2: prisma/migrations/ (6 dated Prisma migrations creating all 30 tables in prisma/schema.prisma), package.json:15 `prisma migrate deploy`. K1 no: data in Postgres via lib/prisma.ts:10-18, photos as Bytes (schema.prisma:390,560). K4 no: CPD dup_pct=0.7. K5 no: Firebase FCM optional (lib/notifications.ts:41-43; lib/kentong-api.ts:1335-1341 503 when unset). S4 no: lib/kentong-api.ts:770,958 fetch MAGMA public geohazard API outside lib/magma/client.ts. |

Flags: PROPRIETARY (Firebase Cloud Messaging: optional, not counted)
Strength: Full Prisma migration history for every table; all user data and uploads in Postgres; proprietary push is optional and the map tile URL is configurable with OSM default.
Weakness: No compose, no CI build/deploy, no dependency bot, no monitoring, no startup config validation; two MAGMA public-API calls bypass the MAGMA client module.
Confidence: high   Not verified: deploy target (no deploy config in repo); behaviour at runtime (static review only).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: -; P: S2). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
