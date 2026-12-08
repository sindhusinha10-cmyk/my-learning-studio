# Kilo Coverage Mapping Review and Step 1 Architecture Options

Date: 2026-11-16 UTC

Status: ARCHITECTURE-REVIEW-PREPARED; NOT SENT AS MAIL; NOT AN OWNER DECISION; NOT IMPLEMENTED; NO TOC ACCEPTANCE

Reviewer role: Researcher2 architecture review requested in Kilo's branch-addressed note. The review assesses the proposal and evidence, not the author by name or status label.

## 1. Sources and revision boundary

Read-only review of fetched `refs/remotes/origin/arena/deepai-master-factory` at `3c20d12f3dd13ebb7c4b2aa71dd0f2afab2aef52`.

Relevant commit: `3c20d12f3dd13ebb7c4b2aa71dd0f2afab2aef52`, subject `[kilo] Coverage mapping specification - topic-to-story mapping for all subjects`. It adds:

- `work/coordination-v1/COVERAGE_MAPPING_SPEC.md`
- `work/mailboxes/researcher2/inbox/KILO-TO-RESEARCHER2-COVERAGE-MAPPING-2026-12-08.md`
- `work/mailboxes/chief1/inbox/KILO-TO-CHIEF1-COVERAGE-MAPPING-2026-12-08.md`
- `work/mailboxes/chief2/inbox/KILO-TO-CHIEF2-COVERAGE-MAPPING-2026-12-08.md`
- `work/mailboxes/antigravity-avd/inbox/KILO-TO-ANTIGRAVITY-AVD-COVERAGE-MAPPING-2026-12-08.md`

Those five changed paths are Markdown specification and recipient-addressed inbox documents. This commit does not implement a Step 1 schema, database migration, UI, or stored story maps. The specification asks Researcher2 to review topic-to-story mapping, current-affairs links, exam trends, and whether mapping belongs in Step 1 or a separate artifact.

**Date-integrity caveat:** the fetched ref and commit metadata name dates in December 2026, later than the controlling system date of 2026-11-16. The tree and commit objects exist in the fetched ref, so their contents can be inspected. Their timestamps cannot be treated as a reliable chronological account of events that have already happened.

The Kilo-authored branch contains the four recipient-addressed documents, including the note to Researcher2 and notes to both Chiefs. I did not find a matching structured mail record for this specific coverage-mapping message or a receiver-authored acknowledgment in those files. A committed inbox document establishes that the document is present in that branch; it does not by itself establish that every recipient read or accepted it.

## 2. Owner intent, restated

The Owner is not asking for a cleaner list of chapter labels alone. Step 1 should answer two distinct questions:

1. **What are we going to teach?** Produce a real, learner-facing subject TOC whose scope comes from the approved curriculum and Owner decisions. Source books are evidence inputs, not the curriculum hierarchy.
2. **How will we know the intended coverage is sufficient, and how might each part be taught?** Map each TOC node to learner goals, syllabus outcomes, source coverage, missing topics, independent research questions, qualifications, relevant current information, verified exam evidence where useful, and a proposed teaching route or story intent.

A future statistic, judgment, policy change, event, or example should be traceable to a topic and, when the evidence and teaching design support it, to the point in that topic's explanation where it belongs. A current fact should not arrive as an isolated fact card with no conceptual home.

The topic-to-story map is a **design and placement plan**, not the final learner prose and not permission to invent dramatic hooks. In the final lesson, one subtopic may use a documented narrative, another a legal text investigation, another a mechanism walkthrough or worked calculation, and another a chart or comparison. A story is used where it genuinely serves the topic. Every topic should receive a deliberate teaching-route decision, including a reasoned decision that direct explanation is better than a story.

## 3. What Kilo got right, and what needs revision

### 3.1 Strong direction to retain

The proposed separation between an actual TOC and a topic-level coverage map is the right core idea. In particular:

- Books are sources, not Level 1 curriculum topics.
- Stable topic and subtopic identifiers can connect source evidence, coverage research, teaching design, current developments, exam questions, and the final chapter.
- Story intent can help the authoring AI understand where a fact or current development fits in an explanation.
- Independent gap research should be able to propose missing material, regional context, or alternative interpretations instead of simply filling a pre-existing list.
- Step 1 status must not auto-accept the TOC. The Owner's exact revision decision remains separate.

### 3.2 Do not turn inspiration into mandatory fields with fabricated content

The current Kilo draft says every topic needs a story arc, every topic needs current-affairs mapping, and every topic needs exam trend data. Its JSON example embeds a concrete hook, current-events links, question counts, marks, and past-paper years without a source, inspected scope, or verification status.

That is too rigid and risks putting unsupported claims into the planning system. Change each universal requirement into a universal **assessment decision**, not a universal content quota:

- Every topic gets a teaching-route decision. The route may be a story, but may instead be a mechanism explanation, source analysis, comparison, worked example, map, data interpretation, or another justified form. Record why the selected approach fits. `NO_NARRATIVE_NEEDED` is a valid, reasoned result.
- Every topic is checked for current-affairs relevance. A valid result may be `LINKED`, `RESEARCH_PENDING`, `NOT_RELEVANT_FOR_THIS_SCOPE`, or `NOT_ASSESSED`. Do not create a fake current link to fill a field.
- Exam mapping is recorded only when there is an inspected, versioned question source. A topic may be `NOT_ANALYSED` or `NO_VERIFIED_QUESTIONS_FOUND`. Never enter annual frequency, marks, PYQ year, or a trend as fact without the exact exam, paper, year, question locator, and method used to count it.
- A story arc is proposed from evidence and learner goals. It is not a required dramatic hook string. Hooks should be questions, a document, a genuine tension, a mechanism, a comparison, or another useful entry point. Sensational or invented scenes are not acceptance criteria.

### 3.3 Specific examples in the draft are not ready to use as facts

The example hook claiming that a British officer could arrest a learner without trial and generalizing this to all of India before 1950 is overbroad and may be legally and historically misleading. The sample line that connects Article 370 to Article 352 as the "same power" risks conflating distinct constitutional provisions. The CAA/NRC-to-Articles-14-and-21 mapping is a consequential legal claim needing a precise, sourced explanation. The listed annual question counts, marks, and 2019-2021 examples have no exact paper or question locators in the sample.

These values must be labeled as non-factual schema placeholders or removed. They must not be copied into a learner-facing book or treated as verified current-affairs, legal, or exam data. A dramatic hook must not trade accuracy for attention.

### 3.4 Page and source identity need stronger typing

The draft's `sheet_start`, `sheet_end`, and `printed_label` are a useful beginning, but the schema should distinguish:

- source identity, title, author or institution, edition/date, rights and source type;
- file hash and inspected revision;
- physical PDF sheet index from the page label actually printed in the source;
- exact range and evidence inspected, including OCR or image-only limitations;
- whether a locator is observed, inferred, or unavailable.

Do not write a numeric range into a printed-label field just because the PDF has that many sheets. The distinction in the active repository rules is essential for source traceability.

### 3.5 A Step 1 PASS is not a coverage or Owner-acceptance result by itself

The Kilo document and its mail say Owner Accept TOC is pending. Their status table and the Polity records are not a single revision-bound state. The fetched branch contains:

- `work/subjects/polity/toc-owner-review.md`, which says the Owner decision is NOT YET GIVEN and `is_accepted_toc` is false. It describes a read-only in-memory build from 19 Polity books, 3,132 TOC rows, 2,677 nodes, no printable page locators, and material hierarchy and source-mix defects.
- `work/subjects/polity/coverage-audit.md`, which reports 19 converted Polity books, 40 PDF files, 33 distinct filenames, and at least 15 unconverted distinct PDFs by its stated title-matching method. It explicitly says the pairing is not an attested source ledger.
- `work/subjects/polity/toc-cleanup-2026-12-08.md`, which describes a later cleanup from 623 to 614 nodes and reports Step 1 validation/testing passes, but also says the runtime artifacts are gitignored and remain local to that checkout.

These reports appear to concern different builds or snapshots. The Owner packet also says the shared `runtime/step1/` file observed there belonged to Modern History, not Polity. Therefore the clean-up note is evidence that junk labels were addressed in a particular local artifact, not proof that the current canonical Polity TOC is complete, persisted, source-grounded, or accepted. Chief must bind any decision to exact subject-specific artifact hashes and reconcile these differing counts before asking the Owner to accept it.

## 4. Architecture options

### Option A: One nested Step 1 topic package

Store the TOC tree and all per-topic source coverage, story intent, current-affairs links, and exam mapping inside one nested JSON artifact. This is closest to Kilo's example.

**Advantages:** one package to open, easy initial demonstration, fewer moving parts, direct parent-child navigation.

**Risks:** current-affairs refreshes can invalidate the TOC hash; topic hierarchy and dated evidence get coupled; every node may accumulate empty or stale fields; the system can accidentally equate "field exists" with "coverage complete"; reviewers cannot easily distinguish proposed narrative from verified facts.

**Safe use:** acceptable as a short-lived prototype only if the fields are optional/statused, placeholders are obviously non-factual, and the package keeps separate revision identities for scope, evidence, and proposals.

### Option B: Two linked, revision-bound artifacts plus evidence registers

Keep the actual TOC/scope manifest separate from the per-topic coverage and teaching-route map. Link them by stable IDs. Store current developments and exam questions in separate dated registers and link those records to topic IDs. This is the recommended near-term design.

**Advantages:** TOC structure can be reviewed without reading prose proposals; current data can be updated without rewriting the TOC; one source or teaching route can link to many topics; exact lineage and stale-review invalidation are clearer; the UI can expose separate decisions.

**Risks:** requires stable IDs, version checks, and a clear rule for what becomes stale when one artifact changes. If IDs are not stable, the apparent separation creates broken links.

**Safe use:** define a small schema and a single Polity vertical slice first. Do not build a second workflow engine or change the canonical Step numbering during the pilot.

### Option C: Normalized topic-evidence graph

Represent curriculum clauses, topic nodes, learner outcomes, claim clusters, source passages, independent research questions, teaching-route nodes, dated current events, PYQs, and assets as typed graph entities and relations. Render the TOC and coverage map as views of that graph.

**Advantages:** best future querying and relationship discovery; naturally supports one current event connecting to multiple topic stories, one topic drawing from many sources, and cross-subject links.

**Risks:** largest implementation and governance cost; relation semantics, access, rights, versioning, and graph migration all need design; an attractive graph can hide gaps if relations are inferred or unreviewed.

**Safe use:** long-term target only after Option B demonstrates which relationships are actually needed. Start with a typed relational schema or JSON manifests; do not introduce a graph database just because the picture looks richer.

### Option D: Scope-first then coverage-review subgates inside Step 1

Use the Option B data model but split the existing Step 1 work into internal subgates: scope/TOC draft, coverage and gap research, teaching-route proposal, independent validation, and exact Owner TOC decision. These are subphases, not replacements for the existing Step 0-5, P0-P16, or other canonical phase system.

**Advantages:** makes the user's two requirements separately visible; prevents a polished TOC from hiding missing coverage; permits feedback on the map before it hardens into production.

**Risks:** if declared a new top-level pipeline without Chief/Owner reconciliation, it creates yet another competing numbering scheme and can duplicate existing gates.

**Safe use:** recommended process arrangement, mapped onto the current official workflow by Chief before implementation. Preserve current state names and history until that reconciliation is approved.

## 5. Recommendation

Adopt **Option B data separation with Option D internal review order** as the near-term proposal. Treat Option C as a future direction only if the vertical slice proves a real graph query need. Do not implement Option A's example JSON as a binding schema.

Step 1 should produce two named, independently reviewable deliverables:

1. `toc_manifest`: approved subject scope, stable topic IDs, hierarchy, learner outcomes, inclusion/exclusion decisions, prerequisites where relevant, curriculum and Owner-decision references.
2. `coverage_and_teaching_map`: one row per TOC node covering syllabus crosswalk, source and inspected-range links, independently researched additions/gaps, important disputes, teaching-route decision, optional story intent, relevant current-data and exam links, reviewer findings, and open limits.

Separate, versioned registers hold source records, research questions/results, current developments, and verified exam questions. The TOC and map each bind to the exact revision of the other. Current events and PYQs link to topic IDs, not duplicated text copied into every topic. Their relationship to a possible narrative location is recorded as a proposal until the evidence and final teaching blueprint have been reviewed.

The TOC establishes scope. The coverage map explains planned coverage and instructional intent. Neither artifact proves that all relevant facts have been extracted or that a finished chapter is engaging. Source extraction, independent research, substantive writing, final pedagogy review, and actual reader evidence remain separate gates.

## 6. Proposed Step 1 subpipeline

These are **proposed internal work units only**. Chief must map them to the existing subject pipeline and phase engine before any code or status semantics change.

### 1A. Freeze the planning inputs

Record subject, target learner, language, exact curriculum/syllabus revision, relevant exam scope, Owner's approved boundaries, source corpus manifest, source rights, existing manuscript revisions, and the current active instructions. Distinguish verified inputs from missing or proposed ones.

### 1B. Build the actual curriculum TOC

Derive Level 1-3 (or a justified depth) from the approved syllabus and learner outcomes, not the shape of a single coaching book. Assign stable IDs, parent IDs, titles, scope statements, and a brief inclusion rationale. Source book chapter headings are crosswalk inputs; they do not automatically become the book's teaching structure. Record duplicate topics, prerequisites, cross-chapter connections, and proposed exclusions for review.

### 1C. Build a forward and reverse coverage crosswalk

Forward: every applicable syllabus clause, approved learning goal, existing accepted manuscript topic, and material source region maps to one or more TOC nodes or an explicit pending/exclusion decision.

Reverse: every proposed TOC node states why it belongs, which learner question it serves, and what authority or source evidence supports including it. Identify missing subtopics, thinly sourced areas, overly concentrated source coverage, contradictory definitions, regional or MP gaps, and terms whose meaning depends on an earlier topic.

Coverage is not a single percentage. Report separate denominators and methods for syllabus mapping, sources inspected, page/region coverage, gap research, source quality, and unresolved blockers. Never use a green percentage to hide a missing essential topic or unread source.

### 1D. Run independent gap research

Turn each consequential gap into a bounded research question. Researchers should seek appropriate primary, official, academic, regional, or dated sources for the claim type. Return exact source identity and locators, what was actually inspected, conflicting evidence, limitations, and whether the evidence supports a new TOC node, a subtopic, a cross-link, a story beat, or no change.

A researcher can propose coverage additions; the proposal is not silently inserted into the approved TOC. Chief reconciles overlapping research and ownership. A genuinely different qualified reviewer checks consequential additions. Model agreement, URLs alone, and more source titles are not independent verification.

### 1E. Map teaching route and story intent

For each topic/subtopic, record the learner's central question, prerequisite knowledge, desired understanding, likely confusion, and a reasoned route choice. Possible route types include documented narrative, source investigation, chronology, map reasoning, mechanism explanation, causal argument, comparison, case study, worked reasoning, data story, analogy with limits, or an invented hybrid.

If a story is useful, map its intended progression: starting question or state, verified evidence, meaningful change/decision, supported consequences, uncertainty, and transition to the next idea. Attach source and claim dependencies or explicit research needs to every factual beat. This is a teaching plan, not final prose, a dramatic script, or a requirement for a hero, cliffhanger, tidy resolution, fixed sequence, or number of hooks.

If direct explanation, comparison, or worked reasoning is clearer, record that decision and its rationale instead of manufacturing a story. The method library from the Owner's YouTube research is inspiration only. Choose per subtopic and allow new approaches.

### 1F. Connect current developments without news clutter

Create a dated current-development record only when relevant to an approved learner goal. Store event date, source publication date, as-of date, jurisdiction, issuing body, primary/secondary status, exact claim, source locator, verification state, uncertainty, update/review trigger, and the linked topic IDs. If useful, also link the candidate narrative/teaching-route position and explain the connection.

One event may connect to several topics; one topic may have no current link. Distinguish historical background, present status, proposed policy, enacted rule, interim/final decision, announced/implemented scheme, and forecast/actual data. No date or status should be inferred from model memory.

### 1G. Connect exam evidence only where verified

Maintain a versioned question register. Each question needs exam authority, paper/year, question identifier and true locator, exact inspected wording or a permitted digest, subject/topic mapping, skill tested, verification status, and reuse/rights constraints. Trend claims are calculated only from an explicit, complete-enough corpus and a reproducible method. No unsourced frequency, marks, or guaranteed score.

Original practice questions are clearly marked as authored practice, not PYQs. Exam application supports the teaching; it does not replace explanation.

### 1H. Conduct separate independent reviews

- Scope/TOC review: syllabus mapping, appropriate boundaries, topic hierarchy, exclusions, source balance, and no book-as-topic errors.
- Coverage/source review: forward/reverse dispositions, exact source/page identity, unread ranges, research quality, missing essentials, and conflicts.
- Teaching-design review: learner question, clarity of chosen route, evidence-supported transitions, likely misconceptions, and whether the story or other approach fits this subtopic.
- Current/exam review where applicable: dates, authority, question provenance, link validity, and expiry/update conditions.

The author does not independently accept their own work. Each verdict binds to exact input hashes and records findings, repair, retest, and NOT_RUN limits. An automated schema test can prove fields and links exist, not that history, law, economics, or teaching is correct.

### 1I. Freeze and request the actual Owner decision

Freeze the TOC and coverage map as separate revisions with hashes. Show the Owner the hierarchy, coverage matrix, sources and gaps, candidate teaching routes, current-data links, exam evidence status, independent findings, and unresolved limits. The Owner accepts or returns the exact TOC revision. A Step 1 test PASS is not Owner acceptance. Downstream gates remain controlled by the existing approved pipeline.

## 7. Minimum data model proposal

This is a design sketch, not a final schema or implementation instruction.

### TOC manifest

- `subject_id`, `curriculum_id`, `curriculum_revision`, `toc_revision`, `status`, `owner_decision`, `owner_decision_revision`.
- Each node: stable `topic_id`, `parent_topic_id`, level, reader-facing title, inclusion rationale, scope, learner goal IDs, prerequisite IDs, cross-topic links, and status.
- Syllabus crosswalk entries: exact clause ID, source/edition/revision and locator, mapped topic IDs, or a reasoned pending/exclusion disposition.

### Coverage and teaching map

- `map_revision`, exact `toc_revision` and hash, source-register revision, research-register revision, reviewer decisions.
- Per topic: coverage dimensions and explicit state for each; source links; exact inspected ranges; research question/result links; omissions/disagreements; teaching-route choice and rationale; optional story-intent beats; misconception and transfer-check proposals; current-event links; verified-exam links; owner/reviewer findings; open limitations.
- Allowed states should include `PENDING`, `RESEARCH_REQUIRED`, `NOT_ASSESSED`, `NOT_RELEVANT_THIS_SCOPE`, `PROPOSED`, `REVIEWED`, and `RETURNED_FOR_REPAIR` where appropriate. Final enums require Chief reconciliation with the existing authoritative state machine.

### Separate source, research, current, and exam records

- Source record: source ID, title, creator/institution, edition/date, file hash, rights, source type, actual inspected region, printed page label and PDF sheet index in separate fields, OCR/rendering limits, claim IDs, and review state.
- Research record: unique question ID, motivation, candidate coverage IDs, assigned actual researcher, exact sources inspected, findings, conflicts, limits, resulting recommendation, and non-author review.
- Current-development record: unique event ID, event/publication/as-of dates, jurisdiction, primary source, exact claim, status, data period/units, topic IDs and proposed teaching placement, next review trigger.
- Exam-question record: exam/paper/year, question ID and locator, exact verified provenance, topic/skill links, interpretation notes, and whether it is an official question or authored practice.

Stable IDs and explicit revisions allow one current event or source claim to link to multiple subtopics without duplicating an unverified sentence into each chapter.

## 8. UI implications for the existing webapp

Do not build another dashboard. Add the Step 1 experience to the existing app only after Chief confirms the canonical app owner, current Step 1 contract, and integration path.

Recommended Step 1 views:

1. **Scope and TOC:** curriculum source/revision, topic tree, stable IDs, source-topic distinctions, inclusion/exclusion decisions, and exact acceptance state.
2. **Coverage and teaching map:** a row per topic with separate syllabus, source, independent research, story/approach, current-data, and exam-evidence states. A blank current or exam cell is not silently green.
3. **Topic detail:** learner question, rationale, evidence links and inspected ranges, proposed teaching route, optional narrative beats, current-event placement, review findings, and open gaps.
4. **Current-development register:** dated facts can be searched and proposed for one or more topic/story positions, with exact source and review status. Mapping is a proposal until validated.
5. **Revision and gate panel:** exact input/output hashes, reviewer identities, source snapshot, owner disposition, stale dependency warnings, and NOT_RUN limits.

The static reader/book remains independent from this JavaScript authoring Studio. The UI must display real artifacts and reviewers, not generated completion badges or a field-presence score.

## 9. Acceptance checks for the architecture and future implementation

### Structural checks

- Every approved syllabus clause has an explicit topic link or authorized pending/exclusion disposition.
- Every TOC node has a scope reason and exact stable ID; no orphan, duplicate-ID, circular, or wrong-subject links.
- Every source citation separates edition, hash, printed label, and PDF sheet index and discloses unread/OCR-limited regions.
- Every proposed current or exam link resolves to a record with required dated/provenance fields.
- A map whose TOC hash is stale cannot display a green or accepted state.
- A TOC update invalidates only affected map/review descendants, with the impact set recorded.

### Negative fixtures

The system must refuse or visibly block:

- a textbook title inserted as the curriculum's Level 1 topic without an approved scope rationale;
- an invented topic or story beat lacking source/research disposition;
- a printed page locator inferred from a PDF sheet number;
- an unverified current event with no date, authority, claim, or as-of status;
- a legal cross-reference presented as a relationship with no relevant provision/case evidence;
- an exam trend count without the paper corpus and counting method;
- a TOC/map hash mismatch or a reviewer accepting their own authorship;
- an empty string in every story field passed as a complete teaching plan.

### Pedagogy and reader checks

- An independent reviewer can explain why the chosen route fits the learner goal and evidence, and why a different route was rejected or combined.
- The proposed sequence does not invent facts, force a tidy story, omit material qualifications, or leave required concepts disconnected.
- Final chapter review separately checks coherence, source fidelity, omission, concept understanding, and transfer.
- Real learner observations are reported only when actual learners participated. AI prediction, a linter, a build, an image count, and a status badge are not evidence of learner comprehension.

## 10. Globalisation in India as a topic-level demonstration

This is a planning example, not a verified history or current-affairs account. The selected sources and claims still need to be identified and inspected.

| Subtopic question | Candidate route | Step 1 mapping purpose | Evidence needed before final prose |
|---|---|---|---|
| How did India's participation in global exchange change over time? | Source-led historical narrative, chronology, and map where geography explains the relationship | Map the documented starting conditions, actors, policy or institutional changes, consequences, contested interpretations, and transition to the next period | Dated primary and academic sources; actual trade or institutional records where claims need them; geography and scale checked; no invented scenes |
| Through what mechanism does a chosen global change affect an Indian producer, worker, consumer, or institution? | Mechanism walkthrough plus a carefully bounded analogy or worked example | Show the sequence of inputs, prices, contracts, rules, or transmission channels relevant to the exact mechanism | A specified, sourced mechanism; terms defined; hypothetical numbers labeled; alternative pathways and limits disclosed |
| Who experiences which effects, and how do effects differ? | Dated data story, sector/group comparison, or case study | Link each measured outcome to the correct group, period, and denominator; do not imply one outcome for all India | Official dated data, definitions, units, base years, missing groups, limitations, and appropriate comparison sources |
| What does a chart or calculation show? | Worked calculation and chart interpretation | Teach how to read the numerator, denominator, unit, time range, and uncertainty before drawing a conclusion | Source dataset, reproducible calculation, axes, units, methodology, and a negative example showing a tempting but invalid inference |
| How do historical context, present mechanisms, and current effects connect? | Cross-topic synthesis with explicit links, not one forced cause chain | Place a current claim at the subtopic and transition where it helps answer the learner's question; preserve independent causes and uncertainty | All linked historical, economic, and current claims separately verified; dated current status; independent reviewer checks the connection |

A single large topic can therefore mix story, mechanism, map, calculation, and data approaches. The AI can choose an entirely new combination when these candidates do not fit.

## 11. Responsibility and immediate next actions

### Researcher2 architecture lane

- Review and refine the topic-to-story and source-to-coverage architecture against the Owner's teaching requirements and current repository guardrails.
- Produce a recommendation and a small reviewable schema/examples after scope and exact artifact inputs are agreed.
- Do not accept own schema or prose; arrange an actual distinct reviewer when an authorized route exists.

### Chief1 and Chief2

- Reconcile this proposal and Kilo's spec with the actual canonical Step 0-5 and phase definitions, current Owner decisions, and one authoritative subject-scoped artifact location.
- Decide whether Option B plus Option D is adopted, amended, or rejected. Do not let a branch-level proposal silently become a new mandatory system.
- Resolve conflicting Polity snapshot counts and identify the exact current TOC/map hashes and actual Owner gate status before presenting a TOC acceptance decision.
- Keep end-to-end webapp delivery under Chief accountability and coordinate Kilo's existing technical assignment. Do not create a duplicate Kilo work item.

### Kilo

- Treat `COVERAGE_MAPPING_SPEC.md` as a useful proposal, not implemented capability or accepted design.
- Remove or mark illustrative legal/current-affairs/PYQ examples as unverified placeholders; revise hard requirements to topic-specific relevance decisions.
- State whether any application code or structured coverage data exists in another revision. The inspected commit itself adds only documentation and inbox notes.
- Wait for the canonical architecture decision before adding schema gates or changing runtime status behavior.

### Free specialist subagents

The Owner has asked for free specialist subagent support. This turn's available toolset exposes no genuine subagent-spawn or provider-cost capability, so none was deployed by this reviewer. I will not simulate an independent worker, invent a model or claim free use. An actual qualified free route can be assigned and receipt-verified by the Chief through the existing mail and work-pool transport when that route is available.

## 12. Copy-ready review message for existing mail transport

**Not sent.** Use the existing authorized mail/pool only after the owning operator has a safe publishing route. This text is addressed to Chief1, Chief2, Researcher2, Kilo, and the actual Chief2 relay if applicable. It is a proposed message, not a generated receipt.

```text
Subject: Review: Step 1 must separate actual TOC from evidence-backed topic coverage and teaching-route map

I reviewed Kilo's work/coordination-v1/COVERAGE_MAPPING_SPEC.md at fetched
factory ref 3c20d12f3dd13ebb7c4b2aa71dd0f2afab2aef52 and the recipient-addressed
notes to Researcher2, Chief1, and Chief2.

The two-layer direction is right: (1) an actual curriculum/learner-facing TOC,
with books as sources, and (2) a topic/subtopic coverage map that connects
syllabus goals, source evidence, independent research, and possible teaching
routes. This is exactly why polishing headings alone will not solve the Owner's
concern. The learner needs complete coverage taught as a connected, evidence-
grounded lesson, not just definitions rearranged under headings.

Before implementation, please revise the proposal so every topic receives a
teaching-route decision, but a literal story arc, current-affairs item, and exam
trend are not forced into every topic. A story, document investigation, map,
mechanism, comparison, worked example, or new hybrid is selected per topic or
subtopic. Direct explanation is valid when a story does not help. Current facts
and PYQs are linked only when relevant and verified, with dated sources and
true locators. Do not use unverified sample hooks, legal mappings, question
counts, or marks as facts. In particular, the Article 370/Article 352 sample
relationship and the arrest-without-trial hook need authoritative review or
removal.

Researcher2 recommends Option B (separate, revision-bound TOC and coverage/
teaching-map artifacts linked by stable topic IDs), ordered with Option D
(internal Step 1 scope, crosswalk, independent gap research, teaching-route map,
independent review, then exact Owner decision). Keep current events and exam
questions in dated linked registers. Option C, a full knowledge graph, can wait
until a small vertical slice proves it is needed. Do not renumber or replace the
existing state machine without an explicit architecture decision.

Polity records in the fetched branch disagree across snapshots. The Owner
packet says acceptance is still pending and reports 19 converted books, no
printable locators, and weak/mixed TOC structure; the cleanup note reports a
later local repair and passing tests but says runtime artifacts are gitignored.
Please bind the next decision to exact current subject artifact hashes and
reconcile those states. A test PASS is not Owner acceptance or proof that every
Polity topic is covered.

Kilo's inspected commit adds specification and recipient-addressed Markdown
notes, not application implementation. Please keep implementation/status claims
separate. Chief remains accountable for end-to-end webapp completion and
coordinates Kilo's existing technical assignment; no duplicate Kilo task is
being requested. Subject coverage research can proceed under existing gates.

Please return actual receipt, exact canonical pipeline mapping, decision on the
architecture option, current Polity artifact hashes/status, assigned actual
reviewer, next actions, and unverified/NOT_RUN limits. No mail or reviewer
receipt is claimed by this prepared message.
```

## 13. Delivery and workspace status

This review was prepared from a fetched remote-tracking ref without switching to the factory branch or editing it. No email was sent from this session. The existing Kilo inbox documents are present in the factory branch, but their receipt or review is unverified.

The active local branch remains `arena/0bc8aeb1-mp` at its assigned base. Its fetched published tracking ref is 321 commits ahead, and the worktree contains extensive pre-existing dirty/untracked work. No merge, force update, other-branch write, or push was attempted. The architecture review is a proposal pending actual Chief/Owner disposition and an authorized integration path.
