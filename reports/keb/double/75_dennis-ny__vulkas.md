### Nomor Model: BS154 (folder 75_dennis-ny__vulkas)
Type: git   Parts: API (Bun/Hono/Prisma) + web (Astro/React, Caddy gateway) + shared lib + Capacitor Android   Stack: TypeScript, PostgreSQL   Commit: db974d7 2026-12-13 23:32:46 +0700
Aspect: Keberlanjutan (double scoring run)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K4 | S2,S3,S4,S5 | 8 | K4: CPD dup_pct=2.1 (1482/68983), top pic-ops.ts:224 <-> pic.ts:215; S2: apps/api/prisma/migrations/* (27 tables) + Containerfile `prisma migrate deploy`; S3: magma/client.ts:162-167 throws on invalid MAGMA_BASE_URL, reached at startup via volcano3d/routes.ts:20 -> service.ts:286; S4: only magma/client.ts:368/:555 call MAGMA; S5: .github/workflows/deploy-dev.yml:32 compose up --build deploy |

K1 no (all records via Prisma stores; radar-store.ts:20 is a flag). K2 no (schema.prisma 27 models = 27 CREATE TABLE). K3 no (snapshot levels only without credentials, or as fallback with a visible "SNAPSHOT LOKAL" badge, AttributionFooter.tsx:122). K5 no (FCM optional + Web Push VAPID; Esri in a switcher with OSM; LLM optional, configurable OpenAI-compatible URL).
S1 no (compose has no Postgres service; app uses a Postgres server). S6 no (no Dependabot/Renovate). S7 no (no metrics/tracing/error tracking).

Flags: PROPRIETARY (Firebase FCM: not counted; Esri World Imagery: not counted; cloud LLM via OpenAI-compatible API: not counted)
Strength: one MAGMA client module with versioned Prisma migrations and a compose-based deploy pipeline.   Weakness: copy-paste across the PIC/operator route and store files (2.1% duplication), and compose does not start the database.
Confidence: medium   Not verified: S3 rests on a single-setting check (MAGMA_BASE_URL protocol) in the client factory, so it is borderline. K3 treats the "SNAPSHOT LOKAL" badge as a visible label. Whether the geohazard snapshot fallback (risk/geohazard-cache.ts:159) puts a status level on the citizen screen was not traced in full.
