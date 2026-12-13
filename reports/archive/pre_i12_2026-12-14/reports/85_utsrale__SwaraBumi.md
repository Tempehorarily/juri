### Kenapa Bandung? (folder 85_utsrale__SwaraBumi)
Type: git   Parts: BE (FastAPI) + FE (React/Vite)   Stack: python, node   Commit: f676c24 2026-12-13 23:53:27 +0700
Aspect: Implementasi (row 85, live row 84)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I13,I16,I19 | P3,P5,P7 | 5 | I13: frontend/src/App.jsx:136 `.catch(() => null)` on geohazard feed, no log/error state -> BerandaView.jsx:227/236-240 shows "0 kejadian" / tsunami "Tidak ada"; also magma_client.py:514-516 VONA failure -> `{}` cached. I16: BerandaView.jsx 1345 scc code lines, JSX 60% of own code. I19: backend/requirements.txt ranges only, no Python lock. P3: main.py:191-192, 203-209 Query bounds/patterns. P5: 36 cases / 125 assertions (backend/tests/test_smoke.py, frontend/src/utils/__tests__/utils.test.js). P7: main.py:86 /api/health + render.yaml:9 |

Not mistakes (checked): I1 gitleaks hits are localStorage key names (App.jsx:35-37); I8 high/critical (tinypool, vite) are dev-only in package-lock; I9 docs/SECURITY_AUDIT.md; I12 timeout=20 on all httpx calls; I6 UNVERIFIABLE (APP_URL "swarabumi.web.id", no scheme).
Not practices: P1 none (poll interval is outbound only); P2 no headers (vercel.json rewrites only); P4 central handlers main.py:69-83 but no logging; P6 no CI.
Deploy config: render.yaml + backend/Dockerfile (README also names a Railway API host).

Flags: MOCK-DATA (magma_client.py:923-937: in live mode the tsunami status is always the fixed text "Tidak ada peringatan tsunami aktif" with active_warnings 0 and landslides []; the user sees it as real at BerandaView.jsx:236-240), NO-HISTORY
UNLISTED: blocking time.sleep in the async path (magma_client.py:336); ValueError/TypeError from upstream parsing not mapped by the central handler.
Strength: clean backend proxy with token reuse, caching, timeouts, input bounds and real tests.   Weakness: silent frontend fallbacks hide feed failures; hard-coded tsunami status; 1.3k-line view file; unpinned Python deps.
Confidence: high   Not verified: runtime behaviour, git history, live URL scheme.
