### Engineer from Merjosari (folder 93_drive)
Type: drive/zip   Parts: fullstack (Next.js + Supabase)   Stack: Next.js 16, TypeScript, Supabase, MapLibre   Commit: drive/zip
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D8 | - | 4 | D8: README.md:103 `cp .env.example .env.local`, no .env.example in zip (.gitignore:34 `.env*`) |

Flags: DOC-OUTSIDE-REPO (badge links only, README.md:3-9), UNLISTED (README.md:119-122 demo login in docs, accounts listed, no password)
Strength: Accurate, complete README: description, MAGMA usage (README.md:52-62), full component table with version/source/licence covering 9/9 runtime deps, npm audit result; every claim checked matched the code.
Weakness: No practices: no diagram, no own-API reference, no deploy guide, no usage flow, no structure map, no troubleshooting; the env template the setup step copies is missing.
Confidence: high   Not verified: licence values in the component table (not compared with packages; node_modules absent); whether the SQL migration applies cleanly (static only).
