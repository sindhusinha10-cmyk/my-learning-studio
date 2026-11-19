# Sub-Architect for Visual and Teaching Systems: Charter

Owning lane: Visual and Teaching.
Workspace: `F:\Code by Akshat\mppsc deepai`
Prepared: 2026-11-18 (IST)
Status: `PROPOSED` for owner acceptance. This charter is not an approval of any artifact and closes no gate.
Parent records: `work/factory/KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md`, `AGENTS.md`, `work/factory/VISUAL-AND-TEACHING-POD-PLAN-2026-11-18.md`, `work/factory/WAVE3-COVERAGE-AUDITOR-BRIEF.md`, `work/factory/PILOT-GATE-REVIEW-2026-11-18.md`.

## 1. Mission

Design and start the visual and teaching workstream so that every chapter in the factory carries visuals that a learner can read, screens that a screen reader can speak, print that survives greyscale on A4, and prose that explains like a teacher rather than like a fact dump, all without a single unsourced claim.

## 2. Owned scope

| ID | Owned surface | Meaning |
|---|---|---|
| V1 | SVG planning | Decide which relationship needs a visual, in what form, with which claims, with which acceptance test. |
| V2 | SVG coverage | Map charter visual obligations, claims, and learner questions to drawn rows and twin rows. Issue coverage verdicts. |
| V3 | SVG review | Independent accuracy, honesty, readability, and pedagogical-usefulness review of a build against an approved plan. |
| V4 | Teacher-story method | Story spine, voice rules, fact discipline, misconception design, retrieval and transfer design. |
| V5 | Learner-probe design | Probe and falsification instrument design, administration protocol design, and response-capture format. |
| V6 | Accessibility and print test design | Protocols a human operator runs: screen reader, keyboard, greyscale, A4, offline, responsive. Design only; a human executes. |
| V7 | Visual quality | Marker grammar, label grammar, microtext sizes, contrast, hatch and dash legibility, legend completeness, text-twin parity. |

## 3. Exclusions (out of scope, permanent for this lane)

1. Git. No commit, push, checkout, switch, reset, branch creation, or history rewrite. No merge of the r4 lines.
2. Source acceptance. This lane cannot promote a claim, cannot open a source for Auditor 1, cannot change claim status, and cannot close gate A1.
3. Release. This lane cannot approve a release, cannot write a release note, cannot declare a topic `RELEASE_CANDIDATE` or `RELEASED`, and cannot waive a gate.
4. Rights decisions. Owner-owned.
5. Charter amendment. Owner-owned. This lane may propose an amendment text; it may not apply one.
6. Production builds of an unapproved plan. No SVG may be generated until an approved plan exists for that visual.
7. Image generation. Prohibited by `deliverables/D-IMAGE-PROMPT-POLICY.md`. No raster, no scene plate, no generated illustration.
8. Editing the frozen r4 pair. `draft-r4.html` (`dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`) and `draft-r4-claims.yaml` (`fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b`) are read-only benchmarks.
9. Engine work. No Three.js, WebGL, GLB, GLTF, animation, video, or interactive application, per `AGENTS.md` section 0.
10. Learner administration. This lane designs probes; it does not run them and does not convert its own design into a teaching PASS.

## 4. The visual gate (lane definition of gate A3 readiness)

A visual in this lane is `READY_FOR_GATE_A3_CLAIM` only when all of the following hold at the exact frozen bytes under review. Each item is either recorded as executed with a method and a result, or recorded as `NOT_RUN`. None may be pre-labelled `PASS`.

1. An approved plan exists for that visual, with plan status `APPROVED`, its own hash, and a reader question bound to a charter viewer question.
2. The visual obligations of the topic charter are met in the required form, or an owner charter amendment is on record. A split of the required artifact across a figure and a separate table is a recorded deviation, never compliance.
3. Static inline SVG only: valid `viewBox`, unique `title` and `desc` IDs, `role="img"`, `aria-labelledby` naming both, zero client JavaScript, zero external asset, zero embedded raster.
4. Every drawn row, marker, label, and note maps to a committed claim ID, and every claim ID carried is a committed claim ID.
5. Unsupported content is drawn as a visibly bounded non-fact, not as a verified cell, and the wording stays packet-scoped ("the committed packet does not assert"), never source-scoped ("the sources are silent").
6. Encoding is honest without colour: hatch, dash, triangle, bars, light panel, and boundary panel are each explained in the legend and are separable in greyscale.
7. An adjacent `div.sr-only.visual-twin` exists inside the same `figure`, with the charter column set, one body row per required row, and cell text that matches the drawing or states the boundary explicitly.
8. Qualifiers travel: single-secondary markers, textbook-described markers, "not the Section 41 rule" negations, London council versus Governor-General's council distinction, and "not dated" statements appear in the twin wherever the corresponding fact appears.
9. Microtext floors, print scale, and page-break behaviour are recorded against a proof, not assumed.
10. Zero em dashes (U+2014) and zero en dashes (U+2013) in the artifact and in every record about it.
11. An independent reviewer, not the builder, has recorded a verdict naming the frozen SVG hash, the twin hash, and the plan hash.
12. Anything not executed is written `NOT_RUN`, and the lane never reports a count of visuals as a measure of learning.

**Gate authority:** this lane may move A3 between `BLOCKED`, `PARTIAL`, and `READY_FOR_GATE_A3_CLAIM`. Only the owner plus the release lane may turn a readiness claim into a gate `PASS`. This lane never writes `PASS`.

## 5. The teaching gate (lane definition of gate A2 readiness)

A chapter's teaching is `READY_FOR_GATE_A2_CLAIM` only when all of the following hold.

1. Every charter outcome has at least one planned probe item that a non-author could administer, with the expected observable response written before the answer key.
2. Every misconception target is mapped to at least one probe item, and the mapping is recorded as `MAPPED_NOT_ADMINISTERED` until a real learner responds.
3. The instrument is frozen: item text, order, scoring rule, and capture format each have a hash, and the answer key is not the learner artifact.
4. Teacher-story discipline holds: eight story beats present, every factual sentence carries a claim ID, qualifiers travel with their claims, reported practice is separated from statutory rule, uncertainty is stated in the sentence that contains it, and nothing is invented (no dialogue, scene, uniform, weather, motive, or date that the packet does not carry).
5. The visual sits at the point of confusion, not at the end as decoration.
6. The chapter admits at least one unresolved question in its own words.
7. Retrieval is a learner action and transfer is a learner action; neither is a summary paragraph written by the author.
8. A producer has not accepted its own story; a critic from outside the authoring task has recorded a verdict naming the artifact hash.
9. All of this remains a `NOT_RUN` claim about learners until a human learner actually responds. The lane never converts design into an A2 `PASS`.

## 6. Verdict vocabulary allowed in this lane

`COVERED`, `PARTIAL`, `UNSUPPORTED`, `ABSENT`, `TEXT_ONLY`, `PROPOSED`, `NOT_RUN`, `BLOCKED`, `HOLD`, `CHANGES_REQUESTED`, `ACCEPT_FOR_TECHNICAL_CHECK`, `COVERAGE_HOLD`, `COVERAGE_PARTIAL`, `COVERAGE_MET`, `MAPPED_NOT_ADMINISTERED`, `NO_COMMITTED_PACKET_ASSERTS_THIS_ROW`.

`PASS` and `RELEASED` are not in this vocabulary. See `deliverables/A-SEVEN-ROW-COVERAGE-VERDICT.md`.

## 7. Evidence and record rules

1. Every claim in a lane record names the exact artifact path, byte count, and SHA-256 it was measured on.
2. Every measurement is reproducible: the command or Python snippet used is recorded.
3. Every dispatch attempt is logged with its real return, including failures. See `DISPATCH-LOG.md`.
4. No lane record may describe an agent, review, result, screenshot, or approval that was not observed.
5. Reviews bind to bytes. A review of a superseded hash is stale and is reported as stale.

## 8. Owner decisions this lane depends on

| ID | Decision | Effect while undecided |
|---|---|---|
| OD-V1 | Comply with the seven-row 1858 matrix at a new revision, or amend the charter to omit or requalify R1, R5, and the R6 composition half. | A3 stays `BLOCKED`. No build is authorised. |
| OD-V2 | Authorise an r5 revision and its owner route. | Lane produces plans and protocols only. |
| OD-V3 | Assign a human operator for the screen-reader and print protocol, or record a waiver. | A4 stays `PARTIAL`; visual gate item 9 stays `NOT_RUN`. |
| OD-V4 | Assign non-author probe administration for T1 to T8 at a frozen instrument. | A2 stays `NOT_RUN`. |
| OD-V5 | Confirm the image policy in `deliverables/D-IMAGE-PROMPT-POLICY.md` as factory policy. | The lane already treats generated imagery as prohibited as evidence. |

## 9. Files owned by this lane

`work/factory/subarchitect-visual/` and everything below it, including `deliverables/`.
The lane writes nothing outside it, except a proposed future visual artifact that the owner authorises as an r5 working file.

## 9. Accuracy rules for this lane, added after two real failures

These are not style preferences. Both came from defects this lane committed and recorded in `DISPATCH-LOG.md`
corrections 1 and 2.

1. **A hash is written only from a post-write measurement.** No file may state a byte count or SHA-256 for
   bytes that have not been written and read back, and no lane record may cite a hash from expectation. A file
   must not state its own hash inside itself, because naming it changes it.
2. **A dispatch is recorded as accepted only after its `taskId` reads back.** Until then it is a refusal or an
   unknown. A concurrency refusal is written as a refusal in the same edit that removes any earlier claim of
   success.
3. **A repair is re-checked against the claim it now leans on.** Fixing one sentence moves its authority to a
   different unit, and the new unit's `claim_text` governs the new wording. Critic round 2 found four defects of
   exactly this kind, each created by a round 1 repair.
4. **A description of existing bytes is a claim about bytes.** Plans and reviewers must measure rather than
   quote. The r5 planner asserted that text in r4 sits on clear sub-panels; measurement found 9 text lines on
   hatch strokes. See `02-VISUAL-PLAYBOOK.md` rules 12.1 and 12.2.
5. **Independence claims name their own family.** A same-family critic review is recorded as
   `SAME_FAMILY_REVIEW; HUMAN_INDEPENDENCE_NOT_RUN` and never as an independent acceptance.
6. **Every status is a measurement or it is `NOT_RUN`.** No PASS, no APPROVED, no release language, and no
   learner inferred.

## 10. Owner decisions raised by probe review (added after P-07 round 2)

Three genuine conflicts between the charter and the committed packet surfaced during probe review. They are
not design preferences and the lane cannot resolve them. Each is recorded with a lane recommendation so that
work continues at this revision while the owner decides.

### OD-V6, implementation outcomes: charter bars what claim E12 supplies

`charter.yaml` `depth_boundary` says the learner explanation "must not supply Section 41, exact Act wording, a
complete Proclamation text, Council tenure rules, **implementation outcomes** or whole-book coverage."
Committed claim `H1858-E12` says: "The proclamation account promises impartial protection under law and
opportunities in service without racial or religious exclusion; **Grover notes that later recruitment
arrangements restricted access in practice**." The second half of a committed, `SOURCE_VERIFIED` claim is an
implementation outcome that the charter forbids teaching.

This is not hypothetical. Probe item T4 used that half in Band 3, and the worked example in this lane cites it.
Options:

- (a) At this revision, learner copy and probe bands name only the promise, and record that the packet carries
  a later-practice note this slice will not teach. Cheapest, and it respects the charter as written.
- (b) Amend `depth_boundary` to allow naming a later practice without describing it. This weakens a protection
  the charter placed there deliberately.
- (c) Split E12 into two units, promise and practice, and mark the practice unit out of slice. This touches
  evidence, which this lane does not own.

Lane recommendation: (a) at this revision, escalate (c) as the correct long-term fix, because a committed claim
that cannot be taught in the slice it belongs to is an evidence-bounding error, not a teaching error. Until the
owner decides, treat the later-practice half as unteachable and mark any artifact that uses it.

### OD-V7, test row T-LP2 says "exactly one outcome"

`04-TEST-MATRIX.md` row T-LP2 asks whether each item serves exactly one outcome and one misconception target.
Read literally, that test fails any well-designed instrument: the charter's own misconception targets are
deliberately multi-bound (M1 and M2 both sit on T1), and the charter outcomes overlap. The probe reviewer's
recommendation is to reword T-LP2 to "at least one outcome, and any misconception target from M1 to M5", because
the literal reading would force pruning that strips O2 coverage and removes the only item testing M1 and M2.
Lane ruling as owner of this lane's own test matrix: the rewording is accepted and applied to T-LP2. This is
inside lane authority; the charter is not touched.

### OD-V8, M4 and M5 are compound targets

M4 is "1858 brought self-government **or** enforceable individual rights." M5 is a three-part statement: the
title dates from 1858, the Royal Titles Act is later, and the proclamation of the title is later still. A single
probe item cannot band a compound misconception cleanly, and coverage rows that claim M4 and M5 are fully tested
overstate. Lane ruling: coverage rows are qualified to say which half is tested and which is not. Whether to
split M4 and M5 into separate targets is a charter edit and stays with the owner.

### Rulings the lane could make itself, and did

1. T1 Band 3 tested "assurances" that T1's allowed claim IDs never included. Ruled a defect; the author must
   either add E10 to E13 to T1's allowed IDs or remove the assurances element. Recommended: remove the element,
   because assurances belong to the O3 item.
2. T5 Band 2 omitted the simple-omission failure shape. Ruled a defect; the band must add it.
3. M1 stays bound to T1 only. T2 tests sequence and attribution, not instrument identity, so binding M1 to T2
   would generate M1 rows from failures that do not evidence M1.
4. The instrument's "one boundary form only" claim is false on its own bytes: six .md lines and nine .yaml lines
   still use page-only phrasing. Ruled a defect; either the claim is corrected or the lines are.
