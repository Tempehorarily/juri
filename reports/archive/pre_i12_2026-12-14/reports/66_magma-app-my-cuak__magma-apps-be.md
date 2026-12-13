### Fourthree ngerjain pas demis (folder 66_magma-app-my-cuak__magma-apps-be; -fe; -mobile)
Type: git (3 repos)   Parts: BE (Go Fiber + worker), Web FE (Next.js 16 BFF), Mobile (Flutter)   Stack: go, node/TypeScript, flutter
Commit: be 1fc1e3f 2026-12-13; fe d2197a8 2026-12-13; mobile c7f6ac1 2026-12-13 (as pulled)
Aspect: Implementasi   Row 66 / live row 65

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I7,I8,I9,I13,I16,I18 | P2,P3,P4,P5,P6,P7 | 5 + 5 - 6 = **4** | see below |

Mistakes:
- I7: mobile `geohazard_repository_impl.dart:74-77` calls MAGMA `/public/geohazard/my-location` directly from the app (`dio_provider.dart:183`, base `app_config.dart:112` vsi.esdm.go.id). No credentials are sent, but it is a MAGMA API call and not a WMS tile.
- I8: osv found `github.com/klauspost/compress` 1.19.0, GHSA-fpmh-frq8-7rj8 HIGH (`be/go.mod:37`, indirect runtime dependency).
- I9: none of the 3 repos has a dependency scan result in its docs. `fe/.agents/docs/security.md:13` only tells the team to run `npm audit`.
- I13 (borderline): mobile `hazard_info_repository.dart:105-106` has `catch (_) { return null; }` with no log. The app then returns a hard-coded volcano and earthquake list (`:51-56`, `:269ff`) with `fetchedAt: DateTime.now()`. `hazard_feed_page.dart:283` shows it as "Sumber: MAGMA Indonesia, PVMBG · Data Referensi Lokal (baru saja)". There is a source-mode label but no error state, so the data looks current.
- I16: mobile `family_workspace_controller.dart` has about 1460 code lines (1591 raw). Dart is 33% of own code.
- I18: `be/pkg/magma/client.go:17` hard-codes `BaseURL`, used at `be/cmd/worker/main.go:80`, with no env override.

Practices:
- P2: `be/internal/infra/server/http_server.go:44` uses Helmet (`helmet.go:7`). The BE is deployed through `.github/workflows/deploy.yml` with `compose.yaml` and `compose.deploy.yaml`. The FE also sets CSP and HSTS in `next.config.ts:5-57`.
- P3: zod in the FE routes (`app/api/auth/login/route.ts:44`) and `be/internal/app/family/validate/validate.go`.
- P4: `http_server.go:29` sets `ErrorHandler: response.Error` (`response.go:20`), and `:43` adds the zerolog request logger.
- P5: BE has 72 tests with 479 checks. FE has 128 tests with 1141 asserts. Mobile has 106 tests with 502 expects.
- P6: BE `deploy.yml` runs `go test`. FE `ci.yml` runs `test:all` and `lint`.
- P7: `/healthz` and `/readyz` with a DB ping (`http_server.go:53,56`).
- P1 is missing: the limiter covers only `/auth/login` and `/families/join` (`ratelimit.go`).

Flags: CRITICAL-SECURITY (I7; public endpoint, no credentials), PROPRIETARY (Firebase Auth/FCM, Google Sign-In, Gemini, CARTO, Google Fonts), MOCK-DATA (hard-coded hazard fallback in the mobile app, labelled "Data Referensi Lokal"), NO-HISTORY
UNLISTED: FE simulation mode accepts fixed session cookie values (`lib/auth/constants.ts:16`). BE `/metrics` has no auth (the compose file binds it to loopback). FE broadcast-history hydration has `.catch(() => undefined)` (`useBroadcastController.ts:119`). The mobile pubspec lists the gitignored `.env` as an asset.
Strength: very mature engineering: layered Go backend, MAGMA token reuse with 401/403/429 cooldowns, timeouts everywhere, zod-validated BFF, extensive real tests and CI on BE and FE.
Weakness: the mobile app calls MAGMA directly and silently falls back to hard-coded hazard data shown as current. The mobile controller file is oversized. The MAGMA base URL is hard-coded in the BE. There is no dependency scan report.
Confidence: medium (I7 and I13 are borderline readings of the rulings; the rest is solid).   Not verified: APP_URL short link (no scheme, I6 UNVERIFIABLE); git history; which FE host is live (the FE has no deploy config).
