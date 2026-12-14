### Lihat Kebunku Telyu (folder 47_RanzyahAdinata__ESDM-TaniLereng)
Type: git   Parts: FE (React/Vite) + BE (Express, Vercel)   Stack: Node.js, React 19, Express, Supabase   Commit: ea3bea5 2026-12-13 18:52:34 +0700
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D8,D9,D10 | Q1,Q4,Q6 | 4 | D6 README.md:243-257 (5/17 deps complete, 29%); D8 README.md:216 MAGMA_EMAIL/MAGMA_PASSWORD not in source (code uses MAGMA_APP_ID/MAGMA_SECRET_KEY, backend/src/config/env.js:19-20); D9 README.md:225-229 audit command only, no result; D10 README.md:251 "MapLibre GL JS 5" vs maplibre-gl ^6.22.0 (frontend/package.json); Q1 README.md:119-153 Mermaid; Q4 README.md:110-115 + screenshots 92-104; Q6 README.md:157-182 + docs/COMPLIANCE_CHECKLIST.md:15 |
Flags: UNLISTED (demo login in docs README.md:190-192)
Strength: Clear README with problem, features, Mermaid architecture, accurate structure map, ports and endpoints.   Weakness: Wrong MAGMA env var names in setup step, incomplete component list, no scan result, one wrong library version.
Confidence: medium   Not verified: docs/COMPLIANCE_CHECKLIST.md treated as a development plan (not checked for D10/D11); if treated as current docs its unchecked items would add D11 (score 3).
