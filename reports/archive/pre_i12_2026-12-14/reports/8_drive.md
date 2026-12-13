### Let Lumpoe (folder 8_drive)
Type: drive (2 zips, already extracted)   Parts: FE (magma-app, React+Vite) + BE (magma-backend, Express)   Stack: node   Commit: drive/zip
Aspect: Implementasi
APP_URL (as written): magma-app-ten.vercel.app

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I3,I12 | P3,P4,P7 | 6 | I3 magma-backend/src/routes/systemRoutes.js:43 POST /api/system/cache/clear with no auth (also :191 DELETE /history/location wipes shared history); I12 magma-app/src/pages/Peta.jsx:260,275 Photon/Nominatim fetch with no timeout, client.js:136 login fetch with no timeout; P3 magmaRoutes.js:320-328, systemRoutes.js:67-70,160,206 bounds/type checks with 400s; P4 server.js:21-28 request log + server.js:60-64 central error handler; P7 server.js:46-48 /health |

Flags: PROPRIETARY (Google Maps satellite tiles, Peta.jsx:955 / Beranda.jsx:712, documented in the PDF with OSM as the alternative); MOCK-DATA (review: client.js:29-94 silently serves bundled fallback/simulated data such as FALLBACK_BMKG, timestamped now, when the backend fails)
Strength: Clean server-side MAGMA proxy (services layer, token reuse, 1-login/hour guard, cache plus last-known snapshot, timeouts and fallbacks on every backend call), lockfiles, 0 osv hits, npm audit in the docs.
Weakness: No tests or CI, unauthenticated maintenance endpoints, browser geocoding calls with no timeout, large page components.
Confidence: medium   Not verified: I6 (no scheme in APP_URL); I16 depends on how the 25% rule is read (Peta.jsx has 1594 code lines = 17% of own JSX; JSX is 63% of own code). Under the language-share reading I16 is yes and the score is 5. P3 is manual checks only (no schema library), a borderline call.
Unlisted: silent fallback data with current timestamp; push subscribe stores raw body; req.query passed through to MAGMA on filter routes; VAPID_*/ALLOWED_ORIGIN missing from .env.example; one shared JSON store for all users (ephemeral /tmp on Vercel).


**Ruling 14 Dec:** I13 is strict; a silent discard in data/API code counts even when deliberate. Mistakes I3,I12,I13; practices P3,P4,P7. **Score 5** (was 6).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 5 -> 5.** Mistakes now: I3,I12,I13. Practices now: P3,P4,P7. Flags: PROPRIETARY,MOCK-DATA. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Both parts on Vercel. Frontend magma-app/vercel.json:3 rewrites /api/(.*) to the own backend on Vercel (magma-backend-sigma.vercel.app); backend magma-backend/vercel.json:2 rewrites all to /api -> api/index.js:1 imports src/server.js (Express app). So the backend Express app (src/server.js) serves the live app's API.

- I1: no -> no (same). gitleaks hits SigapContext.jsx:22,24 are localStorage key-name constants (read); both .env.example have empty MAGMA_* values; README.md:14 shows MAGMA_SECRET_KEY=... placeholder; no hard-coded login/password or published demo login in READMEs or src
- I13: yes -> yes (same). Catch magma-app/src/api/client.js:86-90 (also the !res.ok path :68-73): on any backend/network failure fetchJson returns bundled fallback data via tryFallback (:30-34) with no log, stamping fetchedAt=now; getData (:96-98) drops isFallback, and isFallback is never rendered. Fallback is static/synthesized (data/fallbackData.js:441-462 buildSigapSafetyFallback marks location/volcanoList available:true with lastUpdatedAt=now; :465-485 getMapVolcanoesFallback static volcano levels stamped now). Reaches the user as real data: pages/Beranda.jsx:242-247 renders nearest volcano as available (the 'Data tidak tersedia' branch :265-270 is never reached), Beranda.jsx:725 VolcanoMarkerLayer draws the static fallback volcano levels on the map. (BMKG fallback is partly labelled via source 'Simulasi/Cadangan Lokal' shown at GempaTsunami.jsx:162, but volcano/location fallback is not.)
- P1: no -> no (same). No inbound rate limiter in backend src/server.js:14-64 or routes (grep rate-limit/limiter: none); the 1-login/hour logic in upstream.js:42-63 is outbound to MAGMA
- P2: no -> no (same). No helmet/security headers/CSRF in src/server.js; setHeader calls only set Content-Type/Cache-Control/X-Magma-* (systemRoutes.js:60-61, magmaRoutes.js:14-17); neither vercel.json has a headers block
- P4: yes -> yes (same). Deployed backend src/server.js:21-28 request-logging middleware (console.log method/url/status/ms); src/server.js:56-58 JSON 404 handler and :60-64 central Express error handler logging console.error and returning consistent JSON {available:false,message,reason}; active on Vercel via api/index.js:1


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. Tim-Let Lumpoe/magma-app_extracted/magma-app/src/pages/Peta.jsx has 1594 code lines and JSX is 66% of own code, so I16 = yes. **Nilai Implementasi: 5 -> 4.**
