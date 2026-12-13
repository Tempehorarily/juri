### Tim dadakan (folder 49_fathulalim958-tech__GEOCARE)
Type: git   Parts: fullstack (Next.js 15 App Router: UI + API route handlers)   Stack: node/TypeScript   Commit: 473e27c 2026-12-13 19:09:37 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I2,I8,I13,I18 | P3,P5 | 2 | I1 src/app/api/reports/auth/route.ts:63 (hard-coded officer passcodes, echoed in 401 msg :69) + src/components/hud/UserGuideModal.tsx:121 (demo code in client UI); I2 no .env.example (README.md:80-110 only); I8 osv: zod 3.25.76 GHSA-mrhx-c7xc-m3w5 (direct), postcss 8.4.31 via next GHSA-6g55-p6wh-862q/GHSA-r28c-9q8g-f849; I13 src/services/simulator/geographicDataService.ts:172-173 `.catch(() => null)` on MAGMA calls, src/app/api/flights/metadata/route.ts:56; I18 src/app/api/magma/wms/route.ts:4 MAGMA WMS URL hard-coded, no override. P3 zod in handlers (reports/route.ts:42,177; ai/copilot/route.ts:6,38); P5 tests/flights.test.ts 5 cases / 24 asserts on own code |

M = 5, P = 2, Score = 5 + 2 - 5 = 2.

Flags: CRITICAL-SECURITY (hard-coded officer access codes in source, demo code in client UI), PROPRIETARY (Esri ArcGIS tiles hypsometricProtocol.ts:20; Groq/OpenAI/Gemini LLM orchestrator.ts:58-81; Google Fonts layout.tsx:31)
UNLISTED: fallback JWT secret src/lib/auth.ts:26-28; user picks own role (incl. PETUGAS) at login with any shared code (reports/auth/route.ts:15,63); anonymous DELETE of shared simulation history (simulator/history/route.ts:60-69); MAGMA defaults to mock unless USE_MOCK_MAGMA="false" (client.ts:607); tests not wired to an npm script.

Strength: Clean services layer, MAGMA server-side only with token reuse, cache, stale fallback and timeouts on every outbound call; zod validation and validated uploads (size, MIME, magic bytes).
Weakness: Officer access relies on hard-coded shared passcodes (one shown in client UI), silent catches in MAGMA/data paths, high-severity runtime deps (zod, postcss via next), no CI, no security headers, no rate limit beyond /api/geology.

Confidence: medium   Not verified: I2 is strict (README documents all env names with placeholders but no .env.example file; juror may treat README block as template, which would give 3); P5 counts are from reading the single test file; runtime behaviour not checked (static only).
