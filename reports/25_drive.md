### SRAWUNG BUMI (folder 25_drive)
Type: drive (zip inside the Drive folder, extracted to `source_code/25_drive/_extracted/SRAWUNG_CODE-main/`)   Parts: fullstack Next.js (FE + API routes + scripts)   Stack: Next.js 16 / React 19 / TypeScript, zod, pg/PostGIS, MapLibre   Commit: drive/zip
Aspect: Implementasi

Source note: the local `GIT/` folder was an incomplete partial upload. It had no package.json, README, lockfile or tests, and 25 imported `src/lib` modules were missing. The Drive folder also holds `SRAWUNG_CODE-main (1).zip`, which was not in the local copy. I downloaded it once from the same Drive folder and extracted it. All imports resolve in the extracted tree, so it was scored. The pinned `reports/tool_output/25_drive/` covers only the partial `GIT/` folder. I ran the same `run_tools.sh` commands again on the extracted tree, with output to scratch: gitleaks 0, osv 0 on 225 packages, semgrep 5 ERROR, none of them counted.

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I16,I18,I20 | P2,P3,P5 | 5 | I16 `src/components/GeoEventWorkspace.tsx` 904 code lines (unused); I18 `src/lib/cap-feed.ts:46` MAGMA CAP URL literal (ignores MAGMA_API_BASE_URL), also `src/app/api/wms/route.ts:4`; I20 `package.json:11` `"lint": "next lint"` with next 16.5.1 (subcommand removed in Next 16). P2 `next.config.ts:30-40` CSP/XFO/nosniff/HSTS; P3 zod in handlers (`src/app/api/auth/login/route.ts:6-14`, `src/app/api/field-findings/route.ts:12-45`); P5 5 test files, ~114 assertions on own libs (`tests/api-mode.test.ts` 7 cases/28 asserts) |

Flags: NO-HISTORY
Strength: Very careful server-side MAGMA client: every outbound fetch has a timeout, there is a cache fallback, login is guarded to 1 per hour, and the token is AES-GCM encrypted at rest. Every admin route checks the role, and every write route uses zod.
Weakness: No CI, no inbound rate limit, no central error handler, no health endpoint. The repo carries a 900-line dead component and a broken `lint` script.
Confidence: medium   Not verified: whether the juror accepts the zip fetched from the Drive folder as "the Drive copy", since the local copy lacked it. I20 relies on `next lint` being removed in Next.js 16 (not run). Unlisted items: public `check-updates`/`?refresh=1` can trigger MAGMA refreshes, though a 15 s guard and dedupe limit them, and `token-crypto.ts:31` sets the GCM auth tag without checking its length.


**Strict I13 re-check 14 Dec:** _extracted/SRAWUNG_CODE-main/src/lib/analysis-queue.ts:212 DELETE query .catch(() => {}); src/app/api/admin/api-mode/route.ts:72 audit write .catch(() => {}) (strict ruling 14 Dec). Mistakes I13,I16,I18,I20. **Score 4** (was 5).


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 4 -> 4.** Mistakes now: I13,I16,I18,I20. Practices now: P2,P3,P5. Flags: NO-HISTORY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Single Next.js app (source_code/25_drive/_extracted/SRAWUNG_CODE-main/) on Vercel: vercel.json:3 "framework": "nextjs", vercel.json:6-7 functions src/app/api/**; README.md:5 demo https://srawung-bumi-sigma.vercel.app, README.md:153-157 deploy steps (Vercel + Supabase, push to main deploys). No other runtime part.

- I1: no -> no (same). gitleaks on extracted tree 0 hits (facts); grep for literal DB URLs with password, private keys, password/secret string assignments in src/scripts/docs/README found none (env-file.ts:35 builds URL from variables; AdminPanels.tsx:218 is a placeholder '[YOUR-DATABASE-PASSWORD]'); .env.example all values empty; README/docs publish no demo login (docs/panduan-eo.md:8 says accounts are created by Admin, passwords never shared).
- I13: yes -> yes (same). Catch: src/app/api/monitor/route.ts:32 `const bundle = await getMagmaBundle().catch(() => null);` with no log/record; getMagmaBundle re-throws when the MAGMA fetch fails and no cache/snapshot exists (src/lib/magma-client.ts:633-715, `throw err` at :714). Reaches client: route.ts:33-36 volcanoes/earthquakes become `[]` and route.ts:42-47 return `ok: true` with `magma: null`; UI src/components/workspace/MonitorPanel.tsx:65 computes label `data?.magma?.isStale ? "CACHE" : "LIVE"` -> shows "Data LIVE" (:85) and "Tidak ada." for volcanoes within radius (:90). The failure is shown as a real live 'no volcano nearby' result. Old sites re-checked and NOT I13: analysis-queue.ts:212 DELETE .catch in a test-only cleanup helper (cleanup); admin/api-mode/route.ts:72 audit write .catch (best-effort side work, response unchanged); laporan-pdf.ts:70 cache write (best-effort). Other getMagmaBundle().catch(()=>null) sites (shell-data.ts:11, event-cards.ts:35) label the result CACHE when bundle is null (shell-data.ts:24, event-cards.ts:61), so they are not counted.
- P1: no -> no (same). No inbound rate limiter anywhere in src (no middleware.ts/proxy.ts; grep rate/limit/429 only finds outbound MAGMA guard src/lib/magma-offline.ts:18,137-138 and route-zoning.ts:419, which handle MAGMA's limits). Login route auth/login/route.ts has none either.
- P2: yes -> yes (same). next.config.ts:30-44 async headers() on source '/(.*)': Content-Security-Policy (:35, policy built :7-20), X-Content-Type-Options nosniff (:36), X-Frame-Options DENY (:37), Referrer-Policy, Permissions-Policy, HSTS in production; app config of the Next app deployed on Vercel; vercel.json:9-14 also sets HSTS.
- P4: no -> no (same). No central error handler: no middleware, no app/error.tsx or global-error.tsx, no onRequestError in src/instrumentation.ts (only starts the ESDM guard and local worker). errorResponse helper src/lib/event-api.ts:24-27 is used in only 5 of 42 API route files; other routes do inline try/catch with their own shapes. Logging is scattered console.warn/log (magma-offline.ts:122,140). Logging present but the central handler is missing.


## I12 strict re-audit (14 Dec 2026)
I12 changed no -> yes: yes: SRAWUNG_CODE-main/public/sw.js:45 `const res = await fetch(req)` in cacheFirst(), which the service-worker fetch handler uses for every tile.openstreetmap.org request (sw.js:60-61); explicit team-code fetch to an external host with no AbortSignal/timeout (browser fetch has no default). SW registered at src/components/PwaRegister.tsx:8. All server-side external calls are timed: magma-client.ts:172/175, 388-393, 487/491; cap-feed.ts:46; osm-client.ts:84/91; osm-tiles.ts:47/49; route-support.ts:96/100; route-zoning.ts:408/410; app/api/wms/route.ts:68-69; scripts/refresh_snapshot.ts:85.
**Nilai Implementasi: 4 -> 3.**


## I12 strict re-audit (14 Dec 2026)
I12 changed yes -> no: no: only untimed external call is a tile/asset pass-through (service worker or per-tile map protocol), excluded by the tile ruling; see notes. All other external calls are timed (see the sweep evidence in notes).
**Nilai Implementasi: 3 -> 4.**
