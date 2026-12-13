### GEO-SIGAP AI (folder 2_Inkayns__geo-sigap-hackathon-2026)
Stack: PHP Laravel + Kotlin   Aspect: Implementasi
| Kolom | Mistakes | Practices | Skor (5+min(P,5)-M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I3,I9,I16,I17 | P4,P7 | 3 | see reports/facts/2_Inkayns__geo-sigap-hackathon-2026.json |

Mistakes: {"I3": "web/routes/api.php security-audit POST -> Api/SecurityVaultController.php:25-41 save_vault writes MAGMA app id/secret, no auth; AlertSignalController clear and BroadcastController POST also open (bootstrap/app.php:19-26 only adds CORS/logger)", "I9": "no scan result in README/docs/SECURITY.md", "I16": "apk/source/app/src/main/kotlin/com/geonova/geosigap/GeoSigapMobileApp.kt 2481 lines (42% of Kotlin)", "I17": "apk/GEO-SIGAP.apk 13.8MB, packages/*.zip (source duplicates), 328MB demo mp4 inside repo"}
Practices: {"P4": "Log:: in Admin/AdminPanelController.php:40 + bootstrap/app.php:28-31 JSON exception rendering", "P7": "bootstrap/app.php:14 health '/up'"}
Notes: I5: public POST validation partial (filter_var/is_numeric) not counted; tests are Laravel ExampleTest only; md5 cache key (laravel_helpers.php:97) not a mistake
