### Handaru ga mau jadi ketua (folder 48_HandaruAs__GeoTemu)
Type: git   Parts: backend (Go), frontend (React/Vite), ml (Python FastAPI)   Stack: Go gin + GORM/Postgres, React 19 + Leaflet, FastAPI + scikit-learn   Commit: 68c4ce7 2026-12-13 22:21:05 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S2,S3 | 7 | S2: backend/migrations/000001..000013_*.up.sql + cmd/migrate/main.go:46-60; S3: internal/config/config.go:65-70 checked at cmd/server/main.go:26-28 (log.Fatalf) |

- K1 no: user data in Postgres (database.go:13); photos to local UPLOAD_DIR (operations/handler.go:683), target unknown (no deploy config; README claims a VPS).
- K2 no: all 10 queried tables have CREATE TABLE in backend/migrations.
- K3 no: level literals only in unused MAGMA_DATA_BY_AREA (mockGeoTemu.js:22,33); shown level is live (PublicMapView.jsx:77, catalog.go:24).
- K4 no: CPD dup_pct=1.0 (files=95, 4 duplications, own Go validate code).
- K5 N/A: no proprietary runtime component (Leaflet + OSM/OpenTopoMap/EOX tiles with layer switcher; government data sources).
- S1 no (no compose), S4 no (MAGMA login in cmd/magma-login/main.go:168 and hand-run scripts outside backend/internal/magma; BORDERLINE-S4-SCRIPT), S5 no (no CI), S6 no, S7 no.

Flags: none (no proprietary families)
Strength: versioned SQL migrations with a runner and a strict startup config check.
Weakness: no compose, CI pipeline, dependency bot or monitoring; MAGMA calls split between the server package and hand-run tools.
Confidence: high   Not verified: actual deploy target (no deploy config in repo); BORDERLINE-S4-SCRIPT pending Toni's ruling (S4 yes would give 8).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S4:no>yes.
- Score now: **8** (M: -; P: S2,S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
