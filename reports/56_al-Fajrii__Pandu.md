### Cikini (folder 56_al-Fajrii__Pandu)
Type: git   Parts: FE (Vite/React PWA, src/) + BE (Vercel serverless, api/)   Stack: TypeScript/Node, Neon Postgres   Commit: a80e769 2026-12-13 22:03:48 +0700
Aspect: Implementasi   Row: 56 (live row 55)   APP_URL: https://pandu-wine.vercel.app/

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I8,I9,I12,I13,I16,I17 | P2,P3,P5,P7 | 2 (5+4-7) | see below |

Mistakes:
- I1: the admin invite code is hard-coded, so anyone can sign up as ADMIN. The default is in src/shared/lib/env.ts:10 and ships in the client bundle (auth-service.ts:198,236 via useAuth.ts:8). The same value is the server fallback at api/_lib/auth.mjs:27, and register gives the ADMIN role at auth.mjs:351-352 unless ADMIN_INVITE_CODE is set. ADMIN_INVITE_CODE is not in .env.example. Value redacted ("PAND...").
- I8: osv reports maplibre-gl 4.7.1 GHSA-jrc7-96c5-q579 (CRITICAL). It is a runtime dependency.
- I9: README and docs/ contain no dependency scan result.
- I12: the server-side MAGMA fetches at api/magma/_auth.ts:169 (login) and :218 (data) have no timeout or AbortSignal.
- I13: report sync hides failures. At src/services/magmaService.ts:887, `.catch(() => {})` is followed by markReportAsSynced and removeSyncItem (:892), and App.tsx:463 then says "berhasil dikirim". At magmaService.ts:857, an empty catch is followed by the report being saved as synced:true and a success toast (App.tsx:676-681). The target /api/reports does not exist in api/.
- I16: scc code lines are TacticalMap.tsx 1303, App.tsx 1125, routingService.ts 850 and magmaService.ts 828. TypeScript is about 94% of own code.
- I17: .vscode/settings.json is committed (IDE folder; the file holds only `{}`).

Practices:
- P2: vercel.json (the live deploy) sets X-Content-Type-Options and Referrer-Policy on /(.*). An Origin check, assertSameOrigin (api/_lib/auth.mjs:420), runs on POSTs.
- P3: hand-written schema parsers with key whitelists and bounds, e.g. api/field-reports.ts:192-231, used at :339.
- P5: 13 test files, about 60 cases and about 334 asserts on own code (e.g. tests/unit/hazard-map/magma-adapter.test.ts).
- P7: api/health.ts with a DB check.
- Not given: P1, P4, P6.
  - P1: rate limits exist only on register, login, field-report create (api/field-reports.ts:336) and route search (_safe-routing.mjs:723). They do not cover the MAGMA proxy or the GET routes, so I judged them not general-API coverage. This is borderline.
  - P4: a central handler exists (handleServerApiError, auth.mjs:451), but api/ has no logging.
  - P6: no CI.

Flags: CRITICAL-SECURITY (I1: the admin-role invite code is public in client code and is also the server default)
UNLISTED:
- Postgres TLS uses rejectUnauthorized:false (api/_lib/db.mjs:42). Semgrep did not flag it.
- The two auth modules are incompatible: api/_lib/auth.mjs uses payload.sub and the ADMIN role, while api/_lib/auth.ts expects payload.id and only PUBLIC/SAR. So hazard-zones POST rejects login sessions.
- The client writes to /api/reports, which does not exist.
- The README tells you to set VITE_ADMIN_INVITE_CODE, which would put the code in the browser bundle.
Strength: The structure is clean, split by feature with server services. MAGMA is proxied server-side with token reuse and response validators. Input parsing is strict, and the test suite is substantial.
Weakness: Anyone can get the admin role through a published invite code. Offline report sync fakes success. Server MAGMA calls have no timeouts. Several files are very large.
Confidence: medium. P1 is borderline (non-login routes are partly covered). I17 rests only on an empty .vscode/settings.json.
Not verified: whether the live Vercel deploy sets ADMIN_INVITE_CODE/SAR_INVITE_CODE (static review only); git history (shallow clone).
