### Berkat Ayah Bunda Pasti  Bisa (folder 46_Nadzwo__magmasiaga)
Type: git   Parts: BE (Express, Vercel function / Dockerfile) + FE (React/Vite PWA)   Stack: Node 22, TypeScript, Express, React, Leaflet   Commit: ea0ad30 2026-12-13 20:21:49 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | none | 5 | K1 no: user data in browser localStorage (client/src/store/localStore.ts:1-2,11-12); K2 N/A no DB; K3 no: only status literal is the labelled opt-in fictional drill (shared/preparedness.ts:474,497-498; client/src/App.tsx:191-192); K4 no: CPD dup_pct=0.0; K5 N/A: OSM + MAGMA WMS only. S1 no compose; S2 no DB; S3 no startup check (server/index.ts:120-131); S4 no: scripts/get-token.mjs:42 calls MAGMA login outside server/magma.ts (BORDERLINE-S4-SCRIPT); S5/S6 no .github; S7 none. |

Flags: none (no proprietary components)
Strength: Clean single MagmaClient (server/magma.ts) for all app traffic, no duplication, no proprietary dependencies, privacy-by-design local storage.
Weakness: No delivery pipeline, dependency bot, monitoring or startup config validation.
Confidence: high   Not verified: history (shallow clone). Note: BORDERLINE-S4-SCRIPT — if hand-run scripts are excluded, S4 = yes and score = 6.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **6** (M: -; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
