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
