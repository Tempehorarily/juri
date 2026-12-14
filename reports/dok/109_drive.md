### NavigaSiaga (folder 109_drive)
Type: drive/zip   Parts: backend (Node/Express), frontend (Next.js/Leaflet)   Stack: Node.js, Next.js 16, React 19   Commit: drive/zip
Aspect: Dokumentasi
| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D1,D4,D5,D6,D9 | none | 1 (5+0-5=0, clamped to 1) | README.md:1-15 is the only team doc: name + run steps only. D1 no problem/features; D4 MAGMA used (magmaService.js:25,153-154) but not explained; D5 no stack/architecture; D6 no component list (0/14 deps); D9 no scan result. D2/D3/D8/D10/D11 no (steps, env vars at README.md:6, ports 5000/3000 match). |

Flags: none (UNLISTED: README text corrupted by escape characters - 'pm install', 'ode src/app.js', 'ackend'; AI-tool .snapshots/ folder and a code-dump txt in the zip)
Strength: Short run steps for both parts that point to .env.example and name the two required MAGMA variables.
Weakness: No description, architecture, MAGMA usage, component list, scan result or any practice; frontend README is the untouched Next.js template.
Confidence: high   Not verified: nothing material (static review of a small zip).
