# Plan: an AI tester that questions, generates cases, and tests by itself, 2026-12-09

## What the Owner asked, in their words

"i want a proper ai testing, proper ai will ask questions (i think researcher2 also prepared questions)
and generate the test case positive negative , and then perform different kind of testing by himself, ai
assisted testing even to check the quality created and the proper linking happened fo step 2 or not and
proper coverage for all book is done or not wrt topic subtopic and how they covered hhat thing as it will
be easy for us in future to create thestory, or to find out any story actual happened for polity
for history 99% actual history right
for economics there are proper story telling along with the thing happening actually, fictionl for better
examples etc"

## The shape of it

Two halves that must not be confused with each other:

1. **Deterministic evidence.** Ordinary code computes facts from the artifacts: which rows link to which
   sheet, which topics are covered by which book, how they were covered, what provenance each story
   segment carries. This half never guesses and can fail a build.
2. **AI judgement.** A free agent reads that evidence plus the question bank, asks the questions, writes
   positive and negative test cases, runs them, and reports what a machine count cannot see, such as
   whether a passage reads like a story or like a list.

The AI half must not hold credentials in code and must not be the only thing standing between a bad
artifact and the Owner. Where the AI judges, the deterministic half still records the raw counts.

## The question bank comes first

The Owner believes Researcher2 prepared questions. An inventory is running now to find every existing
question bank, interrogation directive, test-case prompt, quality scorer and stage criteria register, and
to say which are live and which are abandoned. Nothing new is written until that returns, so the tester
asks the real questions instead of invented ones. Output:
`work/coordination-v1/AI-TESTING-ASSET-INVENTORY-2026-12-09.md`.

## Test kinds, and what each one is allowed to conclude

| kind | question it answers | evidence it needs |
| --- | --- | --- |
| structure | does the artifact have the shape the contract requires | node and row fields, statuses, hashes |
| legibility | can a reader read every heading that earns credit | `step1/legibility.py` plus book ids |
| link integrity | does every Step 2 link point at a real sheet in a real book, with an observed location | link audit rows, sheet ranges, locator evidence |
| coverage completeness | for every book, every topic and subtopic, is it covered, partly covered or refused, and by what method | coverage rows with `status`, `verdict`, `part_conflict`, `story_segment_source` |
| story readiness | can this material become a story, and is there an actual story for this subject | `story.json` segments, beats, provenance, unplaced units |
| actuality | is the history real | provenance REAL versus FICTIONAL per segment and per claim |
| fiction labelling | is every invented example labelled as invented, and is it used only to illustrate | fiction notes, segment provenance, prose markers |

## Positive and negative cases

Every question in the bank produces two cases, not one:

- **Positive:** a fixture that must satisfy the rule, proving the check can pass.
- **Negative:** a fixture that must be refused, proving the check can fail.

A gate that has never been shown to fail is not a gate. This is the lesson from the unreadable headings:
every structural check passed because a garbage title is a non-empty string.

## The Owner's content rules, stated as checks

- **Polity:** find out whether an actual story happened. The tester reports, per segment, whether real
  events support it or whether it is a teaching frame, and says plainly where there is no story.
- **History:** about 99 percent actual history. The tester measures the real proportion from provenance
  and reports the number, the method and the exceptions rather than asserting the target is met.
- **Economics:** storytelling alongside what actually happened, with fiction only for better examples and
  clearly labelled. The tester reports how many segments are real, how many are labelled fiction, and
  whether any fiction carries a factual claim.

These are thresholds the Owner owns. The tester measures and reports; it does not decide that 99 percent
is satisfied.

## Order of work

1. Inventory the existing question and test assets. Running now.
2. Consolidate one question bank per step, keeping the original wording, marking duplicates.
3. Build the deterministic evidence layer with positive and negative fixtures, tests written first.
4. Build the AI judgement harness: it loads the bank, reads the evidence, generates cases, runs them and
   writes one structured report plus a readable summary.
5. Run it against the current artifacts for all three subjects and report what fails today.
6. Record the verdicts through `tools/pipeline_state.py` without resetting anything.

## Rules that do not change

No gate accepted by any agent, `accept_toc` stays PENDING_M4_REVIEW, C1-04 stays BLOCKED. No push, no
reset, no servers or background processes, no edits outside a lane, zero U+2013 and zero U+2014, and no
credential or free-model configuration access. The tester reports; it never approves.
