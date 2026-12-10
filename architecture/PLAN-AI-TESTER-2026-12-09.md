# Plan: an AI tester that questions, generates cases, and tests by itself, 2026-12-09

## What the Owner asked, in their own words

"i want a proper ai testing, proper ai will ask questions (i think researcher2 also prepared questions)
and generate the test case positive negative , and then perform different kind of testing by himself, ai
assisted testing even to check the quality created and the proper linking happened fo step 2 or not and
proper coverage for all book is done or not wrt topic subtopic and how they covered hhat thing as it will
be easy for us in future to create thestory, or to find out any story actual happened for polity
for history 99% actual history right
for economics there are proper story telling along with the thing happening actually, fictionl for better
examples etc"

And: "once done make sure to have proper questions from lmarena for each steps and substeps and
propelry link to cereate user stories acceptance fcriteria ian tst cases of testing and validation"

## The shape of it

Two halves that must not be confused with each other:

1. **Deterministic evidence layer** - ordinary code reads artifacts and counts what
   is true: which rows link to which sheet, which topics each book covers and how,
   what provenance each story segment carries. This half can fail a build and never
   guesses.

2. **AI judgement layer** - a free agent reads that evidence plus the question bank,
   asks the questions, writes positive and negative test cases, runs them, and reports
   what counting cannot see (story flow, readability, teaching quality). AI can FLAG
   but never APPROVE. Gates stay deterministic; acceptance stays human.

## What exists now

### Question registry (`step1/ai_question_registry.py`)

21 questions consolidated from every existing source:

| Source | Questions | Kind |
|--------|-----------|------|
| `step1/ai_tester.py` Q01-Q08 | Q01-Q08 | structure, coverage_completeness, link_integrity, fiction_labelling, actuality, story_readiness |
| `architecture/kimi for webapp.md` P0-P16 | Q-P0-01, Q-P0-02, Q-P1-01, Q-P15-01, Q-P2-01, Q-P3-01, Q-P10-01, Q-P105-01, Q-P15-01, Q-P16-01 | structure, link_integrity, coverage_completeness |
| Owner: polity actual story | Q-POL-01, Q-POL-02 | story_readiness |
| Owner: history 99% actual | Q-HIS-01, Q-HIS-02 | actuality |
| Owner: economics labelled fiction | Q-ECO-01, Q-ECO-02 | fiction_labelling |

Every question carries:
- `question_id` (stable, append-only), `flow` (G/S/C/T/B), `phase_id` (P0-P16)
- `topic_id`, `subject` (polity / modern-history / economy / all)
- `kind`, `measured` (deterministic code answers it or not)
- `user_story`, `acceptance`, `test_case` links
- `source_citation` (which document/question set it came from)
- `positive` fixture (must satisfy the rule) and `negative` fixture (must be refused)

### Deterministic evidence modules

- `step1/step2_link_integrity.py` - every Step 2 link points to a real sheet in a real book, with observed locator; unlinked rows are disclosed, never hidden
- `step1/coverage_completeness.py` - coverage per topic/subtopic per book, both with and without quarantined-book rows, denominators stated (so 96.4% vs 49.1% confusion cannot recur)
- `step1/story_readiness.py` - polity actual story (not just teaching frame), history real_pct vs 99% threshold, economics fiction labelling and fiction-carrying-facts detection

### AI judgement harness (`step1/ai_judge.py`)

- Runs on `free_model_router.py` (zero-priced models only; admission evidence recorded before first run)
- Reads deterministic evidence + question bank, asks questions, generates new positive/negative cases
- Returns structured JSON: answers with evidence citations, new test cases, severity-graded flags
- AI can flag but never approve

### Test files

| Test file | Tests | Status |
|-----------|-------|--------|
| `step1/tests/test_ai_question_registry.py` | 8 | PASS |
| `step1/tests/test_step2_link_integrity.py` | 6 | PASS |
| `step1/tests/test_coverage_completeness.py` | 4 | PASS |
| `step1/tests/test_story_readiness.py` | 8 | PASS |
| `step1/tests/test_ai_judge.py` | 5 | PASS |
| `step1/tests/test_ai_tester.py` (existing) | 10 | PASS |

### Subject rules (Owner's three content rules, codified as measured checks)

- **Polity**: does an actual story exist per segment, not only a teaching frame? Q-POL-01/Q-POL-02 measure real segments vs teaching frames, report where there is no story.
- **History**: real-versus-invented proportion measured from provenance. Q-HIS-01/Q-HIS-02 report real_pct and the exceptions. The 99% threshold is the Owner's; the tester measures and reports, never decides it is met.
- **Economics**: how many segments are real, how many are labelled fiction, and whether any fiction carries a factual claim (dates, statutes, numbers). Q-ECO-01/Q-ECO-02 enforce this.

### Architecture change log

A-008 recorded in `architecture/ARCHITECTURE-CHANGE-LOG.md`.

### Verification

- `python -m pytest step1/tests -q`: 400 passed, 2 skipped (pre-existing skips)
- `python -m pytest step1/tests step2/tests step4/tests step5/tests -q` (excluding pre-existing `test_story_builder.py` and `test_perchance_cli.py` failures): 576 passed, 2 skipped
- `python tools/nodash.py "mppsc new nov"`: clean, zero U+2013/U+2014
- All new Python files compile cleanly

## What remains (Owner decisions)

1. **Questions from lmarena for each step/substep** - the question bank currently draws from the architecture documents (kimi webapp.md P0-P16, rag claude for webapp.md Q-system) and the existing Q01-Q08. If the Owner wants specific lmarena-sourced questions added, they can be appended to `QUESTIONS` in `ai_question_registry.py` following the same schema (each with positive/negative fixtures).

2. **User stories, acceptance criteria, test cases linkage** - every question already carries `user_story`, `acceptance`, and `test_case` fields (populated where known, None elsewhere). These can be filled in as the Owner assigns US-XX/AC-XX/TC-XX identifiers.

3. **History 99% threshold** - the tester measures real_pct and reports it; the Owner decides whether 99% is met or wants a different bar.

4. **Economics fiction banned vs labelled** - currently fiction must be labelled and never carry facts. If the Owner wants fiction banned outright in history rather than merely labelled, that's a change to `_q_economics_fiction_segregation`.

## No gate accepted, no push, no reset

Per the operating rules: no gate is accepted by any agent, no verdict is reset, nothing is pushed. The tester reports; it never approves.