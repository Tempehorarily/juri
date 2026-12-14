### TIM YANG PRODINYA GREEN FLAG ABISSS (folder 97_faiz-jihad__Hackathon-Kementrian-ESDM)
Type: git   Parts: fullstack (Nuxt 4 PWA + Nitro server routes)   Stack: TypeScript, Vue 3, Nuxt 4, Vercel   Commit: 80929af 2026-12-13 23:43:37 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | none | 5 | K1 N/A (only anonymous counters/token/caches server-side, telemetry.ts:24); K2 N/A (no DB); K3 no (simulation.ts:14 labelled fallback, ConnectionBanner.vue:38-44, app.vue:28-30); K4 no (CPD dup_pct=0.0); K5 no (Blob optional magmaTokenStore.ts:70-72, LLM optional aiSimplifier.ts:1197, Esri behind OSM wmsCache.ts:679, Edge TTS with Web Speech fallback useMerapiTts.ts:437); S1-S7 none (no compose, DB, startup check, CI, dependency bot, monitoring; MAGMA calls split magma.ts / magmaTokenStore.ts / scripts) |

Flags: PROPRIETARY (Vercel Blob, OpenAI-compatible LLM API, Esri tiles, Microsoft Edge TTS; none counted). Notes: BORDERLINE-S4-SCRIPT, BORDERLINE-K5-PUBLICALT.
Strength: Every proprietary dependency is optional or has a fallback (OSM first, static AI text, browser speech), and there is no duplicated code.
Weakness: No delivery tooling at all: no compose, CI, dependency bot, startup config check or monitoring; MAGMA login and data calls live in separate files.
Confidence: high   Not verified: Vue SFC duplication (outside CPD); runtime behaviour of the Edge TTS/Web Speech fallback (static reading only).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **6** (M: -; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
