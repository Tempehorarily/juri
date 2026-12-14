### PF Space (folder 44_drive)
Type: drive/zip   Parts: FE (Vue 3 PWA on Vercel + serverless MAGMA proxy api/magma.js) / BE (Fastify 5 + Firebase RTDB, Docker compose)   Stack: Node.js, Vue 3, Fastify, firebase-admin   Commit: drive/zip
Aspect: Keberlanjutan

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Keberlanjutan | K5 | S3,S4 | 6 | K5: magma-space-backend/src/plugins/firebase.js:131-134 (backend cannot start without Firebase; RTDB firebase.js:18-79 is the only datastore), no open-source alternative wired or stated. S3: firebase.js:131-134 throw, registered at startup src/app.js:31, awaited server.js:8 before listen. S4: only magma-space-frontend/api/magma.js:46-50,69 calls the MAGMA host; all browser MAGMA calls go through src/shared/api/ (httpClient.js:170, modules/*Api.js) |

No: K1 (all user data in Firebase RTDB: routes/locations.js:62, meetingPoints.js:118, familyCircles.js:97; hazardCache is a cache), K2 (schemaless RTDB), K3 (fallbackMagmaData.js and volcanoVarSnapshot.json are fallbacks, labelled 'Data Fallback · Bukan Data Terkini' at InformationView.vue:64-69, replaced by live MAGMA data at useInformationStore.js:1013-1016), K4 (CPD dup_pct 0.0; 36 skipped files are __MACOSX resource forks). S1 (compose has one service; the Vercel serverless proxy is not in compose; BORDERLINE-S1-ONE), S2, S5 (no CI), S6, S7.

Flags: PROPRIETARY (Firebase: counted; Esri/ArcGIS tiles: not counted, OSM option in layer switcher at InformationMapCanvas.vue:171 and EvacuationMap.vue:77-82)
Strength: clean MAGMA layering (one browser API folder + one server proxy) and a startup check for required backend settings.   Weakness: backend is locked to Firebase (Auth + RTDB) with no open-source alternative; no CI, dependency bot or monitoring.
Confidence: high   Not verified: Vue SFCs (about 17.7k code lines) are outside the CPD measure; no git history (Drive zip).


## Update 14 Dec 2026: Toni's rulings R1-R16 applied
Recheck 14 Dec 2026 under Toni's rulings R1-R16: changed none.
- Score now: **6** (M: K5; P: S3,S4). Facts file is authoritative; open questions in reports/keb/rulings_open_2026-12-14.md.
