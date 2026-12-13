### NavigaSiaga (folder 109_drive)
Type: drive/zip   Parts: backend (Express) + frontend (Next.js)   Stack: Node/Express 5, Next.js 16, React-Leaflet, zod, helmet, turf   Commit: drive/zip (no history)
Aspect: Implementasi (row 109, live row 108)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I5,I9,I18 | P2,P3,P7 | 5 + 3 - 3 = **5** | I5: backend/src/app.js:51-66 POST /api/active-users only presence-checks name/coords; `initial` stored unbounded and rendered raw into divIcon HTML (frontend/src/components/EvacuationMap.jsx:55,192). I9: README.md has no dependency scan. I18: frontend/src/app/page.js:30 BACKEND_URL `http://localhost:5000` hard-coded; magmaService.js:10 LOGIN_URL hard-coded. P2: app.js:13 helmet(). P3: app.js:20-23,85 zod schema. P7: app.js:25 /api/health. |

Flags: MOCK-DATA (magmaService.js:87-134 invented volcano hazards labelled "MAGMA Indonesia, PVMBG" with current timestamp, served and cached when credentials are missing or MAGMA fails, :142-216), NO-HISTORY
Strength: Clean small backend with a service layer, timeouts on every outbound call, token caching, zod validation and helmet.
Weakness: Fake hazard fallback presented as live MAGMA data; public active-users API with no auth/validation (stored-XSS path, phone numbers exposed); hard-coded backend URL.
Confidence: medium   Not verified: git history; MAGMA endpoint conformance (URLs look sanitised); whether any deploy exists (no deploy config, APP_URL is a Drive folder). Borderline: I17 (duplicate page.js + code-dump .txt recorded as UNLISTED, not counted).
