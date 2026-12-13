### MAGMA-GUARD (folder 87_etdpremium__team-magma-guard)
Type: git   Parts: server (Hono) + web (React/Vite) + shared package   Stack: Node 22 / TypeScript, SQLite   Commit: 56ebf9e 2026-12-13 23:05:17 +0700
Aspect: Implementasi (row 87, live row 86)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I1,I13,I16,I18 | P3,P7 | 3 | I1 README.md:131/:340 publish the working /admin demo password (magm...) and seed.ts:79 has a fixed demo resident token. I13 magma/source.ts:123-125 swallow VEN/VONA/VAR failures with no log; the bundle stays "live", and state.ts:80-98 then turns the empty inputs into an escalation index that /api/pantau shows (app.ts:109-110). I16 apps/web/src/pages/Admin.tsx has about 1414 code lines (TS is 90% of the code). I18 magma/client.ts:11 hard-codes the MAGMA base URL and MAGMA_BASE_URL (env.ts:66) is never used; app.ts:698 also hard-codes it. P3: zod schemas used in the handlers (app.ts:47,250,382,408,439,465). P7: /api/health at app.ts:40, used by the docker-compose healthcheck |

Score = 5 + 2 - 4 = 3.

Flags: CRITICAL-SECURITY (admin demo password published in README.md:131/:340), NO-HISTORY (shallow clone), PROPRIETARY (Groq, ElevenLabs, WhatsApp Cloud API, Telegram Bot API; README §7 documents open-source alternatives)
Unlisted: The admin token is base64(sessionSecret:timestamp): it never expires and contains the secret (app.ts:211,741). /api/masuk gives a resident's token for any phone number, with no OTP. The replay fallback uses an embedded SEED_STATUS stamped with the current time when there are no snapshots (source.ts:192,220). The README's data/magma-replay and docs/ folders are not in the repo.
Strength: Clean layered server (magma client with throttle, retry and token cache; engine, repo, notify and routing modules). Every outbound call has a timeout, and the zod validation is shared.
Weakness: The README publishes the live admin password. Partial MAGMA failures are swallowed silently, the configured MAGMA base URL is ignored, there are no tests or CI, and Admin.tsx is a 1.4k-line monolith.
Confidence: high   Not verified: git history (shallow); the live deployment config (Dockerfile/compose or Cloudflare Tunnel over npm start, which both run apps/server); whether the published admin password still works on the live app.
