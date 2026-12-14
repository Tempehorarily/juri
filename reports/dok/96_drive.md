### Meletop (folder 96_drive)
Type: drive/zip   Parts: web (Next.js 16, apps/web + packages), API + worker (Go, services/api), deploy (Compose + Caddy)   Stack: Node 24 / Next.js / React 19; Go 1.26 / PostgreSQL 17 / Valkey 8   Commit: drive/zip
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D9,D10,D11 | Q2,Q3,Q4,Q6,Q7 | 6 | D6: no component list (docs/ci-cd.md:13 only says CI produces one), 0/14 direct runtime deps; D9: no scan result, docs/ci-cd.md:11,13 only says CI runs npm audit/govulncheck; D10: README.md:22 says offline storage, basecamp kiosk and live MAGMA updates are "planned", but apps/web/app/_lib/offline-brief.ts:1-8, apps/web/app/pos/[code]/page.tsx:2-8 and services/api/README.md:8 / DESIGN.md:568,735 show them built; D11: README.md:48 links missing apps/web/public/assets/mountains/CREDITS.md, services/api/README.md:37 cites missing SPEC-tautan-briefing.md, docs/ci-cd.md:33 cites missing 13-rancangan-sistem.md. Q2 services/api/README.md:27-45; Q3 README.md:41 + docs/ci-cd.md:74-92 + deploy/.env.example:15-28; Q4 README.md:16-20; Q6 README.md:24-42 + services/api/README.md:5-23,56-57; Q7 data/sample/README.md:3-13 |

Flags: DOC-OUTSIDE-REPO (attribution/reference web links only)
Strength: Accurate backend README with full endpoint table, layout map and run commands; all make targets, scripts and env names in the docs exist.
Weakness: No dependency/licence inventory or scan result committed; the root README understates built features and links several in-repo files that are not in the package.
Confidence: medium   Not verified: Q4 is borderline (one 3-step demo flow covering search, brief, re-check). ADR-0001:55 `make api-deps` has no Makefile target; treated as a dated decision record (UNLISTED). If the juror counts it as D8, the score is 5. AI-assistant files (AGENTS.md, CLAUDE.md, .claude/, .agents/) excluded.
