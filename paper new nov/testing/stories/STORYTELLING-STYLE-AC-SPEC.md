# Storytelling Style Acceptance Criteria Specification (Step 3 chapters)

Status: AUTHOR DRAFT for Owner review. This document is an acceptance-criteria specification, not chapter content and not a validation verdict. A validator applies it to any Step 3 chapter revision; a `PASS` on one criterion is a check on one revision, never a chapter acceptance and never an Owner gate.

Sources read in full before authoring (paths relative to the repository root):
- `work/factory/manuals/teaching-style/HISTORY-TEACHING-STYLE-MASTER-SPEC.md` (primary; Section 10 Implementor and Validator Protocol read at both locations, and Section 7 Master System Prompt, Section 8 QC checklist, Section 9 style worked examples)
- `work/factory/manuals/teaching-style/BOOKSTAWA-TEACHING-METHODOLOGY.md` (Section 1 source audit, Section 5 worked Modern History examples, Section 6 multi-book routing matrix, Section 7 non-limiting protocol and cognitive invariants)
- `work/factory/manuals/teaching-style/HISTORY-TEACHING-STYLE-GUIDE.md` (quick reference pattern and guardrails)
- `work/factory/manuals/teaching-style/MASTER-QUESTION-AND-PLACEMENT-REGISTER.md` (Sections 4 and 5: where each Step 3 question lives and who owns it)
- `mppsc new nov/prompts/DEEPAI-USER-STORIES-AC-AND-TESTCASES-PROMPT.md` (Section 0.6 required domain skills)
- `mppsc new nov/testing/USE-CASES-AND-TEST-CASES.md` (Section 2 measurable checks already indexed)

Existing executables inspected so the "existing check" column below is honest:
- `mppsc new nov/step3/checkers/section_10.py` (rules X-01 no-dash, X-02 curiosity opening, X-03 flow, X-04 SVG, X-05 image, X-06 exam companion)
- `mppsc new nov/step3/checkers/current_facts.py`, `mp_coverage.py`, `missing_facts.py`, `image_provenance.py`, `run_all.py`
- `mppsc new nov/step3/explanation_scorer.py` (dimensions: conceptual clarity, causal depth, learner-question coverage, SVG accuracy, image captioning, teaching-style adherence)
- `mppsc new nov/step3/writer.py` (`_wrap_svg_with_story`, `_ensure_svg_accessibility`, `_render_exam_companion_file`, `_has_exam_companion_section`)

Verdict vocabulary is the repository standard: `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `PENDING`. Every criterion below carries: a stable AC id, the requirement in the Owner's terms, a BINARY measurable check, the manual section it comes from, the existing checker (or `TEST_PENDING`), and a NEGATIVE case.

## 1. Acronyms and manual shorthand

Short tags used in the "Manual section" column:
- [MASTER-S7] `HISTORY-TEACHING-STYLE-MASTER-SPEC.md` Section 7, Copy-Paste Master System Prompt (mandatory writing rules 1 to 9)
- [MASTER-S8] same file, Section 8, 12-Point Editorial Quality-Control Checklist
- [MASTER-S9] same file, Section 9, worked style examples (Travancore 1947, Swaraj vs Purna Swaraj, Salt Movement brief)
- [MASTER-S10] same file, Section 10, Implementor and Validator Protocol (10.1 author questions, 10.2 validator gates)
- [BOOKSTAWA-S1] `BOOKSTAWA-TEACHING-METHODOLOGY.md` Section 1, source audit of the five videos
- [BOOKSTAWA-S5] same file, Section 5, worked Modern History examples
- [BOOKSTAWA-S6] same file, Section 6, multi-book routing matrix
- [BOOKSTAWA-S7] same file, Section 7, non-limiting AI authoring protocol and cognitive invariants
- [GUIDE-S2], [GUIDE-S3], [GUIDE-S4], [GUIDE-S5], [GUIDE-S6] `HISTORY-TEACHING-STYLE-GUIDE.md` core pattern items 2 to 6 and guardrails
- [REGISTER-S4], [REGISTER-S5] `MASTER-QUESTION-AND-PLACEMENT-REGISTER.md` Steps 3 and 4-5 rows
- [AGENTS-3.1], [AGENTS-3.2], [AGENTS-3.3] root `AGENTS.md` sections as cited inside the manuals
- [UC-2.x] `mppsc new nov/testing/USE-CASES-AND-TEST-CASES.md` Section 2 domain-skill tables

## 2. Acceptance criteria

### AC-STORY-01: Opening hook with real historical stakes

- Requirement (Owner's terms): Never open a chapter with a textbook definition or a dry date list. Open with a real historical tension, contradiction or puzzle: a vivid ground-level scene or a dated primary-source document, plus the central paradox and 2 to 3 curiosity-gap questions the chapter will answer.
- Binary check: In the first 800 characters of visible chapter text, a question or a curiosity marker (the rule X-02 marker set in `section_10.py`) is present, AND at least one concrete named anchor appears in that opening (a dated document, a named place, or a named actor). Both true = PASS.
- Manual section: [MASTER-S10] 10.1 Q1 Curiosity and Stakes; [MASTER-S7] rule 1 Triple-Hook Opening; [MASTER-S8] items 1 and 2; [GUIDE-S2] item 1; [REGISTER-S4] Core Question 1.
- Existing check: PARTIAL. `section_10.py` X-02 asserts the curiosity marker only; the concrete-anchor half is TEST_PENDING.
- Negative case: A chapter opening with "The Revolt of 1857 was a major anti-British uprising in India. In this chapter we will study its causes, events and consequences." No tension, no question, no concrete stake. X-02 fails it today; a chapter that hides the dry opening under a decorative heading "Introduction" still fails because the marker set is matched on visible text.

### AC-STORY-02: Documentary flow order (stakes, backstory, turning point and mechanism, consequences, contested accounts)

- Requirement: The narrative moves through Backstory (pressures that built up) then Turning Point and Mechanism (how it unfolded, who acted, what institutions or laws) then Consequences and Ripples, then Contested Accounts and Qualifications. Causal language links each stage to the next.
- Binary check: The ordered marker sets of `explanation_scorer.score_teaching_style` (backstory/context, turning/mechanism, consequence/impact, myth/qualification) all fire in the chapter text, and the character position of the backstory marker is earlier than the turning marker and the turning marker earlier than the consequence marker. All true = PASS.
- Manual section: [GUIDE-S2] item 2 Narrative-Driven Documentary Flow; [MASTER-S10] 10.1 Q2 Backstory and Causality; [BOOKSTAWA-S7] invariant Zero Isolated Dates; [REGISTER-S4] Core Question 2.
- Existing check: PARTIAL. `explanation_scorer.score_teaching_style` scores presence of all six patterns (threshold 5 of 6) but does not assert their ORDER; `section_10.py` X-03 asserts causal and narrative markers exist without order. The ordered-position assertion is TEST_PENDING.
- Negative case: Consequences narrated first ("The revolt failed and led to direct Crown rule"), then a flashback to causes, with no causal connective between them. Presence passes, order fails.

### AC-STORY-03: Frame clarity (one core idea per frame, before, change, after)

- Requirement: Complex change is broken into clear beats (1 core idea + 1 concrete anchor + 1 causal link) and institutional change is shown as a Before, Change, After frame (for example a Bookstawa diff between two Acts or two states of an institution).
- Binary check: (a) `section_10.py` reports `heading_count >= 2` and `section_count >= 2` for the chapter structure; (b) each comparison figure carries a declared before-state, shift-year and after-state in its caption or story text (structural fields or caption tokens). Both true = PASS.
- Manual section: [BOOKSTAWA-S1] frame-based teaching mechanics (one visual idea per frame, 3-tier buckets); [BOOKSTAWA-S5] Before, Change, After dyarchy diff and voting-math frames; [BOOKSTAWA-S7] Zero Wall-of-Text Fatigue.
- Existing check: PARTIAL. `section_10.py` X-03 counts sections and headings; the before/change/after frame assertion on figure captions is TEST_PENDING.
- Negative case: A six-page undifferentiated paragraph comparing the Regulating Act 1773 with Pitt's India Act 1784 with no frame, no comparison figure and no stated shift. Also negative: a "Before" panel and an "After" panel with no arrow, no shift year and no explanation of what changed.

### AC-STORY-04: Story directly underneath every SVG

- Requirement: Every inline SVG has a short, engaging story or explanation directly underneath it, in document order, never above it and never in another section.
- Binary check: For each `<svg>` element, a story marker (the `STORY_MARKERS` set) or a `<figcaption>` occurs within the 1200 characters following the closing `</svg>` tag. All SVGs satisfy this = PASS.
- Manual section: [MASTER-S10] 10.1 Q3 and 10.2 gate 2; [MASTER-S7] mandatory visual rule 2; [BOOKSTAWA-S7] Visual Justification invariant; [UC-2.3].
- Existing check: YES. `section_10.py` X-04 (`_svg_has_nearby_story`), plus `writer.py` `_wrap_svg_with_story` and the test `test_tc_s3_02` / `test_tc_s3_08` in `step3/tests/test_story_acceptance_s3.py`.
- Negative case: A timeline SVG placed at the end of a section while its explanatory paragraph sits at the top of the next section, or a bare figure with no story text at all.

### AC-STORY-05: Dated current-affairs separation

- Requirement: Every modern or current-affairs reference carries an explicit `as-of` date and is separated from the historical narrative; no present-tense claim sits inside the historical body as if it were past fact.
- Binary check: (a) every text item containing a current-affairs hint (current, now, today, latest, currently, recent, as of) also contains the literal `as of <year>` pattern; (b) all such items are located inside the exam companion or a declared bridge block, outside the teaching body sections. Both true = PASS.
- Manual section: [GUIDE-S3] item 3 Connect Past to Present (dated and separated); [DEEPAI prompt] Section 0.6 skill 1 (explicitly dated `as-of` bridges); [UC-2.1].
- Existing check: PARTIAL. `current_facts.py` asserts (a): items with a current hint and no `as of <year>` are flagged. Part (b), the separation-from-narrative assertion, is TEST_PENDING.
- Negative case: A sentence in the 1857 chapter body reading "Today, Madhya Pradesh remembers..." with no `as-of` date and no separation from the historical narrative. The undated variant fails today under `current_facts.py`; the dated but inline variant ("as of 2025, ...") passes the date check yet must still fail the separation half, which is currently unenforced.

### AC-STORY-06: No invented facts, scenes, dialogue or motives

- Requirement: Zero invented dialogue, fictional scenes, invented motives or unsourced quotes. Every date, number and attribution is grounded in inspected primary or qualified academic sources, with honest qualification where historians disagree.
- Binary check: (a) every quoted passage in the chapter matches a passage in the bound Step 2 source ledger (string match against registered source text); (b) the chapter names at least two named historians or primary sources with locators; (c) any contested claim carries an explicit qualification marker (however, although, debate, uncertain, on the other hand). All three true = PASS.
- Manual section: [MASTER-S10] 10.1 Q5 Evidence and Nuance and 10.2 gate 4; [GUIDE-S6] guardrails; [AGENTS-3.1]; [BOOKSTAWA-S7] (stay 100 percent historically grounded).
- Existing check: PARTIAL, honestly noted. `section_10.py` X-03 only requires an evidence marker to EXIST somewhere; `missing_facts.py` checks only `chapter_id`, `title` and non-empty `sections`. None of the existing executables verifies quotes against the source ledger, counts named sources, or asserts qualification markers. All three halves are TEST_PENDING. No existing checker can currently fail a chapter for invented dialogue.
- Negative case: An 1857 chapter containing "Nana Saheb said: 'I will not surrender'" where no source records those words. The invented line is a FAIL and is never repaired by adding a nearby disclaimer (per `USE-CASES-AND-TEST-CASES.md` Section 2.1).

### AC-STORY-07: No banned phase templates

- Requirement: No `phase-trigger`, `phase-mech`, `phase-mechanism`, `phase-outcome`, `phase-trap` classes or headings, and no renamed clone of the same compulsory pattern, in accepted learner content.
- Binary check: A case-insensitive scan of the chapter HTML (rendered output, not only writer source) returns zero matches for the five banned tokens in class, id and heading text. Zero matches = PASS.
- Manual section: [AGENTS-3.1] as cited by the manuals and the Owner prompt; [UC-2.1]; [REGISTER-S4] (no rigid section labels).
- Existing check: PARTIAL. The existing test `test_tc_s3_04` scans `writer.py` SOURCE for the banned class names; the rendered-output HTML scan and the renamed-clone detection are TEST_PENDING.
- Negative case: A chapter that renames the modules to `beat-setup`, `beat-mechanics`, `beat-consequence`, `beat-pitfall` to dodge the token scan. The ban covers the renamed pattern, not only the literal class names, per [AGENTS-3.1].

### AC-STORY-08: MP and Indian regional depth woven into the national narrative

- Requirement: How the event played out in landlocked and regional contexts (Central Provinces, Madhya Pradesh) alongside national centers, woven naturally into the narrative, not appended as a detached box.
- Binary check: (a) the chapter text contains at least one MP keyword from the `mp_coverage.py` list; (b) the MP keyword occurrence lies inside a teaching-body section (not in a standalone appendix box), asserted by document position. Both true = PASS.
- Manual section: [MASTER-S10] 10.1 Q4 Regional and MPPSC Depth; [REGISTER-S4] Core Question 4 (Central Provinces, MP Forest Satyagraha); [MASTER-S9] Salt Movement brief (Forest Satyagraha in landlocked regions); [UC-2.1].
- Existing check: PARTIAL. `mp_coverage.py` asserts (a) only, over the whole text, so a keyword in an appended box or a single mention passes; the woven-naturally position assertion is TEST_PENDING.
- Negative case: A Quit India chapter that mentions the national movement at length and adds one final box "MP corner" naming Bhopal, detached from the narrative. Under today's checker that box would pass (a); under the full criterion it fails (b).

### AC-STORY-09: Purposeful visuals (no decorative filler, multiple where the topic needs them)

- Requirement: Every raster image and SVG solves a specific comprehension gap; the chapter carries multiple purposeful visuals (maps, causal timelines, comparison diagrams, logistics breakdowns) wherever they help, with no fixed decorative quota.
- Binary check: (a) every `<img>` carries alt text that is not generic (the `GENERIC_ALT` rule) and contains an explanatory-role hint or sits in explanatory caption context; (b) every SVG has `<title>` and `<desc>`. All true = PASS. Note: the "multiple visuals" count is deliberately NOT a binary pass/fail (see ambiguity AMB-2); it is recorded as a detail.
- Manual section: [MASTER-S7] mandatory visual rule 1; [MASTER-S8] item 10; [BOOKSTAWA-S7] Visual Justification (quality floor, not a quota); [UC-2.4]; [AGENTS-3.2].
- Existing check: YES. `section_10.py` X-04 (`has_title`, `has_desc`) and X-05 (`_check_image_explanatory`); `writer.py` `_ensure_svg_accessibility`.
- Negative case: A decorative banner image with alt text "image" or "figure" that explains nothing, or an SVG with no `<title>` and no `<desc>`.

### AC-STORY-10: Exam companion separation (way of answer)

- Requirement: The main story flows uninterrupted from start to finish. Revision summaries, Myth vs Reality tables, Prelims MCQs (each answer explanation teaching a 2-line micro-story or contrast) and Mains prompts sit in the separate end-of-module exam companion, cleanly at the end.
- Binary check: (a) a companion boundary exists (a section with an exam-companion class/id, or a separate `.exam_companion.html` produced by `writer.py` `_render_exam_companion_file`); (b) no MCQ, revision-summary or Mains-prompt block appears inside the teaching-body sections; (c) `_has_exam_companion_section` returns true for the typed companion section. All true = PASS.
- Manual section: [MASTER-S10] 10.1 Q6 and 10.2 gate 6; [MASTER-S7] rules 8 and 9; [GUIDE-S6]; [AGENTS-3.3]; [UC-2.2].
- Existing check: YES. `section_10.py` X-06 (found plus inline-risk boundary), `writer.py` companion functions, `test_tc_s3_05` and `test_tc_s3_07`.
- Negative case: A Prelims MCQ inserted mid-narrative after the Revolt 1857 turning point, breaking the story, or an inline paragraph "Let us revise..." inside the teaching body. X-06 flags the inline variant through the boundary rule.

### AC-STORY-11: Typography hygiene (zero U+2013 and U+2014)

- Requirement: Zero em-dash (U+2014) and en-dash (U+2013) characters in authored Markdown, HTML and SVG. Use ordinary hyphens, colons or parentheses.
- Binary check: A scan of the rendered chapter HTML, the chapter data JSON and any manifest returns zero occurrences. Zero = PASS.
- Manual section: [MASTER-S10] 10.2 gate 5; [GUIDE-S6] guardrails; [REGISTER-S5] Regression and Hygiene (P10.5); [UC-2.3]; [AGENTS-2].
- Existing check: YES. `section_10.py` X-01 (HTML, chapter data and manifest).
- Negative case: A single en-dash in a date range ("1857-58" written with U+2013) anywhere in the chapter. One occurrence fails the whole check.

### AC-STORY-12: SVG technical and print quality with semantic equivalent

- Requirement: Every SVG renders cleanly with a `viewBox`, legible text of 12px or larger, zero overlapping labels, a high-contrast print-safe palette on `#FAF8F5` paper and `#1E293B` ink, and a semantic text equivalent for the visual.
- Binary check: Each SVG reports: `viewBox` present, no text node below 10px (the current detector threshold, see AMB-3), no pair of labels closer than 8px, no light-palette fill risk, and one `<title>` plus one `<desc>`. All true = PASS.
- Manual section: [MASTER-S10] 10.2 gate 3; [MASTER-S7] SVG standards (max 3 semantic colors, 12px minimum, source footer); [REGISTER-S5] P10-C; [UC-2.3].
- Existing check: PARTIAL. `section_10.py` X-04 covers viewBox, title/desc, a small-text heuristic at threshold below 10px, an overlap heuristic and a light-palette scan. The strict 12px floor, true rendered overlap and a monochrome print proof are NOT_RUN (consistent with IQ-S3-02 in the Step 3 stories file, which found no `font-size` declarations in shipped templates).
- Negative case: Two labels placed 4px apart over each other, or light-grey text (`#cccccc`) on white, or a bare `<rect>`-only graphic with no title, desc or story.

### AC-STORY-13: Honest image provenance (illustration, not evidence)

- Requirement: Generated imagery is labelled illustration, not historical evidence. Every image records source, rights or provenance, a factual-fit assessment and a text equivalent. Possession of an image is not use permission.
- Binary check: Each image spec has a non-empty `source`, an `alt_text` not in the generic-caption list, and a `factual_fit` of yes, no or partially; the brief text declares "illustration" or "not evidence". All true = PASS.
- Manual section: [AGENTS-3.2] as cited in the manuals and [DEEPAI prompt] skill 4; [UC-2.4]; [REGISTER-S5].
- Existing check: PARTIAL. `image_provenance.py` asserts source, generic alt and factual_fit. The illustration-not-evidence label and rights field are TEST_PENDING; note `test_tc_s3_09` in `step3/tests/test_story_acceptance_s3.py` recorded this as a FAIL on its revision, and the newer stories file reports it repaired. The rendered brief must be rechecked rather than assumed.
- Negative case: An archival-looking photo of a 1857 battle presented as evidence with no source, no rights record and alt text "image".

### AC-STORY-14: Way-of-answer and explanation quality (four-part score floor)

- Requirement: The way the chapter explains must score at or above 90 percent on the four-part validation gate: Coverage, Current Affairs, Way-of-Answer and Explanation Quality, Visual and Image and Zero-Dash.
- Binary check: Each of the four part scores is computed by the existing runners and compared with the 0.90 floor; all four at or above 0.90 = PASS. `explanation_scorer.score_explanation` supplies the explanation dimension (conceptual clarity, causal depth, learner-question coverage, teaching-style adherence), `run_all.py` the checker aggregate, `current_facts.py` the current-affairs dimension.
- Manual section: [DEEPAI prompt] Section 2 item 2 (Step 3 requirement of 4-part scores at 90 percent); [MASTER-S10] 10.2; [REGISTER-S5].
- Existing check: PARTIAL. The scorer and the runner exist and are deterministic, but no existing executable computes the four aggregated part scores against the 90 percent floor as one pass/fail verdict. That aggregation is TEST_PENDING.
- Negative case: A fluent-sounding chapter whose causal depth and current-affairs dimensions fall below 90 percent while the visual dimension is 100 percent. A high total cannot offset a failing essential dimension.

### AC-STORY-15: Map anchor and macro-micro zoom

- Requirement: An explicit map anchor orients the reader geographically at the start, and the narrative alternates between high-level strategy (treaties, war rooms, maps) and ground-level human reality (food, money, letters, ordinary people).
- Binary check: (a) the chapter contains a map visual or a stated geographic anchor (the [MAP ANCHOR] token or a map-type SVG) within the first third of the chapter; (b) ground-level markers (for example ration, coin, price, letter, household, bazaar) and strategy markers both appear. Both true = PASS.
- Manual section: [MASTER-S8] items 3 and 4; [MASTER-S7] rule 4 Macro-Micro Zoom; [MASTER-S9] Travancore and Fergana worked examples.
- Existing check: TEST_PENDING. No existing checker asserts a geographic anchor or alternating zoom; `section_10.py` X-03 only counts general flow markers.
- Negative case: A chapter about the Swadeshi movement that never says where Bengal, Punjab or the Central Provinces sit, and never drops to street level (no prices, no goods, no household view of the boycott).

### AC-STORY-16: Detective twist, historiography and myth-busting

- Requirement: Present the surface or conventional explanation first, challenge it with a pivot question, then introduce deeper evidence (archaeology, coins, trade, climate, logistics) citing real historians; address common misconceptions directly; flag uncertain legends and later sources explicitly.
- Binary check: The chapter contains a conventional-explanation marker, a pivot question marker, at least two named historian or primary-source citations, and a myth or misconception section in the companion or body with at least one corrected claim. All true = PASS.
- Manual section: [GUIDE-S4] item 4 Myth-Busting and Nuance; [MASTER-S7] rule 5 Detective Twist and Historiography; [MASTER-S8] items 5 and 6; [BOOKSTAWA-S1] (multi-historian debate, epistemic honesty).
- Existing check: PARTIAL. `explanation_scorer.score_teaching_style` rewards a myth/qualification signal among its six patterns; the two-named-source count, the pivot-question structure and the myth-section requirement are TEST_PENDING.
- Negative case: "Historians agree that the Revolt was caused by the greased cartridge" with no named historian, no competing interpretation and no flagged uncertainty, in a topic where accounts are contested.

### AC-STORY-17: Zero isolated dates (causal threading)

- Requirement: Every date, Act or battle connects to what caused it and what it triggered next. No bare chronology lists in the teaching body.
- Binary check: For each year token in the teaching body (regex on 4-digit years within 1500 to 2000), a causal marker (because, led to, caused by, after, before, following, resulted in, which meant) occurs within the same sentence or paragraph. All dated tokens satisfy this = PASS.
- Manual section: [BOOKSTAWA-S7] invariant Zero Isolated Dates; [BOOKSTAWA-S1] (year-by-year causal threading in the Modern History marathon); [GUIDE-S2].
- Existing check: TEST_PENDING. `section_10.py` requires causal markers to exist somewhere but never binds them to individual dates.
- Negative case: "1885: Indian National Congress formed. 1905: Partition of Bengal. 1906: Muslim League." Three dates, zero causal links.

### AC-STORY-18: Zero unexplained jargon

- Requirement: Every technical term is decoded within one or two sentences using etymology, an everyday analogy or a modern Indian parallel (a term decoder behavior, not necessarily a boxed label, since rigid labels are banned when the story flows better without them).
- Binary check: Every glossary or defined-term list in the chapter data has a matching decoder sentence (containing means, in other words, that is, literally, derived from, or an analogy marker) within 2 sentences of the term's first use. All terms satisfied = PASS.
- Manual section: [BOOKSTAWA-S7] invariant Zero Unexplained Jargon; [MASTER-S7] rule 6 Jargon Decoding; [MASTER-S8] item 7.
- Existing check: TEST_PENDING. No existing checker tracks term definitions against decoder sentences.
- Negative case: "The doctrine of lapse was applied" with the term used five more times and never decoded, and no analogy offered.

## 3. Deep-dive: what a good storytelling passage must contain per Modern History subtopic

These requirements are drawn only from manual content that names or clearly exemplifies these topics. Where a topic is NOT named in the manuals, the row says so and the general criteria above apply; nothing is invented.

### 3.1 Revolt of 1857 (named in [BOOKSTAWA-S7] as a dramatic uprising topic)

A good 1857 passage must contain:
- An opening on a concrete ground-level flashpoint or dated document rather than a definition (AC-STORY-01). The manuals do not name a specific 1857 hook; PROPOSED (Owner's most likely intent, consistent with the Travancore primary-document pattern): open on a dated dispatch or a dated first explosion rather than "The Revolt of 1857 began at Meerut".
- Backstory causality: economic, geographic and political pressures built up before the outbreak ([MASTER-S10] Q2).
- Heavy sensory storytelling and macro-micro zoom because 1857 is explicitly listed as a topic that leans into the cinematic register ([BOOKSTAWA-S7] Adapt Pacing), while remaining strictly evidence-backed with no invented dialogue ([GUIDE-S6]).
- Regional and MP depth woven in ([MASTER-S10] Q4); the manuals do not name a specific 1857 MP case, so a validator applies the general woven-naturally rule (AC-STORY-08) rather than a required named event.
- Contested-accounts qualification: causes of 1857 are debated in historiography, so at least two named interpretations and qualification markers are required (AC-STORY-16, AC-STORY-06).

### 3.2 Formation of the Indian National Congress

The manuals do not name this topic directly. [BOOKSTAWA-S7] lists institutional and philosophical topics (Charter Acts, reform schools) as Bookstawa-leaning, so PROPOSED (most likely Owner intent): frame-led treatment. Required of a good passage under the general criteria:
- Before, Change, After or diff frames for the pre-1885 associations and their limitations (AC-STORY-03, per [BOOKSTAWA-S5] frame mechanics).
- Every founding date causally threaded (AC-STORY-17).
- Jargon decoded (for example what a petition, a resolution or a private versus public Congress meant) per AC-STORY-18.
- Contested accounts: founding narratives and early-organisation debates carry explicit qualification (AC-STORY-16). No specific historian list is prescribed because the manuals do not prescribe one; PROPOSED: follow [MASTER-S10] Q5 (inspected academic sources, at least two named, AC-STORY-06).

### 3.3 Swadeshi movement (named in the [MASTER-S9] Salt Movement authoring brief)

The Salt Movement brief is the closest explicit template in the manuals. A good passage must contain:
- Multiple visuals: a route and regional-spread map including inland and MP-facing regions, a breakdown of why one tax touched every household (logistics math), a causal escalation timeline, and a coastal-versus-inland comparison (from [MASTER-S9]; applied to Swadeshi as PROPOSED since the brief names Salt and Boycott-adjacent spread patterns).
- A visual breakdown of the everyday mechanism so the reader sees why a household-level boycott or salt tax mattered ([MASTER-S9] item 2 pattern).
- Spread across regions including landlocked areas woven into the national story ([MASTER-S9] Forest Satyagraha pattern plus [MASTER-S10] Q4).
- Honest consequences and debates: the movement's outcomes are contested and must be qualified ([MASTER-S9] "explain the consequences and debates honestly").
- No artificial section labels if the story flows better without them ([MASTER-S9]).

### 3.4 Quit India (named in [BOOKSTAWA-S7])

- Heavy cinematic register: explicitly listed alongside 1857 as a topic that leans into sensory scenes and macro-micro zoom ([BOOKSTAWA-S7]), bounded by the zero-invented-facts guardrail ([GUIDE-S6]).
- Escalation timeline frame from a prior turning point to the 1942 climax and its aftermath (the [MASTER-S9] Lahore-to-Gandhi-Irwin timeline pattern applied as PROPOSED).
- Contested accounts qualification: interpretations of the movement are contested, so qualification markers and named historians are required (AC-STORY-16). The manuals prescribe no specific debate; do not fabricate one.
- Regional depth woven in (AC-STORY-08); the manuals name no specific Quit India MP case, so none is required by name.

### 3.5 Partition (named in the [MASTER-S9] Travancore worked example, which is a Partition-era primary-document narrative)

- Dated primary-document hook pattern: the Travancore example opens on Nehru's 22 June 1947 letter ([MASTER-S9]); PROPOSED for Partition: open on a dated document or dated decision point, never on a definition.
- Face versus Brain and hidden-interest analysis where the sources support it ([MASTER-S7] rule 3), used only for real figures with recorded positions.
- Causal pivot timeline visual ([MASTER-S7] SVG archetype 5, demonstrated on the Travancore 62-day crisis) showing how a long tradition compressed into days.
- Bottom-up people's movement alongside palace and leader decisions ([MASTER-S9] Travancore pattern: street-level uprisings, citizen pressure).
- Strict epistemic honesty on contested numbers and events: Partition casualty and migration figures are contested; explicit qualification and named sources are required (AC-STORY-06, AC-STORY-16), and no graphic invented scene is permitted.
- A dated current-affairs bridge only in the companion or a declared bridge block (AC-STORY-05).

### 3.6 Cross-topic rule

For any subtopic the manuals do not name, the general Section 2 criteria apply unchanged and no subtopic-specific content requirement is invented. Do not read the deep-dive rows above as extra mandatory facts; they state what a passage must DO, not what it must CLAIM.

## 4. Ambiguities flagged for the Owner (PROPOSED resolutions)

- AMB-1 (flow order): [GUIDE-S2] gives the flow as context, turning point, consequences; the Owner prompt adds contested accounts as a fourth stage. PROPOSED: contested accounts always follow consequences, never interrupt. AC-STORY-02 encodes this.
- AMB-2 (visual count): [MASTER-S7] rule 3 says "2-3 production-ready inline SVGs per chapter" while [BOOKSTAWA-S7] and [AGENTS-3.2] ban fixed visual quotas. PROPOSED: for the History book, treat 2 or more purposeful SVGs as the practical floor and keep "purposeful, never decorative" as the pass/fail rule, recording count as a detail not a verdict. AC-STORY-09 encodes this; the Owner can harden it if desired.
- AMB-3 (font floor): manuals say 12px minimum text; the existing detector in `section_10.py` only flags below 10px. PROPOSED: keep 12px as the authored standard and treat the 10px detector as a coarse safety net until a renderer-based 12px check exists. Recorded under AC-STORY-12.
- AMB-4 (renamed templates): [AGENTS-3.1] bans renamed clones of the banned pattern, but no token list can enumerate every possible rename. PROPOSED: the automated check covers the five literal tokens (TEST_PENDING for rendered output), and the independent validator carries an explicit renamed-clone judgment question. AC-STORY-07 encodes this split.
- AMB-5 (curiosity markers on Hindi text): the X-02 marker set is English; chapters authored partly in Hindi may not carry these tokens. PROPOSED: the Owner confirms whether Step 3 chapters are English, Hindi or bilingual before a Hindi chapter is judged on X-02. NOT resolved here; marked PENDING for Owner.
- AMB-6 (MP woven versus boxed): `mp_coverage.py` accepts any keyword anywhere; the manuals say "woven naturally... not appended as a separate box" ([UC-2.1]). PROPOSED: the woven-naturally position check (AC-STORY-08 part b) is the intended stricter rule; the Owner confirms.

## 5. Source-scope note and manual hygiene observation

- Scope of inspection: all four manuals were read; long SVG markup blocks inside the MASTER-SPEC were skimmed as markup, and all prose rules were read. Some lines in the MASTER-SPEC display were elided by the reader tool at display time; the sections cited above were verified by direct reads.
- Hygiene observation for the Owner (not acted on, since the manuals are outside the writable scope of this task): the dash scan found U+2013 and U+2014 characters in `HISTORY-TEACHING-STYLE-MASTER-SPEC.md` (30 en, 61 em), `BOOKSTAWA-TEACHING-METHODOLOGY.md` (20 en, 20 em) and one em-dash in `MASTER-QUESTION-AND-PLACEMENT-REGISTER.md`, although the Guide, the register's own header, and the two project index files are dash-free. The zero-dash rule applies to authored chapter content, not to raw quoted manuals, but the Owner may want the manuals cleaned in a separate authorized pass.

Zero U+2013 and U+2014 characters appear in this file.