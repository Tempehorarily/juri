### OSSYWAY (folder 18_bangdhidotcom__ossyway)
Type: git   Parts: FE (Vite SPA) + BE (Cloudflare Worker) + Android (Capacitor) + Python data pipeline   Stack: React/TS, Cloudflare Worker + KV, Capacitor, Python   Commit: 94aff41 2026-12-13 19:00:01 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K4,K5 | S4 | 4 | K4: CPD dup_pct 2.03% (268/13212), top scripts/pipeline/build_live_graph.py:84 ~ build_live_graph_multi.py:65, hand-kept copy (build_live_graph_multi.py:4-5 "logika IDENTIK"). K5: Cloudflare Workers KV required on live path (workers/ai-proxy.ts:511, 217, 252; wrangler.jsonc:19-23), no alternative wired or stated. S4: all MAGMA calls in workers/ai-proxy.ts (:173, :412, :457, :584, :955); browser calls only the Worker (src/lib/magmaClient.ts:118). |

K1 no (no server-side user data; per-device browser storage only). K2 N/A (no database, KV as cache). K3 no (synthetic Level III status is fallback-only and labelled in FallbackBanner.tsx:46-51). S1/S2/S3/S5/S6/S7 no (no compose, no DB, no startup check, workflow only regenerates data, no dependabot, no monitoring init).

Flags: PROPRIETARY (Cloudflare Workers KV - counted; Google Gemini - optional, not counted; Groq - optional, not counted)
Strength: Single MAGMA client in the Worker, with token cache, rate-limit and fallback; LLMs optional with a deterministic fallback.   Weakness: Tied to Cloudflare KV with no alternative; copy-pasted Python pipeline scripts for multi-area builds.
Confidence: medium (K4 sits right at the 2% threshold)   Not verified: runtime behaviour; whether the KV binding could be swapped (static review only).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **4** (M: K4,K5; P: S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
