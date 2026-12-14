### Tim Hore (folder 95_ammarzhrn__sigap-magma)
Type: git   Parts: fullstack (Next.js route handlers + PWA)   Stack: Next.js 16, React 19, TypeScript, Leaflet, Turf   Commit: 0568ac8 2026-12-14 00:29:02 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q1 | 5 | D10: README.md:120 React 19.2.4 vs package.json 19.3.1 (exact pin); README.md:125 turf 7.3.4 vs ^7.5.1; README.md:126 lucide 1.16.0 vs ^1.89.0; README.md:70,205 claim a citizen report form at /laporan, but src/app/laporan/LaporanHubClient.tsx has only search/filter. Q1: README.md:81-95 ASCII architecture diagram |

Checked no: D1 (README.md:1-73), D2 (README.md:147-187), D3 (.env.example + README.md:164-174), D4 (README.md:77-104), D5 (README.md:81-129), D6 (README.md:117-129, 7/8 = 87.5% of runtime deps with all four fields), D8 (all commands/files exist), D9 (npm-audit-report.txt:1, README.md:107), D11 (none). Q2/Q3/Q4/Q6/Q7 not present.

Flags: none
UNLISTED: README.md:155 clone URL owner typo (ammarzahran vs ammarzhrn).
Strength: single clear README with an architecture diagram, MAGMA proxy explanation, complete component table and attached npm audit result.
Weakness: component versions are out of date with package.json, and the /laporan "citizen report form" described in the README does not exist in code; no API reference, deploy guide, usage guide or troubleshooting.
Confidence: high   Not verified: nothing run (static only); AGENTS.md ignored (AI-assistant file).
