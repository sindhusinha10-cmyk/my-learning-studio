# Falsifiable validation, corrections and pending decisions

## 1. Acceptance matrix for the proposed application

Every A-case binds the matching R requirement and the exact implementation revision when executed. All application cases below are **NOT RUN** in this proposal. Each later evidence record must contain command/manual procedure, inputs, expected/actual observations, environment, tested hashes, reviewer and limitations. Severity is release impact, not a numerical quality score.

| Case | Requirement / method and concrete stimulus | Required observation; failure condition | Severity / owner / increment |
|---|---|---|---|
| A01 | R01: unit/API/browser identity tests with known ID, explicit alias, unknown ID, punctuation variant, cross-subject alias and duplicate mapping | Known ID/approved alias opens the same exact packet; unknown 404, ambiguous 409; never first-subtopic fallback. Browser title/breadcrumb/source all match resolved ID. | Critical / integration implementor + reviewer / I0 |
| A02 | R02: schema/renderer fixtures with a prose-only supported explanation, multi-scene story, comparison table and unequal numbers of inquiries/blocks | Variable structures load without forced station/MP/current fields or count gates. Expert checks omitted representations do not hide teaching needs; placeholders cannot pass content review merely by being nonempty. | High / content + UI reviewers / I1 |
| A03 | R03: walkthrough prerequisite passage, transfer tasks T1-T7 and parent contribution with content expert and consenting learner | Reader can explain discretion, permission/outcome and exception using the task-specific reasoning in the worked blueprint. Retain actual answers and mistakes; do not invent a learner score. Missing parent work remains incomplete. Expert review and learner observation are separately reported. | High / qualified content reviewer, learning evaluator / I1 then I4 |
| A04 | R04: inspect C2 and C5, unavailable source and changed S1 revision | Exact text/edition/locator and inference distinction visible; mirror/currency caveat persists; changed dependencies stale the affected reviews. Fabricated locators/official authentication or unmarked old review fail. | Critical / source reviewer + API tests / I1/I3 |
| A05 | R05: load actual V1/V3/V4 files and selected images, remove one, inject unsafe SVG; compare visible geometry/labels with semantic twin | Real media teaches the stated distinction, caption/twin accessible, no clipped labels at target widths; missing asset disclosed; hostile file rejected, not executed. Merely having six IDs is not pass evidence. | High, unsafe execution critical / visual + security reviewer / I2 |
| A06 | R06: copy one/selected complete briefs with denied clipboard; import batch I1 produced, I2 failed, I3 not run; retry I2 then update prompt revision | Copy success only after acknowledgement or usable fallback; all context retained. Per-item outcomes/reasons and attempts preserved; old output not presented as current accepted asset. | High / UI/API tests + manual review / I2 |
| A07 | R07: save question, decision and finding; restart service; read history and restore backup; timeout then retry same write | Same committed IDs/history/actor/base survive restart and restore; retry adds no duplicate. A saved badge before acknowledgement, lost records or invented actor fails. | Critical / backend integration reviewer / I3 |
| A08 | R08: force HTTP 503, timeout, empty 200, cold offline, cached offline and stale revision | All six cases distinguishable. Cached version/time shown; offline writes disabled; search error not empty success. Progress only uses actual applicable records, with pending states visible. | High / browser/API tests / I0-I3 |
| A09 | R09: no audit runs; failed/blocked/not-run/stale required run; same-actor independent review; material source edit with transitive dependents | No fixed score/PASS, no release acceptance; dependency closure invalidated. A correct unaffected review stays usable. Author 'fixed' cannot silently close reviewer finding. | Critical / unit/API + governance reviewer / I0/I3 |
| A10 | R10: browser at 360px and desktop, 200% zoom, keyboard only, evidence panel close/return focus, print/PDF with hidden answers expanded | No page overflow or inaccessible required content, focus logical/visible, text conveys diagram meaning, print contains essential lesson/sources/caveats. Run automated a11y plus manual reading-order and visual checks. | High / browser and accessibility reviewer / I2/I4 |
| A11 | R11: reader role writes, forged reviewer role, missing CSRF, stale If-Match, reused key/different body, oversized/hostile import, path traversal and restore | Unauthorized actions rejected server-side; stale save 412 without data loss; key conflict 409; unsafe/oversized input rejected; restore hashes match. No unauthenticated public write mode. | Critical / security + backend reviewer / I3 |
| A12 | R12: build and boot actual integrated stack; open existing chapter plus new packet in preview; inspect browser requests and rollback flag; rerun relevant legacy tests | Both routes resolve correct identities, no browser loopback calls, preview host works; disabling new feature preserves books/revisions and shows honest state. Record actual build/browser commands, not prior agents' claims. | High / integration reviewer + owner release / I0/I4 |
| A13 | R13: compare actual inquiry paths for legal, History and nonregional/nonexam tasks; inject contradictory evidence | Relevant questions diverge by task, uncertainty survives missing facts, boilerplate irrelevance fails review, and changed answers version affected teaching/tests. Detailed counterexamples and reviewer boundary in `05-ADAPTIVE-REASONING-ADDENDUM.md`. | High / subject owner plus competent independent reviewer / I1/I3/I4 |

There is no global 70/90/98 threshold. Required cases derive from the selected scope. A content-only review cannot pass security/browser gates. 'Not applicable' needs a reason and approval, not a silent deletion. Any later criterion change must record why; do not weaken an expected result to hide a failure.

## 2. Proposal checks actually executed

`validate_proposal.py` is a pure specification experiment, not production code. It exercises identity resolution, scoped acceptance, transitive invalidation, base-revision/idempotency/role rules and batch bookkeeping with concrete counterexamples. It also verifies 13 selected source hashes, branch/path preservation and requirement/case ID presence. ID presence is only document hygiene, not semantic proof.

Four deliberately broken variants demonstrate sensitivity: first-item fallback, ignoring dependency versions, invalidating only direct dependents and ignoring caller base revision. Their actual outputs and detected differences are in `evidence/proposal-checks.json`. Partial-batch assertions check a local data example only; they do not demonstrate a real provider/import implementation. The revision model is in memory, so it cannot prove durability, transactional isolation or authentication.

Actual results after correction: 8 tests PASS and 4/4 broken variants detected. Existing consultation regression suite: 10 tests PASS, scoped as described there. `git diff --check`: PASS. No app/browser/content/source-authentication acceptance is implied by these results.

## 3. Review and revision ledger

These are actual self-review challenges made while drafting this proposal, not independent findings or fabricated failed app runs.

| ID | Challenge exposed | Correction made before handoff | Retest / remaining limit |
|---|---|---|---|
| P01 | A first reader-only slice could become another static POC that never delivers durable work. | Separated I1 reader from I3 authenticated durable author/review and made I4 depend on both; no full-workspace completion at I1. | Journey/requirement trace includes R07/A07 and R11/A11; actual persistence NOT RUN. |
| P02 | Rejecting stale acceptance based only on direct dependencies misses C2 -> H3 -> V3 -> review. | Specified transitive invalidation and tested a chain plus cyclic cross-reference closure. | Correct model returns full closure; direct-only mutant detected. Real dependency index NOT IMPLEMENTED. |
| P03 | A retry checked against stale base before idempotency could reject an already committed request; ignoring base could overwrite another editor. | Defined authentication then idempotency lookup then base check for new requests; same key/different hash conflicts. | In-memory retry/conflict test passes; caller-base-ignoring mutant detected. Database/crash behavior NOT RUN. |
| P04 | A local SQLite recommendation could falsely promise durability on ephemeral preview hosting. | Conditioned writes on authenticated persistent single-service storage; read-only/export-only otherwise; added backup/restore tests. | Architecture walkthrough aligns I3 gate and A07/A11. No deployment selected. |
| P05 | Fixture/source transcription and produced media could be mistaken for legal/visual approval. | Separated observation, artifact production, scoped independent review and release gates; retained mirror/currency warning. | Acceptance model rejects missing evidence, old versions and same-author independent signoff. Human review remains pending. |
| P06 | Rolling back I0 could restore known fake quality badges. | Rollback requires honest maintenance/read-only state instead of known-deceptive defaults. | I0 and migration sections now explicit; actual feature flag tests NOT RUN. |
| P07 | A canonical ID with a contradictory legacy alias might be silently preferred. | Resolve union of exact/alias targets and reject conflicts, including aliases colliding with canonical IDs. | Concrete collision case included in identity model test. Real crosswalk decisions pending. |

No known unresolved critical internal proposal contradiction remained after these checks. That statement describes the scoped self-review, not certainty that no defect exists. Independent review may reopen any stage.

## 4. Decisions, blockers and assumptions

| ID | State / actual question | Impact and recommendation | What continued |
|---|---|---|---|
| D01 | OPEN: supply full assignment at dc587953 and exact document | Blocks exact hidden-document compliance, not the pasted assignment. Compare new text and perform delta review when published. | All phases executed against available explicit requirements |
| D02 | OPEN: is Article 136 the chosen demonstration? | Assumed candidate, not approved selection. Recommend conceptual scope with limitations; different subject needs new content criteria. | Subject-neutral contracts and current-app failure analysis |
| D03 | OPEN: approve incremental existing-app extension? | Recommendation B awaits owner review before implementation. | Compared options, identified actual integration files |
| D04 | OPEN: authenticated durable hosting and retention policy? | Blocks writable production mode. Recommend single trusted deployment with durable SQLite or remain read-only. | Specified write contracts, reader and export approach |
| D05 | OPEN: who independently reviews content, visual teaching and accessibility? | Blocks independent/release acceptance, not self-authored proposal. Name qualified reviewers and exact revision scope. | Prepared falsifiable tasks and evidence requirements |
| D06 | OPEN: authoritative identity crosswalk for selected legacy chapter/station records? | Blocks that record's integration; do not guess. Resolve against actual dossiers with recorded reviewer decision. | Designed explicit conflict response and preservation strategy |
| D07 | PENDING SOURCE: official authentication/current text/rules | Blocks current-law publication claim. Keep opened-edition conceptual scope; exclude procedural advice until sources obtained. | Existing bounded teaching design and source caveats |

No answers from owner/Chief/reviewer are presumed. This assignment was executed by one agent, without subagents or independent approval. There is no promise of background continuation after this response.

## 5. Execution and handoff record

1. Confirmed branch and starting HEAD, clean tracked tree and prior prompt presence.
2. Fetched all published origin refs. Attempted both local commit resolution and direct short-ref fetch for dc587953; neither succeeded. Saved inspected ref identities and target-path history search.
3. Read selected latest shared app/API/data/config, prior review and current coordination/Chief guidance. Preserved 13 file hashes and narrow source excerpts. Did not check out another branch or modify shared files.
4. Created substantive baseline/requirements, worked UX/state design, options/contracts and file-level increments; wrote the acceptance matrix before final proposal checks.
5. Challenged dependency closure, retry ordering, canonical/alias collisions, durability assumptions and rollback; corrected the design and ran pure-model counterexamples plus the existing consultation regression suite.
6. Saved actual machine results and ran whitespace checks. The staged whitespace check caught trailing spaces copied into the source-excerpt report; normalized that report's trailing whitespace while preserving original source hashes, then reran the staged check. Final commit/push identity is reported in the handoff message rather than self-referencing a commit that contains this file.

Takeover: read `00-DECISION-BRIEF.md`, review the R/A trace and open D decisions, then inspect the source excerpts rather than treating this prose as current runtime truth. If implementation is authorized, refresh shared HEAD, obtain path locks and execute I0 against reviewed mappings. The exact missing assignment needs a delta review when available. Stop now at proposal-for-owner-review; no implementation or production agent dispatch has been authorized by this output.
