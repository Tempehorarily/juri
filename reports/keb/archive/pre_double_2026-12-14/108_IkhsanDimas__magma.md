### HADASAN (folder 108_IkhsanDimas__magma)
Type: git   Parts: Laravel backend + Blade/vanilla JS frontend (one app, Vercel vercel-php)   Stack: PHP 8.3 / Laravel 13, Postgres (Supabase), Leaflet + OSM   Commit: cfd6c2d 2026-12-13 23:28:10 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2,S4 | 7 | S2: database/migrations/2026_12_12_112746_create_volcanoes_table.php:14, ..._112756_create_activity_reports_table.php:14, ..._112807_create_sync_logs_table.php:14; S4: all MAGMA calls in app/Services/ (MagmaAuthService.php:67-68, MagmaApiService.php:124-126), frontend calls only /api |

K1 N/A (no server-side user data; checklist/prefs in localStorage). K2 no (own migrations cover all tables queried). K3 no (data.js:323 seed levels and VolcanoSeeder replaced by the live fetch, app.js:431-448; seed used only on failure). K4 no (CPD dup_pct 0.0, 25 files). K5 N/A (no proprietary runtime component: Leaflet + OSM, Postgres by connection; Google Maps directions is a plain link).
S1 no (no compose), S3 no (no startup config check), S5 no (no CI), S6 no, S7 no.

Flags: none (no proprietary families)
Strength: clean MAGMA client layer in app/Services with versioned migrations for its own tables.   Weakness: no CI/delivery pipeline, no startup config validation, no monitoring.
Confidence: high   Not verified: whether the Vercel deployment actually runs migrations (Procfile/nixpacks run them; vercel.json does not); Blade template outside the CPD measure.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K3:no>yes.
- Score now: **6** (M: K3; P: S2,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
