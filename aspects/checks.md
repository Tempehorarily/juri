# Regulation checks (shared evidence list)

Run for every repo. Record each as `PASS`, `FAIL`, `PARTIAL`, `N/A`, or `UNVERIFIABLE` with evidence (`file:line`). Each aspect file says which of these feed its mistake list. Section numbers in other files (3.1 to 3.5) refer to this file.

Run all checks, record each as `PASS`, `FAIL`, `PARTIAL`, `N/A`, or `UNVERIFIABLE`, each with evidence (`file:line`). These feed the mistake list in section 5 and the flag list in section 6.

### 3.1 API MAGMA usage [KTK §2, §3, §5]
- Calls MAGMA API **from the server side only**. No MAGMA call, App ID, Secret Key, or token in browser/mobile client code.
- Authenticates by login (App ID + Secret Key) then sends a Bearer token in the `Authorization` header.
- Token is reused. Login is not made per request (limit: 1 login/hour per credential).
- Uses only endpoints in the official API docs. Flag any other URL on the MAGMA host.
- Caches responses. No polling with interval < 3 s.
- One credential pair only. No attempt to bypass rate limits.
- Handles 401/403/429/timeouts without crashing.

### 3.2 Secrets and security [KTK §7]
- No Secret Key, token, password, or other credentials in source (grep the working tree, including `.env`, config files, notebooks, Dockerfiles, CI files, mobile resources).
- `.env.example` exists and lists the needed variables with no real values.
- No history check possible on shallow/zip: mark `UNVERIFIABLE` unless history is present.
- No unauthenticated upload or admin function.
- User input and file uploads validated (type, size).
- HTTPS for any online demo URL given in the submission.
- A dependency vulnerability scan result (`npm audit`, `pip-audit`, OWASP Dependency-Check, etc.) is attached in the docs.

### 3.3 Disaster-information accuracy and attribution [KTK §8]
Each screen showing disaster data must show: (a) source "MAGMA Indonesia, PVMBG"; (b) publish/last-updated time; (c) statement that the app is not an official PVMBG warning channel.
- Volcano status/level taken straight from MAGMA. No recomputed, reinterpreted, or predicted level shown as official.
- Cached data shows its update time and is not shown as current when stale.
- No PVMBG / Badan Geologi / ESDM logo used in a way that suggests an official service.
- Any invented, mock, or hard-coded disaster data is clearly labelled as such and never mixed in as real.

### 3.4 Disclosure and licensing [P §6, §9; KTK §9, §10]
- Documentation lists the **AI assistants used and what for**.
- A component list exists: name, version, source, licence. Cross-check against the manifest files (`package.json`, `requirements.txt`, `pubspec.yaml`, `build.gradle`, `go.mod`...). Report the gap, not just the absence.
- Components (libraries, frameworks, database, datasets, runtime services) are open source with a clear licence. Proprietary runtime services (maps, push/notifications) need an open-source alternative or written committee approval. Flag Google Maps, Mapbox, Firebase, and similar, and say whether an approval or alternative is documented. Dev tools and platform SDKs are exempt. **Record only**: list what is used and whether an alternative/approval is documented. Do not penalise yet (policy decided later).
- No copied code, design, or assets without licence or permission. Look for obvious copy-paste of other teams' code or tutorial templates with the original licence/notice removed.

### 3.5 Required submission items [P §6]
Source code with everything needed to run/build; run instructions; documentation covering name/description, problem, features, MAGMA usage, technology, install/use steps, and repo link; demo material. Record which are missing. (Demo video and the live app are for Juri Konten. Just note if they are absent.)
