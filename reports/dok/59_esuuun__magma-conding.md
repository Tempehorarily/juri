### Conding (folder 59_esuuun__magma-conding)
Type: git   Parts: apps/server (BE) + apps/web (FE) + packages/core + api/ (Vercel wrapper)   Stack: Node 24, TypeScript, Express, React/Vite, SQLite   Commit: 5e97558 2026-12-13 22:52:41 +0700
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | none | Q1,Q2,Q3,Q4,Q6,Q7 | 10 (5 + 5 - 0) | README.md:16-28 problem/features; README.md:30-40 MAGMA use; README.md:62-72 run; .env.example:3-13; docs/LICENSES_AND_COMPONENTS.md:9-28 (19/19 deps, 4 fields); docs/dependency-audit.txt:3 npm audit 0; Q1 TSD p10 App. B sequence; Q2 TSD p6-7 s.7 + 7.1; Q3 README.md:76-86; Q4 README.md:46-60; Q6 TSD p2 Fig.1 + README.md:71; Q7 README.md:86, docs/SECURITY_AUDIT.md:18-21 |

Flags: none
Strength: Short README that is accurate against the code (ports, env vars, scripts, endpoints, hosting all match), plus complete component table and npm audit result.
Weakness: Architecture, own-API reference and structure map exist only in the pre-build TSD PDF (plan, not checked for accuracy; its stack differs from the delivered one: pnpm, better-sqlite3, Drizzle).
Confidence: medium (Q1/Q3/Q6 rest on plan PDF and README deploy section; P stays 5 even if one of them were dropped)
Not verified: PDFs read via text extraction plus two rendered pages only; dependency versions checked against ranges and lock, not every lock entry.
