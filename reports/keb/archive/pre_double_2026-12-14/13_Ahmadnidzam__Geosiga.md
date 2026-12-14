### Jos.js (folder 13_Ahmadnidzam__Geosiga)
Type: git   Parts: server (Laravel BE + panel), mobile (Flutter Android) + geosiga_map package, tools (Python)   Stack: PHP/Laravel 13, MySQL, Flutter   Commit: 5bda8e5 2026-12-13 18:44:49 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2,S4 | 7 | S2: server/database/migrations/2026_12_11_000001..000006 (own tables); S4: server/app/Services/Magma/MagmaClient.php:150 sole MAGMA caller (HazardFetcher.php:45 injects it) |

K1 no (all user/operator data in MySQL via Eloquent; uploads on local disk, target unknown). K2 no (own migrations). K3 no (volcanoes.json = coordinates only; landing mockup labelled SIMULASI). K4 no (CPD dup_pct 0.0; route_page.dart skipped by lexer). K5 no (FCM optional with polling fallback, push.dart:50-52, live_data.dart:50, alt ntfy/UnifiedPush stated in docs/komponen-dan-lisensi.md:70; z.ai off by default geosiga.php:26, OpenAI-compatible configurable base URL).
S1 no (no compose), S3 no (no startup validation, AppServiceProvider boot empty), S5 no (no CI), S6 no, S7 no.

Flags: PROPRIETARY (Firebase Cloud Messaging - not counted; z.ai LLM API - not counted)
Strength: single MAGMA client module, full own migrations, every proprietary service optional with open alternative.   Weakness: no compose/CI/dependency bot/monitoring; no startup config check.
Confidence: high   Not verified: deploy target (no deploy config; docs mention VPS); CPD skipped route_page.dart (778 lines) and Blade templates.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **7** (M: -; P: S2,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
