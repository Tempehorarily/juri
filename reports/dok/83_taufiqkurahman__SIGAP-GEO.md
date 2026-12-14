### Josjis Horizon University (folder 83_taufiqkurahman__SIGAP-GEO)
Type: git   Parts: BE (server.js, Express) + static FE (public/)   Stack: Node/Express, Upstash Redis, HTML/CSS/JS   Commit: 0b2951f 2026-12-13 21:57:51 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D1,D2,D3,D4,D5,D6,D9 | none | 1 (5 + 0 - 7 = -2, clamped to 1) | No doc file in repo (git ls-files: 20 files, no README/.md/.txt/.pdf); env vars server.js:11-12, 97-98 undocumented, no template; MAGMA called server.js:125,165,200,236 but not explained; 0/4 runtime deps listed |

Flags: none
Strength: package.json has start/dev scripts (undocumented).   Weakness: the repository has no documentation at all, not even a README.
Confidence: high   Not verified: nothing; outside-repo docs (if any) are not counted by rule.
