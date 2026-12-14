### TIM YANG PRODINYA GREEN FLAG ABISSS (folder 97_faiz-jihad__Hackathon-Kementrian-ESDM)
Type: git   Parts: fullstack (Nuxt 4 + Nitro server routes)   Stack: Nuxt/Vue/TypeScript on Vercel   Commit: 80929af 2026-12-13 23:43:37 +0700
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D1,D2,D3,D4,D5,D6,D9 | - | 1 (5+0-7 = -2, clamped) | README.md:1-75 is the unmodified "Nuxt Minimal Starter" template (not team docs); AGENTS.md (project overview) is an AI-assistant file, excluded; .env.example lists vars but no doc points to it; MAGMA used in server/api/merapi/report.get.ts:24-40 with no doc; 0/9 runtime deps listed; no scan result |
Flags: DOC-OUTSIDE-REPO (README.md:3,75 Nuxt docs; .env.example:2 Postman)
Strength: commented .env.example covers all env vars.   Weakness: no team-written documentation at all; only the framework template README.
Confidence: high   Not verified: D3 hinges on the strict reading that a template must be pointed to by a doc.
