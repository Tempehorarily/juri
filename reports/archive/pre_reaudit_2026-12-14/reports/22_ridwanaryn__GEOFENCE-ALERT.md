### hore hore sebelum lulus (folder 22_ridwanaryn__GEOFENCE-ALERT)
Type: git   Parts: backend (Fastify/TS) + web (Next.js) + mobile (Flutter)   Stack: node, flutter   Commit: 7aa8d00 2026-12-13 21:10:19 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I7,I8,I9,I10,I12,I13 | P1,P3,P5,P7 | 5 + 4 - 7 = **2** | see below |

Mistakes:
- I1: web/src/app/login/page.tsx:107-108 hard-codes the demo BPBD_ADMIN login (value redacted, "admi...") in client code; the account is auto-provisioned in backend/src/db/seeds/seedData.ts:8-10. gitleaks found nothing.
- I7: web/src/components/HazardMap.tsx:99 and mobile/lib/features/map_home/map_home_screen.dart:631 load the MAGMA host (vsi.esdm.go.id public WMS) straight from the browser and the app. No credentials are sent. This is a judgment call.
- I8: osv flags runtime lockfiles: fast-jwt 5.0.6 CRITICAL (transitive via @fastify/jwt), zod 3.25.76 HIGH (direct), postcss 8.4.31 HIGH (web).
- I9: none of the docs (README, ARCHITECTURE, API_INTEGRATION, PRD, EXECUTION, DESIGN) has a dependency scan result.
- I10: backend/src/realtime/socket.ts:11 sets Socket.IO `cors: { origin: true, credentials: true }`, which reflects any origin with credentials. This is a judgment call.
- I12: backend fetch calls have no timeout or AbortSignal: magmaV2Client.ts:204,244; magmaPublicClient.ts:35,57,107; bmkgClient.ts:30. The mobile app does use `.timeout()`.
- I13: scheduler.ts:41,47,75 use `.catch(() => null)` and magmaV2Client.ts:266 uses `.catch(() => [])`. These drop MAGMA errors without logging them. There is also mobile api_client.dart:192 `catch (_) {}`.
- I18 was not counted separately: the only hard-coded host is the same MAGMA WMS URL as I7, so it is one root cause.

Practices:
- P1: app.ts:43 applies a global @fastify/rate-limit (300 requests per minute).
- P3: zod schemas with safeParse on every body route (admin.ts:11-59, publicMobile.ts:7-50, auth.ts:40). publicMobile.ts:112 bounds lat/lng.
- P5: 13 cases and 101 assertions. backend/tests/api.test.ts has 7 cases and 55 assertions, e2e_demo_flow.test.ts has 2 and 34, mobile/test/geofence_engine_test.dart has 4 and 12. They test the team's own app, ingestion and geofence code.
- P7: app.ts:85 has a `/health` route that also reports the quota.
- Not counted: P2 (no security headers), P4 (Fastify logger is on but there is no setErrorHandler), P6 (no CI).

Unlisted (no points):
- socket.ts:14-20 broadcasts SOS personal and medical profiles and breach locations to any socket that connects, without authentication.
- env.ts:25 falls back to a known default JWT_SECRET.
- magmaPublicClient.ts:107 fetches a capUrl taken from the remote feed without a host allow-list.
- The SOS status read is gated only by device_id.
- The iOS project is incomplete (no Runner.xcodeproj).

Flags: CRITICAL-SECURITY (demo admin credentials in the web client, login/page.tsx:107-108); PROPRIETARY (Firebase FCM in backend firebase-admin and mobile firebase_messaging; an HTTP polling fallback is documented)
Strength: clean layering (routes / store / ingestion), zod validation everywhere, rate limiting, MAGMA token reuse with a login cooldown and circuit breaker, and real tests.   Weakness: a client-side demo admin login, vulnerable runtime deps with no scan in the docs, no outbound timeouts, and silently swallowed ingestion errors.
Confidence: medium   Not verified: history (shallow clone); whether postcss is reachable at runtime; I7 and I10 are literal readings the juror should confirm (if both are dropped the score becomes 4).


**Ruling 14 Dec:** public MAGMA WMS tiles in the client are not I7 (CRITICAL-SECURITY flag for that removed). Mistakes I1,I8,I9,I10,I12,I13; practices P1,P3,P5,P7. **Score 3** (was 2).
