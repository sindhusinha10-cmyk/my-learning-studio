# Feature 004: stage-reviews
Status: DRAFT_REVIEW_REQUESTED
Owner lane: A+B. Requirements: R02 R07 R08 R09 R15 R16 R17 R18.

## Scope and architecture
A owns gate/runner/Step1 acceptance integration. B owns evidence identity/placement/repair adapters in separate modules. Chief serializes any Step1 service.py edits. Map current Step0..5 navigation to existing C1/C2/C3/X and original phase questions before changing labels.

## User stories and acceptance

### US13: Whole-book Step1 accountability
Priority: P0 unless requirement register marks P1.
As Owner I want all required books accounted for before accepting TOC, not a percentage of convenient nodes.

Acceptance: Report shows required/available/converted/fidelity-reviewed/used books with IDs and exclusions. 26/36 availability is not called full-corpus fidelity. Node coverage and book coverage are separately defined; unknown linked runs are unresolved not guessed.
Verification: Fixture 36 required/26 available/44 unresolved references, duplicate editions, empty/Hindi titles, metric denominator checks.

### US14: Source-bound draft TOC and Owner acceptance
Priority: P0 unless requirement register marks P1.
As Owner I want independent gap research and a complete draft before approving that exact TOC.

Acceptance: Draft is the full empty book hierarchy: TOC, chapters, topics, subtopics and useful deeper headings, not a chapter catalogue or one sample card. Every source-derived/gap topic is typed and linked to real edition plus separately observed PDF sheet/printed page or an explicit blocker; fuzzy/token match is only a candidate. Every required book is accounted for. Actual whole-book non-author return, C1 dispositions, repairs and retest precede reserved Owner approval of the exact TOC hash. A changed TOC invalidates eligibility; no fixed chapter/topic count is inferred.
Verification: Missing empty-book level, unsupported topic, candidate-only source match, wrong printed-page offset, required-book exclusion without disposition, all C1 criterion outcomes, and stale TOC acceptance tests.

### US15: Actual independent repair/retest
Priority: P0 unless requirement register marks P1.
As reviewer I want concrete assigned defects and a changed artifact before retesting.

Acceptance: Deterministic failure creates owned repair task; unchanged-input retry does not masquerade as fix. Transient retries capped/backoff. Repair closes essential defect only with actual non-author retest on new hash; unsupported worker remains pending.
Verification: No-op fix, exhausted retries, author-as-reviewer, unavailable actual session, changed artifact and reopen tests.

### US16: Controlled downstream production
Priority: P0 unless requirement register marks P1.
As Owner I want eligible pipeline progress without bypassing content gates or losing valid prior work.

Acceptance: Step2 rejects pending/stale Owner TOC. Steps3..5 use artifact-bound prerequisite policies and separate final release gate. On upstream revision old outputs remain but affected dependents become stale; unrelated subjects stay unchanged.
Verification: Direct CLI/API bypass, cross-subject isolation, final-review automation impersonation, upstream repair and preserved-history tests.

### US21: Step2 lossless placement under the approved hierarchy
Priority: P0.
As a learner and rights holder I want source evidence placed under the exact Owner-approved headings without confusing conversion, fidelity and topic utilization.

Acceptance: Promotion is impossible until the exact Step1 TOC revision is Owner-approved. Every placed passage has stable book/edition/source hash, true PDF sheet and separately observed printed-page label, source block/line locator, target topic ID and disposition. Original text and prior outputs remain immutable. Reports distinguish extracted, fidelity-reviewed, placed/used, excluded, conflicted and unresolved. Summaries never substitute for a requested source passage. Exact block accounting and restore evidence exist for the selected pilot.
Verification: Synthetic clean source with deliberate omitted/duplicated/reordered blocks, wrong edition, false printed-page offset, conflicting text and stale TOC hash. C2-01..C2-12 are individually dispositioned; actual source reading and non-author review are separate from automated fixture checks.

### US22: Step3 research and connected teacher explanation
Priority: P0 for stage-gate integrity; book prose is outside this engineering implementation scope.
As a learner I want evidence-based, readable teaching that explains relationships and uncertainty instead of an imposed template.

Acceptance: Research/gap artifacts preserve source, exact locator, as-of date, review date and disposition. Current-affairs claims are actually dated and rechecked. Observed fact, inference and conflict remain distinct. Connected teacher prose can include necessary context, relationships and qualifications; no mandatory arranged-data reader phase, four-beat sequence, exam-trap box, paragraph/word cap or forced chapter count. C3 criteria, goals and question-bank records are linked to exact revisions.
Verification: Synthetic claim/source conflicts, missing locator/date, stale current-affairs source and unsupported causal statement; real non-author teaching/source review is PENDING until an actual eligible session returns. C3-01..C3-12 are not replaced by a score.

### US23: Step4 meaningful visuals, static assembly and complete pilot before scale
Priority: P0 for progression integrity; actual chapter production remains a separately owned pool task.
As Owner I want a complete, inspectable pilot before bulk production and only visuals that teach a justified point.

Acceptance: Each selected visual has learning goal, representation options, evidence limits, rights, caption, accessible semantic equivalent and print treatment. SVG-only or prose/table/map options are valid when fit; no visual/raster quota. Complete book reading works with JavaScript disabled and print output preserves meaning. The Owner and Chief define the pilot unit/scope before production. That whole approved pilot, not a tiny slice/demo, is assembled and independently reviewed before any scale flag is enabled.
Verification: Broken/misleading SVG, missing accessible text, monochrome/print clipping and JS-disabled tests; a no-content fixture cannot satisfy the full-pilot gate. Actual render/reader and Owner review remain human evidence, not inferred from lint.

### US24: Step5 exact-version independent acceptance and release
Priority: P0 for release integrity.
As Owner I want actual independent acceptance and a separate explicit release action so a green build cannot publish a book.

Acceptance: Distinct qualified actual non-author reviewers inspect the exact assembled manifest for source/fact, teaching/transfer and technical/accessibility/print dimensions; review conflicts and outcomes are recorded separately. Essential defects require authored repair and non-author retest on the changed hash. Owner sign-off names that eligible exact hash and policy version; stale or missing approval blocks publication. P15 learner feedback is recorded only from real learners when authorized; P16 benchmark/system learning occurs after the full pilot and never invents execution. Public exposure also requires source-rights/privacy approval.
Verification: Author-as-reviewer, stale assembled hash, missing reviewer, open essential defect, mocked P15 learner and unsigned final release all block. Verify final F1..F7 criteria where present and current R/A/C/X matrices without replacing them.

## Edge/failure policy
Malformed input, wrong subject, unavailable storage, stale hashes, concurrency, unauthorized actors and interrupted jobs stay explicit non-success states. Preserve old outputs. Error details redact private paths. No fixture result proves real corpus fidelity.

## Exit
All story acceptance assertions evidenced and independently reviewed on exact revision. Use checklist.md; an unchecked essential item blocks feature acceptance.
