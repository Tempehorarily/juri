### RAKSA रक्षा (folder 72_HuwaizaRafi25__raksa)
Type: git   Parts: Laravel fullstack web (Android app and mock server described but not in repo)   Stack: PHP 8.5 / Laravel 13, Blade, Vite, Tailwind, Alpine, MapLibre, Reverb   Commit: 9bfa8b6 2026-12-13 23:32:22 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D8,D9,D10,D11 | Q1,Q4,Q7 | 4 | D8 README.md:515,524-525 (folder raksa-sentinel / gradlew absent), README.md:533 (mock-magma-provider-main absent); D9 README.md:648-653 scan results all `<isi hasil>`; D10 README.md:545 "32 tes JavaScript" vs 38 test() in tests/js, README.md:544 "159 kasus tes PHP" vs 113 methods (~163 with TestWith); D11 README.md:566-569,636,711,743-755 placeholders, broken links README.md:555/THIRD_PARTY_NOTICES.md:15 -> docs/DEPENDENSI.md and README.md:713 -> docs/PENGGUNAAN_AI.md; Q1 README.md:256-283 Mermaid; Q4 README.md:447-460; Q7 README.md:684-698 |

Flags: DOC-OUTSIDE-REPO (README.md:12 Drive folder, Android repo, live web), PARTIAL-SOURCE (Android Sentinel and mock MAGMA server sources not in the submitted repo)
Strength: Rich README: clear problem/features, MAGMA endpoint table with intervals, data-flow diagrams, concrete local setup, 8/9 runtime deps with full component fields, honest limitations table.
Weakness: Unfinished: dependency-scan results, many versions/links/team data left as `<isi ...>`, linked docs/DEPENDENSI.md and docs/PENGGUNAAN_AI.md missing, setup steps for Android/mock server point to folders not in the repo, stale test counts.
Confidence: medium   Not verified: Android and mock server docs (sources absent, port 3001 unverifiable); exact PHPUnit case count (static count only).
