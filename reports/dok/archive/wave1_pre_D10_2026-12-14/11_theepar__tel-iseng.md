### tel-iseng (folder 11_theepar__tel-iseng)
Type: git   Parts: backend (Go), mobile (Flutter/Kotlin), tools (Python, offline)   Stack: Go 1.27 + SQLite, Flutter 3.50.1, Docker Compose   Commit: e07b807 2026-12-13 16:52:40 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6 | Q1,Q2,Q3,Q4,Q5,Q6,Q7 | 9 | D6: no in-repo component list with source+licence; docs/HACKATHON.md:25 only points to go.mod/pubspec.lock/requirements.txt and an outside Google Doc (0/22 direct runtime deps). Q1 README.md:14-21; Q2 backend/README.md:113-147,319-335 + openapi.json; Q3 backend/README.md:376-432; Q4 docs/HACKATHON.md:29-34; Q5 backend/README.md:242,252,254 + README.md:54,56; Q6 backend/README.md:46-58 + 445-457; Q7 backend/README.md:186-193 |

No: D1 (README.md:1-12), D2 (backend/README.md:266-294, mobile/README.md:9-22), D3 (backend/README.md:298-315 + .env.example; mobile API_BASE_URL has a default), D4 (backend/README.md:234-256), D5 (README.md:14-21), D8 (all commands/paths checked exist), D9 (docs/HACKATHON.md:27,38 OSV-Scanner, 0 vulns). D7 HELD.

Flags: DOC-OUTSIDE-REPO (docs/HACKATHON.md:7,25 Google Doc/bit.ly; backend/README.md:254,260 Postman/Google docs)
UNLISTED: mobile/README.md:129 `./gradlew` not committed (Flutter-standard gitignore, tool-generated); OSV attachment named at docs/HACKATHON.md:27 not in repo; AI files CLAUDE.md/AGENTS.md excluded.
Strength: very complete and accurate backend docs (config table, API reference, deployment, MAGMA compliance, limitations).   Weakness: no component list with source and licence in the repo.
Confidence: high   Not verified: outside Google Doc component list (not followed by rule); runtime behaviour.
