### NusaCode (folder 24_waruvenantius-svg__magma_command)
Type: git   Parts: fullstack (single Laravel app)   Stack: PHP 8.3 / Laravel 13, Blade + Tailwind/Alpine CDN, Leaflet, PWA, MySQL   Commit: dd25560 2026-12-13 21:46:08 +0800
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D9,D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 (P=6, capped 5) | 7 | D9: DOKUMENTASI.md:156-165 audit commands listed but no result; HTML:515 "dilampirkan terpisah" (not in repo). D10: README.md:11 "PHP 8.2+" vs composer.json:9 `^8.3`; DOKUMENTASI.md:143 Guzzle `^7` vs composer.lock:648-649 8.7.0. D11: DOKUMENTASI.md:163 "isi setelah menjalankan perintah di atas". Q1 HTML:126-137 ASCII diagram; Q2 HTML:274-284 + :163; Q3 DOKUMENTASI.md:121-127; Q4 DOKUMENTASI.md:129-134; Q6 README.md:101-111 + HTML:171,433; Q7 DOKUMENTASI.md:177-183, HTML:488-495 |

Flags: DOC-OUTSIDE-REPO (own GitHub clone URL only; video/audit/statement "attached separately")
Strength: three consistent docs (README, DOKUMENTASI.md, long HTML) covering MAGMA flow, architecture diagram, install/deploy, routes, limits and troubleshooting; all documented commands exist.
Weakness: dependency scan result left as a placeholder; version claims (README PHP 8.2+, Guzzle ^7) contradict composer.json/lock.
Confidence: high   Not verified: whether the separately attached audit output exists (outside repo); HTML file read as text (not rendered); UNLISTED: README "cd magma-project" typo, missing storage/ dir, "42 gunung api" vs 43 seeded entries.


Updated 14 Dec 2026 (main session, targeted re-check after Toni's rulings): D11 → no. DOKUMENTASI.md:163 placeholder stands where the scan result should be and is counted under D9 only; DOKUMENTASI.md:174 is a conditional note, not a placeholder (ruling of 14 Dec 2026).
