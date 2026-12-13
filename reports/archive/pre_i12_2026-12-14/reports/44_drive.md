### PF Space (folder 44_drive)
Type: zip (Drive)   Parts: FE (Vue 3 + Vite PWA + Vercel proxy function) / BE (Fastify + Firebase RTDB)   Stack: node   Commit: drive/zip
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I9,I12,I13,I17 | P1,P2,P3,P4,P5,P7 | 5 (5 + 5 - 5) | see below |

Mistakes:
- I8: osv: @grpc/grpc-js 1.9.16 GHSA-m9gg-hp2v-232j (HIGH) in magma-space-frontend/package-lock.json, a runtime dependency pulled in by firebase (uuid 9.0.1 GHSA-w5hq-g745-h8pq, 7.5, in backend runtime too). vite HIGH is dev-only, so it is excluded.
- I9: none of the docs (both READMEs, API_SPEC.md) has a dependency scan result.
- I12: nominatimApi.js:135 fetch has only an optional signal. InformationLeftPanel.vue:117 calls searchLocationId(clean) without one, so this call has no timeout.
- I13: magmaSafePointService.js:181 `catch { return [] }` and :198 `catch { /* keep cache */ }` drop RTDB errors without logging them. Also nominatimApi.js:112 and useEvacuationStore.js:1029 `.catch(() => {})`.
- I17: magma-space-frontend/dist/ (24 MB build output, even though .gitignore lists dist) is committed, plus .DS_Store files and .vscode/settings.json.

Practices:
- P1: rateLimit.js:5-8 is a global limit of 60/min, registered at app.js:30.
- P2: helmet is registered at app.js:28, and vercel.json:20-40 sets security headers.
- P3: the JSON schemas in evacuationSchema.js are applied on every route.
- P4: Fastify logger at app.js:22-26 plus a central handler, setErrorHandler at app.js:33-58.
- P5: 8 test files, 44 cases, about 200 assertions, using node:test + fastify.inject on the team's own routes, schemas and jobs.
- P7: /health at app.js:60, /health/firebase, and a Docker HEALTHCHECK.
- P6: no. There is no CI workflow.

Not counted (checked):
- I1: 4 gitleaks hits are localStorage key names. The 5th is the Firebase Web apiKey in the committed dist bundle, which is public by design.
- I7: MAGMA is reached through the server-side Vercel function api/magma.js using a server env token. Only public WMS is loaded in the client. authApi.js (browser login using VITE_MAGMA_SECRET_KEY) is dead code and is not in dist.
- I16: the largest file is 17.5% of Vue code lines, under the 25% threshold.

Flags: PROPRIETARY (Firebase Auth/RTDB, Esri imagery; no alternative documented), NO-HISTORY
UNLISTED:
- GET /api/v1/locations/public-live (locations.js:234) has no auth and exposes exact lat/lng, uid and name of every active user.
- POST /api/v1/meeting-points/hazards-context (meetingPoints.js:68) has no auth and overwrites the shared hazard snapshot that drives the "safe point" estimates.
- Dead client-side MAGMA login module (authApi.js:94-95).
- scope=responders lets any logged-in user read all locations.

Strength: clean layered Fastify backend (helmet, rate limit, JSON schemas, central error handler, health, 44 real tests) and a server-side MAGMA proxy with timeout and caching.
Weakness: committed dist build, silent catches in the service path, a runtime HIGH vuln, no dependency scan in the docs, and unauthenticated endpoints that leak or overwrite shared location/hazard data.
Confidence: medium   Not verified: history (zip); live deployment; whether the Firebase apiKey has restrictions; the frontend has no tests to inspect.


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 5 -> 5.** Mistakes now: I8,I9,I12,I13,I17. Practices now: P1,P2,P3,P4,P5,P7. Flags: PROPRIETARY,NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Both parts serve the live app: frontend (Vue + Vercel function api/magma.js) on Vercel (magma-space-frontend/vercel.json, APP_URL magma-space.vercel.app), and the Fastify backend reached through vercel.json:5 rewrite of /api/v1/* to the team's own host, run via magma-space-backend/docker-compose.yml:1-18 (+ Dockerfile) on a VPS (README.md:580-619).

- I1: no -> no (same). gitleaks: 4 hits are localStorage key names (useEducationStore.js:6, useEvacuationStore.js:39, SimulationStage3D.vue:105,142); dist/assets/EvacuationView-BBXzoajM.js:1 is the Firebase Web apiKey (AIza..., public by design). No .env, service-account JSON, private key, hard-coded password or demo login in source or README/docs (grep password/email/demo).
- I13: yes -> yes (same). magma-space-backend/src/services/magmaSafePointService.js:181-182 'catch { return [] }' discards the RTDB read error of magmaHazardSnapshots with no log; result reaches the API client at src/routes/meetingPoints.js:45-46 (activeHazards=[] -> no estimated safe points) and :56-59 reply 200 {ok:true, items} as if there were no active hazards. Not I13: magmaSafePointService.js:198 (best-effort RTDB write, in-memory cache still used, response unchanged); magmaSimulationCache.js:250 (fallback labelled 'Mode Simulasi / Cache Lokal', visible state); nominatimApi.js:112/162 (optional geocoding enrichment); useEvacuationStore.js:1029 (side action).
- P1: yes -> yes (same). magma-space-backend/src/plugins/rateLimit.js:5-8 @fastify/rate-limit global:true, max 60 per minute, registered at src/app.js:30 before all routes; backend is deployed (vercel.json:5 rewrite, docker-compose.yml).
- P2: yes -> yes (same). magma-space-frontend/vercel.json headers for /(.*): X-Content-Type-Options, X-Frame-Options, Referrer-Policy, Permissions-Policy (deploy config actually used on Vercel); also backend src/app.js:28 fastify.register(helmet).
- P4: yes -> yes (same). magma-space-backend/src/app.js:22-26 Fastify pino logger (level by NODE_ENV); src/app.js:33-58 setErrorHandler returning consistent {ok:false, code, message} and logging 5xx via request.log.error (line 47).


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. magma-space_extracted/magma-space-frontend/src/features/education/components/simulation/SimulationStage3D.vue has 3088 code lines and Vue is 53% of own code, so I16 = yes. **Nilai Implementasi: 5 -> 4.**
