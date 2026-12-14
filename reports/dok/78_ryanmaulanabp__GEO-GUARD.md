### Sahabat Selamanya (folder 78_ryanmaulanabp__GEO-GUARD)
Type: git   Parts: fullstack (Next.js App Router + server route handlers)   Stack: Next.js 16 / React 19 / TypeScript, MapLibre, Leaflet, Vercel   Commit: a7dcdc5 2026-12-13 22:56:03 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D9,D10,D11 | Q3,Q7 | 4 | D9: README.md:202-211 npm audit result block is an unfilled placeholder (210). D10: README.md:101 claims switching to Ollama by env only, but app/api/assistant/route.ts:20 hard-codes the OpenRouter URL (lib/ai-client.ts with AI_BASE_URL is imported nowhere); README.md:55 "max 3 parallel connections" queue does not exist in lib/magma-client.ts (only in-flight dedup, 395/448). D11: README.md:13-15 and 267-272 unfilled `<isi-...>` / `<Isi Nama Tim>` placeholders. Q3: README.md:183-190 Vercel guide with prod env vars. Q7: README.md:152-156, 168-171 troubleshooting items with fixes. |

Flags: none
Strength: Full README with description, MAGMA endpoint mapping table, 93% complete component list (name/version/source/licence), env template and accurate commands.
Weakness: Scan result and team/link sections left as placeholders; two feature claims (Ollama switch, 3-connection queue) not backed by the code; no diagram, usage guide or developer notes.
Confidence: high   Not verified: nothing runtime (static only); UNLISTED: README.md:133 env example has a broken Markdown link as the MAGMA_BASE_URL value.
