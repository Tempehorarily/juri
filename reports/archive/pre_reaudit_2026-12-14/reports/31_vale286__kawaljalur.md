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
