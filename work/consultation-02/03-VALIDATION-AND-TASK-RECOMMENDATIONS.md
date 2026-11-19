# Falsifiable validation plan and bounded future-task recommendations

Status: consultation, not a production dispatch. No agent has received a new implementation mandate from this report.

## 1. What was actually executed

See `evidence/adversarial-results.json`, reproducible with `reproduce_adversarial.py`.

| Experiment | Method and pinned input | Actual observation | Meaning and limit |
|---|---|---|---|
| A1 Vacuous blueprint | Extract original `validate` function from POC baseline `b69456e`; pass a deliberately meaningless packet with `?` fields | Returned true | Current validator does not measure educational or blueprint quality. Not a test of every UI behaviour. |
| A2 Different necessary length | Same validator; take its Polity packet and append a fifth conceptual node | Returned false | Four-node quota is executable, not merely a visual convention. Does not establish that every five-node design is good. |
| A3 Unknown station, Stage I | Extract audit function from app `45b9cfa`; local stubs and empty taxonomy; no server/network | Overall score 0/NEEDS_REVISION, but facts row says PASSED with 0 facts and dash invariant is asserted | Row labels overclaim actual checks; do not incorrectly say Stage I overall passes. |
| A4 Unknown station, Stage II | Same isolation, one clearly labelled local current-affairs fixture so registry lookup is defined | PASSED, score 98, zero-word answers ACCEPTABLE, citations/SVG declared verified | A serious false-success path. The isolated result is not an HTTP end-to-end run, but directly executes the pinned return logic. |
| A5 Example arithmetic | Recalculate numbers printed in old blueprint example | 88,441,144 / 403 / 1000 = approximately 219.456933, not 208 | Confirms the example's own warning; not a determination of official 2022 vote values. |
| A6 Source opening | Open mirrored constitutional PDF and local Laxmikanth file, inspect selected pages | Constitutional wording and secondary explanation identified at exact locators | Source-grounded draft, not official-host authentication, independent acceptance or a 2026-current-law guarantee. |
| A7 Requested consultation availability | Check exact path at fetched remote tips and path-specific fetched history | Not found in the inspected refs/history | Requested pin list cannot be recovered from a document that is absent; does not prove it exists nowhere in a private/local workspace. |

No POC result files were regenerated. No book, app or POC code was changed. Original navigation tests were read, not rerun to create another misleading acceptance report. No real-browser, learner or independent academic test occurred in this consultation.

## 2. Validation questions precede validation criteria

Before testing any artifact, ask:
1. Which claim about this artifact are we trying to establish or falsify?
2. Which exact revision and dependencies would a result certify?
3. What is the expected result on a known good example and a deliberately wrong example?
4. Is the check syntactic, factual, logical, pedagogical, visual, functional or experiential?
5. What can this method not establish, even when it passes?
6. IF a source, reviewer, learner, browser or environment is missing, is the result BLOCKED or NOT RUN rather than PASS?
7. IF requirements changed, who approved the new criterion and what prior failures remain in history?
8. IF a score is useful, what evidence supports each component and what critical failures block acceptance regardless of average?

These questions adapt to the output. A compiler can establish execution results under an environment; it cannot establish historical causation. An expert review can challenge wording; it does not certify mobile clipping without seeing the render.

## 3. Worked blueprint validation matrix

The criterion IDs below belong to the Article 136 specimen, not to every future topic.

| Criterion | Need/question | Test and falsifier | Expected result | Actual state here | Required assessor |
|---|---|---|---|---|---|
| AC-HIERARCHY | How do children support parent conclusions? | Remove SL-D; inspect whether the topic still claims its boundary is covered. | Missing exception dependency blocks that conclusion's acceptance. | Dependency specified; no production graph engine exists to execute it. | Semantic reviewer plus future dependency test |
| AC-CONTEXT | Can the learner understand the problem before the rule? | Give H1 without article title to a learner; ask what decision Meera is trying to make. | Learner distinguishes legal route from desire for another hearing. | NOT RUN; authored passage exists. | Actual learner, with recorded consent/response |
| AC-TEXT | Q03-Q06: who acts and what may be granted? | Compare C1-C3/H2/V2 against opened 136(1); mutate may to shall. | Preserve actor, discretion and object; mutation fails. | Source compared by author; independent mutation review NOT RUN. | Legal/source reviewer |
| AC-SCOPE | Q06-Q09: what decisions and forums? | Substitute only final High Court judgments. | Reviewer identifies narrowing inconsistent with source. | Source-supported correction specified; independent test NOT RUN. | Legal/source reviewer |
| AC-PERMISSION | Q05: permission versus result | Replace V3 grant branch with appeal won; use T2 explanation task. | Reject diagram; learner explains two questions. | Spec/reasoning supplied; diagram/learner test NOT RUN. | Meaning reviewer and learner |
| AC-EXCEPTION | Q10-Q11: what is actually excluded? | Replace forum/legal-basis criterion with litigant is a soldier, or cross out all remedies. | Reject both over-broad statements. | Text checked by author; actual asset and independent assessment NOT RUN. | Legal reviewer |
| AC-COMPARE | Q12-Q13: adjacent powers | Swap descriptions for Articles 136 and 137 in V5. | Detect incorrect pairing with exact constitutional text. | Source comparison performed; independent review NOT RUN. | Source reviewer |
| AC-LIMIT | Q14: unresolved procedural consequences | Insert universal merger/deadline claim without primary authority. | Flag unsourced statement; do not cite a gap as proof. | Such claims excluded; rules/judgment work BLOCKED by uninspected sources. | Legal reviewer |
| AC-CLAIM-TRACE | Can a label/arrow be traced? | For each material V1-V5 label, require source/inference identity; remove one link. | Missing trace returns unresolved, not verified. | Manual mapping authored; no semantic acceptance engine claimed. | Technical check + expert |
| AC-MEDIA | Does media solve distinct learning needs? | Compare V1/V3/V4 against actual learner errors; ask whether I2 adds useful context. | Keep, alter or omit with observed reason, not quota. | Proposed alternatives and rationale only; NOT RUN. | Teaching designer/learners |
| AC-ASSET-TRUTH | Is an image actually produced and reviewed? | Mark I2 SUCCEEDED with no file/hash. | Reject status. | All images honestly NOT RUN. | Asset validator and reviewer |
| AC-ACCESS | Can the full explanation be read without vision/colour/JS? | Navigate print/static proof, SVG twin, contrast, keyboard and screen reader. | Required content and relationships remain accessible. | NOT RUN; no production artifact made. | Browser/a11y testing |
| AC-FRESHNESS | Does this teach current law? | Compare publication cutoff and later legal changes with current official sources. | Current claim withheld until checked. | BLOCKED for current release; edition cutoff disclosed. | Authorised current-source review |
| AC-INDEPENDENCE | Is this independently accepted? | Inspect actual reviewer identity, review evidence and version. | Author self-check never counts as independent approval. | NOT RUN; explicitly one person. | Distinct reviewer/owner |

A draft may be valuable before all release criteria pass. Label it as a draft and state what it demonstrates. Do not use the existence of pending labels to excuse substantive omissions from an owner-requested complete demonstration.

## 4. Proposed app contract and behaviour tests

These are future tests, not completed app work. BDD is used only because these are observable software behaviours.

| Case | Given / when | Required observation | Negative/edge case |
|---|---|---|---|
| ID-01 Identity | An exact known node ID and pinned revision are requested. | Return that artifact and revision. | Unknown ID returns not-found; never first-subtopic fallback. |
| ID-02 Granularity | Two source schemes divide a chapter differently. | Show unresolved mapping and alternatives until reviewed crosswalk exists. | A spelling-only normaliser must not silently declare semantic equivalence. |
| Q-01 Inquiry | A law+economic-process topic is imported. | Both relevant routes can be active, with concrete answers and follow-ups. | No subject enum may force exactly one route or six headings. |
| Q-02 Applicability | Current route cannot be verified. | PENDING evidence, distinct from reasoned NOT_APPLICABLE. | Blank answer cannot be labelled complete. |
| SYN-01 Synthesis | A parent conclusion cites child claim revisions. | Display dependencies and invalidation if a supporting claim changes. | Deleting a child cannot leave unqualified parent acceptance. |
| REV-01 Staleness | A review accepted revision A; material content changes in B. | Review remains attached to A; B shows review needed. | No automatic accepted badge transfer. |
| REV-02 Independence | Author imports their own test report as review. | Retain self-check role; request independent review where required. | Different role label with same actor does not create independence. |
| RUN-01 Honest status | Stage II sees an unknown station/no artifact. | Typed error or NOT_RUN result, no score 98 and no citation verification. | Empty model answers cannot become ACCEPTABLE by fallback. |
| RUN-02 Method scope | An XML validator passes. | Report XML validity only. | Must not imply source accuracy, label geometry, accessibility or learner mastery. |
| UI-01 Errors | Backend unavailable or schema malformed. | Loading resolves into actionable error; last-known state explicitly stale if shown. | Valid empty list must remain distinct from error. |
| UI-02 Version context | User deep-links directly to a subtopic. | Subject, hierarchy, source ref, revision and status visible. | Wrong subject/chapter combination does not render a plausible unrelated fixture. |
| UI-03 Accessibility | Keyboard/mobile/print user opens a visual-rich lesson. | Test focus order, readable labels, overflow, table alternatives and complete print output. | Title/desc presence alone cannot certify comprehension or clipping. |
| IMP-01 Safe import | An agent without provider credentials exports/returns a packet. | Validate dependencies and present a diff before apply. | Malformed IDs, oversized payloads and external instruction content rejected/quarantined. |
| IMP-02 Conflict | Two writers apply against the same old base. | One update succeeds; the stale update gets a conflict with preserved input. | Never silently lose a response or overwrite a review. |
| SEC-01 Source safety | Imported SVG includes script/event handlers/external references. | Sanitise/reject according to tested policy. | A safe caption does not make the underlying active content safe. |
| EVT-01 No connector | App has no authenticated event producer. | Display disconnected/durable snapshots and last update. | Animated live generation label fails. |
| ASSET-01 Asset result | A batch partly succeeds. | Each asset has separate success/partial/failure, file/hash and actual reason if known. | Batch-level success cannot mask missing files. |
| REC-01 Resume | Worker stops mid-task; another agent loads checkpoint. | Recover exact inputs, completed outputs, open questions and next action without repeating finished writes. | No implication that a stopped Arena turn continued in the background. |
| BK-01 Restore | State is restored into an isolated location. | Canonical artifact and event/index revisions reconcile; old review stays attached to old content. | Copying files without testing relationships is not backup verification. |
| PROV-01 Provider-free mode | User browses/exports/reviews locally. | Zero external provider requests. | Provider-list refresh is still an external call and needs separate policy. |

Environment-aware browser checks should run in a real browser at representative narrow/wide widths and print settings chosen for the actual content. Do not treat one hardcoded viewport or a fixed SVG viewBox as universal. Document unavailable browsers and provide reproducible cases without claiming they passed.

## 5. Validate the criteria and the validator

The rejected POC demonstrates why test presence is not sufficient. The replacement review should ask:

- Could meaningless text pass? Use an adversarial vacuous packet.
- Could a richly justified topic fail only because it has five or seven nodes? Remove cardinality quotas unrelated to this artifact's meaning.
- Could a claim be called verified with a real page number but unrelated text? Test a citation/claim mismatch; reference integrity alone must not pass semantic support.
- Could an unsupported diagram succeed while all prose is carefully qualified? Review arrows/labels and captions as claims.
- Could a higher aggregate score conceal a removed exception or stale review? Critical failures remain visible and block the relevant acceptance scope.
- Could the author rewrite the rubric after failure? Retain original criterion/run, record change reason, require review of material relaxations.
- Could the tool's own exception handler swallow errors into empty data? Seed failure and assert observable distinction.

Automate what is deterministic, then explicitly assign remaining judgments to qualified review. Do not replace a weak content score with a more elaborate but equally unvalidated AI score.

## 6. Future-task recommendations for the four agents

These are planning recommendations only, not copy-ready production prompts. Owner must review this response, confirm actual subject/branch mandates and authorise work. All exact source/destination refs and write locks need confirmation at task start.

### Implementor 1: bounded Polity teaching packet

Proposed outcome: produce one substantive revised Polity topic from existing approved material, using the worked specimen as an example of depth, not a mandatory format. Article 136 is a candidate only; existing Chapter 01A commitments may take priority.

Inputs: approved topic scope, actual book/blueprint revisions, source corpus, owner feedback on this consultation. Deliver: answered inquiry graph, actual teacher explanation, heading provenance, evidence/claim ledger, multiple-purpose media plan where needed, conclusion dependencies and test report. No production rewrite until owner authorises the next increment.

Paths: role-owned draft/report paths chosen in register; never assume this agent may edit another subject. Reviewer: named competent legal/source reviewer plus a separate learning/visual review where available. A subject auditor from another field should not certify legal doctrine without sources/competence.

Criteria: meaningful answers, source/wording fidelity, contextual clarity, boundary coverage, traceable visual claims, no false verification. Continue independent research on ready branches while current-law or primary-judgment gaps remain pending.

### Auditor 1: Ancient History recovery and evidence interpretation pilot

Proposed outcome: inspect one existing Ancient History unit, compare its book and blueprint both ways, and produce a source-grounded revision proposal. If assigned authoring too, distinguish the authoring role and obtain separate review.

Questions: site/phase/chronology, observation versus inference, regional variation, source perspective, prior context, unsupported institution names, and which reconstructions require interpretive labels. Deliver: anchored gap matrix, one developed teaching correction with media rationale, and explicit evidence limits. Do not force polity-style Acts, contemporary links or a generic municipal story.

Paths: Auditor 1's own review/proposal files until revisions are separately authorised. Review partner: appropriately sourced History reviewer, not self-acceptance. Criteria: major inferences can be traced and challenged; invented political detail is not smuggled through images. Learner/print/a11y review remains separately identified.

### Auditor 2: Economics reconciliation and actual derivation

Proposed outcome: one existing Economics topic aligned with the ratified Display 01/02 mapping, not an old filename assumption. Distinguish current official data from authored model examples.

Questions: units, period, geography, denominator, definition, accounting identity versus causal theory, assumptions, intermediate steps, data revisions, current updates and what a chart can legitimately imply. Deliver: two-way coverage analysis, concrete worked derivation, numerical twin, source metadata, visual alternatives and recomputation evidence. No chart of unexplained approximate numbers.

Paths: own analysis/specimen/test outputs; no unilateral rewriting of ledgers or another agent's chapter. Reviewer: independent quantitative/source checker plus learning reviewer. Criteria: calculations reconcile, assumptions are visible and conclusions do not exceed the model/data. A correct fictional example must not become a claim about actual Indian GDP.

### Auditor 3: Modern History context and causal explanation pilot

Proposed outcome: select one already drafted Modern History issue, reconstruct its before-context, sequence, actors and documentary basis, and identify missing teaching transitions.

Questions: why the event/document emerged, demands, differing perspectives, action/outcome differences, chronology versus causal proof, legal consequences versus later analogy, and regional connections only when sourced. Deliver: precise evidence gaps, one substantial context-rich passage/storyboard proposal, alternate interpretations and testable criteria. Do not turn a legislative or political event into inevitable linear progress.

Paths: own review/proposal files; content changes only under a confirmed writer lock. Reviewer: another competent History/source reviewer, with self-challenge honestly labelled. Criteria: source-supported distinctions and understandable transitions; images do not fabricate quotations, motives or documentary scenes.

## 7. Coordination without serial paralysis

Preserve each subject's ownership. Permit parallel disjoint analysis and draft specimens. A lead can maintain the shared index while each agent writes its own report/question log. Assign cross-review based on competence and evidence, not merely a cyclic numbering scheme that makes everyone falsely expert in every subject.

Do not make all four agents wait for the app. Versioned Markdown/JSON task packets and Git reviews can establish the workflow first. Do not interpret this as permission to issue production prompts now: the current owner explicitly requires review of this consultation before those prompts or app rewrites.

One person in three roles can offer integrated reasoning and self-tests; it cannot supply three independent acceptances. The next owner decision is whether this demonstrated depth and architecture capture the intended approach, followed by selection of a bounded reviewed task and an independent assessor.
