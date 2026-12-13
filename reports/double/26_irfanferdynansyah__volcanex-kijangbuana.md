### kijangbuana (folder 26_irfanferdynansyah__volcanex-kijangbuana)
Type: git   Parts: BE (server.js, Express proxy) + FE (single index.html)   Stack: Node/Express, vanilla JS + Leaflet   Commit: 5aaee6f 2026-12-13 17:51 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I2,I9,I12,I15,I16 | none | 1 (raw 0, clamped) | I2: no .env.example (README.md:28 claims one); I9: no dependency scan in docs; I12: server.js:75,116,203 fetch without timeout; I15: server.js:101-165 fetch/cache/snapshot logic inline in route handler, index.html:1667-3205 all logic in UI; I16: index.html 2802 scc code lines (94% of own code), ~1540 lines inline JS |

Flags: PROPRIETARY (Esri World Imagery index.html:2460, Google Fonts); MOCK-DATA (demo dataset index.html:1673 incl. thermal values stays shown after the badge switches to "LIVE MAGMA" index.html:3078; only status/report merged :3054-3064)
Strength: MAGMA credentials stay on the server, token cached 55 min, data cached, WMS layer allowlist, snapshot fallback with logging, lockfile, 0 osv/semgrep/gitleaks hits.
Weakness: No practices at all (no rate limit, headers, validation schema, central error handler, tests, CI or health route); one 3200-line HTML file holds all frontend logic.
Confidence: high (small repo, read fully; score clamps to 1 even if I15 is debated)   Not verified: deployed Vercel config (no vercel.json in repo); history (shallow clone); docs/ PDFs and video named in README are absent from the repo.
Unlisted: index.html:1921 own backend defaults to http://localhost:3001 unless page port is 3001 (UI override exists, so not I18); /api/wms forwards unchecked extra query params upstream; README lists missing files; lucide@latest unpinned CDN.
