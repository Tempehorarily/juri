### Siap Siaga ICT (folder 98_faridannas1196__siap-siaga)
Type: git   Parts: Backend (Express+MySQL), Frontend (React/Vite), Chatbot (Next.js), ChatbotLokal (Streamlit), legacy root server.js   Stack: Node.js, Python   Commit: f5856e4 2026-12-13 20:21:40 +0700
Aspect: Keberlanjutan (row 98, live row 97)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K2,K5 | S3,S4 | 5 | K2: Backend/models/reportModel.js:24 (incident_reports), userModel.js:11, contentModel.js:65, alertModel.js:19 — no schema (CREATE TABLE only otpModel.js:16, newsNotifier.js:15; no .sql/migrations). K5: Backend/services/mailService.js:9-15 Gmail SMTP fixed host, required for signup OTP (authController.js:72-85, 391-406), no alternative named. S3: Backend/config/jwt.js:3-5 throws at startup (server.js:9 -> authRoutes.js:3 -> authController.js:7). S4: Backend/services/magmaService.js:4,72 only MAGMA caller. |

Not deducted: K1 no (records in MySQL; uploads on local disk but deploy target unknown; in-memory subscribers only in legacy root server.js not used by the Frontend). K3 no (volcano status only from live fetch, DisasterMap.jsx:232-241; "Level Siaga" headline only in dead files beritaData.js/newsFallback.js). K4 no (CPD dup_pct 0.9).
No practice: S1 (no compose), S2 (no migrations), S5 (no CI), S6 (no Dependabot/Renovate), S7 (no monitoring).

Flags: PROPRIETARY — Gmail SMTP (counted); GNews (optional, BeritaPage.jsx:50-56 allSettled); Esri ArcGIS tiles (cleared, OSM layer DisasterMap.jsx:28-35); Groq (legacy non-running server.js only; Ollama in ChatbotLokal). CARTO named only in .env.example, unused.
Strength: one clean server-side MAGMA client with token cache and timeouts; secret check stops startup.
Weakness: no DB schema for the main tables (users, reports, content, alerts, notifications) and signup depends on Gmail SMTP with a hard-wired host.
Confidence: high   Not verified: live deploy target (no deploy config in repo); whether the live app runs the legacy root server.js.
