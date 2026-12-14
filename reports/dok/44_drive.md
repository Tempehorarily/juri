### PF Space (folder 44_drive)
Type: drive/zip   Parts: FE (Vue 3 + Vite PWA, Vercel proxy api/magma.js) + BE (Fastify + Firebase RTDB)   Stack: Node.js   Commit: drive/zip
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D9,D10 | Q2,Q3,Q6 | 5 | D6: fe README.md:19-24, be README.md:11-18 names only, 0/15 runtime deps with version+source+licence; D9: no scan result in any doc; D10: be README.md:387-388,:512 (and fe API_SPEC.md:385-386,:443) say POST /api/v1/meeting-points is volunteer/officer only with 403 for citizen, but src/routes/meetingPoints.js:86-133 has no role check; Q2: be README.md:153-492; Q3: fe README.md:86-88 + be README.md:580-624; Q6: structure maps fe README.md:26-41, be README.md:20-62 + test note be README.md:560-576 |

Flags: none (UNLISTED: backend docs use the old name "GEOPULSE / ARAHBUMI" while the frontend README says "MAGMA SPACE"; API_SPEC.md is an older copy of the backend README; readme.md vs README.md case in structure map)
Strength: thorough backend API reference, install/run/test/Docker docs, every documented command and env var exists.   Weakness: no component list with version/source/licence, no dependency scan result, and the documented role restriction on creating meeting points is not in the code.
Confidence: high   Not verified: runtime behaviour (static only); D10 rests on a role/behaviour claim (code has no role check; the team's own test expects 403).
