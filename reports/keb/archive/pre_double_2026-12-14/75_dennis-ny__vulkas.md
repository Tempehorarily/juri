### Nomor Model: BS154 (folder 75_dennis-ny__vulkas)
Type: git   Parts: BE (apps/api) + FE gateway (apps/web) + shared pkg + Android Capacitor (mobile)   Stack: Bun/Hono/Prisma/PostgreSQL, Astro/React/MapLibre, Caddy, Capacitor+Kotlin   Commit: db974d7 2026-12-13 23:32:46 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1,K4 | S2,S4,S5 | 6 (5 + 3 - 2) | K1 apps/api/src/routes/operator/radar-store.ts:20,710-711 (drill broadcast_all only in a module-level Set, read at routes/citizen/store.ts:482; no column in schema.prisma:169-182); K4 CPD dup_pct=2.1 (pic-ops.ts:224 / pic.ts:215, risk-engine.ts:78 / web circle-api.ts:352); S2 prisma/migrations/20261211154500_init + 20261213000100_agency_tasks; S4 apps/api/src/magma/client.ts:206,368,555 only MAGMA caller; S5 .github/workflows/deploy-dev.yml:33 compose up --build |

Not deducted: K2 (Prisma schema + migrations), K3 (snapshot mode labelled LIVE API / SNAPSHOT LOKAL, AttributionFooter.tsx:122), K5 (all proprietary parts cleared).
Not earned: S1 (compose.prod.yaml has api + gateway but no database; DB is external Neon), S3 (no startup config check), S6 (no Dependabot/Renovate), S7 (no metrics/tracing/error tracking).

Flags: PROPRIETARY (Esri World Imagery tiles: not counted, OSM default + open layers in switcher; Firebase FCM: not counted, optional + Web Push VAPID; LLM API (Gemini via OpenAI-compatible endpoint): not counted, configurable base URL + Ollama/vLLM stated). Neon is Postgres via connection string, not a component.
Strength: one MAGMA client module, Prisma migrations, and a compose deploy pipeline; every proprietary service has an open alternative wired in.
Weakness: copy-paste across the PIC operator routes/stores (2.1%), and the drill broadcast-to-all setting lives only in process memory.
Confidence: medium (K1 rests on one narrow in-memory flag; K4 is just over the 2% threshold)
Not verified: runtime behaviour; whether the APK works without google-services.json; history (shallow clone).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes, K1:yes>no, K3:no>yes.
- Score now: **7** (M: K3,K4; P: S2,S3,S4,S5). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
