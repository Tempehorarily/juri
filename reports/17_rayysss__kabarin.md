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


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 7 -> 7.** Mistakes now: I12,I13. Practices now: P2,P3,P4,P5. Flags: NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: no deploy config file (no railway/vercel/render/Procfile/Dockerfile). README deploy steps: README.md:79 'npm start' (package.json scripts.start -> node server.js) and README.md:83 run behind a Caddy HTTPS reverse proxy. The single Node server (server.js + lib/, serving public/) runs the live app.

- I1: no -> no (same). gitleaks.json: 0 hits; .env.example:4-16 empty values (MAGMA_SECRET_KEY=, MAGMA_TOKEN=) and placeholder mailto:tim@example.org; server.js:33 VAPID keys from env, fallback subject admin@example.org placeholder; no password/demo login in README.md or public/app.js
- I13: yes -> yes (same). public/app.js:289 (and :228) syncSub(...).catch(() => {}) discards a failed POST /api/subscribe after adding/removing a place (syncSub at :202-205 also ignores non-ok status), with no log and no error state; the UI keeps telling the user at public/app.js:195 'Notifikasi aktif untuk semua lokasimu' although the server never got the new place list, so alerts for the new place silently never arrive. Not I13: app.js:149 catch on /api/location leaves the panel at 'Memuat zona...' or shows old zones with their fetch date (app.js:141), no fake data; app.js:45 keeps last snapshot and shows its age (app.js:58); server.js:39 startup cache read; server.js:150 static 404; validate.js:33 falls through to throw; sw.js:23 push payload parse fallback (side work).
- P1: no -> no (same). server.js:104-107 only a global 30/s cap on /api/location, commented as staying under MAGMA's outbound limit (outbound protection, one route, not per client); no limit on /api/subscribe, /api/unsubscribe, /api/snapshot (server.js:114-137)
- P2: yes -> yes (same). server.js:156-160 every response of the deployed Node server sets Content-Security-Policy (strict policy server.js:29-30), X-Content-Type-Options nosniff, Referrer-Policy, Permissions-Policy in app code
- P4: yes -> yes (same). server.js:161-170 central try/catch around the whole request handler: status-aware consistent JSON error via send() (server.js:76-79, :169), internal errors logged with console.error (:168) without leaking detail; deliberate logs server.js:56 [refresh], :69 [push]
