### Conding (folder 59_esuuun__magma-conding)
Type: git   Parts: BE (apps/server, Vercel function via api/index.mjs) + FE (apps/web) + shared lib (packages/core)   Stack: Node 24/TypeScript/Express/SQLite, React 19 + Vite + MapLibre   Commit: 5e97558 2026-12-13 22:52:41 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1 | S3 | 5 | K1: live target Vercel (vercel.json:5-8, README.md:9) keeps SQLite in /tmp (config.ts:32); bookings bookingService.ts:76, acks governanceService.ts:91, reread answers reread.ts:141 lost on instance change (README.md:86). S3: config.ts:21-56 zod schema + process.exit(1), loaded at api.ts:2 / app.ts:7 |

Other items: K2 no (CREATE TABLE in db/database.ts:14-283); K3 no (magmaSnapshot.ts used only on fetch failure, dated and ARSIP-labelled, workerEngine.ts:110-127; replay labelled archive); K4 no (CPD dup_pct 0.7); K5 N/A (MapLibre + OpenFreeMap, no proprietary runtime service). S1 no (no compose), S2 no (single schema block, no migrations), S4 no (scripts/magma-token.mjs:14-17 calls MAGMA login outside services/magmaClient.ts), S5 no (no CI), S6 no (no Dependabot/Renovate), S7 no (no metrics/tracing/error tracking).

Flags: none (no proprietary families)
Strength: config validated at startup with a zod schema; app MAGMA calls centralised in one client; schema fully in code.
Weakness: the live Vercel deployment keeps bookings and signatures in an ephemeral /tmp SQLite file; no compose, migrations, CI or dependency bot.
Confidence: medium   Not verified: runtime behaviour (static only). Juror notes: K1 dual target (render.yaml:3-9 has a persistent disk; if that clears K1, score 6); BORDERLINE-S2-SINGLE; BORDERLINE-S4-SCRIPT (only outside call is the hand-run token script; server WMS tile proxy tilesHealth.ts:50,59 ignored as WMS).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **6** (M: K1; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
