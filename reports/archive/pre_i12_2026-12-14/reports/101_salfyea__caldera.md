### Boboboy magma mahu tampil (folder 101_salfyea__caldera)
Type: git   Parts: Next.js fullstack (web + API, Vercel) / worker / Android (Kotlin)   Stack: TypeScript, Next.js 15, Prisma, zod; Kotlin   Commit: 993e413 2026-12-13 23:58 +0700
Aspect: Implementasi
Row: 101 (live row 100)   App URL: https://caldera-tau.vercel.app/

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I8,I12,I17,I18 | P1,P3,P4,P5,P6 | 6 | I8: osv postcss 8.4.31 HIGH, runtime dep of next (package-lock.json:2949); I12: src/lib/magma/client.ts:61,130 and src/lib/sms/gateway.ts:40 fetch with no timeout; I17: public/unduh/caldera-cari.apk committed; I18: src/lib/magma/area.ts:5 + worker/index.ts:53 hard-coded MAGMA CAP URL, android Tautan.kt:7-8 own host loaded at MainActivity.kt:241. P1: src/lib/rateLimit.ts:7 applied on public API routes (cuaca:20, zona:15, warga:11, kades:8, bantuan:36...) on the Vercel deploy; P3: zod in handlers (zona/route.ts:8,16; var/route.ts:20); P4: central api() wrapper src/lib/http.ts:25-41 with console.error:39; P5: 21 vitest files, 64 cases, ~174 expects (magma/client.test.ts); P6: .github/workflows/ci.yml:27-28 |

Flags: NO-HISTORY; PROPRIETARY (optional Google Map Tiles and Esri basemaps; React Bits components under MIT + Commons Clause, disclosed in docs/KOMPONEN.md:31)
Strength: Clean layering (routes -> src/lib services), zod validation, role checks on every staff route, encrypted MAGMA token with login throttling, real tests and CI.   Weakness: MAGMA client and SMS gateway calls have no timeout; built APK committed; MAGMA CAP URL and own host hard-coded; runtime postcss vuln.
Confidence: medium   Not verified: history (shallow clone); live deploy config beyond vercel.json/vercel-build; I13 borderline: peta-krb/route.ts:30 and magma/area.ts:38 silently fall back to stale/empty data (200, no log) but the client hides the layer rather than showing "no zones" (judged no); I16 relies on treating src/components/rb/ (React Bits, >800 lines) as vendored.
UNLISTED: GCM without authTagLength (crypto.ts:19); in-memory rate limiter per serverless instance; passwordless demo login gated by LOGIN_DEMO env.
