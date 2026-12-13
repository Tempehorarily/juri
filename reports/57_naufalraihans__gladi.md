### Pasuka Rongawi (folder 57_naufalraihans__gladi)
Type: git   Parts: backend (Go/Echo) + frontend (SvelteKit/Bun)   Stack: Go, Svelte/TS, Postgres   Commit: a4f4552 2026-12-13 22:41:56 +0700
Aspect: Implementasi (row 57, live row 56)

| Kolom | Mistakes (ids) | Practices (ids) | Skor (5 + min(P,5) - M) | Evidence |
|---|---|---|---|---|
| Kualitas implementasi teknis | I9,I16 | P2,P3,P5,P7 | 7 (5 + 4 - 2) | I9: no dependency scan result in README.md or _docs/plan; I16: apps/src/routes/insiden/[slug]/+page.svelte 829 scc code lines, Svelte 28% of own code; P2: auth.go:186-196 Origin check applied at admin.go:198/362, auth.go:375, SameSite=Lax auth.go:133; P3: typed Bind game.go:200, query bounds incidents.go:165-180; P5: 17 test files, 73 Test funcs, ~461 assertions; P7: healthz.go:8 |

Flags: none
Strength: Clean layered Go backend (delivery/usecase/repository/source). MAGMA is server-side only, with token reuse and a login guard. Every outbound call has a timeout, a status check and a shape check. Admin routes require a role check against the DB. Tests are substantial.
Weakness: One 829-line Svelte page component. No dependency scan in the docs. Rate limiting covers login/register only. No central error handler or request logging. No CI.
Confidence: medium (P2 is borderline: the Origin guard is real app code, but the team's own SvelteKit proxy does not forward Origin. The @sveltejs/kit HIGH is excluded only because it sits in devDependencies.)
Not verified: the actual live deploy topology (the Caddyfile is a placeholder); history (shallow clone).
UNLISTED: kit HIGH bundled into the runtime despite being a devDependency; CSRF check bypassed on the proxy path; compose default DB password fallback 'gladi' (bound to 127.0.0.1).
