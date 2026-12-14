### NusaCode (folder 24_waruvenantius-svg__magma_command)
Type: git   Parts: fullstack (Laravel)   Stack: PHP 8.3 / Laravel 13, Blade, Leaflet + OSM, Web Push (VAPID), MySQL   Commit: dd25560 2026-12-13 21:46:08 +0800
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | - | S2,S4 | 7 | S2: database/migrations/2026_12_10_000001..000006 (Schema::create :11), alters 2026_12_13_000001/000002; S4: all MAGMA calls in app/Services/MagmaService.php:86,157 (base URL config/services.php:8), no other caller |

Checked "no": K1 (push subscriptions in DB, MagmaController.php:185), K2 (own migrations for all tables), K3 (seeded Inerie 'waspada' DatabaseSeeder.php:22 is shown only through the labelled demo fallback on fetch failure, MagmaService.php:317-342 / index.blade.php:81; magma:sync overwrites DB levels, MagmaService.php:219-229), K4 (CPD dup_pct 0.0), K5 N/A (Leaflet/OSM, open Web Push standard, no proprietary service).
Flags: none (no proprietary components)
Strength: clean single MAGMA client service and versioned own migrations for every table.
Weakness: no compose, CI build/deploy, startup config check, dependency bot or monitoring.
Confidence: high   Not verified: deploy target (no deploy config); Blade views outside the CPD measure; whether the live MAGMA fetch succeeds with the team's invented volcano codes (map popup level from DB has no demo label - failure path only, noted as UNLISTED).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K3:no>yes.
- Score now: **6** (M: K3; P: S2,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.

## Update 14 Dec 2026: Toni's answers Q-A/Q-B
- Main session: K3 no under Toni ruling Q-B.
- Score now: **7** (M: -; P: S2,S4).
