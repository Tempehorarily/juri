### MAGMA-GUARD (folder 87_etdpremium__team-magma-guard)
Type: git   Parts: server (Hono/Node 22, node:sqlite) + web (React/Vite/Leaflet, served by server) + shared lib   Stack: TypeScript monorepo   Commit: 56ebf9e 2026-12-13 23:05:17 +0700
Aspect: Keberlanjutan (row 87, live row 86)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S1,S4 | 7 | S1 docker-compose.yml:2-10 (one service runs the only server part, SQLite on ./data volume); S4 apps/server/src/magma/client.ts:11,201 + source.ts:96 hold every MAGMA API call |

Mistakes checked:
- K1 no: user data in SQLite (env.ts:84, driver.ts:32) on compose volume ./data:/app/data (docker-compose.yml:8-9).
- K2 no: schema.sql:6-108 creates all 9 tables used, applied at boot (index.ts:43).
- K3 no: level literals only in replay seed (source.ts:220) and seed script; live poll overwrites them (poller.ts:129-152); snapshot labelled "MAGMA SNAPSHOT" + fetch time (Pantau.tsx:192).
- K4 no: CPD dup_pct=0.1 (1 duplication, repo.ts:261/266).
- K5 no: WhatsApp optional (whatsapp.ts:41), Telegram optional (telegram.ts:35), Groq fallback (composer.ts:68) + Ollama/vLLM stated (README.md:182), ElevenLabs Piper/Coqui stated (README.md:183).
Practices not earned: S2 (one schema.sql only), S3 (config only defaults, env.ts:62-97), S5 (no CI), S6 (no Dependabot/Renovate), S7 (no metrics/tracing/error tracking).

Flags: PROPRIETARY (WhatsApp Cloud API, Telegram Bot API, Groq, ElevenLabs; 0 counted). Borderline tags: BORDERLINE-S1-ONE, BORDERLINE-S2-SINGLE, BORDERLINE-S4-ASSET (app.ts:698-704 WMS legend image proxy outside the client module). UNLISTED: comments mention a missing Cloudflare Workers entry (worker-entry.ts); README.md:176 says the services can be swapped "without changing code", but the Groq and ElevenLabs URLs are hard-coded.
Strength: clean MAGMA client module with a persistent SQLite store and a replay fallback that is clearly labelled.   Weakness: no versioned migrations, no startup config check, no CI or dependency automation.
Confidence: high   Not verified: whether the deployed demo actually uses the compose volume (README says it runs on a box behind Cloudflare Tunnel).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **7** (M: -; P: S1,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
