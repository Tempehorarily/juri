### Mecara (folder 37_8qbal__Kabarin)
Type: git   Parts: BE (Rust axum + SQLite, Docker on Railway) / FE (React+Vite PWA on Vercel) / tools (Python, hand-run)   Stack: Rust, TypeScript, Python   Commit: b374738 2026-12-13 20:22:47 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2,S3 | 7 | S2: backend/migrations/0001_init.sql, 0002_login_state.sql, run by backend/src/db.rs:23; S3: backend/src/lib.rs:72-73 required KABARIN_PETUGAS_TOKEN, checked at startup backend/src/main.rs:10 |

Mistakes checked: K1 UNVERIFIABLE (user data in SQLite at /vol on Railway, Dockerfile:9-11 says /vol must be a volume; the volume is set up in the platform, so it can't be checked from the repo), K2 no (migrations cover all tables), K3 no (demo snapshot is opt-in, shown on screen as a dated sample (Dashboard.tsx:109-111) and replaced by the live poll), K4 no (CPD 0.2%; the Rust backend is outside CPD), K5 N/A (Leaflet + OSM, public MAGMA/BMKG/USGS data, simulated SMS gateway).
Practices not earned: S1 (no compose), S4 (MAGMA calls are spread over magma.rs, magma_auth.rs and krb.rs:50-58), S5 (no CI), S6 (no dependency bot), S7 (logs only).

Flags: none (no proprietary components)
Strength: versioned sqlx migrations applied at startup, and required config checked at startup.   Weakness: no compose/CI/dependency bot, and MAGMA calls are split across three backend modules.
Confidence: high   Not verified: whether the Railway volume for /vol exists (K1); duplication in the Rust backend (CPD has no Rust lexer).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Main session: CPD rerun with Rust added to the language list; K4 unchanged (no).
- Score now: **8** (M: -; P: S2,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.

## Update 14 Dec 2026: Toni's answers Q-A/Q-B
- Main session: S4 no under Toni ruling Q-A.
- Score now: **7** (M: -; P: S2,S3).
