### Jos.js (folder 13_Ahmadnidzam__Geosiga)
Type: git   Parts: server (Laravel 13 + Vite assets), mobile (Flutter Android), local lib geosiga_map, tools (Python asset builders)   Stack: PHP/Laravel, Flutter/Dart, Python   Commit: 5bda8e5 2026-12-13 18:44:49 +0700
Aspect: Dokumentasi

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Dokumentasi | D10 | Q1,Q6 | 6 | D10: docs/instalasi-dan-penggunaan.md:99 "47 uji aplikasi" vs 50 test()/testWidgets() cases in mobile/test (live_flow_test.dart 11, evac_route_test.dart 9, widget_test.dart 9, ...). Q1: docs/cara-kerja.md:7-21 Mermaid data-flow diagram. Q6: docs/cara-kerja.md:73-87 code map + docs/instalasi-dan-penggunaan.md:91-97 test/lint commands. |

D1-D6, D8, D9, D11 no: description docs/deskripsi-aplikasi.md:7-44; install/run per part docs/instalasi-dan-penggunaan.md:33-85; env table :55-61 + server/.env.example; MAGMA usage docs/pemanfaatan-api-magma.md:9-30; stack + flow docs/cara-kerja.md:7-69; component list docs/komponen-dan-lisensi.md:11-47 covers 18/18 direct runtime deps with all four fields; all 14 documented commands/paths exist; scans docs/keamanan.md:11-13; no placeholders, all 40 relative links resolve. D7 HELD, Q5 DROPPED.
Not counted: Q2 (no own endpoint reference), Q3 (no server deployment guide), Q4 (menu table + one flow, not 3 step-by-step flows), Q7 (no limitations/troubleshooting section; scattered notes only, borderline).

Flags: DOC-OUTSIDE-REPO (YouTube demo README.md:14, live site/APK download README.md:15-16, osv.dev, BNPB PDF; not opened)
Strength: Complete, well-indexed doc set; versions, ports, paths, schedule intervals and counts checked against source almost all match exactly.
Weakness: The stated mobile test count (47) does not match the 50 tests in the submitted source; no API reference, deployment guide or troubleshooting section.
Confidence: medium (D10 rests on one exact count, which may have been true when written on 13 Dec; Q7 borderline)
Not verified: test counts by running (static count of test()/testWidgets() calls only); outside links not opened.
