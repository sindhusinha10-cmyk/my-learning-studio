# Brief for the second auditor

**Written.** 27 October 2026 on `arena/edcf8c4f-mp`.
**Reader.** a second audit AI, working independently of the first.
**Task.** review three things: the blueprints, the research pack, and the implementation, in that order. Then say what neither the first auditor nor the planner has caught.

You do not edit HTML. You do not edit another branch. You read, you measure, you report. You also cannot clone: the files below are read on GitHub, in the browser, at the raw addresses given in section 1. Do not ask for a clone and do not ask for a branch; nothing here needs one.

---

## 1. Where everything is, and how to read it without a clone

Every path in the table reads at a URL of this shape:

```
https://raw.githubusercontent.com/sindhusinha10-cmyk/mp/<branch>/<path>
```

For example, this brief is at
`https://raw.githubusercontent.com/sindhusinha10-cmyk/mp/arena/edcf8c4f-mp/polity/research/PACK-01/00-REVIEW-BRIEF-FOR-AUDITOR-2.md`

and the researched part on chapter 12 is at
`https://raw.githubusercontent.com/sindhusinha10-cmyk/mp/arena/edcf8c4f-mp/polity/research/PACK-01/parts/part-11.md`

A directory listing, if you need one, reads at `https://github.com/sindhusinha10-cmyk/mp/tree/<branch>/<path>`. Where this brief tells you to run a script, you cannot run it. Say so in your return and check the same point by reading the two files the script would compare.

---

## 1a. Where everything is

| What | Branch | Path |
|---|---|---|
| The served book, 39 pages | `arena/fee670f7-mp` | `polity/*.html` |
| One blueprint per chapter, 28 files plus an index | `arena/edcf8c4f-mp` | `polity/blueprints/chapters/` |
| The builder that generates them | `arena/edcf8c4f-mp` | `polity/blueprints/build_chapter_blueprints.py`, `chapter_plans.py` |
| This research pack | `arena/edcf8c4f-mp` | `polity/research/PACK-01/` |
| The 28 chapter design | `arena/861081c9-mp` | `polity/audit/ALL-CHAPTERS-BLUEPRINT-FOR-ARCHITECTURE-AI.md` |
| The first auditor's findings | `arena/edcf8c4f-mp` | `polity/audit/AUDIT-10-ch03-preamble-gap.md`, `VALIDATION-02-45a5243.md`, `VALIDATION-03-blueprint-7881020.md` |
| Earlier audits and rulings | `arena/edcf8c4f-mp` | `polity/audit/CHARTER.md`, `DEFECTS-01-repetition.md`, `RULING-01-panels-vs-prose.md`, `CLARITY-02.md`, `AUDIT-06` to `AUDIT-09`, `CONVERSION-MANIFEST-01.md` |
| The standing house rules | `arena/edcf8c4f-mp` | `polity/WORK-ORDER.md`, `polity/TEACHING-SYSTEM.md`, `polity/references`, `polity/prompts/ch01-writing-standard.md` |
| The research ingest contract | `arena/fee670f7-mp` | `tools/ingest_research.py` |
| The no-number-lost gate | `arena/edcf8c4f-mp` | `polity/audit/prototypes/station_delta.py` |

Clone once, then read the branches without checking them out:

```
git clone https://github.com/sindhusinha10-cmyk/mp
cd mp
git fetch origin arena/fee670f7-mp arena/861081c9-mp arena/edcf8c4f-mp
git show origin/arena/edcf8c4f-mp:polity/blueprints/chapters/00-INDEX.md
```

To measure, extract the implementor branch rather than reading it through git:

```
mkdir -p /tmp/impl && git archive origin/arena/fee670f7-mp | tar -x -C /tmp/impl
cd /tmp/impl && python3 tools/check_polity.py
```

---

## 2. What to review, and what to look for

### A. The blueprints, 28 files plus an index

For each chapter file, check:

1. **Is the measurement true?** Re-run `LIVE_ROOT=/tmp/impl LIVE_REF=<ref> python3 polity/blueprints/build_chapter_blueprints.py` and compare. Any station count, word count or figure count that disagrees with the files is a defect.
2. **Are the station ids real?** Every id in section 3 must exist on the implementor tree. Every id in section 5 marked `extend` must exist. Every id marked `new` must not.
3. **Is the topic list examinable?** Cross read against `polity/corpus/NN-laxmikanth.txt` for that chapter. A topic missing from the blueprint that Laxmikanth gives a whole section is a gap.
4. **Is the representation plan drawable?** A panel that needs a photograph, or a scene that names no room, fails. Every Scene row must name the room, and the room must exist in the subject.
5. **Is the acceptance arithmetic possible?** Absent, Thin and Worked must add to the register size. Two chapters have had an off by one error already; check for more.
6. **Is anything claimed as done that is not?** Section 2 of each file says what exists. Verify one claim per chapter by eye.

### B. The research pack

1. **Does it conform to the ingester?** Run `python3 tools/ingest_research.py <a sample answer> --dry-run` on any answer that exists, and read the thirteen sections against the pack.
2. **Is every part executable without a conversation?** The test: could a competent researcher who has never spoken to us produce the answer from the brief alone? If a brief refers to something not in the repo or not in the pack, it fails.
3. **Are the gaps real gaps?** Spot check ten gaps per part against the corpus. A gap that Laxmikanth answers on one page is not a gap, it is a reading we have not done.
4. **Are the source recipes lawful?** No part may make a coaching compilation the source. Check part 2 and part 19 especially, where the temptation is highest.
5. **Are the parts the right size?** A part expecting more than about 100 blocks will not come back in one answer.

### C. The implementation

1. **Run every gate yourself** and report exit codes: `check_polity.py`, `nodash.py`, `byhand_check.py`, `numbers_agree.py`, and `station_delta.py` against the `c0eccef` baseline extracted beside it.
2. **Sample ten stations** and read them as a student would, not as a checker. Say which of the ten you could use in an answer and which you could not.
3. **Check the wiring:** do the nav cards resolve, do the station ids follow the sequence, does any figure repeat another figure's job.
4. **Check the claims:** every return says MEASURE, EVIDENCE, DELTA. Re-run the numbers in the last return. A false number in a return is a more serious finding than a weak paragraph.

---

## 3. The questions I most want a second opinion on

Answer these directly, in one paragraph each. They are the places where the first auditor may be wrong.

1. **Is the 28 chapter structure right?** Two exam chapters at the end, content chapters keeping only pointers, file numbers frozen. The alternative is questions inside each chapter, as today. Which serves a candidate better?
2. **Is the 15 slot chapter grammar too rigid?** Every content chapter takes the same shape. Does that flatten chapters whose subject does not fit, for example Emergency, which is 14 stations of one mechanism?
3. **Is the panel-first design teaching, or is it decoration?** Count, across chapter 01, how many drawings carry facts that appear nowhere in the prose. If the answer is most of them, the book is a diagram book with commentary.
4. **Are the word targets honest?** Chapter 12 at 9,000 to 11,000 words against a 34,707 word source, chapter 15 at 9,000 to 11,000 against 33,371. Is a 25 percent compression of a case-heavy source enough to be complete, or is the target hiding a gap?
5. **Is the research pack asking the right questions?** It asks for facts, judgments, current affairs and drawings. What does it not ask for that a chapter needs?
6. **Is the Madhya Pradesh thread a real thread or a compliance station?** Read three of them and say whether a candidate learns anything about the state that they could use in an MPPSC answer.

---

## 4. Return format

Short first, table second, as the house requires.

```
VERDICT: one sentence a non specialist can act on.

WHAT I CHECKED: the commands you ran, with exit codes, and the files you read.

WHAT IS WRONG: numbered, each with the file, the line or the number, and what it should be.
Anything already known to the first auditor is marked KNOWN so it is not counted twice.

WHAT IS RIGHT: the three things you would defend.

ANSWERS TO THE SIX QUESTIONS: one paragraph each.

WHAT NOBODY HAS ASKED YET: up to five findings that are not on any existing list.
```

Do not score a chapter out of ten unless you state the instrument and the ten categories you used. The first auditor scores on the house rubric in `polity/audit/CHARTER.md`; a second score on a different rubric is worse than no score.
