### Nomor Model: BS154 (folder 75_dennis-ny__vulkas)
Type: git   Parts: apps/api (Bun+Hono+Prisma), apps/web (Astro+React), packages/shared, mobile (Capacitor Android)   Stack: TypeScript/Bun   Commit: db974d7 2026-12-13 23:32:46 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D8,D9 | Q1,Q2,Q3,Q4,Q6,Q7 | 7 | D6: no list has name+version+source+licence (docs/tech_stack_dan_container.md:14-24 has layer licences only, 0/30 deps); D8: mobile/README.md:91 `CAPACITOR_SERVER_URL` but mobile/capacitor.config.ts:3 reads `VULKAS_MOBILE_URL`; D9: no dependency scan result in any doc. Q1 arsitektur.md:19-34 mermaid; Q2 api-magma.md:27-99 endpoint table + portal-instansi.md:30 params; Q3 docs/deployment.md:7-159; Q4 README.md:39-94 four captioned screenshots; Q6 struktur-folder.md:7-11 + testing.md:19-27; Q7 troubleshooting.md:19-34 |

Score: 5 + min(6,5) - 3 = 7.

Flags: DOC-OUTSIDE-REPO (README.md:35 demo videos on Google Drive; web links in mobile/README.md:22, docs/deployment.md:78)
UNLISTED: plan/spec docs link to the author's local paths (file:///home/dns/...) and to an older prototype's ../src files (not checked, plans); #L line anchors in docs/dokumentasi-kode drift a few lines; endpoint index omits /api/operator/agency-tasks (documented in portal-instansi.md).
Strength: very complete and accurate docs: 49-topic code guide, 71-endpoint index, deployment runbook, troubleshooting table; 17 factual claims checked, all match the source.
Weakness: no component list with versions/sources/licences, no dependency scan result, one wrong env var name in the mobile guide.
Confidence: high   Not verified: images 01, 02, 04 not opened (03 opened: real UI screen); many line anchors not checked one by one; plan/spec docs (about 4,000 lines) skimmed, not checked for D10/D11 by rule.
