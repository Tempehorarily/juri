### tel-iseng (folder 11_theepar__tel-iseng)
Type: git   Parts: backend (Go), mobile (Flutter/Kotlin Android), tools (offline Python, not runtime)   Stack: Go 1.27 + SQLite, Flutter, Python   Commit: e07b807 2026-12-13 16:52:40 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D8,D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 | 6 (5 + 5 - 4) | D6: no component list (docs/HACKATHON.md:25 only points to go.mod/pubspec.lock/Google Doc), 0/23 direct deps. D8: mobile/README.md:83 `./gradlew` but there is no gradlew in mobile/android (gitignored). D10: backend/README.md:321 "25 operasi" vs 35 operations in openapi.json; README.md:25 vs docs/HACKATHON.md:32 (VPS vector catalog served vs 404); tools/ranking/README.md:28,440 "shelters.json kosong" vs 504 entries. D11: docs/HACKATHON.md:26 "Tautan video final belum tercantum", :24 APK still to be attached, :27 attachment SIAGA-OSV-2026-12-13.json not in source. Q1 README.md:14-21 mermaid; Q2 backend/README.md:319-349 + openapi.json; Q3 backend/README.md:376-432; Q4 docs/HACKATHON.md:29-34; Q6 backend/README.md:46-58 + 445-459; Q7 backend/README.md:186-193 |

Flags: DOC-OUTSIDE-REPO (Google Doc docs/HACKATHON.md:25, Postman/FCM/ADC links in backend/README.md:254-262)
Strength: Very thorough docs: architecture diagrams, full config table plus .env.example, endpoint reference and OpenAPI, VPS deployment guide, limitations, an OSV scan result.
Weakness: No component list with licences; some stale or contradictory facts (operation count, VPS vector status, "empty" shelters.json) and unfinished submission notes.
Confidence: medium   Not verified: deployed VPS state (vector catalog 404 or not); D8 rests only on the gitignored Gradle wrapper (Flutter regenerates it on first build). Without D8 the score would be 7.


Updated 14 Dec 2026 (main session, targeted re-check after Toni's rulings): D8 → no. Only mismatch was mobile/README.md:83 ./gradlew, which Flutter generates on first build (gitignored by the Flutter template): not missing under the ruling of 14 Dec 2026. All other commands/paths match.
