### Cidang (folder 35_kepinlagii__MAGMA-HACKTHON)
Type: git   Parts: fullstack (Next.js app + route-handler BFF)   Stack: Next.js 16, React 19, TypeScript, Leaflet   Commit: fbe6a38 2026-12-14 00:20:44 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D9,D10,D11 | Q2,Q3,Q6,Q7 | 5 (5 + 4 - 4) | D6 DEPENDENCIES.md:7-14 (no source column, 2 licences "PERLU CEK"); D9 no scan result in any doc; D10 README.md:23 / DEPLOY.md:55 claim package-lock.json exists (absent), DEPENDENCIES.md:43 claims Dockerfile added (absent), DEPLOY.md:34 package.json in `magma-loka` (it is at root); D11 README.md:62 refers to a PRD not in the source, DEPENDENCIES.md:3 refers to package-lock.json; Q2 README.md:27-32; Q3 DEPLOY.md:26-42; Q6 README.md:60-62 + 46-53; Q7 DEPLOY.md:44-56 |

Flags: DOC-OUTSIDE-REPO (DEPLOY.md:28,33 web links, not followed)
UNLISTED: DEPLOY.md:28 names a different repo/branch than the one submitted; DEPLOY.md:8 cd into the author's local Windows path; DEPLOY.md:30 assistant-style text addressed to the owner.
Strength: Clear run steps, a full env-var table matching the code, an own-API table and a frank known-issues section (WAF 403, cold-start token cache).
Weakness: Docs drifted from the repo (lockfile, Dockerfile, folder name, missing PRD), and the component list has no source column and no scan result.
Confidence: high   Not verified: the branch/repo named in DEPLOY.md and the credential dates (outside the source).
