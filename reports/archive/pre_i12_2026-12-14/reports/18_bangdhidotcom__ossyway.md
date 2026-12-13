### OSSYWAY (folder 18_bangdhidotcom__ossyway)
Type: git   Parts: FE (React/Vite SPA) + BE (Cloudflare Worker `workers/ai-proxy.ts`) + Android (Capacitor) + Python data pipeline + Remotion video   Stack: TypeScript/React, Cloudflare Workers, Python   Commit: 94aff41 2026-12-13 19:00:01 +0700
Aspect: Implementasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I12,I13,I17 | P4 | 3 | I12: workers/ai-proxy.ts:173,412,457,584 (MAGMA), :1020 (FIRMS), :1095 (Open-Meteo) fetch with no timeout (only LLM calls have one). I13: workers/ai-proxy.ts:627-629 and :515 empty catch, :192 `catch { return null }` discards the MAGMA login error with no log. I17: public/apk/ossyway.apk (5 MB built APK) committed. P4: workers/ai-proxy.ts:1180-1191 central router catch with console.error and consistent fallback responses. |

Flags: PROPRIETARY (Gemini and Groq LLM APIs, optional with deterministic fallback; Cloudflare Workers/KV/Pages)
Unlisted: /api/ai/answer and /api/ai/probe forward unbounded user text to paid LLMs with no inbound rate limit; Gemini key in URL query (ai-proxy.ts:756); root-level screenshots and the rules PDF committed; pipeline requirements are ranges, not pins.
Strength: MAGMA is server-side only, with a KV-cached token, a login lock, 401 re-login once, 429 backoff, careful response-shape parsing and mock fallback everywhere. The npm audit result is in docs/QA_REPORT.md:67.
Weakness: no tests, no CI test/lint step, no security headers/inbound rate limit/schema validation, and no timeouts on the MAGMA/FIRMS/Open-Meteo fetches.
Confidence: medium   Not verified: history (latest commit only). I13 is borderline (the catches are deliberate fallbacks, but they are literally empty or discard the error silently). P7 is borderline (`GET /` self-info rather than a dedicated health endpoint, scored no). I8 excludes the certifi CRITICAL in scripts/pipeline/requirements.txt as data-build tooling.


## Re-audit 14 Dec 2026 (final rules)
Only I1, I13, P1, P2 and P4 were re-checked under the final rules (aspects/implementasi.md section 10). **Nilai Implementasi: 3 -> 3.** Mistakes now: I12,I13,I17. Practices now: P4. Flags: PROPRIETARY. The sections above reflect the earlier run; where they disagree, this section wins.

Deploy part: Frontend src/ on Cloudflare Pages (README.md:161 'git push ke main -> Cloudflare Pages ... https://ossyway.pages.dev'; public/_redirects SPA only) + API = Cloudflare Worker workers/ai-proxy.ts (wrangler.jsonc 'main': 'workers/ai-proxy.ts'; package.json:13 'worker:deploy': 'wrangler deploy'; .env.production VITE_WORKER_URL points at the Worker). Runtime P items judged on the Worker (own inbound API) and the Pages config.

- I1: no -> no (same). gitleaks.json = []; .env.example values empty; .env.production holds only the public Worker URL; wrangler.jsonc vars are public endpoints/CORS list and a KV namespace id (not a secret); android/app/build.gradle:29-35 reads keystore password from a gitignored file, no keystore or pass file committed; app has no login, so no demo credentials in README/docs
- I13: yes -> yes (same). src/state/hazardStore.tsx:523-525 `.catch(() => { /* gagal muat -> pertahankan graph lama */ })` swallows a failed load of the newly selected area's road graph + shelters (loadGraphFromUrl/loadSheltersFromUrl throw on HTTP error, src/lib/roadGraphLoader.ts:46-63) with no log and no error state; activeArea is already switched (setArea: setActiveAreaId, hazardStore.tsx:578) while roadGraph/baseShelters stay those of the previous area, and these reach the user as real: store.shelters rendered in src/pages/Shelters.tsx:61 and on the map src/components/map/HazardMap.tsx:205, routes computed on the old graph (hazardStore.tsx:333-358). Old worker sites are NOT I13: ai-proxy.ts:192 (login fail -> null -> mockStatusBody() with mode 'mock', ai-proxy.ts:285, shown by amber banner src/components/layout/FallbackBanner.tsx:15 + AppShell.tsx:29); :515 corrupt cache -> continues to fetch; :627-629 cache write, best-effort; :613 directory pull -> [] with mode 'mock', UI says 'Direktori MAGMA belum terjangkau' (VolcanoDirectory.tsx:39-49); :971/:1042/:1115 return 502 'unavailable'; src/lib/magmaClient.ts:125-129 falls back to synthetic data with mode 'mock' + fallback:true (banner shown); :188 localStorage write.
- P1: no -> no (same). workers/ai-proxy.ts:249-268 rateLimited() is a global counter called only before outbound MAGMA calls (:521, :577); no per-client inbound limit on the router (ai-proxy.ts:1120-1178), /api/ai/* unthrottled; no Cloudflare rate-limit binding in wrangler.jsonc
- P2: no -> no (same). workers/ai-proxy.ts:111-120 json() sets only Content-Type, Cache-Control and CORS (:97-108); no public/_headers for Pages (public/ has only _redirects); no CSP/X-Frame-Options/nosniff/HSTS anywhere in workers/, src/, index.html
- P4: yes -> yes (same). workers/ai-proxy.ts:1129-1191 single router wrapped in try/catch; catch at :1180 logs console.error('worker error', err) and returns a consistent fallback JSON per route; unknown routes get JSON 404 (:1178); wrangler.jsonc 'observability': { 'enabled': true } in the deployed Worker


## I16 ruling applied (14 Dec 2026)
Toni ruled that I16 means: an own logic file over 800 scc code lines, in a language that is at least 25% of the team's own code. workers/ai-proxy.ts has 924 code lines and TypeScript is 78% of own code, so I16 = yes. **Nilai Implementasi: 3 -> 2.**
