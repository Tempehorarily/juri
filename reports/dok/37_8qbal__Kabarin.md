### Mecara (folder 37_8qbal__Kabarin)
Type: git   Parts: backend (Rust axum), frontend (React/Vite PWA), tools (Python, offline)   Stack: Rust + TypeScript   Commit: b374738 2026-12-13 20:22:47 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D6,D9,D10 | Q1,Q2,Q3,Q4,Q6,Q7 | 7 (5 + 5 - 3) | D6 DEPENDENCIES.md:29,298 tables have name/version/licence but no source column (0/20 direct runtime deps with all four fields); D9 no vulnerability-scan result anywhere (DEPENDENCIES.md is a licence scan); D10 README.md:360 "ikon PWA hanya SVG (belum PNG)" vs frontend/vite.config.ts:44-46 + committed frontend/public/icon-*.png. Q1 README.md:103-114 Mermaid; Q2 plans/2026-12-08-kabarin.md:274-346; Q3 README.md:29-35; Q4 docs/demo-script.md:48-95, README.md:68-72; Q6 plans:54-79 + README.md:148,206,240; Q7 README.md:335-366 |

Flags: DOC-OUTSIDE-REPO (README.md:8,20,331-333 web links, not followed)
Strength: Very complete README: MAGMA endpoint table with auth flow, full env-var table matching lib.rs, quick start, deploy commands, long honest limitations list; every command checked exists.
Weakness: Component list lacks a source column; no dependency vulnerability scan; one stale feature-status line (PWA icons).
Confidence: medium (D6 borderline: section headings "Rust"/"npm" imply the registry but there is no source column, scored yes under the strict ruling)
Not verified: demo video docs/demo/kabarin-demo.mp4 not opened; Python tools deps not counted for D6 (not runtime).
