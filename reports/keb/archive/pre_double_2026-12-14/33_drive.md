### jozzzjizzz (folder 33_drive)
Type: drive (zip with git)   Parts: backend, frontend PWA, contracts, infra   Stack: Node 22 / Express 5 / TS / node:sqlite; React 19 / Vite 7 / Leaflet; nginx + systemd + cloudflared   Commit: 3bedfc0 2026-12-13 18:19:55 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | - | S3 | 6 | S3: backend/src/config/env.ts:3-40 zod env schema, run at backend/src/server.ts:111 before listen, exitCode 1 at :188-205; K1 no: GET-only backend, user plan in browser localStorage (localStorageAdapter.ts:10,160); K2 no: CREATE TABLE in magma-db.ts:15-54, token-rejection-store.ts:28; K3 no: fixtures labelled "SYNTHETIC TEST FIXTURE - NOT LIVE" (fixtures/report-v1.json:14), prod requires live mode (env.ts:29-39); K4 no: CPD dup_pct=0.0; K5 no: Cloudflare Tunnel (infra/systemd/evakuaksi-tunnel.service:19) cleared by stated alternative Nginx + Certbot (docs/third-party-components.md:53-61) |

Flags: PROPRIETARY (Cloudflare Tunnel hosted ingress, counted: no, alternative stated), PROPRIETARY-APPROVAL-CLAIMED (docs/third-party-components.md:72-75)
Strength: Clean single-module MAGMA client in the runtime, zod config check at startup, no duplication (CPD 0.0%), schema created in code.
Weakness: No compose, migrations, build/deploy pipeline, dependency bot or monitoring; operator scripts (scripts/magma-login.mjs:87, scripts/magma-discovery.mjs:86) call MAGMA outside the client module, so S4 fails.
Confidence: medium   Not verified: S3 is borderline (the specific config error is discarded and only "Application startup failed" is printed; all env fields have defaults); whether Cloudflare Tunnel counts as hosting rather than a proprietary component (no score effect).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
