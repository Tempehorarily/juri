### tel-iseng (folder 11_theepar__tel-iseng)
Type: git (shallow)   Parts: BE (Go) + Mobile (Flutter + Kotlin) + tools (Python)   Stack: Go net/http + SQLite, Flutter/Dart, Kotlin, Python   Commit: e07b807 2026-12-13 16:52:40 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I16,I18 | P1,P2,P3,P4,P5,P6,P7 | 8 (5 + 5 - 2) | I16: mobile/android/app/src/main/kotlin/id/teliseng/tel_iseng/NearbyChatBridge.kt is 830 lines, about 29% of Kotlin code. I18: mobile/lib/features/hazard/data/volcano_krb.dart:19 has the BNPB GIS host hard-coded and mobile/lib/shared/widgets/basemap_layer.dart:54 has the OSM tile URL hard-coded; neither can be overridden. P1: routes/api.go:113-121,157-164,191-202. P2: httpx/httpx.go:71-72. P3: httpx/httpx.go:30-43 with community/shelter.go:120. P4: main.go:37 slog with httpx/httpx.go:57-79 recover middleware and httpx.Error. P5: 234 Go tests / ~891 assertions, 173 Dart tests / 803 expects. P6: .github/workflows/ci.yml. P7: routes/api.go:133 /healthz |

Flags: NO-HISTORY (shallow clone). PROPRIETARY: Firebase Cloud Messaging (mobile/pubspec.yaml:30-31, backend/internal/fcm/client.go). It is optional through FCM_PROJECT_ID, and no alternative or approval is documented.
Strength: Hardened Go backend. The MAGMA client reuses a cached token, allows 1 login per hour, honours 429 Retry-After and uses timeouts. It has strict JSON decoding, rate limits for each device and IP, signed device auth, and recover middleware. There is a large real test suite and CI covers Go, Flutter and Python.
Weakness: Both mistakes are borderline. One oversized Kotlin bridge file is just over the 800-line limit (775 code lines), and two third-party service URLs are hard-coded in the mobile client.
Confidence: medium (I16 depends on counting raw lines rather than code lines; I18 applies the rule's "hosts of other services" wording literally to public endpoints).
Not verified: git history (shallow); runtime behaviour; the OSV attachment named in docs/HACKATHON.md:27 is not in the repo (the result and the command are documented). Unlisted: one widget calls the API directly (hazard_zone_info.dart:47); best-effort catch discards an error (device_identity.dart:71).


**Juror ruling (14 Dec 2026):** I16 uses code lines (775 < 800); I18 narrowed (BNPB GIS, OSM tiles are public). Mistakes none; practices P1-P7. **Final score: 10** (was 8).
