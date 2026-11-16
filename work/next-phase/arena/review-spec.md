# Arena AI Independent Review Specification: Shared Book and Blueprint Workspace (App Slice)

**Branch:** `arena/f3417d95-mp`
**Review target revision:** `e99031ddcf6a12c0992a5053f70c2e1a50512b2f` (Kilo-owned app code as pushed; no newer app commit exists at authoring time)
**Author:** Arena AI (independent reviewer, register writer)
**Date:** 2026-11-16 UTC
**Framework note:** Spec Kit and GSD command tooling are not installed in this sandbox (`which spec-kit gsd` empty; no `.specify` or GSD config in repo). Per `prompts/next-phase/COORDINATION.md` this document is the declared portable Markdown equivalent: inspectable scenarios, criteria trace, risks and test linkage. No framework execution is claimed.
**Scope of review:** `webapp/**` (Next.js reader and dashboard), `subjects/polity/app.py` (FastAPI portal and API), `webapp/next.config.js` rewrite proxy, and the static book isolation boundary (`polity/book/`, `history/book/`, `economy/`, `language/`).
**Non-goals:** no competing app design; no edits to Kilo-owned paths; no paid tools or provider calls; no browser verification claims (sandbox has no browser; such checks are NOT RUN with repro steps in `test-design.md`); no re-litigation of completed content remediation (TR-02, TR-03, TR-07).

---

## 1. User journeys under review

- **J1 Learner opens a chapter with provenance.** A MPPSC learner arrives from the repo catalog, opens a chapter or blueprint page, and can see which subject, chapter, blueprint revision and source authority they are viewing, without chat history or tribal knowledge.
- **J2 Offline contributor obtains a task packet.** An agent or human contributor with no provider credentials exports or reads a bounded task packet (chapter, station, criteria, base SHA), does the work offline with their own intelligence, and returns exact results (commands, exit codes, evidence paths) through Git.
- **J3 Reviewer certifies a revision.** A reviewer opens a task together with the exact revision that was tested; a review recorded against an old revision cannot silently certify newer content.
- **J4 Learner prints a book chapter.** The static book path (`/polity-book/...` proxy or direct `history/book/`, `polity/book/` files) renders print-complete: pagination friendly, zero scripts, captions and twins present.
- **J5 Mobile learner at 360 to 414 px.** Blueprint and chapter pages remain readable and operable at narrow widths.
- **J6 Operator runs the portal with the backend down.** Every state is honest: offline banner, cached or static label with last-known timestamp, actionable next step; never a fake live badge and never a compliance claim substituted for a connectivity state.

## 2. Risks (observed or anticipated in the target revision)

- **R1 Loopback leakage to browsers.** Rendered anchor hrefs pointing at `http://127.0.0.1:8095/...` break any hosted preview or deployment because the user browser is not the server host. Observed (see findings F-01).
- **R2 Credentialled wildcard CORS.** `allow_origins=["*"]` with `allow_credentials=True` on the FastAPI portal broadens abuse surface (findings F-02).
- **R3 Assertions of unrun checks.** API payloads that report a gate as PASSED without executing it mislead reviewers even when the real gate would pass (findings F-03).
- **R4 Silent provider fallback.** Live outbound discovery against an external model registry, cached 10 minutes, with silent fallback to a hardcoded list while the payload still claims realtime discovery; also violates the zero-provider slice rule (findings F-04).
- **R5 Fixture drift.** Chapter content duplicated as a static TypeScript fixture with no displayed source revision can diverge from canonical blueprints and the stations JSON (findings F-06).
- **R6 Confused state labels.** Connectivity badges that display unrelated compliance text when offline (findings F-05).
- **R7 Future persistence without conflict detection.** Any later write path needs server-side validation, revision conflict rejection and append-only history; until then the UI must stay read-only labelled (anticipatory; criterion ARS-13).
- **R8 Unsafe markup from agent submissions.** Future markdown or HTML ingestion needs script and active-link sanitization (anticipatory; criterion ARS-14).

## 3. Independent questions (frozen before testing)

- Q1 (J1): Can a first-time contributor identify chapter, blueprint, evidence links, task and revision on screen without chat history?
- Q2 (J1, R5): If a book is half implemented or has no blueprint, does the UI show those as distinct honest states instead of a misleading completion bar?
- Q3 (J1, R5): If content diverges from its blueprint, can the user inspect both directions of mismatch?
- Q4 (J2): Can an offline agent obtain a useful task packet and return exact results with zero provider credentials?
- Q5 (J3): Does the interface prevent a review recorded at revision X from certifying revision Y greater than X?
- Q6 (J6): When backend or network fails, are unsaved work, actionable error, last known state and next action all clear?
- Q7 (J4): Does the printed book chapter keep captions, twins and pagination without scripts?
- Q8 (J5): Do blueprint pages survive 360 px width with operable navigation?
- Q9 (R1): Do all browser-issued requests use same-origin paths, with loopback addresses confined to server-side code?
- Q10 (R3, R4): Does every status string in an API payload correspond to a check actually executed in that request, with fallbacks disclosed?
- Q11 (R7, R8): When persistence or ingestion arrives, are conflict detection, history preservation and sanitization testable?
- Q12 (general): If all mechanical gates pass, which factual, explanatory, visual and usability questions remain untested, and where is that stated?

## 4. Acceptance criteria (frozen; changes require recorded rationale and review)

Columns: ID, parent question, artifact and version, expected result, test method, severity, actual result at `e99031d`, evidence.

| ID | Parent | Artifact and version | Expected result | Test method | Severity | Actual at e99031d | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ARS-01 | Q9 | `webapp/src/lib/polityApi.ts:49-51` | Browser-side fetch base is the relative `/api/polity`; loopback base only in server context | Static inspection plus TD-01 | P0 | PASS | findings.md F-00 note; grep log in execution-log.md |
| ARS-02 | Q9 | `webapp/src/app/page.tsx`, `webapp/src/components/SubjectDetail.tsx` | Zero rendered hrefs or src attributes containing `127.0.0.1` or `localhost` | Static grep plus TD-02 | P0 | FAIL | findings.md F-01 (page.tsx:408,453,504,589,597; SubjectDetail.tsx:382,390) |
| ARS-03 | Q6, R2 | `subjects/polity/app.py:26-33` | CORS origins explicit allowlist, or credentials disabled | Static inspection plus TD-03 | P1 | FAIL | findings.md F-02 |
| ARS-04 | Q10 | `subjects/polity/app.py:3875-3915` (`/api/audit/stage1`) | Every PASSED string in payload computed in-request; no canned gate claims | Code read plus TD-04 (response inspection) | P1 | FAIL | findings.md F-03 (`zero_dash_invariant` returned without scanning) |
| ARS-05 | Q10, slice rule | `subjects/polity/app.py:3276-3352` (`fetch_live_free_models`) | Zero outbound provider or registry calls in this slice; any fallback disclosed in payload (`source`, `fetched_at`) | Code read plus TD-05 (run backend in sandbox where openrouter.ai is unreachable) | P1 | FAIL | findings.md F-04 (urlopen to openrouter.ai at app.py:3319; note still claims realtime) |
| ARS-06 | Q6 | `webapp/src/app/page.tsx:291-293,329` | Offline state labelled as offline with last-known timestamp; no unrelated compliance text substituted | Code read plus TD-06 (backend-down run) | P2 | FAIL | findings.md F-05 (line 329 shows "Zero-Dash Compliant" when disconnected) |
| ARS-07 | Q1, Q3, R5 | `webapp/src/lib/polityData.ts`, blueprint pages | Displayed source revision or manifest hash for chapter and blueprint data | Code read plus TD-07 | P2 | FAIL | findings.md F-06 (hardcoded fixture, no revision shown) |
| ARS-08 | Q7 | `polity/book/`, `history/book/` served via `/polity-book/` and `/book` mounts | Book directories remain script-free static HTML; mounts add no dynamic execution | Existing gates (`verify_topic_acceptance.py`, `test_history_acceptance.py`) plus TD-08 | P0 | PASS | gate runs in execution-log.md (28 of 28 modules) |
| ARS-09 | Q7 | Any book chapter page | Print layout preserves captions, twins, tables across pages | Real browser print emulation | P2 | NOT RUN | no browser in sandbox; repro steps TD-09 |
| ARS-10 | Q8 | Blueprint and chapter routes | Full keyboard traversal of nav and content at desktop and narrow width | Real browser keyboard session | P2 | NOT RUN | repro steps TD-10 |
| ARS-11 | Q5 | Future task and review persistence | Review bound to tested revision; newer content requires new review | Adversarial fixture once persistence exists | P1 | BLOCKED | persistence not implemented at e99031d; TD-11 prepared |
| ARS-12 | Q2 | Task packet export path | Packet includes chapter, station, criteria, base SHA, return format; usable with zero credentials | Fixture run once endpoint exists | P2 | BLOCKED | not implemented; TD-12 prepared |
| ARS-13 | Q6 | Dashboard polling `webapp/src/app/page.tsx:223-226` | Backend-down degrades with backoff and last-known-good timestamp, no unbounded 15 s polling under failure | Code read plus TD-06 | P2 | FAIL (design) | findings.md F-07 |
| ARS-14 | Q12 | This specification and `test-design.md` | Every NOT RUN item lists why and how a human could run it; no mechanical pass presented as factual validation | Document review | P1 | PASS | test-design.md layer L3 notes |

## 5. Trace to test design

Every criterion above maps to at least one case in `work/next-phase/arena/test-design.md` (TD-01 to TD-14 plus adversarial fixtures AF-01 to AF-05). Results are recorded in `findings.md` and mirrored into `book/audit/ARENA-APP-REVIEW-01.md` and the shared register Section 5 by the register writer (Arena AI).
