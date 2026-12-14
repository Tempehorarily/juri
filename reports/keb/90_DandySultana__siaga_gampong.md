### Pejioh Bala (folder 90_DandySultana__siaga_gampong)
Type: git   Parts: backend (Express/TS), mobile (Expo RN, Android APK + Vercel web), landing (gitlink only)   Stack: Node.js/TypeScript, React Native/Expo   Commit: 29b7ed0 2026-12-13 23:45:50 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K4 | S4 | 5 | K4: CPD dup_pct=2.8 (416/14814 lines); backend/src/data/fallbackSummaries.ts:282 = mobile/src/data/mockMagmaData.ts:281 (51 lines, +3 more blocks of the same pair), backend/src/types/geohazard.ts:35 = mobile/src/types/geohazard.ts:72; hand-kept, no sync script. S4: all MAGMA calls in backend/src/services/magmaClient.ts (:158-162, :214, :286-291); no other own file calls the MAGMA host. |

Other items: K1 no (backend keeps only caches/token; user settings per-device in AsyncStorage, storageService.ts:73). K2 N/A (no database). K3 no (baseline levels dated 10 Des 2026 and labelled "Bukan data terkini"/offline in AttributionFooter.tsx:33-37 and HomeScreen.tsx:179-200; live MAGMA replaces them in regionAggregator.ts:261-335). K5 no (FCM optional: notificationProvider.ts:84-107 falls back to log-only). S1 no compose; S2 no DB; S3 no (zod schema env.ts:6-37 exits on invalid values, but every setting has a default); S5 no CI; S6 no bot; S7 no monitoring init.

Flags: PROPRIETARY (Firebase Cloud Messaging, optional, not counted); PROPRIETARY-APPROVAL-CLAIMED (notificationProvider.ts:21, DEPENDENCIES.md:40); PARTIAL-SOURCE (landing/ is a gitlink without .gitmodules); NO-HISTORY
Strength: one MAGMA client class, push provider behind an interface with a log-only fallback.   Weakness: baseline data and types kept by hand in both backend and mobile (2.8% duplication); no compose, CI, dependency bot or monitoring.
Confidence: high   Not verified: landing page source (not submitted); backend deploy target (no deploy config in repo).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes, K3:no>yes.
- Score now: **5** (M: K3,K4; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
