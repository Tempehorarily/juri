### polines ijin tampil (folder 58_gazfath12__tim-polines-ijin-tampil)
Type: git   Parts: apps/api (Express), apps/worker (Cloudflare Worker), apps/web (Next.js PWA), apps/android-widget (Kotlin)   Stack: TypeScript/Node, Supabase PostGIS, Kotlin   Commit: 45a3560 2026-12-13 22:47:39 +0700
Aspect: Dokumentasi
Row: 58 (live 57)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D8,D9,D10,D11 | Q1,Q2,Q4,Q6,Q7 | 6 | see below |

Mistakes:
- D8: README.md:43 copies .env.example to apps/web/.env.local, which sets NEXT_PUBLIC_API_BASE_URL (.env.example:23). No code reads that name. The web reads NEXT_PUBLIC_API_URL (apps/web/src/lib/api.ts:26, push.ts:6), so local setup silently uses the production API. This is a borderline call.
- D9: docs/SECURITY_AUDIT.md:9-11 has TODO in place of the pnpm audit and gitleaks results. No scan result appears in any team doc.
- D10: README.md:27 says the frontend uses Rive/Lottie, but there is no such dependency and no such code in apps/web. docs/DEPENDENCIES.md:14 says leaflet is "belum ditambahkan", but apps/web/package.json has leaflet ^1.9.4. docs/TEAM_PLAYBOOK.md:61 says only apps/api calls MAGMA, which contradicts docs/ARCHITECTURE.md:20 and the code (apps/worker/src/magmaClient.ts).
- D11: docs/DEPENDENCIES.md:62 has gitleaks version TODO, and :14-15 have version TODO. docs/SECURITY_AUDIT.md:12-13 and :49 have TODO in the review and findings rows.
Not mistakes: D1 (README.md:1-19), D2 (README.md:36-56; android-widget README:7-9), D3 (.env.example + .dev.vars.example, copy steps in README.md:41-42), D4 (docs/MAGMA_API.md:24-162), D5 (README.md:23-30, ARCHITECTURE.md:9-21), D6 (DEPENDENCIES.md, 16 of 17 runtime deps complete, 94%). D7 is held.

Practices:
- Q1: docs/ARCHITECTURE.md:9-18, ASCII topology with 5 components and arrows.
- Q2: docs/API_CONTRACT.md:106-686, all 14 own endpoints with examples. Matches the route files.
- Q4: README.md:93-97, a step-by-step demo across register, home/TTS, map, emergency and safe screens.
- Q6: docs/ARCHITECTURE.md:25-46 folder map, plus docs/TEAM_PLAYBOOK.md:52,54 branch and commit conventions.
- Q7: docs/API_CONTRACT.md:654-665 lists known limits (no volunteer token endpoint, no Web Push, real tsunami advisory only).
- Q3 not earned: Dockerfile, docker-compose and wrangler deploy exist, but no doc explains deployment. Q5 is dropped.

Flags: DOC-OUTSIDE-REPO (Trello board, docs/TEAM_PLAYBOOK.md:5)
UNLISTED:
- android-widget has no Gradle files.
- The README quick start skips the Supabase migrations and inject-volcanoes.sh.
- There are many AI-assistant rule files, and README.md:8 points to AGENTS.md as the source of truth.
- SETUP_AGENT.md describes the abandoned Laravel/Redis stack.
- apps/web/README.md is the unmodified template.
Strength: Rich, mostly accurate docs: an API contract that matches the routes, an architecture diagram, a structure map, the MAGMA usage and a complete component list.
Weakness: The audit and dependency docs are left as TODO templates (no scan result). Some docs contradict the code (Rive/Lottie, leaflet status, which part calls MAGMA), and the web env var name in the template is wrong.
Confidence: medium. D8 is borderline (an env-template name, not a command).
Not verified: The pre-build plans and specs were not checked for D10/D11: PRD.md, references/PHANDU_PRD_v1_0.md, WEB_PUSH_VAPID.md, fitur-tambahan.md and FEATURES.md. SETUP_AGENT.md and AGENT_WORKFLOW.md were treated as AI-assistant files. External links were not opened.
