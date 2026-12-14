### Langganan Kantin Nyai (folder 69_gitraya1400__KAMASI)
Type: git   Parts: fullstack (kamasi/ Next.js) + offline Python scripts   Stack: Next.js 16 / Node 22, PostgreSQL/PostGIS (pg), Docker Compose   Commit: 4d06252 2026-12-13 23:12:37 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1 | 6 | S1: kamasi/docker-compose.yml:1-47 (postgres + web). K1 no: Postgres + uploads on compose volume (docker-compose.yml:36-37). K2 no: kamasi/db/schema.postgres.sql, src/lib/db/schema.ts run at src/lib/db/index.ts:137. K3 no: dated snapshot labelled (HazardAttributionFooter.tsx:17-20). K4 no: dup_pct=1.1. K5 no: Mapbox optional (MapboxMapAdapter.tsx:83,271; OpsMapMapbox.tsx:259,439; TugasMap.tsx:120,217). S4 no: src/lib/pipeline/jobs.ts:102 calls MAGMA CAP feed outside src/lib/magma/client.ts. |

Flags: PROPRIETARY (Mapbox: 1 family, not counted, optional in code). Notes: BORDERLINE-S2-SINGLE, BORDERLINE-S4-ASSET.
Strength: One-command compose (app + PostGIS with persisted volumes), schema recreated at start, proprietary map cleanly optional, low duplication (1.1%).   Weakness: No migrations, no startup config validation (env.ts defaults everything), no CI build/deploy, no dependency bot, no monitoring; one MAGMA call outside the client module.
Confidence: high   Not verified: runtime behaviour (static review only); history not verifiable (shallow clone).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: -; P: S1). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
