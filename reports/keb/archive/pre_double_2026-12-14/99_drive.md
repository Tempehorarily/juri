### HIMAFI WAHANA EXPRESS (folder 99_drive)
Type: drive/zip   Parts: FE (static HTML/vanilla JS, Vercel static) + BE (Node/Express + PostgreSQL, Vercel function)   Stack: JS, Express 4, pg, Leaflet/OSM   Commit: drive/zip
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2,S4 | 7 | S2: backend/db/migrations/001_init.sql..004_translate_push.sql + runner backend/scripts/migrate.js:14-29; S4: all MAGMA calls via backend/src/lib/vsiClient.js:62,165 (no other caller) |

Checked no: K1 (all user data in Postgres, pool.js:15-22; Maps are caches), K2 (all tables in migrations), K3 (mock volcano data only on 501 + DATA CONTOH banner; pemda mock labelled and dated; archives are failure fallbacks labelled DATA ARSIP), K4 (CPD dup_pct 0.0, 22 frontend files skipped by lexer), K5 (Google Translate and Telegram both optional in code; LibreTranslate also wired). S1 no compose; S3 config/index.js:60-63 only warns; S5 workflow is a cron ping only; S6, S7 none.

Flags: PROPRIETARY (Google Cloud Translation: not counted, optional + LibreTranslate wired; Telegram Bot API: not counted, optional)
Strength: Versioned SQL migrations with a runner and a single MAGMA client module with token handling.   Weakness: No compose, no startup config check (warn only), no build/deploy pipeline or monitoring.
Confidence: high   Not verified: CPD skipped 22 frontend JS files (non-ASCII lexer errors), so duplication in those files is unmeasured.

Main session update (14 Dec 2026): CPD rerun with the JS lexer fallback (tools/keb_cpd_jsfix.sh) read the files the ecmascript lexer had skipped. New measure: 99_drive: files=145 measured_lines=8446 duplications=35 dup_lines=212 dup_pct=2.5. K4 = yes, so the score drops by 1.

Main session update 2 (14 Dec 2026): the K4 change above is REVERTED. The typescript lexer counts JS differently (it finds duplicates among files the standard lexer also read), so it is not the same measure. K4 = no under the standard measure; JS-LEXER is a pending ruling for Toni.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Main session 14 Dec 2026: typescript-lexer K4 change reverted (lexers count differently); pending ruling JS-LEXER.
- Score now: **7** (M: -; P: S2,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
