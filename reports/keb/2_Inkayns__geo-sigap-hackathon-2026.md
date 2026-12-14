### GEO-SIGAP AI (folder 2_Inkayns__geo-sigap-hackathon-2026)
Type: git   Parts: web (Laravel fullstack, MySQL), mobile (Kotlin/Compose APK)   Stack: PHP Laravel + Leaflet; Kotlin   Commit: 22789cd 2026-12-13 10:30:36 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2,S4 | 7 | S2: web/database/migrations/2026_12_11_000001_create_geo_sigap_tables.php:12-107, 2026_12_12_000002_add_admin_and_api_logs.php:27. S4: web/app/Services/Engine/magma_client.php:88,137,159 is the only MAGMA caller; the mobile app calls only the BFF (HazardCalculator.kt:559-560). K4: CPD dup_pct=1.1. K5: every proprietary component is optional or has an alternative wired in code. |

Mistakes checked: K1 no (data in MySQL; the vault file sits on an unknown deploy target). K2 no (migrations and schema.sql). K3 no (the APK snapshot is the initial state, labelled not-live at HazardCalculator.kt:536-537, and is replaced by the live fetch at GeoSigapMobileApp.kt:216-219). K4 no (1.1%). K5 no.
Practices not earned: S1 (no compose file), S3 (no startup config check), S5 (no CI), S6 (no dependency bot), S7 (no monitoring).

Flags: PROPRIETARY. 7 families, 0 counted:
- Esri tiles: BIG RBI basemap in the layer switcher (app.js:279, GeoSigapMobileApp.kt:825).
- Google tiles and CARTO: mobile tile-error fallbacks only.
- Fonnte, Meta WhatsApp Cloud, Wablas and Twilio: optional, with a simulation mode when not configured (whatsapp_gateway.php:288,436).
Strength: one MAGMA adapter used by all server code, and versioned migrations for every app table.   Weakness: no compose, CI, startup config check, dependency bot or monitoring.
Confidence: medium (clearing Esri relies on BIG RBI counting as an open/public basemap; in mobile RBI mode Esri topo still loads underneath)   Not verified: the zips in packages/ were not extracted; the deploy target is unknown.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K3:no>yes.
- Score now: **6** (M: K3; P: S2,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
