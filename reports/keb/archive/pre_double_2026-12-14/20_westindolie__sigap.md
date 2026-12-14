### Info Proyek Kanda? (folder 20_westindolie__sigap)
Type: git   Parts: BE (sigap-api, Node on Vercel) + mobile (sigap_app, Flutter)   Stack: Node 22 / Flutter   Commit: a4e38ba 2026-12-13 19:05:18 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S3 | 6 | S3: sigap-api/lib/magma.js:28 throws on missing MAGMA_BASE_URL, run at startup via api/index.js:5 and scripts/server.mjs:7 |

Checked, no mistake: K1 (user data is per-device SQLite, sigap_app/lib/core/db.dart:10-12; backend only caches), K2 (CREATE TABLE in db.dart:37-79), K3 (assets/fallback.json is a dated, labelled fallback used only on network failure, magma_repository.dart:117-124, add_kandang_screen.dart:260), K4 (CPD dup_pct 0.0), K5 (Gemini optional gemini.js:616 + local fallback chat_controller.dart:399-400; Google Maps is a deep link only, with OSRM/OSM in-app).
Practices not earned: S1 (no compose), S2 (inline schema, no migration files), S4 (app.js:68,74 and scripts/login-once.mjs:60 call MAGMA outside lib/magma.js), S5 (no CI), S6 (no dependency bot), S7 (no monitoring).

Flags: PROPRIETARY (Google Gemini API: optional, not counted; Google Maps directions deep link: not counted)
Strength: clean single MAGMA client for data endpoints with caching, optional AI with offline fallback, user data kept on device by design.
Weakness: no compose, migrations, CI pipeline, dependency bot or monitoring; camera-photo proxy bypasses the MAGMA client.
Confidence: medium   Not verified: CPD skipped tanya_screens.dart (Dart lexer error); S3 covers one required setting only; S4 no rests on the photo proxy and a manual login helper (borderline).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
