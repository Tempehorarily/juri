### GEO-SIGAP AI (folder 2_Inkayns__geo-sigap-hackathon-2026)
Type: git   Parts: web/ (Laravel fullstack), apk/source (Android)   Stack: PHP Laravel 13 + MySQL, Kotlin Compose   Commit: 22789cd 2026-12-13 10:30:36 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D9 | Q1,Q4,Q5,Q7 | 7 (5 + 4 - 2) | D6: no component list with version/source/licence (0/14 direct runtime deps); D9: no dependency scan result (SECURITY.md:3 is a secret-leak claim only). Q1 README.md:59-69 Mermaid; Q4 PDF p.15 usage flows + p.19-24 7 captioned screens; Q5 README.md:77, SECURITY.md:6, README.md:124-127; Q7 PDF p.16 Batasan prototipe, p.10 Catatan teknis |

Doc files: README.md (147 lines), SECURITY.md, apk/README.md, Proposal PDF (37 pages, incl. system and admin appendices). web/README.md and web/CLAUDE.md/AGENTS.md are Laravel defaults, not team docs.
Not mistakes: D1 (README.md:5, 28-30, 34-42), D2 (README.md:114-122 + PDF p.13 prerequisites; APK install README.md:129-131), D3 (web/.env.example covers all env() in config/geosigap.php), D4 (README.md:73-84 endpoint table + token flow), D5 (README.md:26, 59-68), D8 (all 9 documented commands/paths exist).
Practices not earned: Q2 (no own API reference), Q3 (local setup only, one-line deploy hint), Q6 (structure map README.md:88-107 but no developer note).

Flags: DOC-OUTSIDE-REPO (live demo/badge links only; not opened)
UNLISTED: PDF p.13 PHP 8.2 vs composer.json php ^8.3; PDF p.17 stale repository plan; PDF p.36 mentions a (masked) credential example on the admin login page.
Strength: README with Mermaid architecture, MAGMA endpoint table and clear install commands, plus a PDF with usage flows and captioned screens.   Weakness: no component/licence list and no dependency scan result; no own API reference or developer notes.
Confidence: high   Not verified: PDF p.10 architecture graphic not rendered (text-only read); Android build-from-source steps absent (APK install accepted for D2, borderline).
