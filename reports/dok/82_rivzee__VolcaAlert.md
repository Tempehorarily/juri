### Tektok (folder 82_rivzee__VolcaAlert)
Type: git   Parts: fullstack (FastAPI + static Leaflet frontend, Vercel)   Stack: Python FastAPI, Leaflet   Commit: 3dd751b 2026-12-13 23:41:45 +0700
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6 | Q2,Q3 | 6 | D6: README.md:60-66 no versions, SECURITY_AUDIT.md:12-19 no source column, 0/6 deps complete; Q2: README.md:91-99,115; Q3: README.md:117-123 |

Checked and fine: D1 README.md:1-42; D2 README.md:105-115; D3 all env vars have defaults, .env.example + README.md:106,119-122; D4 README.md:42,50-54,96; D5 README.md:62-83; D8 all commands/files/env vars exist; D9 SECURITY_AUDIT.md:5-9 (pip-audit, 0 vulns); D10 structure map, 8 endpoints, port, Vercel, 68 volcanoes, versions, poster size all match; D11 none.
Flags: DOC-OUTSIDE-REPO (web links README.md:6-7,10,62-66, not followed); UNLISTED (.env.example:23 / app/main.py:48 fixed default operator token; DESIGN.md describes an "Agentic AI" pipeline unlike the delivered deterministic app, treated as design spec; slightly different cache/polling minimums across README.md:51, SECURITY_AUDIT.md:26, .env.example:18)
Strength: accurate README with matching endpoint table, structure map, run and Vercel deploy steps, plus a pip-audit result.
Weakness: no complete component list (versions and sources split across two tables), no diagram, usage guide, developer notes or limitations.
Confidence: high   Not verified: external links (not followed); D10 borderline on cache-minimum wording not counted.
