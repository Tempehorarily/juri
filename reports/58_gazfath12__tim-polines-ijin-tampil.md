### polines ijin tampil (folder 58_gazfath12__tim-polines-ijin-tampil)
Type: git   Parts: BE (apps/api Express) / worker (Cloudflare cron, MAGMA) / FE (apps/web Next.js PWA) / Android widget prototype   Stack: TypeScript, Kotlin, Supabase   Commit: 45a3560 2026-12-13 22:47:39 +0700
Aspect: Implementasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I12,I13,I16,I18 | P1,P2,P3,P4,P5,P7 | 5 | I9 docs/SECURITY_AUDIT.md:9-10 audit rows "TODO"; I12 apps/worker/src/magmaClient.ts:136,197 MAGMA fetch with no timeout; I13 apps/web/src/app/safe/page.tsx:67 `.catch(() => {})` then :85-91 hard-coded "1.248 Orang"/"14:32 WIB" shown as real (also emergency/page.tsx:162 confirm-safe failure then "/safe"); I16 apps/web/src/app/home/page.tsx ~930 code lines; I18 apps/android-widget/.../PhanduWidgetProvider.kt:24 (+3 providers) hard-coded own app URL. P1 app.ts:43 apiRateLimiter on /api/v1; P2 app.ts:20 helmet; P3 zod in all controllers; P4 pino/pino-http app.ts:29-37 + errorHandler.ts:22-53 (app.ts:46); P5 21 files, 131 cases, 245 expects; P7 app.ts:39 /health. Deploy: apps/api/Dockerfile + docker-compose.yml and apps/api/vercel.json, both via createApp(). |

Flags: PROPRIETARY (Esri World Imagery tiles SatelliteMapClient.tsx:59,67; Cloudflare Workers/KV; Vercel), MOCK-DATA (safe/page.tsx:85-91 unlabelled hard-coded safe count)
UNLISTED: global demo reset open to any registered user (demo.routes.ts:12); password reset via phone + NIK last 4 + birth date, no OTP; push.ts:45 calls non-existent /notifications/subscribe; env name mismatch NEXT_PUBLIC_API_BASE_URL vs NEXT_PUBLIC_API_URL; semgrep gcm-no-tag-length crypto.ts:45; rate limiter without trust proxy; widget has no Gradle files.
Strength: clean layered API (routes/controller/service/repository, zod, helmet, rate limit, pino, central handler) and a careful MAGMA worker (token cache, login guard, 429 handling) with 131 real tests.
Weakness: frontend swallows failures and shows hard-coded figures/success screens; no outbound timeouts; no dependency scan result; no CI.
Confidence: medium   Not verified: which deploy (VPS Docker vs Vercel) actually serves the API; scc per-file code count for home/page.tsx (estimated from non-blank lines); whether worker MAGMA endpoints match the official docs.
