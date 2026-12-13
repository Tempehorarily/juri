### Akatsuki (folder 86_drive)
Type: drive (zip, extracted)   Parts: Go backend / Next.js web / Flutter Android / deploy   Stack: Go (chi, SQLite), Next.js 16, Flutter   Commit: drive/zip (REVISION.txt: 63472e96da19)
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I16 | P1,P2,P3,P5,P6,P7 | 8 (5 + 5 - 2) | I13 mobile/lib/core/providers/app_providers.dart:372 (empty catch on fetchDossiers) -> dossier_sheet.dart:447 shows "Belum ada laporan PVMBG" as if none exist; I16 mobile/lib/features/map/evacuation_map_screen.dart 1820 code lines (Dart ~46% of code); P1 main.go:152-154,188,209,243 + sar/handlers.go:30-37 IP limiters; P2 security/security.go:19-30 (main.go:118) + deploy/vps/gateway.conf:60-65; P3 httpapi/json.go:28-41; P5 43 Go + 37 Flutter + 11 node tests; P6 .github/workflows/ci.yml:22-82; P7 main.go:131 /api/health |

Flags: none
Strength: MAGMA access is fully server-side with single-flight login, a quota ledger, timeouts, shape normalisation and stale/archive metadata, backed by many real tests and CI across all three parts.
Weakness: one mobile path hides a failed PVMBG report fetch as "no reports", and the Flutter screens are very large (1820 and 1332 code lines).
Confidence: high   Not verified: history (zip); Dokploy backup deployment (not in repo); P1 is borderline because cache-backed /presets, /lifelines and /magma/* have no limiter (score unchanged either way, since P would still be 5); P4 marked no (request errors are not logged).
UNLISTED: README links to qna.md and docs/MAGMA_API_Documentation.md, which are missing from the zip; the live site is routed through a Cloudflare Worker/tunnel and loads Cloudflare Insights (infrastructure, not flagged).
