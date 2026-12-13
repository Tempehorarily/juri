### One and Only (folder 31_vale286__kawaljalur)
Type: git (shallow)   Parts: fullstack (Next.js app + API routes)   Stack: Next.js 16 / React 19 / TypeScript, node:sqlite, Leaflet, Docker+Caddy   Commit: 49b460a 2026-12-13 20:49:26 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I12,I13,I18 | P2,P5 | 4 | I12: src/app/api/wms/feature-info/route.ts:41 fetch to MAGMA WMS without timeout; I13: src/lib/magma-client.ts:148 `catch { row = null; }` (also :262, feature-info/route.ts:65) discards errors silently; I18: src/lib/magma-client.ts:14 MAGMA BASE_URL hard-coded, no env override. P2: Caddyfile:4-9 security headers, wired in docker-compose.yml:36-50; P5: tests/rules.test.mjs 9 cases / 27 asserts on own src/lib/rules.ts + sanitize.ts |

M = 3, P = 2 -> 5 + 2 - 3 = 4.

Flags: NO-HISTORY (shallow clone, 1 commit)
UNLISTED: GET /api/shipments and /api/decisions (with CSV export) are readable without login; login lockout keyed on spoofable X-Forwarded-For; `next lint` script while on Next 16 (command removed upstream, not verifiable from source); WMS proxy forwards bbox/width/height/x/y unchecked; cookie `secure` depends on x-forwarded-proto.
Notes: demo is hosted on Vercel, and the README documents Docker+Caddy as the open-source alternative. Not flagged PROPRIETARY because this is hosting, not a component.

Strength: clean server-only MAGMA client with timeout, TTL cache in SQLite, fallback to labelled snapshot data, and a 2-min failure cooldown. Inputs on write routes are checked by allowlists and length bounds. Real unit tests cover the segment-labelling rules.
Weakness: no CI, logger, central error handler, health endpoint or general rate limit. Some catches drop errors silently. The WMS proxy has no timeout. MAGMA URLs are hard-coded.

Confidence: medium (P2 counted from the Docker/Caddy deploy config, but the live demo runs on Vercel without it; P3 was not counted because only inline checks exist and there is no schema layer).
Not verified: runtime behaviour (static review only); git history (shallow); whether `npm run lint` works on the installed Next version.


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 4 -> 4.** Mistakes now: I12,I18. Practices now: P5. Flags: NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Single Next.js fullstack app at '.', live on Vercel (APP_URL kawal-jalur.vercel.app; README.md:88-92 'Demo Publik Cepat (Vercel)'). No vercel.json; next.config.mjs has no headers. Docker+Caddy (docker-compose.yml, Caddyfile) is only the documented alternative, not the live deploy.

- I1: no -> no (same). gitleaks 2 hits src/lib/local-store.ts:4-5 are localStorage key-name constants (not secrets); demo login and secrets read from env only (src/lib/env.ts:56-62); .env.example:8 DEMO_DISPATCHER_PASSWORD empty; README.md:61,92 names variables only, no values; no hard-coded password/token found in src or README
- I13: yes -> no (changed). magma-client.ts:148 snapshot parse failure -> row null, but buildFallbackResult (magma-client.ts:191-205) still returns meta.error with the MAGMA error, shown in UI via KawalJalurApp.tsx:371-375 and HeaderBar.tsx:117-121 'Bukan data terkini' -> visible error state; magma-client.ts:262 only ignores parsing of the error body, the HTTP error is still reported (:269-271); feature-info/route.ts:65 JSON parse failure falls through to returning the real text body (:69-74), not fake data; KawalJalurApp.tsx:144 ignores non-JSON error body then throws (:146); local-store.ts:13 localStorage read (excluded side storage)
- P1: no -> no (same). only login lockout src/lib/auth.ts:62 checkLoginRateLimit used in src/app/api/auth/login/route.ts:21; no limit on general API routes (overview, shipments, decisions, wms)
- P2: yes -> no (changed). Live app is on Vercel: no vercel.json, no headers() in next.config.mjs, no middleware/proxy, no headers set in route handlers; Caddyfile:4-9 headers apply only to the Docker+Caddy alternative which does not serve the live app. Cookie sameSite 'lax' (login/route.ts:67) is not a CSRF guard.
- P4: no -> no (same). no logger and no console logging in src; no central error handler, only per-route try/catch (e.g. src/app/api/overview/route.ts:44-47)


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. src/components/MapCanvas.tsx has 862 code lines and TypeScript is 86% of own code, so I16 = yes. **Nilai Implementasi: 4 -> 3.**
