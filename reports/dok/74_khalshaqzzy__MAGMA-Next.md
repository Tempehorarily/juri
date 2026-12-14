### Fuad Tampoboussono (folder 74_khalshaqzzy__MAGMA-Next)
Type: git   Parts: backend apps/api (NestJS 12 + PostGIS, pg-boss worker), frontend apps/web (Vite + React 19 PWA), packages/shared (lib), deploy/ (Docker, Caddy, Compose, GCP VM)   Stack: Node.js 22 / pnpm monorepo   Commit: 7736eca 2026-12-13 16:40:15 +0000
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D9 | Q1,Q2,Q3,Q4,Q6,Q7 | 8 | D6: no component list (name/version/source/licence) in README.md or docs/; 0 of 44 direct runtime deps covered (ADR 0007:37 only describes an in-app inventory page). D9: no scan result in team docs; docs/adr/0014-single-vm-ci-cd-and-release-promotion.md:15 only names the `pnpm audit` CI job; the only result is in .agent/sessionHandoff.md:140 (AI coding-agent memory folder, not documentation). Q1 docs/adr/0019-multi-hazard-intelligence-and-citizen-services.md:21-32 Mermaid component diagram; Q2 docs/operations/local-backend.md:69-113,254-277 own route tables with params/bodies; Q3 docs/operations/deployment.md:3-73 GCP VM deploy, secrets list, manual deploy, rollback; Q4 README.md:17-39 per-screen usage for 10 routes; Q6 README.md:72-79 structure map + :81-103 dev/test commands; Q7 docs/operations/local-backend.md:304-319 troubleshooting table |

No mistake for D1-D5, D8, D10, D11: description README.md:1-15; install/run README.md:43-62 (+ local-backend.md:37-40); only required var DATABASE_URL is in .env.example, which README.md:49 points to; MAGMA usage docs/integrations/magma-open-api-v2.md:1-60; stack and connections README.md:64,74-76 + ADR 0008/0019; all 22 documented commands/paths exist; 18 claim groups (versions, ports 55432/5173/3000/4173/8080/8443, ~60 own endpoints vs controllers, structure map, GCP platform, WS limits, feature status) all match; no placeholders and all 148 relative links resolve. Plans (docs/design/*plan*, multi-hazard-intelligence-implementation.md, DESIGN.md) and audit/validation records not checked for D10/D11. D7 HELD, Q5 DROPPED.

Flags: DOC-OUTSIDE-REPO (Postman MAGMA docs docs/operations/local-backend.md:54, docs/integrations/magma-open-api-v2.md:3; web-push/Resend/Telegram links local-backend.md:365; not followed)
Strength: very thorough and accurate operational docs: full own-API reference, deploy and rollback runbook, troubleshooting, MAGMA integration reference, 19 ADRs, Mermaid diagram.
Weakness: no SBOM-style component list with licences and no dependency scan result in the reader docs.
Confidence: medium   Not verified: whether `.agent/` should count as documentation (it self-describes as coding-agent rules/memory; if counted, D9 would be no and the score 9); VM/DNS details in deployment.md; outside links not opened.
