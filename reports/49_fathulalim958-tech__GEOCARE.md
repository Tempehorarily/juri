### Tim dadakan (folder 49_fathulalim958-tech__GEOCARE)
Type: git   Parts: fullstack (Next.js 15 App Router: UI + API route handlers)   Stack: node/TypeScript   Commit: 473e27c 2026-12-13 19:09:37 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I2,I8,I13,I18 | P3,P5 | 2 | I1 src/app/api/reports/auth/route.ts:63 (hard-coded officer passcodes, echoed in 401 msg :69) + src/components/hud/UserGuideModal.tsx:121 (demo code in client UI); I2 no .env.example (README.md:80-110 only); I8 osv: zod 3.25.76 GHSA-mrhx-c7xc-m3w5 (direct), postcss 8.4.31 via next GHSA-6g55-p6wh-862q/GHSA-r28c-9q8g-f849; I13 src/services/simulator/geographicDataService.ts:172-173 `.catch(() => null)` on MAGMA calls, src/app/api/flights/metadata/route.ts:56; I18 src/app/api/magma/wms/route.ts:4 MAGMA WMS URL hard-coded, no override. P3 zod in handlers (reports/route.ts:42,177; ai/copilot/route.ts:6,38); P5 tests/flights.test.ts 5 cases / 24 asserts on own code |

M = 5, P = 2, Score = 5 + 2 - 5 = 2.

Flags: CRITICAL-SECURITY (hard-coded officer access codes in source, demo code in client UI), PROPRIETARY (Esri ArcGIS tiles hypsometricProtocol.ts:20; Groq/OpenAI/Gemini LLM orchestrator.ts:58-81; Google Fonts layout.tsx:31)
UNLISTED: fallback JWT secret src/lib/auth.ts:26-28; user picks own role (incl. PETUGAS) at login with any shared code (reports/auth/route.ts:15,63); anonymous DELETE of shared simulation history (simulator/history/route.ts:60-69); MAGMA defaults to mock unless USE_MOCK_MAGMA="false" (client.ts:607); tests not wired to an npm script.

Strength: Clean services layer, MAGMA server-side only with token reuse, cache, stale fallback and timeouts on every outbound call; zod validation and validated uploads (size, MIME, magic bytes).
Weakness: Officer access relies on hard-coded shared passcodes (one shown in client UI), silent catches in MAGMA/data paths, high-severity runtime deps (zod, postcss via next), no CI, no security headers, no rate limit beyond /api/geology.

Confidence: medium   Not verified: I2 is strict (README documents all env names with placeholders but no .env.example file; juror may treat README block as template, which would give 3); P5 counts are from reading the single test file; runtime behaviour not checked (static only).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 2 -> 3.** Mistakes now: I1,I2,I8,I18. Practices now: P3,P5. Flags: CRITICAL-SECURITY;PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Single Next.js 15 fullstack part (repo root) deployed on Vercel: README.md:126-127 'Catatan Deploy Vercel' (import repo to Vercel), APP_URL geocare-web.vercel.app. No vercel.json; next.config.ts is the only runtime config.

- I1: yes -> yes (same). src/app/api/reports/auth/route.ts:63 hard-coded set of 4 real access passcodes (PETU..., SIAG..., RELA..., GEOC...) that are the only gate for logging in to the live app, including the PETUGAS (officer) role; :69 echoes two of them in the 401 message; src/components/hud/UserGuideModal.tsx:121 publishes a working demo code (SIAG...) in client UI. Real working login for the live app published in the public repo. gitleaks 0 hits. (src/lib/auth.ts:27 fallback JWT secret noted as secondary.)
- I13: yes -> no (changed). Re-checked each site. src/services/magma/client.ts:668 catch -> stale cache labelled upstreamStatus STALE_CACHE or mock labelled MOCK_FALLBACK/SIMULATION_MOCK (:708), shown to the user in src/components/hud/TopHudBar.tsx:204-210 ('Fallback Simulasi'): visible state. client.ts:807 catch -> stale (STALE_CACHE) or empty result labelled upstreamStatus UNAVAILABLE_FALLBACK, returned by /api/magma/location-awareness with that label; UI uses only kabKota/provinsi (TopHudBar.tsx:182), the KRB fields are not rendered as 'safe'. src/services/simulator/geographicDataService.ts:172-173 .catch(()=>null) wrap service calls that already catch internally; null sets krbStatus UNAVAILABLE (:229) and drops the MAGMA source from sources (:211-216); counts of 0 only suppress an optional note (earthquakeEngine.ts:336). src/app/api/simulator/analyze/route.ts:313 same pattern, krbLookup includes upstreamStatus (:413-419). src/app/api/flights/metadata/route.ts:56 = optional aircraft enrichment (adsbdb). src/services/flights/openSky.ts:631 fallback after a logged error (:620). Client: IncidentReportsPanel.tsx:149 session probe, :208 post-login/logout list refresh (previous real list stays; best-effort refresh, borderline), GeologicalMapCanvas.tsx:527 cluster zoom, ImpactSimulatorShell.tsx:471/631 optional AI insight. None hides a failure by presenting empty/fake data as real.
- P1: no -> no (same). Only a 3 s per-client poll limit on /api/geology (src/app/api/geology/route.ts:35-51). No middleware.ts; other routes (reports, ai/copilot, simulator/*, flights, weather, geocode, magma/*) have no limit.
- P2: no -> no (same). next.config.ts:3-6 only reactStrictMode and poweredByHeader:false; no headers(), no middleware, no vercel.json; sameSite=lax cookie (reports/auth/route.ts:91-97) is not a CSRF guard.
- P4: no -> no (same). No central error handler: each route has its own try/catch (e.g. geology/route.ts, geo-preview/route.ts:41-46); no shared handler helper or middleware. Logging only via logAdsbEvent in src/services/flights/openSky.ts:620; 1 console call in src.


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. src/components/map/GeologicalMapCanvas.tsx has 1563 code lines and TypeScript is 100% of own code, so I16 = yes. **Nilai Implementasi: 3 -> 2.**


## I12 strict re-audit (14 Dec 2026)
I12 changed no -> yes: src/components/map/hypsometricProtocol.ts:161 browser fetch directly to external https://s3.amazonaws.com/elevation-tiles-prod/terrarium tiles (:160) inside a custom maplibre protocol handler registered by the team (wired in GeologicalMapCanvas.tsx:98 and SimulatorMapCanvas.tsx:145); the only signal is maplibre's tile-cancel abortController, no timer, and browser fetch has no default timeout. All server-side external calls are timed: services/magma/http.ts:73/134 (https.request timeout :86/:147), openSky.ts:125/270/431 (AbortSignal.timeout :134/:276/:437), orchestrator.ts:302/369 (controller with 16s timer :298, signal :381), geographicDataService.ts:13 (6.5s), flights/metadata/route.ts:49 (6s), simulator/analyze/route.ts:145 (7s), weather/wind/route.ts:117 (8s), geocode/reverse/route.ts:43 (5s).
**Nilai Implementasi: 2 -> 1.**


## I12 strict re-audit (14 Dec 2026)
I12 changed yes -> no: no: only untimed external call is a tile/asset pass-through (service worker or per-tile map protocol), excluded by the tile ruling; see notes. All other external calls are timed (see the sweep evidence in notes).
**Nilai Implementasi: 1 -> 2.**
