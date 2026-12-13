# Aspect: Integrasi API MAGMA (sheet: Juri API / Nilai API)

> **DRAFT, kept from draft 4 of `AGENTS.md` (14 Dec 2026).** Not yet converted to the scoring model of `aspects/implementasi.md` (start at 10, 1 point off per mistake). The juror who owns this aspect should review it, then decide the model. Shared rules (inputs, limits, process, output) are in `AGENTS.md`.

## Checks
See `aspects/checks.md`, sections 3.1, 3.3 and 3.4.

## 4.1 Pemanfaatan dan integrasi API MAGMA
Accuracy, depth, and effectiveness of MAGMA use: data relevance, integration between services, data processing and presentation.

| Score | Anchor |
|---|---|
| 1-2 | MAGMA mentioned but not actually called, or only mock data. |
| 3-4 | One endpoint, thin pass-through, or client-side/insecure use. Key rules in 3.1 broken. |
| 5-6 | A few endpoints used correctly via backend with auth and caching. Data shown with little processing. |
| 7-8 | Multiple relevant endpoints. Data transformed, joined, or combined with other (open) data in a useful way. Robust token, cache, and rate-limit handling. |
| 9-10 | Broad, well-chosen use of the available API. MAGMA is the core of the product. Data is faithfully presented, attributed, and fresh-or-flagged-stale throughout. |

Adjust inside the band using 3.1 and 3.3. Reinterpreting status as official or hiding stale data is a serious fault here **and** in 4.2.


## Mistakes (draft)
1. MAGMA call, App ID, Secret Key, or token in client-side code (browser/mobile app) [KTK §2].
2. Login made per request instead of reusing the token (limit is 1 login/hour) [KTK §2, §3].
3. No caching of MAGMA responses [KTK §3].
4. Polling more often than every 3 seconds [KTK §3].
5. Endpoint outside the official API documentation [KTK §5].
6. No handling of 401/403/429/timeout from MAGMA (crash or blank screen).
7. Status or activity level changed, reinterpreted, or predicted and shown as official [KTK §8].
8. Cached data shown as current with no update time, or no update time on MAGMA data [KTK §8].
9. Missing attribution: "MAGMA Indonesia, PVMBG" as source [KTK §8].
10. Missing statement that the app is not an official PVMBG warning channel [KTK §8].
11. PVMBG, Badan Geologi, or ESDM logo used so that it looks like an official service [KTK §8].
12. Invented or mock disaster data not labelled as such.
