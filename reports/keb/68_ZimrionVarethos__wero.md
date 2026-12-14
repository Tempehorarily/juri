### Baru Selesai UAS Berangkat Ke Bandung (folder 68_ZimrionVarethos__wero)
Type: git   Parts: web/ Next.js fullstack (Vercel) + Flutter mobile/web (lib/) + supabase/ migrations   Stack: Next.js 16/TypeScript, PostgreSQL (Supabase), Flutter/Dart   Commit: d1435a4 2026-12-13 22:20:36 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none (K4 no after rerun, 0.5%) | S2,S4,S5 | 8 | S2 supabase/migrations/ (17 numbered SQL files, e.g. 20261211000100_magma_cache.sql:11); S4 web/src/lib/magma/client.ts:7,58,108 is the only MAGMA caller; S5 .github/workflows/build_ios.yml:110,123,141 (iOS build + artifact + release). K1 no: data in Postgres (web/src/lib/db.ts:16, web/src/app/api/sos/route.ts:25). K2 no: all used tables in migrations. K3 no: no status literals. K5 no: Firebase/Mapbox/Gemini/YouTube all optional (web/src/lib/fcm.ts:74,99; web/src/lib/public-map-config.ts:3-6; web/src/app/api/assistant/chat/route.ts:21; web/src/lib/youtube.ts:2) |

K4: CPD `dup_pct=2.2`, but the top duplications are Flutter CanvasKit/skwasm runtime files and `mobile-shell.js` inside `web/public/app/`, the Flutter web build output copied by `web/scripts/sync-flutter-web.cjs:17`. Rerun CPD without `web/public/app/`; own Dart blocks left (about 92 duplicated lines in 3 pairs) look well under 2%. If the rerun gives >= 2.0%, K4 = yes and the score becomes 7.

Flags: PROPRIETARY (Firebase FCM, Mapbox, Google Gemini, YouTube embed; 4 families, 0 counted)
Strength: Versioned Supabase migrations, one server-side MAGMA client with cron sync, and every proprietary service is optional with an open default (PostgreSQL inbox, OSM, Nominatim).
Weakness: No compose setup, no startup config validation, no dependency bot and no monitoring.
Confidence: high (medium for K4 until the rerun)
Not verified: K4 final value (needs a CPD rerun without web/public/app/); hosted Supabase project state is not checked.

Main session update (14 Dec 2026): CPD rerun with CPD_EXCLUDE=web/public/app/ gave dup_pct=0.5 (files=327 measured_lines=36915), so K4 = no. Score stays 8.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Main session: K4 UNVERIFIABLE resolved by rerun excluding the sync-script copy; K4 = no.
- Score now: **8** (M: -; P: S2,S4,S5). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
