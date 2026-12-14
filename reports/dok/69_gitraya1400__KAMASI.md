### Langganan Kantin Nyai (folder 69_gitraya1400__KAMASI)
Type: git   Parts: fullstack Next.js app (kamasi/) + offline Python data scripts   Stack: Next.js 16, Node 22, PostgreSQL 16/PostGIS, Docker Compose; Python 3.13   Commit: 4d06252 2026-12-13 23:12:37 +0700
Aspect: Dokumentasi
Row: 69 (live 68)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D10 | Q3,Q6,Q7 | 6 | D6: kamasi/docs/DEPENDENCIES.md:7-16 has name/version/licence but no source column (0/15 complete). D10: kamasi/docs/SECURITY_AUDIT.md:133 says `.env*` is in .dockerignore, but kamasi/.dockerignore:6-7 lists only .env/.env.local and kamasi/README.md:51 relies on .env.production entering the build. Q3: Dockerfile + compose, README.md:102-107, SECURITY_AUDIT.md:172-174. Q6: kamasi/README.md:113-127 + :91-99. Q7: kamasi/docs/METODOLOGI.md:182-190 |

Checked and not a mistake: D1 (README.md:5-61), D2 (README.md:100-108, kamasi/README.md:55-63), D3 (all vars in kamasi/.env.example), D4 (kamasi/docs/API_USAGE_MAGMA.md:18-39), D5 (README.md:79-90), D8 (all commands/scripts/paths exist), D9 (SECURITY_AUDIT.md:84-88 npm audit / pip-audit), D11 (no placeholders; all relative links resolve). Q1 no (Mermaid README.md:65-75 is a business workflow, not components), Q2 no (no own API reference), Q4 no (page/role tables only).

Flags: UNLISTED (kamasi/README.md:67 demo login in docs; app name KOMPAK vs SIAGA OPS across docs; licence "belum ditetapkan"), PROPRIETARY (mapbox-gl, DEPENDENCIES.md:62-75)
Strength: thorough, accurate docs set (MAGMA usage, security audit with raw scan output, methodology with honest limitations); versions, ports, counts and schedules all match the source.
Weakness: component list lacks a source column; one security-doc claim about .dockerignore contradicts the config and the README; no own-API reference or usage walkthrough.
Confidence: medium (D10 rests on one claim; Q1 is a judgement call on a workflow diagram)
Not verified: whether Next standalone output actually carries .env.production into the runtime image (static only); e2e step count derived by reading loops, not running.
