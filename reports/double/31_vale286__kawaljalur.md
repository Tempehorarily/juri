### One and Only (folder 31_vale286__kawaljalur)
Type: git   Parts: fullstack (Next.js app + API routes)   Stack: Node / Next.js 16, React 19, Leaflet, node:sqlite   Commit: 49b460a 2026-12-13 20:49:26 +0700
Aspect: Implementasi (live row 30)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I5,I12,I13,I18 | P2,P5 | 3 | I5 src/app/api/wms/feature-info/route.ts:11-16 (bbox/width/height/srs/x/y forwarded with no checks); I12 wms/feature-info/route.ts:41 (fetch without timeout); I13 src/lib/magma-client.ts:148 (snapshot read error dropped, `row = null`, no log; also :262); I18 src/lib/magma-client.ts:14 (MAGMA base URL hard-coded, no override); P2 Caddyfile:4-9 + docker-compose.yml caddy service; P5 tests/rules.test.mjs (9 cases, ~28 assertions on rules.ts/sanitize.ts) |

Not mistakes: I1 gitleaks hits at local-store.ts:4-5 are localStorage key names. MAGMA token stays on the server (magma-client.ts:247-254). Client loads only public WMS tiles. osv found 0 issues, semgrep found 0. README reports npm audit. .env.example is present. lockfile is present. Writes need a signed session cookie.
Not practices: P1 is a login-only limit. P3 uses ad-hoc typeof checks, no schema. P4 has no logger and no central handler (0 console calls in src). P6 has no CI. P7 has no health route (compose healthcheck probes /api/auth/session).

Flags: PROPRIETARY (Vercel hosting for the demo, Google Fonts via next/font; README gives Docker+Caddy as the open-source alternative)
UNLISTED: GET /api/decisions and /api/shipments (with CSV export) are open without auth. Login rate limit uses a spoofable X-Forwarded-For. Cookie `secure` depends on x-forwarded-proto. Tooling scripts have no fetch timeouts. Server code has no logging.
Strength: Clean server-side MAGMA client with cache, cooldown, timeout, snapshot fallback and a stale label. Real unit tests cover the risk rules.   Weakness: Error paths are silent (no logging, swallowed catches). The WMS proxy has no timeout and does not check its input.
Confidence: medium   Not verified: P2 counts Caddy headers from the documented Docker deploy, but the live Vercel demo does not use them (juror may want to revisit). I5 rests only on the WMS proxy params, which are URL-encoded to a fixed host (low impact). History not checked.
