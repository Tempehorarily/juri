### bismillah kali ini menang (folder 76_Kaizaki-NZ__Lentera-Bumi-FE;76_masean24__Lentera-Bumi-BE)
Type: git (2 repos)   Parts: FE (Next.js 16) + BE (Fastify 5, Postgres/node:sqlite)   Stack: TypeScript/Node   Commit: FE 2cf8d96 2026-12-14 00:33 +0700; BE 8233796 2026-12-13 21:23 +0700
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q1,Q2,Q3,Q6,Q7 | 9 | D10: FE README.md:229 says backend "32/32 tes Vitest lolos"; BE README.md:163 and FE docs/ATRIBUSI-DAN-LISENSI.md:37 say 10 suites / 45 tests, and BE tests/*.test.ts hold 10 files with 45 it() cases. Q1 BE README.md:26-38 (ASCII architecture); Q2 FE docs/KONTRAK-API.md:102-497 + JSON Schemas; Q3 FE docs/DEPLOY-COOLIFY.md:23-67; Q6 FE README.md:144-165 + KONTRAK-API.md:23; Q7 FE docs/DEPLOY-COOLIFY.md:84-93 |

Checked and fine: D1 (FE README:1-50), D2 (FE README:122-140, BE README:107-135), D3 (both .env.example cover all vars read in code), D4 (FE README:52-80 MAGMA endpoint table), D5 (FE README:103-116, BE README:24-38), D6 (15/15 direct runtime deps with version, source URL and licence in ATRIBUSI-DAN-LISENSI.md:43-54, 79-88), D8 (all scripts, paths and vars exist), D9 (npm audit 0 vulns, FE README:229), D11 (no placeholders, all relative links resolve).

Flags: DOC-OUTSIDE-REPO (live app, repo and attribution links only; record only)
UNLISTED: fastify 5.12.8 (FE README:221) vs 5.12.9 (SBOM). Both satisfy ^5.4.0. The KONTRAK-API.md header says "Versi 0.3", but its change log goes further, and the FE and BE copies have diverged. The image-proxy allowlist in KONTRAK §3.6 lists 2 hosts, while the code default has 3.
Strength: Full two-repo docs: MAGMA endpoint table with cache TTLs, API contract with JSON Schemas, Coolify deploy guide with troubleshooting, and a complete SBOM with sources and licences.   Weakness: A stale backend test count in the FE README contradicts the backend docs and tests. There is no step-by-step usage guide.
Confidence: high   Not verified: whether the tests pass and the npm audit results (static review only); external links not opened.
