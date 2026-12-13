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
