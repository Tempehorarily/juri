### E-BANK (folder 103_geosense-app__geosense-app; 103_geosense-app__geosense-backend)
Type: git (shallow, 2 repos)   Parts: Flutter mobile app + NestJS backend   Stack: Flutter/Dart, Node/TypeScript (NestJS 12)   Commit: app 1fa6456 2026-12-14 01:21 +0900; backend b9dbe50 2026-12-14 00:45 +0900
Aspect: Implementasi (row 103, live row 102)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I13,I16,I17 | P3,P5,P7 | 4 (5 + 3 - 4) | I9: no dependency-scan result in either README; I13: backend/src/domains/geohazard/feed/feed.service.ts:158 empty catch drops VAR volcano status, client gets `unavailable: []` (feed.service.ts:58/79); I16: app/lib/screens/keluarga_screen.dart 895 scc code lines, Dart ~64% of own code; I17: app/.vscode/c_cpp_properties.json committed. P3: main.ts:28 global ValidationPipe + keluarga.dto.ts; P5: backend 22 cases/81 asserts, app 24 cases/132 asserts; P7: health.controller.ts:3 |

Not counted: P1 (throttler only on korelasi/panduan controllers), P4 (ApiExceptionFilter only on 2 controllers, not global), P2 (no headers), P6 (no CI). I8 no: all 8 high osv hits (undici, tmp) come only via devDependency @nestjs/mau.

Flags: NO-HISTORY
UNLISTED: backend README is the stock NestJS template; pubspec.yaml lists gitignored `.env` asset and README's `--dart-define` is never read; unauthenticated `/magma/v2/*` passthrough uses the team token; leftover template MainActivity / duplicate gradle files; unused assets/mock_korelasi.json.
Strength: Very careful server-side MAGMA client (single-flight login, persisted token, 1/hour login guard, >=3 s cache, timeouts, mapped errors) and real tests in both parts.
Weakness: Swallowed VAR failure in the feed, no CI, no global error handler or rate limit, one oversized screen file, template backend README.
Confidence: medium   Not verified: runtime behaviour (static only), history (shallow clones), deploy setup (no deploy config, APP_URL is a Drive folder).
