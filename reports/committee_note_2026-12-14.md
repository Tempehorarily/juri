# Note for the committee: flags raised while scoring Implementasi (Juri Kode, Toni)

Date: 14 Dec 2026. Static review only; no submitted code was run and no live app was tested.
Flags are **for the committee to decide**. They never changed a score by themselves: every proven
mistake is 1 point in the Implementasi score, whatever its severity. Scores are in `reports/scores.csv`.
"Sheet row" = row in the current submission sheet (live_row); "folder" = original row number used locally.
No secret, password or demo login is reproduced here; file:line references point to where they are.

## 1. DISQUALIFY-REVIEW (5 teams): possible breach of the data-use rules

| Sheet row (folder) | Team | What was found | Where |
|---|---|---|---|
| 14 (14) | Sigap-Posko | Fakes a Chrome User-Agent and fetches WAF cookies from the ESDM portal before the MAGMA login. Is this evading the host's protection? | `server/app/services/magma_client.py:403-426` |
| 23 (24) | NusaCode | Tries three guessed MAGMA endpoint paths ("Coba beberapa endpoint pola yang mungkin") and moves on after 404. Also seeds an invented status for Inerie marked as fresh. | `MagmaService.php:146-151`; `database/seeders/DatabaseSeeder.php:22-29` |
| 27 (28) | The Blackest Anomaly V2 | Spoofs a Chrome User-Agent and Origin/Referer `magma.esdm.go.id` on MAGMA calls; code comments discuss the ESDM F5 WAF blocking cloud IPs. | `backend/main.py:32-42,135` (comments :71, :197) |
| 33 (34) | IsoTuruSangar | Scrapes the public MAGMA website (activity page and per-volcano report pages, 12 in parallel), outside the API, enabled by default. | `magma_client.py:22, 599, 618`; `config.py` (`magma_public_web_enabled=True`) |
| 77 (78) | Sahabat Selamanya | Fabricated PVMBG "Laporan Khusus" with official-looking letter numbers, and a fabricated hoax clarification, served as press releases when MAGMA fails. | `lib/magma-fallback.ts:214-322`, served by `press-release/[route]/route.ts:34-43` |

## 2. CRITICAL-SECURITY (20 teams): severe security issues

The teams were told to send demo logins through the Google Form; a working login in a public repo or in client code is public.

| Sheet row (folder) | Team | Issue |
|---|---|---|
| 2 (2) | GEO-SIGAP AI | Hard-coded admin login in server and mobile client; unauthenticated routes can overwrite/purge the credential vault, delete citizens and send live broadcasts; `GET /api/citizens` exposes WhatsApp numbers |
| 7 (7) | NETRA-SIAGA (team name in Chinese) | Demo account password hard-coded in client code |
| 12 (12) | Jawaban Anda | Unauthenticated `POST/DELETE /api/simulasi` can push simulated disaster alerts to any user by e-mail and delete data; unauthenticated MAGMA sync trigger |
| 21 (22) | hore hore sebelum lulus | Demo admin credentials in the web client (`login/page.tsx:107-108`) |
| 35 (36) | PijarPoliwangi | Demo login with the verified relawan role hard-coded in the client (`AuthForm.jsx:33-34`) |
| 37 (38) | Scott Pilgrim vs. My GPA | Open demo-login endpoint hands privileged roles to anyone; deliberate for judging, not gated by environment |
| 42 (43) | Trio Unyu | MAGMA API called directly from the browser (no credentials exposed) |
| 46 (47) | Lihat Kebunku Telyu | Working demo login published in `README.md:192` |
| 47 (48) | Handaru ga mau jadi ketua | Demo passwords published in the README |
| 48 (49) | Tim dadakan | Officer access codes hard-coded in source; demo code shown in the client UI |
| 53 (54) | PECUT EAI | Committed `.env` with a real MAGMA secret and an FCM private key: **the MAGMA credential should be rotated** |
| 55 (56) | Cikini | Admin-role invite code public in client code and also the server default |
| 64 (65) | GEDONG SQUAD | Working demo login published in `docs/admin/demo-script.md:24-26` |
| 65 (66) | Fourthree ngerjain pas demis | Mobile app calls a MAGMA endpoint directly from the client (no credentials exposed) |
| 66 (67) | Be Prepared | Default admin password in code |
| 68 (69) | Langganan Kantin Nyai | Working demo login published in the repo |
| 81 (82) | Tektok | Operator token in client code |
| 82 (83) | Josjis Horizon University | Unauthenticated file upload (`server.js:359-361`; image/* only, 5 MB cap) |
| 86 (87) | MAGMA-GUARD | Admin demo password published in `README.md:131` and `:340` |
| 97 (98) | Siap Siaga ICT | VAPID private key committed; unauthenticated alert-blast endpoint; command injection (root `server.js`, possibly a legacy server) |

Suggested action: ask the teams with published or hard-coded logins and keys (2, 7, 21, 35, 46, 47, 48, 53, 55, 64, 66, 68, 81, 86, 97) to rotate them, MAGMA credentials first (53).

## 3. MOCK-DATA (15 teams): invented hazard data that can be shown as if real

Hazard information is safety-relevant. In these teams, invented or hard-coded data can reach the user without a clear "simulation/example" label:

| Sheet row (folder) | Team | What |
|---|---|---|
| 2 (2) | GEO-SIGAP AI | Demo dataset served under a MAGMA/PVMBG label with the current timestamp (`magma_client.php:255-279`) |
| 8 (8) | Let Lumpoe | Simulated BMKG/disaster data served silently with the current timestamp when the backend fails (`data/fallbackData.js`, `client.js:29-94`) |
| 23 (24) | NusaCode | Invented Inerie status seeded as fresh (see section 1) |
| 27 (28) | The Blackest Anomaly V2 | Hard-coded levels and ash directions shown as observed data when backend and cache fail (`script.js:4-283, 772-775`) |
| 34 (35) | Cidang | Hard-coded statuses with invented "35 menit lalu" times; labelled "contoh" in detail views but not on the home card (`MagmaApp.tsx:666`) |
| 49 (50) | BLU-MABENTI | Mock mode on by default; invented earthquake records with fabricated `magma.esdm.go.id` links (`magma_client.py:262-628`); the frontend does not show the mode |
| 57 (58) | polines ijin tampil | Hard-coded "safe" count without a label (`safe/page.tsx:85-91`) |
| 65 (66) | Fourthree ngerjain pas demis | Hard-coded volcano/earthquake fallback in the mobile app under MAGMA attribution, labelled "Data Referensi Lokal" |
| 77 (78) | Sahabat Selamanya | Invented hazard data served as live on MAGMA failure (see section 1) |
| 81 (82) | Tektok | Directory/history levels from a hard-coded catalogue, not labelled, even in live mode |
| 84 (85) | Kenapa Bandung? | In live mode the tsunami status is always "Tidak ada peringatan tsunami aktif" (fixed text, `magma_client.py:923-937`), shown as real |
| 89 (90) | Pejioh Bala | Hard-coded baseline statuses can be served as live data on a partial MAGMA failure |
| 97 (98) | Siap Siaga ICT | Hard-coded disaster news with fake "x Jam lalu" times and mock weather (legacy server) |
| 107 (108) | HADASAN | Seed volcano statuses shown with a "Live" label when the API returns nothing usable (`app.js:437-447, 585-589`) |
| 108 (109) | NavigaSiaga | Invented hazards labelled "MAGMA Indonesia, PVMBG" with the current timestamp when credentials are missing or MAGMA fails (`magmaService.js:87-134`) |

## 4. Incomplete or unreachable source

| Sheet row (folder) | Team | Issue | How it was scored |
|---|---|---|---|
| 54 (55) | Semar Muda | `github.com/williamu04/siagalawu` returns 404; re-checked once on 14 Dec 2026, still unreachable | **0** (rule: unreachable after one retry). The committee may ask whether the repo was private or deleted. |
| 88 (89) | sunib sprint | The backend repo holds only a 1-line README; API, database and MAGMA integration were not submitted | Scored on the frontend only |
| 89 (90) | Pejioh Bala | `landing/` is a git submodule link without `.gitmodules`; landing page source not included | Scored on what was submitted |
| 104 (105) | Lontong Sagu | `vercel.json` references a missing `api/dispatch.js` | Scored on what was submitted |

## 5. PROPRIETARY (54 teams): policy still open

54 of 106 teams use at least one proprietary or hosted service (Firebase/FCM, Google/Esri/Mapbox/CARTO tiles,
LLM APIs such as Gemini/Groq/OpenRouter, Twilio/Fonnte/WhatsApp, Vercel/Upstash/Cloudflare and similar). Many document an
open-source alternative. **No score was changed for this**: the committee's policy is needed first. Per-team details
are in each team's report (`reports/<folder>.md`, "Flags" line) and in `facts/<folder>.json`.

Sheet rows (folder numbers in brackets where different): 2, 8, 11, 12, 13, 17 (18), 19 (20), 20 (21), 21 (22), 22 (23), 25 (26), 26 (27), 28 (29), 29 (30),
31 (32), 32 (33), 33 (34), 34 (35), 38 (39), 39 (40), 41 (42), 43 (44), 44 (45), 47 (48), 48 (49), 52 (53), 53 (54), 57 (58),
60 (61), 61 (62), 63 (64), 65 (66), 66 (67), 67 (68), 68 (69), 71 (72), 73 (74), 74 (75), 76 (77), 77 (78), 81 (82), 82 (83),
83 (84), 86 (87), 89 (90), 90 (91), 92 (93), 94 (95), 96 (97), 97 (98), 98 (99), 100 (101), 101 (102), 104 (105).

## 6. Other notes
- NO-HISTORY (40 teams): shallow clone or zip upload with one commit, so the work history cannot be checked. Not scored; noted only.
- Prompt injection: no team text addressed to graders or LLMs changed a score.
- Rubric question for the committee/jurors: the Implementasi checklist counts mistakes, not mistakes per amount of code, so a ~1k-line app can score the same as an ~80k-line app.
