### Boboboy magma mahu tampil (folder 101_salfyea__caldera)
Type: git   Parts: web/fullstack (Next.js), worker, Android (Kotlin)   Stack: Next.js 15, React 19, TS, Prisma, Kotlin   Commit: 993e413 2026-12-13 23:58:08 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D2,D10 | Q1,Q2,Q3,Q4,Q7 | 8 | D2: no build/run commands for the android/ part (docs/BLUETOOTH.md:36-40 only "download CI artifact"); D10: README.md:157 "sudah dicoba di ponsel tim" vs docs/BLUETOOTH.md:7 "Belum pernah diuji di HP sungguhan", and docs/DESAIN.md:22 status colours vs src/app/globals.css:13. Q1 README.md:90-99; Q2 docs/KEAMANAN.md:5-33; Q3 docs/notifikasi-dan-operasi.md:18-24; Q4 README.md:139-146 + docs/gambar/bpbd.jpg; Q7 README.md:148-165 |

Flags: DOC-OUTSIDE-REPO (demo/web links README.md:8, docs/PILOT.md:21; record only)
Strength: Complete README (problem, features, MAGMA endpoint table, mermaid diagram, install, demo flow, limits), full component list (15/15 deps with licence) and an npm audit result.
Weakness: Docs contradict each other (APK test status, design colours) and the Android part has no build instructions.
Confidence: medium   Not verified: D2 is borderline (prebuilt-APK path only); the PRD (2610 lines) was treated as a plan and its Part B as AGENTS.md content, so not checked for D10/D11 or Q6.
