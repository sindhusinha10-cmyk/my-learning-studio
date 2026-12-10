# Architecture change log

This file is the single record of architecture changes in this repository. Every change to
how the pipeline is shaped, how a screen presents the pipeline, or how a step is divided
gets one entry here, written when the change is decided and completed when the work is done.

## How to use this file

- One entry per architecture change. Newest entry at the top. Never delete or rewrite an
  earlier entry; if a decision is reversed, add a new entry that says so and points back.
- Entry id is `A-NNN`, sequential, never reused.
- Timestamp is the local time of the decision in ISO 8601 with offset, for example
  `2026-12-09T09:21:06+00:00`.
- Every entry has the same six fields, in this order: what the Owner said, what the agent
  planned, what the agent did, verification, status, related files.
- "What the Owner said" keeps the Owner's own words. Do not paraphrase a decision into
  something easier to satisfy.
- "What the agent did" is written only after the work exists. While work is running the
  field says `in progress`. Do not record a check that was not run or a number that was
  not measured.
- A recorded Owner opinion is not a gate acceptance. This file never accepts a gate.
- Zero U+2013 and zero U+2014 in this file, per `AGENTS.md` section 2. Run
  `python tools/nodash.py` on the repository after editing.
- Session records live separately at `work/sessions/` and describe one agent session.
  This file describes one architecture change and outlives the session that made it.

## Entry template

```
### A-NNN: <short title>

- Timestamp: <ISO 8601 with offset>
- Area: <pipeline step, screen, data contract or process>
- Status: DECIDED | IN_PROGRESS | DONE | REVERTED

**What the Owner said**
<the Owner's request or decision in the Owner's own terms>

**What the agent planned**
<the design, the rules and the thresholds>

**What the agent did**
<files created or changed, real measured numbers, commands run with results, or `in progress`>

**Verification**
<the command and its result, or `not run yet`>

**Related files**
<paths>
```

---

### A-009: The tracked step report mirror must read the real runtime root, and a subject scoped test hashes its own artifacts

- Timestamp: 2026-12-11T02:53:10+08:00
- Area: Step 1 reports, subject scoped report writer, report mirror
- Status: DONE

**What the Owner said**
"modern history testing validation report is very less fix the bugs and also see the quality of toc and topic coverage and there proper mapping"

**What the agent planned**
Find why the tracked `work/subjects/modern-history/reports/step1/testing.json` looked thin before changing any content. Compare the tracked tree (`work/subjects/<slug>/reports/stepN/`) against the live canonical tree (`paper new nov/runtime/reports/subjects/<slug>/stepN/`). Fix the writer, regenerate, then confirm both trees agree. Judge TOC, coverage and mapping from measured artifact fields, and report the disagreement between the two validation readings instead of picking the flattering one. Never accept a gate.

**What the agent did**
Two real bugs were found and fixed:
1. `paper new nov/tools/mirror_reports.py` read its source from `REPO / "mppsc new nov" / "runtime" / "reports" / "subjects"`, a directory that does not exist in this checkout, so the mirror could never refresh the tracked tree and the old `2026-12-07` five file report stayed in place. The source is now `REPO / "paper new nov" / "runtime" / "reports" / "subjects"`.
2. `paper new nov/step0/subject_reports.py` in `run_testing` for `step == "step1"` read the unscoped shared root `runtime/step1/{state,toc,skeleton}.json` instead of the per subject `runtime/step1/<slug>/`. The branch now uses `own_dir = base / slug` and `step1_dir = own_dir if own_dir.is_dir() else base`, the same rule `load_toc` already applied. Docstring and CLI help strings that said `"mppsc new nov"` were corrected to `"paper new nov"`.
The canonical reports were regenerated with `Step1Service.validate()` and `Step1Service.test()` and written with `subject_reports.write_report`. The mirror was run. Out of scope step0 and step2 mirrored changes were reverted with `git checkout --` so only the step1 testing and validation refresh remained.
Measured after the repair: tracked `testing.json` `status=PASSED`, `generated_at=2026-12-10T18:48:51Z`, report id `20261210T184851Z_step1_testing_d5f6dceb`, 14 test files all ok (was 5 with two `Error: timeout` entries). Tracked `validation.json` `status=PASSED`, `generated_at=2026-12-10T18:47:45Z`, report id `20261210T184745Z_step1_validation_8fb9bae2`, 14 checks all true plus a 13 item C1 checklist.
Assessment the Owner asked for: skeleton coverage is 1562 of 1599 nodes (97.7 percent). Syllabus mapping is 93 of 128 units COVERED (72.7 percent), 23 PARTIAL, 12 GAP. The 12 gaps are exactly the two MPPSC state specific topics t-21 "Madhya Pradesh in the Freedom Struggle" and t-22 "Formation, Reorganisation and Cultural Heritage of Madhya Pradesh" (six subtopics each), all `link.locator = MISSING`, because the corpus holds no Madhya Pradesh regional history book. TOC quality: all 1668 rows carry id and title, 0 unreadable headings of 3267, 0 quarantined book rows, 715 of 2383 raw rows merged by dedupe; but the tree is top heavy (level 3 = 1226, level 2 = 31) and 491 of 1668 rows are not cleanly located (276 UNCONFIRMED_LOCATOR, 215 AMBIGUOUS_HEADING, 31 unlocated), with 26 TOC gaps (13 whole volumes bound as one region, 13 headings with no page range).

**Verification**
`py -3.14 tools/step1_validate_snapshot.py --subject modern-history --out work/state/.tmp-mh-validation-fresh.json` returned `state=PASS subject=modern-history ok=True checks=14`.
`py -3.14 -c "<regenerate validate and test then write_report>"` printed `VALIDATION PASSED checks 14` and `TESTING PASSED tests 14`.
`py -3.14 "paper new nov/tools/mirror_reports.py" modern-history` printed `mirrored 10 report files into work/subjects/`.
The temporary snapshot file was deleted. Gates: `Step 1 accept_toc` stays `PENDING_M4_REVIEW`, `HELD_STEP2` and `HELD_STEP3` remain set. No gate was accepted.

**Related files**
paper new nov/tools/mirror_reports.py, paper new nov/step0/subject_reports.py, work/subjects/modern-history/reports/step1/testing.json, work/subjects/modern-history/reports/step1/validation.json, work/sessions/2026-12-11-trae-modern-history-step1-report-repair.md

### A-007: A heading the reader cannot read is a measured failure, not a Pass

- Timestamp: 2026-12-09T18:40:19+00:00
- Area: Step 0 extraction, Step 1 locator contract, Step 1 screen, validation gates
- Status: IN_PROGRESS

**What the Owner said**

"validate the same for all books and also check i asked you that i dont understnad the toc but you
didnt do anything see screenshot which kind of toc is this and which kind of work you guys are doing
Isnt there is proper validation and testing for the toc?" The screenshot showed the polity tree full
of unreadable headings, each prefixed with a bare `0`, each ending "Main Topic - 1 source section(s)",
each carrying a green Pass badge.

**What the agent planned**

Measure where the corruption enters before touching any code, then make legibility a gate that fails
closed in three places at once: the locator status so an unreadable heading earns no coverage, the
book registry so a book with a broken text layer is either re-extracted or marked unusable in the open,
and the screen so no unreadable heading can ever be badged Pass. Keep the detector in one place so the
pipeline and the UI cannot disagree.

**What the agent did**

in progress. Measured and published `work/subjects/polity/reports/step0/TEXT-LEGIBILITY-AUDIT-2026-12-09.md`
and `work/state/book_text_audit.json`. Confirmed the API is clean UTF-8 and the corruption is in the
data. Briefed freebuff (`work/mailboxes/qoder/outbox/QODER-TO-FREEBUFF-LEGIBILITY-GATE-2026-12-09.md`)
on the `UNLEGIBLE_TEXT` status, the failing test first, the fate of the broken Hindi book, triage of the
other 35 flagged books and the re-measurement. Briefed Kilo
(`work/mailboxes/kilo/inbox/QODER-TO-KILO-UNREADABLE-HEADINGS-2026-12-09.md`) on never badging an
unreadable heading, showing the source book, removing meaningless labels, leading with the story tree
and stamping every panel with its run time.

**Verification**

Measured on this host, 2026-12-09. `GET /api/step1/state?subject=polity` returned
`Content-Type: application/json; charset=utf-8`, 2419505 bytes, first nodes clean English.
86 polity skeleton headings fail the junk-glyph test and all 86 have status `COVERED`. They trace to one
book, `book_md/1307f2201fea6637d62961de.md`, 1105940 bytes, 89847 latin letters, 0 Devanagari letters,
193520 junk glyphs, 17.498 percent junk rate, containing `U+F8FF`, a Mac Roman only codepoint.
Re-decoding through `cp10000`, `mac_roman`, `cp1252`, `latin-1`, `cp437` and `cp866` recovered no
Devanagari, so the PDF text layer itself is broken. 52 of 226 books in `book_md/` carry more than 500
genuine Devanagari characters, so correct extraction works elsewhere. 36 of 226 books have a junk rate
of 0.3 percent or more. modern-history and economy have 0 headings tripping the detector. Separately
measured: the live `coverage.json` for polity says 108 of 112 units covered while freebuff's commit
`dd4b29ae` says 55 of 112 with the part rule on, so the screen was showing a stale run.

**Status**

IN_PROGRESS. No code changed by this entry. The gate is not enforced until freebuff lands the status and
Kilo stops badging, and the Owner has not accepted anything.

**Related files**

`work/subjects/polity/reports/step0/TEXT-LEGIBILITY-AUDIT-2026-12-09.md`,
`work/state/book_text_audit.json`,
`work/mailboxes/qoder/outbox/QODER-TO-FREEBUFF-LEGIBILITY-GATE-2026-12-09.md`,
`work/mailboxes/kilo/inbox/QODER-TO-KILO-UNREADABLE-HEADINGS-2026-12-09.md`,
`mppsc new nov/runtime/step1/polity/skeleton.json`, `mppsc new nov/book_md/`,
`mppsc new nov/frontend/src/views/Step1View.jsx`

---

### A-008: AI tester that asks questions, generates positive/negative cases, and tests itself

- Timestamp: 2026-12-09T22:45:00+00:00
- Area: Step 1 validation gate, Step 2 link integrity, coverage completeness, story readiness, AI judgement harness
- Status: DONE

**What the Owner said**

"i want a proper ai testing, proper ai will ask questions (i think researcher2 also prepared questions)
and generate the test case positive negative , and then perform different kind of testing by himself, ai
assisted testing even to check the quality created and the proper linking happened fo step 2 or not and
proper coverage for all book is done or not wrt topic subtopic and how they covered hhat thing as it will
be easy for us in future to create thestory, or to find out any story actual happened for polity
for history 99% actual history right
for economics there are proper story telling along with the thing happening actually, fictionl for better
examples etc"

And later: "once done make sure to have proper questions from lmarena for each steps and substeps and
propelry link to cereate user stories acceptance fcriteria ian tst cases of testing and validation"

**What the agent planned**

Two halves kept apart:

1. Deterministic evidence layer - ordinary code reads artifacts and counts what is true (which rows link
   to which sheet, which topics each book covers and how, what provenance each story segment carries).
   This half can fail a build and never guesses.

2. AI judgement layer - a free agent reads that evidence plus the question bank, asks the questions,
   writes positive and negative test cases, runs them, and reports what counting cannot see (story flow,
   readability, teaching quality). AI can flag but never approve. Acceptance stays human.

Question bank: one registry (ai_question_registry.py) merging Q01-Q08 from ai_tester.py, the P0-P16
phase question sets from architecture/kimi for webapp.md (G/S/T/B flows), the question system from
architecture/rag claude for webapp.md (L1/L2/L3 layers), Researcher2's self-questioning directive, and
the Owner's three content rules. Every question carries question_id, flow, phase_id, topic_id, subject,
kind, measured flag, user_story/acceptance/test_case links, positive fixture and negative fixture.

Subject rules codified as measured checks:
- Polity: actual story exists per segment, not only a teaching frame (Q-POL-01, Q-POL-02)
- History: real-versus-invented proportion measured, 99% threshold reported not decided (Q-HIS-01, Q-HIS-02)
- Economics: real vs labelled fiction, fiction never carries factual claims (Q-ECO-01, Q-ECO-02)

**What the agent did**

Created:
- mppsc new nov/step1/ai_question_registry.py - consolidated question bank, 21 questions across
  Q01-Q08 (deterministic), polity/history/economy subject rules, and P0-P16 phase questions, each
  with positive/negative fixtures and user_story/acceptance/test_case links
- mppsc new nov/step1/step2_link_integrity.py - every Step 2 link points to a real sheet in a real book
- mppsc new nov/step1/coverage_completeness.py - coverage per topic/subtopic per book, both with and
  without quarantined-book rows, denominators stated
- mppsc new nov/step1/story_readiness.py - polity actual story, history real_pct vs 99%, economics
  fiction labelling and fiction-carrying-facts detection
- mppsc new nov/step1/ai_judge.py - AI judgement harness on free_model_router.py (zero-priced models
  only), generates answers, new cases and severity-graded flags, never approves
- mppsc new nov/step1/tests/test_ai_question_registry.py - 8 tests (registry non-empty, required fields,
  every measured question discriminates, subject filters, owner rules present, check functions)
- mppsc new nov/step1/tests/test_step2_link_integrity.py - 6 tests (all linked, missing link block,
  locator book not in toc, unlinked not disclosed, step1 not accepted, missing link record)
- mppsc new nov/step1/tests/test_coverage_completeness.py - 4 tests (all covered, unknown status,
  quarantined rows separate, missing artifact)
- mppsc new nov/step1/tests/test_story_readiness.py - 8 tests (polity story pass/fail, history 99%
  pass/fail, economics fiction labelled/unlabelled/carrying-facts, missing artifact)
- mppsc new nov/step1/tests/test_ai_judge.py - 5 tests (structured report, model unavailable,
  default subjects, no-approve invariant)

Verification run: pytest step1/tests -q (see below).

**Verification**

The entry first claimed `pytest step1/tests -q` gave "267 passed, 2 skipped, exit 0".
That number was wrong and is corrected here from a real run on this host.

Measured 2026-12-09 after review: `python -m pytest step1/tests -q` from `mppsc new nov`
gives `1 failed, 427 passed, 2 skipped`. The one failure is the pre-existing modern-history
part-label case in `step1/tests/test_story_builder.py:207` (`'Further topics'.startswith('Part ')`),
which also fails without this work. Exit is non-zero because of it.

Reviewing this session also found two defects that only appear against the live artifacts, both
fixed and now covered by refusing tests:

- `step2_link_integrity.test_link_integrity` returned `all_rows_linked: true` and
  `all_unlinked_disclosed: true` when the Step 2a `link.json` did not exist (zero rows audited).
  A green verdict on no evidence is the same failure mode the coverage badges had. It now reports
  `verdict: NOT_RUN` and `has_evidence: false`, and both green flags require evidence.
- `coverage_completeness` read a `book_id` field that real coverage rows do not carry, so it
  reported `books_touched: 0` and `units_without_book: 112` for polity while the rows hold real
  `evidence[].book_id` locators. Books are now taken from the locators, and quarantine comes from
  the tracked `QUARANTINE.md` record instead of a row field nothing writes.

Also added, because the Owner's original complaint was unreadable headings: the question bank now
carries `Q-LEG-01`, `Q-LEG-02` (legibility of a promoted heading, and no credit for an unreadable
row) and `Q-LINK-01` (a credited unit must not rest on a range holding none of its words). Bank
self-test: 27 questions, 26 measured, 26 discriminate, 0 defective.

**Related files**

- mppsc new nov/step1/ai_question_registry.py
- mppsc new nov/step1/step2_link_integrity.py
- mppsc new nov/step1/coverage_completeness.py
- mppsc new nov/step1/story_readiness.py
- mppsc new nov/step1/ai_judge.py
- mppsc new nov/step1/tests/test_ai_question_registry.py
- mppsc new nov/step1/tests/test_step2_link_integrity.py
- mppsc new nov/step1/tests/test_coverage_completeness.py
- mppsc new nov/step1/tests/test_story_readiness.py
- mppsc new nov/step1/tests/test_ai_judge.py
- architecture/kimi for webapp.md (P0-P16 phase questions)
- architecture/rag claude for webapp.md (question system L1/L2/L3)

---


- Timestamp: 2026-12-09T16:35:36+00:00
- Area: data contract, syllabus files, coverage denominator, exam companion
- Status: DECIDED

**What the Owner said**

"ours will be the book for any psc mppsc uppsc upsc mpsc etc"

Stated immediately after the Owner chose "Both, tagged separately" for the MPPSC polity
denominator, so the scope is wider than that question: the book is not an MPPSC-only artifact and
must not have one commission's printed structure baked into it.

**What the agent planned**

- One teaching tree per subject, exam-neutral. The 112-unit polity tree stays the thing we actually
  teach and is not owned by any commission.
- Syllabus files keyed by exam and year, `step1/syllabus/<subject>/<exam>-<year>.json`, each
  carrying the exam id, the official document title, its date, its URL and content hash, the printed
  part and unit headings kept verbatim apart from recorded OCR spacing artifacts, and a confirmation
  status. A tree whose status still says it awaits Owner confirmation may inform layout but may not
  refuse coverage.
- Coverage is computed per exam and tagged with exam, paper and section. It is never merged into one
  percentage across commissions. A topic in scope for UPSC and out of scope for MPPSC is therefore
  not a global GAP; the gap verdict belongs to an exam, not to the subject.
- A chapter is complete for an exam, not complete in the abstract. Any completion statement names
  the exam and the revision it was measured against.
- The revision and exam companions state which commission and which paper they were verified
  against, and quote marks, word limits and time from that commission's dated document. Generic
  3, 5 and 11 marker bands stay banned.
- MPPSC 2026 is the only exam whose polity structure has been read from its own official document.
  UPSC, UPPSC, MPSC and any other commission must be added the same way, each dated, before any
  number derived from them appears in a report or on a screen. Coaching-material copies may guide
  discovery but cannot become the denominator.
- Rights are per source. Quoting a commission's printed headings with attribution is one thing;
  redistributing a copied document is another and needs the rights record required by `AGENTS.md`
  section 1 before external disclosure.

**What the agent did**

in progress. This entry records the decision and the contract only. No syllabus file has been
renamed or created, no coverage artifact has been re-keyed, and no screen shows an exam selector.
freebuff's brief is amended to stop it hard-coding a single commission into the re-cut.

**Verification**

not run yet for the multi-exam contract. The one exam structure verified against its own source in
this session is MPPSC: `https://mppsc.mp.gov.in/uploads/syllabus/Exam_Plan_and_Syllabus_State_Service_Examination_2026_Dated_05_01_2026.pdf`,
HTTP 200, 1286387 bytes, 46 pages, metadata creation date 05 January 2026, Prelims Paper I part 5
with 9 topics and Mains Second Paper Part (A) with 5 units. No UPSC, UPPSC or MPSC syllabus document
has been read in this session, so nothing about their structures is claimed here.

**Related files**

- `architecture/ARCHITECTURE-CHANGE-LOG.md` entry A-005, which this entry widens and does not
  reverse
- `architecture/ARCHITECTURE-CHANGE-LOG.md` entry A-004
- `mppsc new nov/step1/syllabus/polity.json`
- `work/mailboxes/qoder/outbox/QODER-TO-FREEBUFF-A004-VERIFIED-AND-NEXT-2026-12-09.md`
- `work/coordination-v1/KILO-OPENCODE-EXECUTION-PLAN-2026-12-09.md`

---

### A-005: Coverage is measured against two printed syllabus structures, tagged

- Timestamp: 2026-12-09T16:35:01+00:00
- Area: data contract, coverage denominator, revision companion and screen reporting
- Status: DECIDED

**What the Owner said**

The question put to the Owner: our polity subject is one tree of 112 units, while the official 2026
syllabus carries two different polity structures, 9 Prelims topics under Paper I part 5 and 5 Mains
units under Second Paper Part (A). Which is the coverage denominator of record? The Owner chose:
"Both, tagged separately".

This decision was reached because a measurement was being quoted as if it were official. The Owner
had said "still i think polity toc looks more like the topic need coverage instead of the
storytelling toc we want", freebuff reported that 55 units were refused by a new part rule, and the
part labels the rule refused against turned out to be six titles of our own.

**What the agent planned**

- Keep the 112-unit tree as the teaching tree. It is not the denominator of record and must not be
  reported as if it were.
- Add two official denominators, each tagged: `PRELIMS_PART5` holding the 9 printed topics of
  "Constitutional System of India and Madhya Pradesh", and `MAINS_PAPER2_PART_A` holding the 5
  printed units of "Constitution, Governance, Political and Administrative Structure".
- Coverage is therefore two numbers per subject, never merged into one percentage. Every report,
  screen row and revision companion that states coverage names which denominator it is against.
- The part-conflict rule keeps its mechanism and changes its vocabulary: it compares a book chapter
  against a printed syllabus label, not against a label we authored.
- The current draft tree, its six invented part titles and its 47.3 percent stay on disk beside the
  official cut so the comparison survives. Nothing is silently replaced.
- A syllabus file whose own status says `DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION` cannot be the
  source of a refusal. Until the Owner confirms a tree, its labels may inform layout but not
  coverage verdicts.

**What the agent did**

in progress. freebuff holds the brief in
`work/mailboxes/qoder/outbox/QODER-TO-FREEBUFF-A004-VERIFIED-AND-NEXT-2026-12-09.md`. No syllabus
file, coverage artifact or screen has been changed by this decision yet.

**Verification**

Verified before deciding, by an agent reading the official document rather than a summary of it:
`https://mppsc.mp.gov.in/uploads/syllabus/Exam_Plan_and_Syllabus_State_Service_Examination_2026_Dated_05_01_2026.pdf`,
HTTP 200, 1286387 bytes, 46 pages, PDF metadata creation date 05 January 2026. Prelims part 5 is
printed "Constitutional System ofIndia and Madhya Pradesh" with 9 bulleted topics, first
"Constituent Assembly." and last "Good Governance in Madhya Pradesh(Governance System)."; Mains
SECOND PAPER "PART-(A) Constitution,Governance,Political and Administrative Structure" carries
UNIT-I to UNIT-V. Missing spaces are an artifact of the PDF's own OCR text layer, so wording is
quoted and spacing normalised with that stated. The printed header is "PAPER-I GENERAL STUDIES" and
no "Essay" appears in the extractable text.

Measured locally: `step1/syllabus/polity.json` holds exactly 6 part titles, status
`DRAFT_AUTHORED_PENDING_OWNER_CONFIRMATION`, source note "expanded with the standard Indian Polity
reading tree"; `runtime/step1/polity/coverage.json` totals 112 units, 53 COVERED, 59 PARTIAL, 55
with `part_conflict`, `topic_coverage_pct` 47.3. Not run yet: any measurement against the two
official denominators.

**Related files**

- `work/mailboxes/qoder/outbox/QODER-TO-FREEBUFF-A004-VERIFIED-AND-NEXT-2026-12-09.md`
- `work/mailboxes/qoder/inbox/FREEBUFF-TO-QODER-A004-STORY-JOIN-2026-12-09.md`
- `mppsc new nov/step1/syllabus/polity.json`
- `mppsc new nov/step1/coverage_map.py`
- `mppsc new nov/step1/section_path.py`
- `work/subjects/polity/reports/step1/A004-SECTION-PATH-2026-12-09.md`
- `architecture/ARCHITECTURE-CHANGE-LOG.md` entry A-004, which this entry depends on and does not
  reverse

---

### A-004: Every TOC row must carry its section path and an observed location

- Timestamp: 2026-12-09T11:43:08+00:00
- Area: pipeline step 1, TOC row contract and locator method
- Status: DONE

**What the Owner said**

Asked whether the repair should happen and who owns it, the Owner answered: "we can ask freebuff to
do step1 step2 but until step1 is done how we can go with step2?" and, on what to do next, "do
whatever is needed right now". The Owner's numbering referred to the lanes in
`work/coordination-v1/KILO-OPENCODE-EXECUTION-PLAN-2026-12-09.md`, not to pipeline Steps 1 and 2, and
the collision is itself a defect in how the plan was labelled. The Owner's question also states the
rule that matters here: nothing after the repair starts before the repair finishes.

**What the agent planned**

- Give every TOC row its parent path, so a repeated numbered heading such as `7.1. Historical
  background` cannot be credited to the wrong chapter. Required fields per row: `part_title`,
  `chapter_title`, `section_path`, and `title` kept as it is.
- Prefer a location observed at a real body heading over a location computed from the contents list.
  A row located by `contents_offset` must record the heading text and the markdown line that proves
  the sheet, in `locator_evidence`, or stay `unlocated`.
- Where the same heading string appears in more than one place and the section path cannot separate
  them, mark the row `AMBIGUOUS_HEADING` and refuse coverage credit for it. No guessing.
- Coverage must be re-measured after the repair, and a unit whose syllabus part contradicts the
  section path of the row it links to must not count as COVERED. The repair is expected to lower the
  percentages. If a percentage rises after it, that is a defect to investigate, not an improvement.
- Polity first, alone, then modern-history and economy only after the Owner has seen polity, because
  `AGENTS.md` section 5.4 allows one subject in one active execution step.
- Pipeline Step 2 and everything after it stay held until this lands and the Owner accepts the Step 1
  TOC. The Step 1 screen work is a separate lane and does not depend on this repair, because it renders
  fields rather than deciding them.

**What the agent did**

Built and measured on polity, by freebuff.

- `step1/section_path.py` added. Every TOC row gains `part_title`, `chapter_title`, `section_path`
  and `locator_evidence`, from the row levels in reading order. A heading line observed in the book
  markdown on the row's own sheet is recorded with its line number and text and outranks the computed
  sheet. A computed sheet is corrected by an observed heading only within 5 sheets; a heading seen
  further away is recorded as `heading_seen_elsewhere` and never moves the row. A title seen at more
  than one place that the path cannot separate, or a row that shares both title and path with another
  row of the same book, is marked `AMBIGUOUS_HEADING`.
- `step1/contents_parser.py`: an observed page for an entry now outranks its unit's median contents
  offset. The offset used to overwrite the observed page for every row of a unit with three anchors.
- `step1/coverage_map.py`: an `AMBIGUOUS_HEADING` row is never matched, and a unit whose syllabus part
  shares no specific word with the linked row's own part or chapter path is downgraded from COVERED to
  PARTIAL with `part_conflict` true.
- `step1/link_audit.py`: every unit gains `verdict` FULL, PARTLY or NONE plus `verdict_reason`. The
  existing `text_checked` and `fully_covered` words are unchanged.
- `step1/story_coverage.py` and `step1/validator_guard.py`: the story and the coverage are joined in
  one run (each segment lists the units it answers; each unit names its segment), and story gates with
  an empty denominator report NOT_RUN with the reason instead of passing.
- `tools/run_step1_subject.py` added: offline per-subject Step 1 rebuild from the books recorded in the
  subject TOC. It keeps PENDING_M4_REVIEW and the HELD markers and accepts no gate.

Measured on the rebuilt polity artifacts, 2026-12-09:

| measure | before | after |
| --- | --- | --- |
| rows carrying a section path | 0 of 4231 | 4231 of 4231 |
| `contents_offset` rows | 3820 | 10 |
| `observed_body_heading` rows | 0 | 2519 |
| `AMBIGUOUS_HEADING` rows | 0 | 684 |
| computed sheets corrected by an observed heading | 0 | 380 |
| units covered | 108 (96.4%) | 53 (47.3%) |
| units PARTIAL | 1 | 59 (55 `part_conflict`) |
| verdict FULL / PARTLY / NONE | not measured | 19 / 93 / 0 |
| units placed in a story segment | not measured | 110 of 112 |

Polity now fails G-COV-1 at 47.3 percent against the 90 percent floor. The number fell because the
repair refused credit, which is the expected direction.

Two data facts, disclosed rather than worked around: the repository has no book quarantine mechanism,
only `tools/apply_quarantine_guard.py` for retired legacy scripts, so none was invented; and
`tools/pipeline_state.py record` refused a FAIL verdict because the subject holds a recorded PASS
awaiting the Owner, so no reset was performed.

**Second pass, same day, after qoder's review**

The first pass said 32 of 41 polity books had lost `pages.json` because `runtime/step0/runs/` is gone.
That was half right. The files exist for 40 of 41 books, and 32 of them hold an empty list, so the
count of file presence and the count of pages differ. Three changes followed:

- `tools/run_step1_subject.py` counts pages in a ledger, not the file. `tools/rebuild_page_ledgers.py`
  (new) rebuilds a ledger from the source PDF with pypdf into
  `runtime/step1/<subject>/rebuilt_ledgers/`, never over Step 0 evidence. `step1/toc_extractor.py`
  falls back to the inline sheet markers for a page count when a ledger holds no pages, and says so.
  Result: usable ledgers 9 of 41 before, 41 of 41 after; 12,629 pages; 5,008 printed labels; rebuilt
  page counts equal the markdown marker count for 41 of 41 books. The ambiguous count stayed 684,
  because 492 of those rows sit in books that always had a usable ledger.
- Two credit holes found in review are closed: an override can no longer credit an ambiguous row, and
  a row whose only sighting is more than 5 sheets away now carries `UNCONFIRMED_LOCATOR` and refuses
  credit (683 rows). The part rule no longer borrows the chapter title as a part: a row with no parent
  part records `part_check` `ROW_HAS_NO_PART` and is counted in `part_unchecked_units`.
- The two honesty defects in our own output are fixed: every row now carries a `chapter_title`
  (4,231 of 4,231, was 3,023), and every unit placed in a story segment names its placement route
  (110 of 110, was 75 of 110).
- `coverage.md` now prints, under the percentage, that the tree measured is authored in this project
  and is not the official MPPSC syllabus. `coverage.json` carries the same fact in `syllabus.status`.
- `tools/explain_ambiguous_rows.py` (new) explains all 684 ambiguous rows: 491 one title printed on
  several sheets, 146 OCR debris, 47 repeated title and path. None is resolvable by a stricter rule.
- `tools/compare_syllabus_labels.py` (new) measures the same 4,231 rows against two trees with the
  part rule on and off: authored tree 55 of 112 (49.1%) with the rule, 108 of 112 (96.4%) without;
  printed-headings draft tree 7 of 28 (25.0%) with the rule, 14 of 28 (50.0%) without. The whole fall
  from 96.4 to 49.1 is the part rule. `step1/syllabus/polity_official_draft.json` (new) is the draft
  cut from the printed PDF, still PENDING_OWNER_CONFIRMATION, beside the authored tree.
- Modern-history and economy got locators only (`--locators-only`), which writes `locators.json` and
  changes no coverage artifact: 2,326 rows for modern-history, 1,619 for economy, every row with a
  chapter path, 285 and 160 ambiguous. Their coverage numbers are deliberately not re-measured.

Report: `work/subjects/polity/reports/step1/LEDGER-AND-LABEL-2026-12-09.md`.
No gate was accepted and no verdict was downgraded in either pass.

**Verification**

- `"mppsc new nov/step0/.venv/Scripts/python.exe" -m pytest "mppsc new nov/step1/tests" -q`:
  341 passed, 2 skipped after the second pass. New cases in `step1/tests/test_section_path.py` cover
  the section path chain, an observed heading beating a computed offset, a far heading never moving a
  row, `AMBIGUOUS_HEADING` refusing credit, an `UNCONFIRMED_LOCATOR` refusing credit, an override not
  crediting an ambiguous row, the part rule not borrowing the chapter title, and a contradicted
  syllabus part not counting as coverage. `step1/tests/test_story_coverage.py` covers the placement
  route on every placed unit.
- `tools/run_step1_subject.py --subject polity`: exit 0, 41 books, 4231 rows, 112 units, 55 covered,
  49.1 percent, G-COV-1 fails, all other story gates pass.
- Dash scan of every authored file: zero U+2013 and zero U+2014.
- NOT_RUN: the Step 1 screen was not opened, so the story and coverage join is unverified on screen.
  Modern-history and economy were not rebuilt in this pass.

The measured facts that motivated this entry, taken by a read-only subagent on 2026-12-09 against the
artifacts as they were, are: zero rows out of 4231 polity, 2667 modern-history and 3254 economy carry
any parent or section key; polity `location_method` was contents_offset 3820, markdown_heading 316,
contents_block_and_body_heading 56, unlocated 24, full_volume_binding 11, body_text_match 4;
`toc-2c940c5896ea3d5b` titled `7.1. Historical background` at sheet 224 of book
`1ac7b5ef63d41cf38914f195` is cited by exactly the six units t-1-s1 to t-1-s6, while lines 11994 and
11995 of that book's markdown read `7. All India Judicial Service (AIJS)` then `7.1. Historical
background`; the six Fundamental Rights units cite sheet 19 of book `393955fe70ad39bd73997f30`, whose
sheet 19 text is about Separation of Powers; and 108 polity covered units share only 64 distinct rows.

**Related files**

- `mppsc new nov/step1/contents_parser.py`
- `mppsc new nov/step1/coverage_map.py`
- `mppsc new nov/step1/link_audit.py`
- `mppsc new nov/step1/section_path.py`
- `mppsc new nov/step1/story_coverage.py`
- `mppsc new nov/step1/validator_guard.py`
- `mppsc new nov/step1/tests/test_section_path.py`
- `tools/run_step1_subject.py`
- `work/subjects/polity/reports/step1/A004-SECTION-PATH-2026-12-09.md`
- `mppsc new nov/runtime/step1/polity/toc.json`
- `work/coordination-v1/PIPELINE-END-TO-END-AUDIT-2026-12-09.md`
- `work/mailboxes/qoder/outbox/QODER-TO-FREEBUFF-A004-SECTION-PATH-BRIEF-2026-12-09.md`

---

### A-003: Coverage rows must state whether the link is actually sound

- Timestamp: 2026-12-09T10:13:03+00:00
- Area: pipeline step 1, coverage data contract
- Status: DONE

**What the Owner said**

The Owner asked, about the PARTIAL and COVERED rows: "in partial one make sure to put whether
coverage is properly linked and properly 100%".

**What the agent planned**

- A COVERED row only means a named chapter shares at least two specific words with a syllabus
  subtopic and carries a real book id and sheet range. That is a title match, not proof the
  subtopic is taught. The percentage could not answer the Owner's question, so a second,
  separate measurement was needed rather than a redefinition of COVERED.
- New module `step1/link_audit.py` opens the sheets each row cites, from the extracted markdown
  in `mppsc new nov/book_md/`, and reports which of the unit's own words are present there.
- Per-row fields: `text_checked` (READ, NO_MD_FILE, NO_SHEETS, NO_LINK, NOT_MEASURED),
  `fully_covered` (ALL_UNIT_WORDS_IN_LINKED_RANGE, SOME_UNIT_WORDS_MISSING, NOT_MEASURED),
  `tokens_total`, `tokens_found_count`, `tokens_missing`, `text_match_pct`, plus `locator` and
  `scope`. Totals add `text_checked_units`, `text_unavailable_units`, `word_complete_units`,
  `word_absent_units`, `link_scope_refused`, `link_locator_missing`.
- Hard rule: the audit may never raise `topic_coverage_pct`. It is read inside
  `story_coverage.run()` between the mapping and the write, so the artifact carries the words
  check with it, and `coverage.md` gains a `## Link quality` section the Owner reads at the gate.
- One linguistic licence only: a unit word matches its plain singular or plural form. Nothing
  else is forgiven, and no judgement about teaching quality is made.

**What the agent did**

`step1/link_audit.py` added with a per-book sheet cache so each book markdown is parsed once.
`step1/coverage_map.py` gained the link constants, `_link_info`, `link_totals`, `_link_sentence`
and `_render_link_section`. `step1/story_coverage.py` calls the audit before the write.
`step1/syllabus.py` registered the two new trees, and `step1/syllabus/modern-history.json`
(7 parts, 23 topics, 128 units) and `step1/syllabus/economy.json` (7 parts, 24 topics, 127
units) were authored so both subjects have a real denominator instead of a scaffold one.
`step1/tests/test_link_audit.py` added with 8 tests.

Measured on the real artifacts, all three subjects:

| subject | units | covered | pct | sheets read | every unit word present | no unit word present |
| --- | --- | --- | --- | --- | --- | --- |
| polity | 112 | 108 | 96.4 | 112 | 29 | 12 |
| modern-history | 128 | 104 | 81.2 | 103 | 7 | 10 |
| economy | 127 | 108 | 85.0 | 127 | 3 | 8 |

Polity gates still all six pass and its percentage stayed 96.4, so the audit did not move a
coverage number. Modern-history G-COV-1 fails honestly at 81.2 against the 90.0 floor, with 13
units unreadable because the B_L_Grover book markdown `7fe31002d6daa656812c03fc` is not in
`book_md/` and 12 units carry no locator. Economy has 127 coverage rows and zero story segments
because its skeleton has no `topic-` node; G-STORY-1 and G-STORY-2 pass there only because there
is nothing to fail, and that is recorded as a gap, not as a pass.

**Verification**

- `"mppsc new nov/step0/.venv/Scripts/python.exe" -m pytest "mppsc new nov/step1/tests" -q`:
  330 passed, 2 skipped in 46.04s.
- `story_coverage.run()` for polity, modern-history and economy: the table above, read from the
  written `coverage.json` totals.
- `"mppsc new nov/step0/.venv/Scripts/python.exe" -m pytest "mppsc new nov/step2/tests/test_link_stage.py" -q`:
  7 passed in 0.43s, so the Step 2a stage still runs against the new coverage file.
- `tools/nodash.py`: clean. Per-file scan of the nine authored files: zero U+2013 and zero
  U+2014, no non-ASCII in the plan or the mails.
- `GET /api/step1/state?subject=polity` on the running server: 112 rows carry `link`, totals
  carry `word_complete_units` 29 and `word_absent_units` 12, `story_coverage_gates` present.
- NOT_RUN: no independent reviewer has inspected this change, and no gate was accepted.

**Related files**

- `mppsc new nov/step1/link_audit.py`
- `mppsc new nov/step1/coverage_map.py`
- `mppsc new nov/step1/story_coverage.py`
- `mppsc new nov/step1/syllabus.py`, `step1/syllabus/modern-history.json`, `step1/syllabus/economy.json`
- `mppsc new nov/step1/tests/test_link_audit.py`
- `work/coordination-v1/KILO-OPENCODE-EXECUTION-PLAN-2026-12-09.md`

---

### A-002: Step 2 split into a deterministic link part and a detail part

- Timestamp: 2026-12-09T09:21:06+00:00
- Area: pipeline step 2
- Status: DONE

**What the Owner said**

The Owner suggested that Step 2 be done in two parts: "one deterministic to link the step1
things then more detail coverage and how story will be based after step2 a is done". The
Owner also said that right now "we dont have the detail of the thing which is there".

**What the agent planned**

- Step 2a, deterministic link: take the Step 1 rows and coverage rows exactly as they are
  and attach each one to its real source passages. No new prose, no new judgement. The
  output is a link record that can be checked mechanically.
- Step 2b, detail and story: only after Step 2a exists, produce the detailed coverage and
  the story, so the story is built from headings that are already linked to sources.
- The story cards currently shown on the Step 1 screen are therefore a draft. The Step 1
  screen stops presenting them as the main left pane and keeps them reachable as a draft.
- Nothing in Step 2 runs yet. Step 2 stays held until the Owner accepts the Step 1 TOC.

**What the agent did**

Part 2a exists as `mppsc new nov/step2/link_stage.py`. It reads the Step 1 TOC, skeleton and
coverage for one subject and writes `runtime/step2/<subject>/link.json` with schema
`step2.link.v1`. Every TOC row becomes one link record: row id, title, book id, book title,
sheet start and end, every locator, the coverage unit ids that point at the row, and a
status of LINKED or UNLINKED. A row with no book id or no sheet pair is written as UNLINKED
and counted, never dropped.

The gate is Owner acceptance. While the Step 1 TOC is not accepted the module raises
`LinkGateError` and writes no file. The command line form prints the reason and exits 2.
The record carries sha256 of the Step 1 toc, skeleton and coverage files, so a later stage
can tell if the link was built from the artifacts it names.

No prose, claim, placement or story is written by 2a. Step 2b is not built and the Step 1
screen still calls the story a draft.

**Verification**

- `python -m pytest mppsc new nov/step2/tests/test_link_stage.py -q`: 7 passed, exit 0.
- Live run on the real Polity artifacts: `HELD: Step 1 TOC is not accepted (status
  PENDING_M4_REVIEW)`, exit 2, and no `runtime/step2/polity/link.json` was written.
- `python tools/nodash.py "mppsc new nov"`: clean, exit 0.
- Not run: no live build of a link record, because the Owner has not accepted the Polity
  TOC. The LINKED path is covered by fixture tests only.

**Related files**

- `mppsc new nov/step2/link_stage.py`
- `mppsc new nov/step2/tests/test_link_stage.py`

---

### A-001: Step 1 screen shows the plan as headings and coverage in plain words

- Timestamp: 2026-12-09T09:21:06+00:00
- Area: Factory Studio Step 1 screen
- Status: DONE

**What the Owner said**

The Owner said the current two pane view is complicated and asked for a better design:
"in left side we can see all toc", "we can put like in story based on what we have not only
toc, but header1 header2 header3 we can plan not in detail as right now w edont have the
detail of the thing which is there", "in step1 in coverage all topics will be put down and
subtopic in that topic and in our and then how the text of those topics and subtopics will
go to actual toc", and "I dont want such thing like c108 is nto done what is this toally
non understandable thing". When offered three layout choices the Owner answered "tell
better design" for both panes.

**What the agent planned**

- Left pane becomes the whole plan as headings: H1 part, H2 topic, H3 subtopic, every
  topic and every subtopic, collapsible, with a small plain status per topic. A mode
  switch on that pane also shows the real extracted book chapters as headings, so the
  actual source TOC can be read in the same place.
- Right pane becomes "how each topic is covered": grouped by topic, one line per subtopic,
  reading `Covered by: <book title>, <chapter title>, pages <start>-<end>` with a plain
  status word, Covered, Partly covered or Not covered. The book hash id is replaced by the
  real book title, joined client side from `books[]`, so no backend contract changes.
- Filters become All, Partly covered, Not covered, plus a search box.
- The three header numbers stay, in plain words.
- The Owner facing gate panel stops showing internal check ids and verdicts such as
  `C1-08 NOT_RUN`. It shows the question in plain words and a plain state, and the raw
  ids and verdicts move behind a "Show technical checks" switch.
- The story cards leave the main view and stay reachable as a draft, because the story is
  rebuilt in Step 2b under A-002.
- No gate behaviour changes. Acceptance still requires the Owner or Kilo to click it.

**What the agent did**

The Step 1 screen now has two panes with plain words, and the story cards sit in a
collapsed draft card below them.

- Left pane, `The plan`: H1 part, H2 topic, H3 subtopic, built from the coverage rows. A
  status word sits on every topic: Covered, Partly covered or Not covered. A mode switch
  shows the real extracted book chapters as headings in the same pane.
- Right pane, `How each topic is covered`: grouped by topic, one line per subtopic, reading
  `Covered by: book title, chapter title, sheets start to end`. Book ids are joined to real
  book titles from the TOC books list. A row with no source says so in words.
- Filters read All, Partly covered, Not covered, plus a search box on topic, subtopic and
  chapter title.
- The three header numbers stay: covered with real source, partial, gap, plus the percent
  of syllabus units.
- The checklist tab and the Owner gate card hide internal ids and verdicts such as `C1-08
  NOT_RUN` behind a `Show technical checks` switch. The default view shows the question in
  plain words and a plain state.
- The story segment cards moved out of the main view into a `Story draft` card that opens
  on click and says it is a draft that Step 2b rebuilds.
- No gate behaviour changed. Acceptance is still a click by the Owner or Kilo.

**Verification**

- `npm run build` in `mppsc new nov/frontend`: exit 0, 1947 modules, built in 4.50s, one
  chunk size warning at 546.99 kB.
- `python -m pytest mppsc new nov/step1/tests -q`: 318 passed, 2 skipped, exit 0.
- `python tools/nodash.py "mppsc new nov"`: clean, exit 0.
- Not run: the screen was not opened in a browser. The layout, the mode switch and the two
  filters are checked by the build only.

**Related files**

- `mppsc new nov/frontend/src/views/Step1View.jsx`
- `mppsc new nov/frontend/dist`
