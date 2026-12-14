### GEO-SIGAP AI (folder 2_Inkayns__geo-sigap-hackathon-2026)
Type: git   Parts: web (Laravel fullstack + MySQL), Android app (Kotlin/Compose, BFF client)   Stack: PHP Laravel 11, vanilla JS/Leaflet, Kotlin   Commit: 22789cd 2026-12-13 10:30:36 +0700
Aspect: Keberlanjutan (independent double scoring)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K3 | S2,S4 | 6 | K3: apk/.../assets/magma_official_snapshot.json:1 levels loaded HazardCalculator.kt:117 -> GeoSigapMobileApp.kt:141-144, shown on Beranda "Pantauan Live 69 Gunung Api" (GeoSigapMobileApp.kt:748, :941 "Lv N", :885-889 counts), kept when BFF fetch fails (HazardCalculator.kt:561, GeoSigapMobileApp.kt:216-219), no visible demo/offline label. S2: web/database/migrations/2026_12_11_000001_create_geo_sigap_tables.php:12-107, 2026_12_12_000002_add_admin_and_api_logs.php:11-27. S4: web/app/Services/Engine/magma_client.php:88,137,159 sole MAGMA caller; MagmaController.php:83 etc. call into it; Android calls only the BFF. |

Other items: K1 no (records in MySQL; local files hold only credential vault and a TTL alert flag). K2 no (migrations + schema.sql). K4 no (CPD dup_pct 1.1%). K5 no (all proprietary parts cleared). S1 no (no compose), S3 no (no startup config check), S5 no (no CI), S6 no (no Dependabot/Renovate), S7 no (no error tracking/metrics).

Flags: PROPRIETARY: Esri/ArcGIS tiles (not counted, BIG RBI government basemap in layer switcher app.js:279/288, MobileMapView.kt:279), Google Maps tiles (not counted, fallback only MobileMapView.kt:295), CARTO tiles (not counted, fallback only MobileMapView.kt:300), Fonnte WhatsApp (not counted, optional wa_formatter.php:70-72), Meta WhatsApp Cloud API / Twilio (not counted, code never called), Gmail SMTP default host (not counted, host configurable email_gateway.php:312).
Strength: one clean MAGMA client module with token reuse and cooldown, plus own Laravel migrations for every table.
Weakness: the Android app ships a bundled level snapshot shown as "Pantauan Live" with no label when the server is unreachable; no compose, CI, startup config check or monitoring.
Confidence: high   Not verified: live deploy target (no deploy config); whether the server snapshot file (storage/app/geosigap/magma_official_snapshot.json, not in repo) exists on the host; app.js skipped by the CPD JS lexer (R15).
