### last game (folder 84_NjieNjie__gema-siaga)
Type: git   Parts: worker (Cloudflare Worker + KV, live), server (Express, Render/Dockerfile), client (Vite + Leaflet)   Stack: Node.js / JS   Commit: 6149160 2026-12-13 23:45:03 +0700
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K1,K4 | - | 3 | K1: server/app.js:160, :278-279 (accounts only in .cache/users.json) on render.yaml:1-8 (Render free, no disk). K4: CPD dup_pct=4.1; server/magmaClient.js:524 = worker/magmaKvGateway.js:465 (43 lines), server/app.js:556 = worker/index.js:557 (hand-kept copies, no sync script). |

Not mistakes: K2 N/A (no database; KV and JSON files only). K3 no (volcano status literals in server/demoData.js:198 are "(Simulasi)" and used only in demo mode or when the live fetch fails). K5 no (all 6 proprietary families optional or with an alternative).
Practices: none. No compose (S1), no DB/migrations (S2), no startup config check (S3, server/config.js:27-47 defaults only), two MAGMA clients (S4: server/magmaClient.js and worker/magmaKvGateway.js), no CI (S5), no Dependabot/Renovate (S6), no in-code monitoring (S7).

Flags: PROPRIETARY (none counted): Cloudflare Workers KV (alternative wired: server/ Express + file runtime; stated docs/COMPONENTS_AND_LICENSES.md:43), Cloudflare Workers AI (optional, chatAssistant.js:575), OpenRouter (optional, :530), Groq default of configurable OpenAI-compatible LLM (optional, :600), Google Sign-In (optional, worker/index.js:332), Esri World Imagery tiles (OSM switcher, mapController.js:128-141).
Strength: every proprietary service is optional or has a working open alternative; demo data is clearly labelled and only a fallback.
Weakness: the MAGMA gateway and API routes are kept twice by hand (Express and Worker), and the Express path keeps user accounts in a local file on a deploy target with no persistent disk.
Confidence: medium (K1 rests on the non-live Express/Render path; the live Worker stores accounts in persistent KV)
Not verified: whether Render would be used at all (the live app runs on Cloudflare Workers); one JS file skipped by CPD. Notes: BORDERLINE-S4-SCRIPT (scripts/magma-check.mjs:36 hand-run probe).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed K1:yes>no.
- Score now: **4** (M: K4; P: -). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
