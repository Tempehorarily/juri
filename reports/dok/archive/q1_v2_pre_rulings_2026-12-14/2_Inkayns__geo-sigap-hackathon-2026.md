### GEO-SIGAP AI (folder 2_Inkayns__geo-sigap-hackathon-2026)
Type: git   Parts: web (Laravel fullstack), apk/source (Kotlin Android)   Stack: PHP Laravel 13 + MySQL, Kotlin + Jetpack Compose   Commit: 22789cd 2026-12-13 10:30:36 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D9,D10 | Q1,Q4,Q7 | 5 | D6: no component list with version/source/licence (0/14 direct runtime deps). D9: no named dependency scan result in any doc. D10: README.md:93 "7 API Controllers" vs 8 in web/app/Http/Controllers/Api/; README.md:94 "6 Eloquent Models" vs 8 in web/app/Models; README.md:103 "6 tabel" vs 8 CREATE TABLE in database/schema.sql; README.md:42 "0 kredensial di Git" vs sealed credentials in web/app/Services/Engine/secret_vault.php:46-64. Q1: README.md:59-68 mermaid. Q4: PDF Lampiran 1 (pp.19-24) 7 captioned screens + Lampiran 2 admin screens. Q7: PDF p16 "Batasan prototipe", p10 "Catatan teknis". |

Flags: DOC-OUTSIDE-REPO (README.md:10 live demo; PDF p1 links), UNLISTED (PDF Lampiran 3 contains team members' KTP images; sealed channel credentials in secret_vault.php, an Implementasi matter; web/README.md is the unmodified Laravel template)
Strength: Clear README with problem statement, feature pillars, MAGMA endpoint table, mermaid architecture and concrete Laravel install commands; long PDF with captioned screenshots and limitations.
Weakness: No component list or dependency scan; README counts (controllers, models, tables) and the "0 credentials in Git" claim contradict the source; no own-API reference, deployment guide or developer notes.
Confidence: medium   Not verified: PDF read mainly as extracted text (pages 10 and 21 rendered); D2 for the Android part rests on the prebuilt-APK install step only (no Gradle build command documented, judged borderline no); "32 rute REST" count is ambiguous and not counted.
