### Boboboy magma mahu tampil (folder 101_salfyea__caldera)
Type: git   Parts: Next.js fullstack (Vercel + Postgres) / Node worker / Android app   Stack: TypeScript, Prisma, Kotlin   Commit: 993e413 2026-12-13 23:58:08 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | none | S4,S5 | 7 | S4: all MAGMA HTTP calls in src/lib/magma/ (client.ts:59, lokasi.ts:18, cap.ts:57), worker uses it (worker/index.ts:3-12); S5: .github/workflows/apk.yml:25-45 builds APK, uploads artifact, creates release |

Checked no: K1 (data in Prisma DB, prisma/schema.prisma:129-317), K2 (Prisma models cover queries), K3 (mock status labelled fictional and env-gated, src/lib/api.ts:4; Semeru replay dated and labelled simulasi), K4 (CPD dup_pct 0.0), K5 (4 families, none counted). S1 no compose; S2 db push only, no migrations; S3 lazy checks only; S6 no Dependabot/Renovate; S7 no monitoring.

Flags: PROPRIETARY (Google Maps Platform: optional, lapisanPeta.ts:112-113; Esri imagery: OSM/OpenTopoMap in switcher; Resend: SMTP driver; Meta WhatsApp Cloud API: wppconnect driver; none counted)
Strength: driver switches for every proprietary service and a single MAGMA client folder.   Weakness: no migrations, no startup config check, no compose or dependency bot.
Confidence: high   Not verified: worker deploy target (no config); BORDERLINE-S2-SINGLE (prisma db push only).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **7** (M: -; P: S4,S5). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
