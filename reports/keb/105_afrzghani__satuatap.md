### Lontong Sagu (folder 105_afrzghani__satuatap)
Type: git   Parts: backend (Express), frontend (React/Vite PWA)   Stack: Node.js 22, Express 5, React 19, Vite 7, Leaflet, web-push   Commit: bd79d73 2026-12-13 23:39:59 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1 | none | 4 | K1: user push subscriptions saved only to a local JSON file (backend/notifications.js:42-58 -> :21-26 -> backend/storage.js:5-6,17-22); the only deploy config vercel.json:7-14 runs /api/* as a Vercel serverless function (no persistent disk, no volume anywhere). K2 N/A (no DB). K3 no (volcano-locations.json has coordinates only; status from MAGMA, volcano.js:121). K4 no (dup_pct=0.0). K5 no (Gemini optional, report-summary.js:92; Ollama wired report-summary.js:13,106). S1-S7 none (no compose, no DB/migrations, no startup check of required settings, MAGMA URL built in volcano.js:7 and location-profile.js:25, no CI, no dependabot, no monitoring). |

Flags: PARTIAL-SOURCE (vercel.json function api/dispatch.js missing), PROPRIETARY (Google Gemini, 1 family, not counted: optional + Ollama alternative)
Strength: Very little duplication (0%), proprietary AI is optional with a local open-source alternative, and volcano status always comes from MAGMA.
Weakness: Push subscriptions live in local files on a serverless target; there is no compose, CI pipeline, dependency bot or monitoring.
Confidence: medium   Not verified: real backend entry on Vercel (api/dispatch.js absent) and the live hosting (Firebase per sheet, no config); K1 depends on taking vercel.json as the target. S4 borderline: all MAGMA calls share the budget wrapper quota.js:21-26, but the MAGMA host is built in two files.


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed S3:no>yes, S4:no>yes, K1:yes>no.
- Score now: **7** (M: -; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
