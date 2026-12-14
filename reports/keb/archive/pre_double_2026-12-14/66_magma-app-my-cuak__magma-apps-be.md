### Fourthree ngerjain pas demis (folders 66_magma-app-my-cuak__magma-apps-be; 66_magma-app-my-cuak__magma-apps-fe; 66_magma-app-my-cuak__magma-apps-mobile)
Type: git (3 repos)   Parts: BE (Go/Fiber + PostGIS + Redis worker), FE (Next.js BFF), mobile (Flutter)   Commit: be 1fc1e3f 2026-12-13; fe d2197a8 2026-12-13; mobile c7f6ac1 2026-12-13
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K5 | S2,S3,S5,S7 | 8 | K5: Firebase Auth required for real login (be/internal/app/identity/service/identity_service.go:46-47; mobile firebase_auth_datasource.dart:34), no OSS alternative wired or stated. S2: be/database/migrations/000001..000006 *.up.sql. S3: be/internal/infra/env/env.go:143 run at be/cmd/app/main.go:30. S5: be/.github/workflows/deploy.yml:82,140 (GHCR push + SSH deploy); mobile ios-testflight.yml. S7: be/internal/infra/server/http_server.go:64 Prometheus /metrics. |

Not deducted: K1 no (Postgres with compose volume on VPS), K2 no (migrations cover all tables), K3 no (literal levels only in mobile failure fallback / explicit demo preview), K4 no (CPD dup_pct 0.5).
Not earned: S1 (compose starts all BE services but not the server-side FE BFF), S4 (three independent MAGMA clients: be/pkg/magma/client.go, fe/lib/api/external/magmaClient.ts, mobile geohazard_repository_impl.dart:74), S6 (no Dependabot/Renovate).

Flags: PROPRIETARY (Firebase: counted; Gemini: optional via AI_ENABLED, fe/lib/ai/geminiClient.ts:63; CARTO: OSM in FE layer switcher, fe/features/monitoring/mapBasemaps.ts:27, though mobile uses CARTO only; Esri World Imagery: optional switcher layer)
Strength: Production-shaped BE: versioned migrations, startup config validation, image build + VPS deploy pipeline, Prometheus metrics.
Weakness: Real user login depends on Firebase Auth with no open-source alternative; MAGMA access is split over three separate clients.
Confidence: medium (K3, S1 and S4 are reading-dependent; see notes in facts)
Not verified: FE deploy target (no config in repo); whether the demo-preview mobile screen counts as a main path for K3; S4 if ruled per part instead of per team.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K3:no>yes.
- Score now: **7** (M: K3,K5; P: S2,S3,S5,S7). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
