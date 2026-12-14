### semoga adam lekas pulih, feat. natha (folder 106_kikirpl__rewindu)
Type: git   Parts: server (Fastify + socket.io + SQLite), web (Vite + MapLibre), shared lib, tools   Stack: Node/TypeScript monorepo   Commit: 8c1516d 2026-12-13 23:08:13 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3,S4 | 7 | S3: apps/server/src/config.ts:5-15,28 zod env schema, run at startup index.ts:23, exits with message index.ts:48-51. S4: all MAGMA calls in apps/server/src/magma/client.ts:36,58-61. K1 no (SQLite file, target unknown); K2 no (db/schema.ts run at db/index.ts:14); K3 no (only dated 2021 replay statuses, labelled "Status saat itu", panel.ts:164); K4 no (CPD 0.1%); K5 N/A (MapLibre + PMTiles + OpenFreeMap, no proprietary service). |

Flags: none (no proprietary components)
Strength: clean single MAGMA client module with rate limit and token manager; startup env validation; no proprietary services.
Weakness: no deploy/compose config, no CI pipeline, no dependency bot, no monitoring; schema is one create-if-not-exists string rather than versioned migrations.
Confidence: high (S3 medium: all settings have defaults/optional; BORDERLINE-S2-SINGLE noted)
Not verified: real deploy target (no deploy config; app appears meant for laptop/LAN use).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Main session: S4 set to no (only the hand-run admin CLI calls MAGMA), pending Toni Q-C.
- Score now: **6** (M: -; P: S3). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
