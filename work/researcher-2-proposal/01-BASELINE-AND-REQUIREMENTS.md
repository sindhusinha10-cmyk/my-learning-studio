# Baseline research, requirements and gap analysis

## 1. Evidence and inventory

All current-source observations B01-B10 below refer to `7070540b17cf368594501359e6391b4b0bbd79d2`. `evidence/baseline.json` pins 13 selected files by SHA256. `evidence/source-excerpts.md` preserves relevant line-numbered excerpts. This is a scoped source audit, not a build or a complete security audit.

| ID | Actual observation | Reuse / defect / consequence |
|---|---|---|
| B01 | `webapp/package.json` uses Next 14.2, React 18.3, TypeScript and Tailwind; existing subject, chapter, blueprint and subtopic routes exist. No `test` script is declared. | Retain routing and styling foundation. Do not infer absent tests everywhere from a missing package script. Add scoped test tooling only when implementation starts. Audit dependency advisories before deployment; no present security certification. |
| B02 | `polityApi.ts` browser base is `/api/polity`; server base is loopback. `next.config.js` rewrites API/book routes to backend loopback. | Valid same-origin browser architecture. Retain proxy pattern; environment-configure backend target. Server loopback is not a browser defect. |
| B03 | `polityApi.ts` returns null on several request failures and `{results: []}` on search HTTP/network error. | Empty knowledge and failed transport can be indistinguishable. Return a discriminated result, preserve HTTP error information safely. |
| B04 | Subtopic route `getSubtopicData` defaults unknown chapter to 01B, then missing subtopic to the chapter's first item. Generic result assigns done/100 and six stations. | Unknown routes can show unrelated content as finished. Remove default substitution, resolve explicit aliases, render 404/conflict/pending honestly. |
| B05 | Same route contains static 01B.1.1 source coverage, prompt/media and authored-content status fields. Generic fallback manufactures broad coverage and exam labels. | These are fixtures/assertions, not production artifact evidence. Quarantine as fixtures and do not migrate them to accepted records. This audit does not verify their historical claims or PYQ attributions. |
| B06 | `subjects/polity/app.py` Stage I weights named fields including MP link, uses an 80 gate and calls fact count PASSED even when zero. Stage II returns PASSED/98 and fixed verification strings. | Presence scoring is neither factual review nor adaptive acceptance. Replace public quality assertions with explicit criterion runs. Previously reproduced failures remain historical; latest canned code confirmed by source reading. |
| B07 | Same backend `api_get_blueprints` assigns completed/P11/100 and done asset counts from subtopic counts. | Catalog presence cannot determine completed assets or publication. Counts must derive from exact artifact/review records; unavailable counts are unknown, not zero or 100%. |
| B08 | `work/next-phase/arena/VALIDATION-REPORT.md` preserves historical build/runtime repairs, failures and browser NOT RUN; `polityData.ts` includes pending-template warnings. | Retain explicit warnings and review evidence. Do not erase repairs or assert the app never ran. Existing reports are attributed evidence, not rerun results. Need new route/identity tests after latest integration. |
| B09 | Current `work/next-phase/arena/test-design.md` TD-20/21 reports the cycle-6 canonical 01A crosswalk fixed, five canonical IDs returning authored content, and legacy IDs preserved. | Do not repeat the older claim that all 01A identity integration is still broken. Reuse/retest this explicit crosswalk; B04 is a separate frontend fallback defect, not a denial of the backend repair. No fresh endpoint run here. |
| B10 | Current Kilo `tasks.md` repeats IDs (TR-01-09), lists overlapping tasks DONE and PENDING, and retains TODO entries for claimed completed components. Its design also repeats image interface fields. | Treat these as inconsistent planning artifacts, not reliable implementation inventory. The actual tree contains no proposed SVGRenderer/station component files in the inspected `webapp/` listing. Inventory actual files before assigning replacement work. |

Current shared coordination favors provider-free integration, disjoint ownership, adaptive criteria and honest states. A newer Chief POC document also proposes fixed topic lengths/four sections and a multi-subject scope. Those prescriptions conflict with the owner's explicit later rejection of fixed teaching shapes and the currently bounded planning task. Treat them as historical/proposed inputs, not authority to regenerate five shallow samples. Record the conflict rather than silently importing a universal schema.

## 2. People, problems and journeys

- Learner: needs an understandable source-aware explanation, not a production dashboard masquerading as study material. Journey: locate topic -> see scope/source limits -> learn prerequisites -> read prose with useful visuals -> distinguish related powers -> attempt transfer -> inspect explanation/source -> understand parent contribution.
- Author/researcher: needs existing evidence before drafting, flexible inquiry and media placement, durable unanswered questions and exact source links. Journey: open exact revision -> inspect gaps -> answer a question -> revise passage/asset plan -> compare changes -> submit criteria-linked review packet.
- Reviewer: needs the exact assessed version, evidence and failure reproduction, not a score badge. Journey: review claim/media/task -> record finding -> author disposes -> reviewer retests -> accept only defined scope/revision.
- Owner/coordinator: needs real progress, decisions and takeover. Journey: inspect pending decisions/blocked dependencies -> approve bounded scope -> see exact evidence and changed revisions -> authorize next work.

Non-goals now: a universal autonomous content factory, five new subject courses, automatic legal certification, guaranteed free provider access, editing canonical static books, a production deployment or full implementation. Cross-subject extensibility is a design requirement tested by variable-shape fixtures later, not a claim of completed subjects.

## 3. Requirement and acceptance trace

Requirements derive from the owner's messages and prior consultation, not a recovered hidden assignment. Every row has a planned observable test in `04-VALIDATION-AND-DECISIONS.md`. A test plan is not a passed product test.

| ID | Required capability / rationale | Current gap | Design and implementation link | Acceptance case |
|---|---|---|---|---|
| R01 | Preserve exact content identity and source revision | B04, competing chapter/station IDs | Explicit crosswalk, no guessed normalization; I0 | A01 |
| R02 | Adaptive teaching structure without compulsory pillars/counts | B04/B06 and conflicting guidance | Ordered typed blocks, authored inquiry graph; I1 | A02 |
| R03 | Teach prerequisites and connect/synthesize across hierarchy | Rejected POC labels did not teach relationships | Article 136 sequence and bounded parent contribution; I1 | A03 |
| R04 | Claim-level evidence, editions, unknowns and freshness | B05/B06 | Evidence drawer and pinned observations; I1/I3 | A04 |
| R05 | Interleave useful SVG, images, tables and accessible equivalents | Plans/done labels do not prove files | Block-linked asset artifacts, actual rendering; I2 | A05 |
| R06 | Detailed consolidated prompt copying, per-image outcomes/reasons | Static briefs and unproven done counts | Prompt library and item-level attempts; I2 | A06 |
| R07 | Actual durable questions/decisions/conversations/errors/tests | Snapshots and canned quality badges | Revision/event store with real actor and base revision; I3 | A07 |
| R08 | Honest offline/stale/empty/fallback/failure/progress | B03/B04/B07 | Orthogonal state labels and typed errors; I0-I3 | A08 |
| R09 | Task-derived validation and repair history, not universal scores | B06 | Criterion/run/finding dependencies; I0/I3 | A09 |
| R10 | Browser, responsive, keyboard, print and media accessibility | Not established by this audit | Reader-first layouts, static export; I2/I4 | A10 |
| R11 | Safe imports, rendering, roles, concurrency and preservation | No reviewed write contract in this scope | Bounded read-only first, authenticated revision writes later; I3 | A11 |
| R12 | Resumable integration into existing app with real preview/tests | Existing divergent refs; no runtime rerun here | File-level increments and rollback; I0-I4 | A12 |
| R13 | Generate task-specific questions, pursue relevant branches, explain material irrelevance, investigate uncertainty and revise from answers | Flexible fields alone do not establish adaptive reasoning | `05-ADAPTIVE-REASONING-ADDENDUM.md`; I1 inquiry contract, I3 history, I4 review | A13 |

## 4. Scope and priority reasoning

First remove deceptive identity/status behavior because it undermines every later review. Then connect one coherent packet and actually render its lesson/media. Add durable collaboration before claiming saved work or real activity. Release only after content, UI, failure and preservation checks for the chosen scope.

The first demonstration covers the conceptual meaning of Article 136, clause (2), permission versus outcome and neighboring remedies. It excludes unsourced merger/dismissal doctrine, current filing rules, named-tribunal advice and fabricated exam history. Its part/chapter text is a bounded contribution, not proof the whole parent is complete. All existing subjects/books remain untouched.

The provider-free route is deliberate: the owner can review learning quality and truthful workflow without credentials. Optional image generation is a later authorized attempt or an external manual import; plans remain planned until real files arrive. A rich visual final experience still requires produced, reviewed media. Missing media is not excused by marking prompts done.

## 5. Risks and containment

Identity collision: conflict screen and manual reviewed mapping, never punctuation stripping as identity proof. Source currency: exact edition warnings and separate release review. False confidence: remove public scores unless a disclosed criterion-specific rubric computes them. Data loss: immutable revisions, optimistic concurrency and tested restore. Scope dilution: one end-to-end experience plus separate existing navigation regression. Narrative fabrication: hypothetical scenes labelled; no fake court/exam/source claim. Unavailable reviewers: proposal can proceed, publication acceptance cannot. Deployment uncertainty: read-only/export mode until durable authenticated storage is demonstrated.
