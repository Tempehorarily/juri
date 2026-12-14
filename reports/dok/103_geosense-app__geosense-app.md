### E-BANK (folder 103_geosense-app__geosense-app; 103_geosense-app__geosense-backend)
Type: git (two repos)   Parts: mobile (Flutter) + backend (NestJS)   Stack: Flutter/Dart, NestJS/TypeScript (pnpm)   Commit: app 1fa6456 2026-12-14 01:21 +0900; backend b9dbe50 2026-12-14 00:45 +0900
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D1,D2,D3,D6,D8,D9,D10 | none | 1 (5+0-7 = -2, limited to 1) | see below |

- D1: app README.md:1-8 gives name and some features, but never states the problem the app solves. The backend README is the unmodified NestJS starter, so it is not team docs.
- D2: the backend has no team install or run steps. backend README.md:24-26 is the template ("Nest framework TypeScript starter repository"), and app README.md:44 only links to the backend repo by an external URL.
- D3: the backend requires MAGMA_BASE_URL, MAGMA_APP_ID and MAGMA_SECRET_KEY (src/config/configuration.ts:7-16). backend/.env.example lists them, but no team doc names them or points to the template.
- D6: app README.md:33-37 lists 3 packages with all four fields. That is 3 of 25 direct runtime deps (app 11 + backend 14) = 12%.
- D8: app README.md:15,18,21 say to set the URL with `--dart-define=API_BASE_URL`. The app reads no dart-define anywhere (no String.fromEnvironment). It reads API_BASE_URL only from the `.env` asset via flutter_dotenv (lib/config/api_config.dart:15,25,43).
- D9: no dependency scan result in any doc.
- D10: app README.md:4-5 says the Panduan steps and attribution are still TODO. assets/panduan.json:8-30 has the steps and a BNPB `sumber` block per scenario. app README.md:40-41 says location is used only in the foreground. lib/services/background_monitor.dart:112 reads location in the background service, which main.dart:79 starts.
- Not mistakes: D4 and D5 pass, at the minimum (README.md:3,6-7 give Flutter -> NestJS -> MAGMA earthquake data, and OSM via the backend). D11: no placeholders and no relative links.
- Practices: none. No diagram, no own-API reference, no deploy guide, no usage guide, no structure map (there is a dev note at README.md:24-29), and no limitations section.

Flags: DOC-OUTSIDE-REPO (README.md:35-37 pub.dev, :44 backend GitHub link)
UNLISTED: pubspec.yaml:70 needs a `.env` asset, which is gitignored and never mentioned in the README, so the build likely fails without it. The backend README is a template. backend/AGENTS.md is an AI file.
Strength: the app README has concrete Flutter run commands for Chrome, emulator and device, plus a correct component table for 3 packages.
Weakness: the backend (the part that holds all the MAGMA logic) has no team documentation at all. The short app README contradicts the code twice and documents a URL mechanism the app does not use.
Confidence: medium (D1 is borderline; even with D1 = no the score stays 1)
Not verified: whether the build actually fails without `.env` (static review only).
