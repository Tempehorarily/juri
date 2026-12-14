### Siap Siaga ICT (folder 98_faridannas1196__siap-siaga)
Type: git   Parts: Backend (Express + MySQL), Frontend (React/Vite), Chatbot (Next.js), ChatbotLokal (Streamlit + Ollama), root server.js (legacy, not wired)   Stack: Node.js/JS/TS, Python   Commit: f5856e4 2026-12-13 20:21:40 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K2,K5 | S3,S4 | 5 | K2: Backend/models/userModel.js:11, reportModel.js:24, alertModel.js:19, contentModel.js:65, notificationModel.js:241 query 5 tables with no schema (only otpModel.js:16 and newsNotifier.js:15 CREATE TABLE); K5: Backend/services/mailService.js:10 Gmail SMTP fixed host, required for register OTP (authController.js:73-84,394); S3: Backend/config/jwt.js:3-4 throws on missing JWT_SECRET at startup (server.js:9 -> authRoutes.js:3 -> authController.js:7); S4: all MAGMA calls in Backend/services/magmaService.js (:72,:118,:204,:231,:269) |

Not deducted: K1 no (MySQL; uploads on local disk but deploy target unknown), K3 no (volcano status fetched from MAGMA, DisasterMap.jsx:232; status literal only in unused beritaData.js/newsFallback.js), K4 no (CPD dup_pct 0.9).
Not earned: S1 (no compose), S2 (no migrations; BORDERLINE-S2-SINGLE noted), S5 (no CI), S6 (no Dependabot/Renovate), S7 (no monitoring init).

Flags: PROPRIETARY (Gmail SMTP counted; GNews API optional, not counted; Esri/ArcGIS tiles with OSM in switcher, not counted; Groq only in unwired root prototype, not counted)
Strength: one clean MAGMA client module in the backend, frontend goes through the backend proxy.   Weakness: no schema for the core MySQL tables, so the database cannot be recreated from the repo.
Confidence: medium   Not verified: deploy targets (no deploy config in repo); whether Gmail SMTP should count as a proprietary component (fixed host via nodemailer service 'gmail') - hand-check suggested.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **5** (M: K2,K5; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
