### kemarin kita gagal di gdgoc itb jadi kita coba daftar disini (folder 17_rayysss__kabarin)
App: Kabarin (sheet row columns look shifted)
Type: git (shallow)   Parts: Node server (server.js, lib/) + PWA frontend (public/)   Stack: Node 22 built-in http, web-push, Leaflet, vanilla JS   Commit: 928a913 2026-12-13 19:17:51 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I12,I13 | P2,P3,P4,P5 | 7 (5 + 4 - 2) | I12: server.js:66 webpush.sendNotification has no timeout, public/app.js:246 Nominatim fetch has no AbortSignal (the MAGMA calls do have one, lib/magma.js:18). I13: public/app.js:149 empty `catch {}` on the /api/location fetch, app.js:228,289 `.catch(() => {})` on POST /api/subscribe. P2: server.js:157-160 CSP/nosniff/Referrer/Permissions-Policy. P3: lib/validate.js:7-35 used at server.js:124,132, plus query bounds at server.js:97-100. P4: server.js:161-170 central handler that logs errors, plus console.error at :56,:69. P5: test/core.test.js has 6 cases and 21+ assertions on own modules. |

Not counted: I6 UNVERIFIABLE (the app-URL cell holds a description, not a URL). P1 no: the 30/s cap at server.js:104-107 protects the outbound MAGMA quota and does not limit inbound clients. P6 no: there is no CI. P7 no: there is no health route.
Unlisted: the in-memory zone cache is cleared in one go (server.js:109). Push notifications are sent one by one in a single loop (server.js:63-71). The README has no AI disclosure (that belongs to another aspect).

Flags: NO-HISTORY
Strength: The structure is small and clean. MAGMA access is server-only, with a timeout, a cached token, 401 handling and checks on the response shape. Input validation is strict, security headers are set, and real unit tests cover the core logic. The npm audit result is documented.
Weakness: The browser and push outbound calls have no timeout. A few client-side API failures are silently swallowed. There is no CI and no health endpoint.
Confidence: medium (I12 and I13 depend on counting the web-push call and the client-side calls. The core MAGMA path is clean.)
Not verified: commit history (shallow clone); the demo URL scheme (no URL in the sheet cell); runtime behaviour (static review only).
