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
