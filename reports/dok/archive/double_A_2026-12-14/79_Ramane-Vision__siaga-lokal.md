### ceo antropic (folder 79_Ramane-Vision__siaga-lokal)
Type: git   Parts: Flutter app (web/Android), Node backend, C# safe-points service, Docker Compose + Caddy   Stack: Flutter, Node/Fastify/TS, ASP.NET Core 8   Commit: 4681586 2026-12-13 23:41:35 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D8,D10,D11 | Q1,Q2,Q3,Q4,Q6,Q7 | 6 | D6 docs/komponen.md:81,:181 (no source column; 0/20 direct deps complete); D8 README.md:170 `cd safepoints && dotnet test` but no .sln/.csproj in safepoints/ (CI uses `dotnet test SafePoints.Tests`, ci.yml:59); D10 docs/demo.md:29 "Video demonstrasi: belum ada" vs README.md:8, docs/pengumpulan.md:12; D11 docs/penggunaan-ai.md:18 "(El: lengkapi)", docs/surat-ke-panitia-wms.md:11 "[isi nama tim dan kontak]". Q1 README.md:114-120; Q2 docs/layanan-titik-aman.md:20-65; Q3 README.md:173-183; Q4 docs/demo.md:6-23; Q6 README.md:185-195 + 165-171; Q7 README.md:197-207 |

Flags: DOC-OUTSIDE-REPO (YouTube video, GitHub release, README.md:8-9)
Strength: Thorough README (MAGMA route map, architecture diagram, run/test/deploy steps, known limits) plus API-failure guide and scan results.
Weakness: Component list has no source column; a wrong dotnet test command; demo doc contradicts the submission guide on the video; unfinished drafts (AI usage, letter).
Confidence: medium (D11 borderline: one placeholder sits in the AI-disclosure doc while D7 is held; the other is in a draft letter)
Not verified: commands not run (static only); outside links not opened.
