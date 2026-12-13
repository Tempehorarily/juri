### Berkat Ayah Bunda Pasti  Bisa (folder 46_Nadzwo__magmasiaga)
Type: git (shallow)   Parts: Express proxy server (server/, api/ Vercel function) + React/Vite PWA client + shared TS   Stack: Node 22, TypeScript, Express, React 19, Leaflet   Commit: ea0ad30 2026-12-13 20:21:49 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I18 | P2,P3,P5,P7 | 7 | I13: client/src/store/localStore.ts:161 `catch { /* ignore */ }` (also :139; server/magma.ts:454 login catch returns null, no log). I18: server/magma.ts:25 MAGMA base URL hard-coded, never overridable from env (server/index.ts:122, api/index.ts:8). P2: server/index.ts:43-67 helmet + vercel.json headers. P3: server/magma.ts:50-67 validateCoords used at server/index.ts:87. P5: 6 test files, 68 cases, 141 assertions on own code. P7: server/index.ts:74 /api/health |

Not counted: P1 (rate limiter only on /api/hazards/location, server/index.ts:86; summary/health unlimited), P4 (no central error handler), P6 (no CI).
UNLISTED: client fetch to own API without timeout (client/src/App.tsx:87); in-memory rate limiter on serverless.

Flags: none
Strength: Clean MAGMA proxy service (5 s timeout, single-flight login with cooldown, TTL cache with stale fallback, shape-checked normalisation, HTML sanitising) backed by real tests.   Weakness: Some silent catches in data persistence and login path; MAGMA base URL not configurable; no CI or central error handler.
Confidence: medium   Not verified: git history (shallow clone); runtime behaviour (static review only); P1 is a borderline call (limit covers the main data route but not the general API).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 7 -> 8.** Mistakes now: I18. Practices now: P2,P3,P5,P7. Flags: none. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Vercel (APP_URL sigana-gamma.vercel.app): vercel.json rewrites /api/(.*) -> /api/index (api/index.ts:8 exports createApp from server/index.ts) and serves dist/client as static output (vercel.json outputDirectory). Live API = server/index.ts createApp; Dockerfile exists but is not the live deploy.

- I1: no -> no (same). reports/tool_output gitleaks.json = []; .env.example values empty; grep for password/sandi/email in *.md/*.ts/*.tsx/*.mjs/*.json found nothing; no demo login in README/docs or client code; MAGMA credentials read from env only (server/index.ts:122-126, api/index.ts:8)
- I13: yes -> no (changed). Old sites: client/src/store/localStore.ts:139 saveHousehold and :161 savePosko are localStorage writes (explicitly excluded best-effort); server/magma.ts:454 login catch returns null, but getAuthed throws MagmaUnavailableError('no_token') (magma.ts:~474) which surfaces as failedFeeds/failed:true in getSummary/getLocationSnapshot or 503 at server/index.ts:81-82/91-92, so no fake data; PoskoPage.tsx:112/122 are camera/QR frame loop (UI, not data). Other catches: magma.ts:514 stale-on-error returns isStale:true (visible); App.tsx:96 sets visible error; localStore.ts:131/153 corrupted-JSON recovery of local storage; PreparednessTab/PoskoPage catches set visible state. No swallow hides a MAGMA/API failure.
- P1: no -> no (same). server/index.ts:86 createRateLimiter applied only to GET /api/hazards/location; /api/hazards/summary (:78) and /api/health (:74) have no limiter; no app-wide limiter. Not on the general API.
- P2: yes -> yes (same). server/index.ts:43-67 helmet with custom CSP, frame-ancestors, referrer policy (runs in the deployed Vercel function via api/index.ts:8); vercel.json headers block (CSP, X-Content-Type-Options nosniff, X-Frame-Options, Referrer-Policy) on source /(.*) in the deploy config actually used.
- P4: no -> no (same). server/index.ts has no central error middleware (no app.use((err,req,res,next)...)); errors handled per route with try/catch (:79-83, :89-93) plus /api 404 at :96; catches discard err without logging; only logging is the startup console.log at :130, which does not run on Vercel (isMain false). No logger and no central handler in the deployed part.
