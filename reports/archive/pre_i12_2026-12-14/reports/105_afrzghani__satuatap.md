### Lontong Sagu (folder 105_afrzghani__satuatap)
Type: git (shallow)   Parts: backend (Express) + frontend (React/Vite PWA), one package   Stack: Node 22, Express 5, React 19, Leaflet, web-push   Commit: bd79d73 2026-12-13 23:39:59 +0700
Aspect: Implementasi (row 105, live row 104)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I18 | P2,P3,P5,P7 | 8 (5 + 4 - 1) | I18: backend/volcano.js:7 MAGMA base URL hard-coded, no override (also location-profile.js:61, Ollama host report-summary.js:13). P2: backend/server.js:18-26 security headers middleware (+ vercel.json:17-27). P3: server.js:38-45, address-search.js:7, notifications.js:160,166, report-summary.js:91. P5: backend/test/*.test.js, 18 cases / ~87 assertions on own modules. P7: server.js:28 /api/health. |

Not credited: P1 (only per-endpoint caps such as address-search.js:10-13 and server.js:46; no general API limiter), P4 (central handler server.js:73-77 does not log; only 2 scattered console.warn, borderline), P6 (no CI).
The live app is on Firebase Hosting, but the repo has no Firebase config, and vercel.json points to a missing api/dispatch.js. So P1, P2 and P4 were judged on the wired-up Express server (the no-deploy-config rule).

Flags: NO-HISTORY, PARTIAL-SOURCE (vercel.json:8,14 references a missing api/dispatch.js; no Firebase config for the live URL), PROPRIETARY (optional Gemini API in report-summary.js:32, Ollama alternative documented; Firebase Hosting)
Unlisted: the missing Vercel function file is deploy config, not an I20 script/CMD/README command.
Strength: Careful MAGMA client: token reuse with a 1/hour login cooldown, a request budget, timeouts on every outbound call, shape checks and stale-marked fallbacks with visible error states, plus real tests.
Weakness: MAGMA and Ollama hosts are hard-coded; no general rate limiter, CI or logged central error handling; the live deploy path is not in the source.
Confidence: high   Not verified: the live deployment wiring (Firebase/Vercel function absent); behaviour at runtime (static review only); git history (shallow).
