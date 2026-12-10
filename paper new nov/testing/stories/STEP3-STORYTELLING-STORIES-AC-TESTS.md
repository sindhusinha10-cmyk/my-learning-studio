# Step 3 storytelling user stories, acceptance criteria and test mapping

Status: AUTHOR DRAFT written by the coordinating session for Owner review. Authoring is not validation. This file adds storytelling-specific stories on top of the existing `STEP3-STORIES-AC-TESTS.md` and does not replace it. It does not create or modify any executable code; it maps stories and criteria to checkers that exist today and marks the rest honestly as TEST_PENDING.

Sources:
- `mppsc new nov/testing/stories/STORYTELLING-STYLE-AC-SPEC.md` (the AC-STORY-xx criteria this file executes against)
- `work/factory/manuals/teaching-style/HISTORY-TEACHING-STYLE-MASTER-SPEC.md` (Section 10 protocol)
- `work/factory/manuals/teaching-style/BOOKSTAWA-TEACHING-METHODOLOGY.md` (frames and cognitive invariants)
- `work/factory/manuals/teaching-style/HISTORY-TEACHING-STYLE-GUIDE.md` and `MASTER-QUESTION-AND-PLACEMENT-REGISTER.md`
- `mppsc new nov/testing/USE-CASES-AND-TEST-CASES.md` (Section 2 measurable checks)

Existing executables referenced (all inspected before this mapping was written):
- `step3/checkers/section_10.py` (`check_section_10`, rules X-01 to X-06)
- `step3/checkers/current_facts.py` (`check_current_facts`)
- `step3/checkers/mp_coverage.py` (`check_mp_coverage`)
- `step3/checkers/missing_facts.py` (`check_missing_facts`)
- `step3/checkers/image_provenance.py` (`check_image_provenance`)
- `step3/checkers/run_all.py` (`run_all_checkers`, aggregate)
- `step3/explanation_scorer.py` (`score_explanation`, `score_teaching_style`)
- `step3/writer.py` (`_wrap_svg_with_story`, `_ensure_svg_accessibility`, `_render_exam_companion_file`, `_has_exam_companion_section`)
- `step3/tests/test_story_acceptance_s3.py` (TC-S3-01 to TC-S3-12), `test_checkers.py`, `test_explanation_scorer.py`

Verdict vocabulary: `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `PENDING`. Existing means an executable today enforces part of the criterion on the code shapes described. TEST_PENDING means no executable enforces it yet and a new test must be written. A checker that only covers one half of a criterion is marked PARTIAL, never PASS.

## 1. User stories

- US-STORY-01: As the Owner (author of the teaching style), I want every Step 3 chapter to open with a real historical stakes hook so that no chapter can regress into a dry textbook summary without a test failing.
- US-STORY-02: As a learner, I want each chapter to flow through backstory, turning point and mechanism, consequences and contested accounts in that order so that I understand why things happened, not just what happened.
- US-STORY-03: As a learner, I want every diagram to carry its short story directly underneath it so that the visual and the narrative reinforce each other.
- US-STORY-04: As the Owner, I want every modern or current-affairs reference dated with an as-of marker and separated from the historical narrative so that past fact and present claim never blur.
- US-STORY-05: As the Owner, I want zero invented dialogue, scenes or motives, enforced by source-ledger matching, so that narrative fluency never buys fabricated evidence.
- US-STORY-06: As a learner, I want the banned phase templates and their renamed clones absent from every accepted chapter so that teaching stays free-form and non-robotic.
- US-STORY-07: As an MPPSC aspirant in Madhya Pradesh, I want MP and Central Provinces perspectives woven into the national narrative so that regional history is part of the story, not an afterthought box.
- US-STORY-08: As a validator, I want one binary verdict per storytelling criterion, with the manual section cited, so that my acceptance review is reproducible and I never judge on taste alone.
- US-STORY-09: As the Owner, I want the explanation to clear the four-part 90 percent gate (coverage, current affairs, way-of-answer and explanation quality, visual and image and zero-dash) so that style enforcement is measured, not argued.
- US-STORY-10: As a reader, I want the story uninterrupted and all practice material in the separate exam companion so that reading and revision serve different minds.
- US-STORY-11: As the Owner, I want deep-dive content expectations for named Modern History subtopics (1857, Congress formation, Swadeshi, Quit India, Partition) so that authoring briefs per topic are checkable.

## 2. Acceptance criteria and test mapping

| Story | AC ids enforced | Requirement (short) | Existing executable coverage | Test status |
| :--- | :--- | :--- | :--- | :--- |
| US-STORY-01 | AC-STORY-01 | Stakes hook opening | `section_10.py` X-02 (curiosity marker in first 800 chars) | PARTIAL; concrete-anchor half TEST_PENDING (TC-STORY-01b) |
| US-STORY-02 | AC-STORY-02, AC-STORY-17 | Documentary order, causal threading | `explanation_scorer.score_teaching_style` (presence, not order); `section_10.py` X-03 (markers exist) | PARTIAL; ordered-position and per-date causal assertions TEST_PENDING (TC-STORY-02, TC-STORY-17) |
| US-STORY-03 | AC-STORY-04, AC-STORY-12 | Story under every SVG; SVG quality | `section_10.py` X-04; `writer.py` `_wrap_svg_with_story`, `_ensure_svg_accessibility`; `test_tc_s3_02`, `test_tc_s3_08` | EXISTING for story placement and title/desc; 12px floor and rendered overlap NOT_RUN (AMB-3) |
| US-STORY-04 | AC-STORY-05 | Dated current affairs, separated | `current_facts.py` (as-of flagging) | PARTIAL; narrative-separation half TEST_PENDING (TC-STORY-05b) |
| US-STORY-05 | AC-STORY-06 | No invented facts or dialogue | None verifies quotes against the source ledger; `missing_facts.py` checks fields only | TEST_PENDING (TC-STORY-06); honestly recorded as the largest enforcement gap |
| US-STORY-06 | AC-STORY-07 | Banned templates absent | `test_tc_s3_04` scans writer source only | PARTIAL; rendered-HTML scan and renamed-clone judgment TEST_PENDING / manual reviewer question (AMB-4) |
| US-STORY-07 | AC-STORY-08 | MP depth woven in | `mp_coverage.py` (keyword anywhere in text) | PARTIAL; woven-naturally position half TEST_PENDING (AMB-6) |
| US-STORY-08 | all | Binary verdict with manual citation | This spec file plus the per-AC Manual section column | EXISTING as document; no code needed for the citation itself |
| US-STORY-09 | AC-STORY-14 | Four-part 90 percent gate | `explanation_scorer.score_explanation`, `run_all.py`, `current_facts.py` supply the parts | PARTIAL; the aggregated four-part pass/fail verdict TEST_PENDING (TC-STORY-14) |
| US-STORY-10 | AC-STORY-10 | Companion separation | `section_10.py` X-06; `writer.py` companion functions; `test_tc_s3_05`, `test_tc_s3_07` | EXISTING |
| US-STORY-11 | deep-dive rows | Per-subtopic passage requirements | None; deep-dive lives in `STORYTELLING-STYLE-AC-SPEC.md` Section 3 | TEST_PENDING as authoring-brief checks; the general ACs apply today |

## 3. Test case rows (design, honest execution status)

Each row names the intended assertion, the executable it should attach to, and its honest status. None of the TC-STORY rows has been executed as part of writing this file; the status column records what exists in the repository today.

| TC id | Type | Assertion | Existing hook | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC-STORY-01a | Negative | Chapter opening with no curiosity marker fails X-02 | `section_10.check_section_10` | EXISTING (rule X-02 already fires) |
| TC-STORY-01b | Positive | Opening contains a named dated document or actor within first 800 chars | new test | TEST_PENDING |
| TC-STORY-02a | Negative | Consequences precede backstory; order assertion fails | new test using `score_teaching_style` signal positions | TEST_PENDING |
| TC-STORY-02b | Positive | Marker order backstory, then turning, then consequence | new test | TEST_PENDING |
| TC-STORY-03 | Positive | Every SVG has a story within 1200 chars after closing tag | `section_10` X-04, `test_tc_s3_02`, `test_tc_s3_08` | EXISTING |
| TC-STORY-04 | Positive | SVG has viewBox, title, desc, no light-palette risk | `section_10` X-04 | EXISTING |
| TC-STORY-05a | Negative | Current-hint item without as-of year is flagged | `current_facts.check_current_facts` | EXISTING |
| TC-STORY-05b | Negative | Dated current-affairs item sits inside teaching body; separation fails | new test on section boundaries | TEST_PENDING |
| TC-STORY-06a | Negative | Quoted speech absent from source ledger fails AC-STORY-06 | new test against Step 2 ledger (ledger itself must exist; if no accepted ledger exists for a chapter, the test is BLOCKED, not passed) | TEST_PENDING |
| TC-STORY-06b | Negative | Chapter names fewer than two historians or primary sources fails | new test | TEST_PENDING |
| TC-STORY-07 | Negative | A banned token appears in rendered chapter HTML | new test scanning rendered output (today only writer source is scanned by `test_tc_s3_04`) | TEST_PENDING |
| TC-STORY-08 | Positive | At least one MP keyword present | `mp_coverage.check_mp_coverage` | EXISTING |
| TC-STORY-08b | Negative | MP keyword only inside an appended box; woven check fails | new test | TEST_PENDING (AMB-6) |
| TC-STORY-09 | Negative | Decorative img with generic alt fails X-05 | `section_10` X-05 | EXISTING |
| TC-STORY-10 | Negative | Em or en dash anywhere in chapter HTML or data fails X-01 | `section_10` X-01 | EXISTING |
| TC-STORY-11 | Negative | Exam companion missing or inline fails X-06 | `section_10` X-06 | EXISTING |
| TC-STORY-12 | Negative | Image spec without source, or generic alt, or unclear factual_fit fails | `image_provenance.check_image_provenance` | EXISTING (with the known repair note from `test_tc_s3_09`) |
| TC-STORY-13 | Positive | Illustration-not-evidence label and rights field present in image brief | new test on rendered brief | TEST_PENDING |
| TC-STORY-14 | Negative | Any of the four part scores below 0.90 fails the aggregate verdict | new aggregation over `run_all_checkers` plus `score_explanation` | TEST_PENDING |
| TC-STORY-15 | Negative | Isolated date with no causal marker in its sentence fails AC-STORY-17 | new test | TEST_PENDING |
| TC-STORY-16 | Negative | Undefined technical term without a decoder sentence fails AC-STORY-18 | new test | TEST_PENDING |
| TC-STORY-17 | Negative | Chapter with no map anchor in first third fails AC-STORY-15 | new test | TEST_PENDING |
| TC-STORY-18 | Positive | Deep-dive rows for named subtopics are present in the spec and cited by every authoring brief | document meta-test similar to `test_tc_s3_12` index agreement | TEST_PENDING |

## 4. Implementation questions for the author and validator (carried from the spec)

- IQ-STORY-01: Does a Step 3 chapter have a bound Step 2 source ledger that TC-STORY-06a can match quotes against? If not, that test must be recorded BLOCKED with the missing ledger named, never silently passed.
- IQ-STORY-02: Is the four-part score computed anywhere today as one aggregate verdict? Observed: the parts exist as separate executables; no aggregation with the 90 percent floor was found in `run_all.py` or the scorer.
- IQ-STORY-03: Does the current 10px small-text detector in `section_10.py` need to become 12px, or should the authored standard stay 12px and the detector stay coarse? See AMB-3 in the spec; Owner decision PENDING.
- IQ-STORY-04: Are chapters English, Hindi or bilingual? See AMB-5; this decides whether X-02 English markers are valid for X-02 on a given chapter.
- IQ-STORY-05: The renamed-clone rule ([AGENTS-3.1]) cannot be fully automated. Does the Owner accept the split of literal-token automation plus a named human or independent-reviewer judgment question, as proposed in AMB-4?

## 5. BLOCKED, NOT_RUN and limits

- The largest honest gap is AC-STORY-06 (invented facts). No existing executable can fail a chapter for fabricated dialogue or unsourced quotes. Until TC-STORY-06a and TC-STORY-06b exist and run against a real ledger, invented-fact enforcement rests entirely on the independent validator in `section_10.py` Section 10.2 gate 4 of the master spec, which is a human or reviewer act, not code.
- NOT_RUN: the 12px font floor and true rendered label overlap (no renderer output available; consistent with IQ-S3-02 in `STEP3-STORIES-AC-TESTS.md`).
- BLOCKED (in principle): any deep-dive check that requires a named MP or subtopic event must not invent the event to make a test pass; where the manuals name no specific event, the deep-dive row in the spec requires behavior, not a claim.
- Limit: this mapping proves nothing about factual accuracy, teaching quality or print quality. A chapter can pass every automated check listed here and still be historically wrong; the independent source and teaching audits in the register (`P10-A`, `P10-B`) remain the controlling human gates.
- Limit: no test in this file has been executed by the authoring session; statuses describe what exists in the repository, not fresh results.

Zero U+2013 and U+2014 characters appear in this file.