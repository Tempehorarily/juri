### last game (folder 84_NjieNjie__gema-siaga)
Type: git   Parts: server (Express), worker (Cloudflare Worker, live), client (Vite)   Stack: Node.js, Express 5, Vite, Leaflet   Commit: 6149160 2026-12-13 23:45:03 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q1,Q3,Q4 | 7 | D10: README.md:83,118 say 28 tests vs 35 test() cases in tests/*.test.mjs (and docs/DEMO_GUIDE.md:31 says 35/35). Q1: docs/DOKUMENTASI_APLIKASI.md:20-41 ASCII architecture. Q3: README.md:131-136 + :121-123 (Cloudflare build:cf, Docker/Render, env as Worker Secret). Q4: docs/DEMO_GUIDE.md:13-31, DOKUMENTASI_APLIKASI.md:45-61 |

D1-D6, D8, D9, D11 no: description README.md:1-61; install/run README.md:89-126; env via .env.example (README.md:23,101); MAGMA table README.md:65-74; stack + architecture README.md:78-83, DOKUMENTASI_APLIKASI.md:18-41; component list docs/COMPONENTS_AND_LICENSES.md:11-20 (7/7 complete, 100%); all commands/files exist; npm audit result docs/SECURITY_AUDIT.md:31-40; no placeholders or broken links. D7 HELD, Q5 DROPPED.

Flags: DOC-OUTSIDE-REPO (live app and /demo/ web URLs). UNLISTED: CLOUDFLARE_KV_ID default to the team's own KV id is undocumented (scripts/build-cf-output.mjs:19).
Strength: Clear, complete required content: MAGMA endpoint table, full component list with licences, scan result, architecture diagram.   Weakness: Stated counts are stale (28 vs 35 tests; also 18 vs 19 TES, an unused '/latest' endpoint); no own-API reference, no structure map, no troubleshooting.
Confidence: medium (Q3 and Q4 are borderline)   Not verified: the live /demo/ page and external links (not opened); the 69-volcano count was not counted entry by entry.
