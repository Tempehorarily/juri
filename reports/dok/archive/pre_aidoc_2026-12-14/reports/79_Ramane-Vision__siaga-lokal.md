### ceo antropic (folder 79_Ramane-Vision__siaga-lokal)
Type: git   Parts: backend (Node/Fastify), safepoints (C# ASP.NET Core 8), app (Flutter web+Android), deploy (Compose+Caddy)   Stack: TypeScript, C#, Dart   Commit: 4681586 2026-12-13 23:41:35 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D8,D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 | 6 (5 + 5 - 4) | see below |

Mistakes:
- D6: docs/komponen.md tables give name, version, licence but no source column (registry/URL); 0/20 direct runtime deps with all four fields (url_launcher also not listed).
- D8: README.md:170 `cd safepoints && dotnet test` - safepoints/ has no .sln or .csproj (CI uses `dotnet test SafePoints.Tests`, .github/workflows/ci.yml:59).
- D10: docs/demo.md:29 "Video demonstrasi: belum ada" vs README.md:8 / docs/pengumpulan.md:12 (video exists); also docs/pengumpulan.md:13 "13 paket ... belum terverifikasi" vs 9 marked in docs/komponen.md.
- D11: docs/penggunaan-ai.md:18 "(El: lengkapi)" placeholder row, :3 "Draf" (acknowledged at docs/pengumpulan.md:15).
Practices:
- Q1 README.md:114-120 ASCII architecture diagram. Q2 docs/layanan-titik-aman.md:21-54 GET /safe-points params + example response. Q3 README.md:173-183 build-web + docker compose + Caddy. Q4 docs/demo.md:6-23 step flow with 4 captioned screenshots. Q6 README.md:185-195 layout + :165-171 tests. Q7 README.md:197-207 known limits + docs/kendala-akses-api.md.
No mistake: D1 (README:17-56), D2 (README:129-177), D3 (.env.example + docs/layanan-titik-aman.md:84-90), D4 (README:73-94), D5 (README:112-127), D9 (docs/audit/npm-audit-backend.txt:5, OSV file).

Flags: DOC-OUTSIDE-REPO (README.md:8 YouTube, :9 GitHub releases; docs/pengumpulan.md:12)
Strength: thorough README with MAGMA route table, architecture, deploy guide, known limits, and real npm audit/OSV scan output in repo.
Weakness: small accuracy slips across many docs (stale demo.md, wrong count, dotnet test without project) and an unfinished AI-usage doc; component list lacks a source column.
Confidence: medium   Not verified: Cloudflare rate limit (config not in repo); D11 borderline because the placeholder sits in the held D7 AI-disclosure doc (if not counted, score 7). Internal planning/status docs (jobs, pembagian-tugas, rencana-perbaikan, status-developer-a, catatan-*) treated as plans/phase records, not checked for D10/D11.
