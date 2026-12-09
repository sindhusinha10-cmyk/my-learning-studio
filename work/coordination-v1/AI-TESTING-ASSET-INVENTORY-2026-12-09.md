# AI testing asset inventory, 2026-12-09

Step 1 of PLAN-AI-TESTER-2026-12-09.md. This is what actually exists on disk, checked by
listing and reading files, not by memory. Nothing here is a claim that an asset works; it says
where the asset is and what it appears to be for.

## Question banks and interrogation directives (existing, not new)

| path | what it is | state |
| --- | --- | --- |
| `prompts/researcher1/DIRECTIVE-RESTORE-SELF-QUESTIONING-ENGINE.md` | the self-questioning engine directive | present |
| `mppsc new nov/prompts/DEEPAI-USER-STORIES-AC-AND-TESTCASES-PROMPT.md` | user stories, acceptance criteria and test case generation prompt | present |
| `work/factory/manuals/teaching-style/MASTER-QUESTION-AND-PLACEMENT-REGISTER.md` | master question and placement register | present |
| `work/factory/evidence/CLAUDE-KIMI-QUESTION-CROSSWALK-01.md` | question crosswalk between two review lanes | present |
| `book/audit/AUDITOR2-OPEN-QUESTIONS-LOG.md` | auditor open questions | present |
| `book/audit/INTER-AGENT-QUESTIONS-AND-DOUBTS-REGISTRY-01.md` | inter-agent questions registry | present |
| `work/researcher-2/knowledge-base/QUESTION-ENGINE-CORRECTION.md` | correction to the question engine | present |
| `work/researcher-2/knowledge-base/deepai-prompt-design/PHASE-QUESTION-*.md` | per-phase question sets | present |
| `economy/research/QUESTION-LEDGER-01.tsv` | economy question ledger | present |
| `economy/research/QUESTION-COVERAGE-LEDGER-01.tsv` | economy question coverage ledger | present |
| `economy/work/cline-lane-c/CLINE-C-QUESTION-PROPOSALS-01.tsv` | proposed questions from one lane | present |
| `subjects/webapp-planning/CHIEF-QUESTIONS.md`, `subjects/KILO-OWNER-QUESTIONS.md` | open questions to Owner | present |
| `work/consultation-02/04-OPEN-QUESTIONS.md`, `work/next-phase/*/QUESTIONS.md` | consultation and phase questions | present |

The Owner's recollection is correct: Researcher2 and the surrounding lanes did prepare question
material, and it is spread across at least these files rather than one bank. Consolidating them
into one bank per step is step 2 of the plan and is not done yet.

## Deterministic check modules that already exist in `mppsc new nov/step1/`

These are the measured half. They are real modules with real functions, not stubs.

| module | purpose | entry points |
| --- | --- | --- |
| `legibility.py` | refuse headings that cannot actually be read | `is_unlegible`, `mark_row`, `unlegible_detail` |
| `link_audit.py` | prove a link points at a real sheet in a real book | `audit_row`, `verdict`, `audit_coverage` |
| `coverage_map.py` | map syllabus units to rows and segments | row and segment mapping helpers |
| `story_coverage.py` | join story segments to coverage rows | `run`, `story_only_gates` |
| `fiction.py` | propose and refuse fiction, keep it labelled | `propose_fictions`, `refused_fictions`, `merge_story` |
| `story_builder.py` | build story segments from skeleton nodes | part and beat mapping |
| `validator_guard.py` | stop a validator passing on its own low ratio | `assert_ratio_checks_real` |

## What was added today

`mppsc new nov/step1/ai_tester.py` plus `mppsc new nov/step1/tests/test_ai_tester.py`.

It is the deterministic evidence layer described in the plan. It reads `coverage.json`,
`story.json` and `skeleton.json` for a subject and counts what is true. It holds no credentials,
calls no model, and cannot approve anything.

Eight questions, each with a positive fixture that must pass and a negative fixture that must be
refused. The tester checks itself first: if a question passes both fixtures or fails both, it is
reported as defective rather than trusted.

| id | kind | question |
| --- | --- | --- |
| Q01 | structure | are all three artifacts present |
| Q02 | coverage completeness | is at least 90 percent of units fully covered |
| Q03 | coverage completeness | is every unit at least partly covered, no gaps |
| Q04 | link integrity | does every row carry a link block |
| Q05 | link integrity | does every row carry an observed locator |
| Q06 | fiction labelling | is every fictional segment labelled |
| Q07 | actuality | is the real share at or above the Owner threshold |
| Q08 | story readiness | does every unit sit inside a story segment |

## What this inventory does not claim

- It does not claim the existing question banks are consistent, current or free of duplicates.
- It does not claim the deterministic modules are wired into the pipeline. `heading_recovery.py`
  is present but not imported by `toc_extractor.py`, which is a known open gap.
- It does not claim any subject passes. The measured result is in the report below and most
  subjects fail several questions today.
