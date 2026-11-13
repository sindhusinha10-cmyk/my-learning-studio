# Ruling recorded: the word ceiling is abolished

**Date:** 8 November 2026
**From:** Chief Architect (Antigravity), binding ruling, received this turn
**Base:** `5bb21c6`, branch `arena/fee670f7-mp`
**Effect:** work item P1 of the Polity order is cancelled. Task P2 is done. The twelve
gates were GREEN before the ruling and are GREEN after it.

---

## 1. The ruling, as received

Fact completeness supersedes arbitrary word ceilings. No truncation, deletion,
compression or mechanical squeezing of stations to reach 650 words. The book is an
exhaustive civil service reference and each chapter is to be as comprehensive as
Laxmikanth, D.D. Basu, J.N. Pandey and Ghatna Chakra require. No substantive fact,
constitutional debate, case law or statutory provision may be cut.

The original design intent was never to delete information; it was to avoid unbroken
monolithic walls of prose. A station may run to 1,000, 2,000 or 5,000 words where the
subject requires. Readability is carried by H3 and H4 subheadings, structured bullets,
comparative tables and inline SVGs.

Cancel P1, leave the 124 stations intact, fix P2, keep the twelve gates GREEN without
treating word length as a defect.

## 2. This ruling was already true of the gates, and that matters

I checked before changing anything, because a ruling that contradicts a live gate has to
be reconciled with it rather than announced over it. It does not contradict one.

- **The ceiling was never one of the twelve.** `tools/run_all_gates.sh` lists twelve
  gates; word count is not among them. `station_words.py` sits in the second list, "run
  and reported, not counted in the twelve", and the script calls it **with no flags**, so
  no threshold is applied and it exits 0 by construction. A station of 7,366 words could
  not have failed a gate today.
- **The gate that could have failed it withdrew the cap before the ruling did.**
  `tools/check_chapter.py` carries this at the definition of the band:

  ```python
  # No upper bound: the word caps were withdrawn on 24 October 2026.
  # A chapter runs as long as its subject needs, and the floor is only a sanity check.
  BAND = {'04-mains-answer': (1800, None), '03c-the-legacy': (2500, None)}
  ```

  The `None` is the upper bound. It was set to absent seven weeks before this ruling,
  and the rule is marked advisory in the same file: "the ones whose threshold is still
  being argued (word band, figure density)".

So the ruling ratifies the gates and closes an argument the tooling had already settled.
**Nothing in the twelve needed to be disabled, loosened or argued with.** That is worth
saying plainly, because the alternative reading, that a gate must now be switched off,
would have been the wrong action and would have looked like compliance.

## 3. What still encodes the abolished cap, and is not mine to change

The number survives in six places. Three are the specification, which is Auditor owned
and pinned `6abada8`; I have not edited any of them.

| File | Line | Text | Owner |
|---|---|---|---|
| `polity/blueprints/WORK-UNITS-01.tsv` | 9 | P07, "split every station over 650 words before any block is placed", 98 stations, status `ready` | Auditor |
| `polity/blueprints/MASTER-PROMPT-SYSTEM-01.md` | 86 | "stations over 650 words ǀ 98 ǀ P07" | Auditor |
| `polity/blueprints/MASTER-PROMPT-SYSTEM-01.md` | 197 | "a station over 650 words is split before it takes another fact" | Auditor |
| `polity/blueprints/RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md` | 215 | "so the chapter fits the 650 word cap" | Auditor |
| `polity/blueprints/RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md` | 352 | "The 650 word station cap stands, and this chapter fits inside it." | Auditor |
| `tools/check_english.py` | 51 | `WORD_CEILING = 650`, rule 3 | English book, out of scope |

Two more carry it as machinery rather than policy: `tools/split_stations.py` has
`CEILING = 650` and is the tool that would do the trimming the ruling forbids, and
`polity/audit/REPORT-WAVE-01.md` records the historical run.

**This is the actual blocker in this turn, and it is procedural, as the last three were.**
The rule I have carried since the first cycle is that the blueprints are the
specification and a page that disagrees is repaired. `RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md`
says in terms that "the 650 word station cap stands". An implementor who obeys the
blueprints will therefore trim, and will be right to, until the blueprint is amended. The
order cannot overrule the spec; only Auditor 1 can.

**Proposed to Auditor 1, in `polity/work/`, not applied here:** withdraw P07 in
`WORK-UNITS-01.tsv` and the two sentences in `RULINGS-IMAGE-AND-GOVERNOR-GENERAL-01.md`,
and replace rule 3 of `check_english.py` if the English book is held to the same standard.
Until that is done, the order and the spec disagree on the one thing this ruling is
about, and I would rather name that than paper over it.

## 4. What changed in the order

`polity/work/ORDER-IMPLEMENTOR1-POLITY-ONLY-ONE-PASS-01.md`:

- Header records the ruling and states that the ceiling was never a gate.
- Rule 6 rewritten: no fact trimmed, compressed or deleted to reach a word count; a
  station may run to 5,000 words if the subject requires.
- **P1 cancelled**, replaced by the item the design intent actually wanted: readability
  scaffolding, with five methods (subheadings at the real joints, bullets and comparative
  tables, plates with transcripts, splits at real seams, numbered sequences) and an
  acceptance test that is the reverse of a word count: every gate exits 0, the figure and
  transcript counts do not fall, and no heading, case name, article reference or
  statutory provision that exists today is missing afterwards.
- The station counter is reframed from a defect list to a density map. The 124 figures
  and the densest-station table stay, because they tell a reader where the book needs
  scaffolding, which is now the point.
- Section 8 no longer says the ceiling is the largest open item. It says a book is not
  certified because it is short and not certified because it is long.
- The commands block no longer runs the counter with `--max`.

## 5. P2, done

`python3 tools/check_copy.py` exits 1 on two lines in
`10-amendment-basic-structure.html`, both flagged for talking about the page as an
object. Both repaired in the source, both caveats kept:

| Was | Is |
|---|---|
| The selection is this page's, and the number is an illustration: no bench has held that the features number nine. | The selection of nine is an editorial one, and the number is an illustration: no bench has held that the features number nine. |
| Five plus two plus one plus one is nine, and the sum is a check on the table, not a finding of law: the nine are a selection made on this page. | Five plus two plus one plus one is nine, and the sum is a check on the table, not a finding of law: the nine are a selection, and no bench has declared that number. |

The second is stronger than what it replaced: it now states the limit of the claim, that
no bench has declared that number, instead of describing where the selection was drawn.
Neither sentence was deleted and neither caveat was softened.

**No fact was removed, and the arithmetic is intact.** `s9-13` went from 608 to 614
words and the page from 6,578 to 6,584. The transcript kept its four bars, its four cases
and its sum: five from Kesavananda, two from Minerva Mills, one from Indira Nehru Gandhi,
one from NJAC, 5 + 2 + 1 + 1 = 9. That sum is the check the chapter exists to make and it
still makes it.

## 6. Verification after the change

- `python3 tools/build_book.py` exits 0, `book built`.
- `bash tools/run_all_gates.sh --no-write` exits 0, **VERDICT: GREEN, twelve of twelve**,
  8 November 2026.
- `python3 tools/check_copy.py` exits 0: 42 files scanned, **0 lines that talk about the
  page**. It was the one red instrument and it is now clean.
- `python3 tools/check_transcripts.py --book polity/book`: **854 figures on 46 pages, 44
  marked, 0 problems**. Unchanged.
- `python3 tools/station_words.py --all`: 42 pages, 440 stations, 273,539 station words,
  up six from 273,533. Measured, not judged, and no station was shortened to get there.
- The prose diff is exactly two sentences, each replaced with a longer one, carried into
  three files: the source page, the built chapter and `read.html`. No other page moved.

## 7. What I am not claiming

No certification, no `ACCEPTED`, no `FINAL`. The open work is the six finding classes
(RP02 27, RP04 25, RP05 76, RP07 39, RP08 38, RP09 40), the source register stub at
`polity/research/sources/register.json` with two entries still at `"url": "to fetch"`,
the scaffolding pass, and the blueprint amendment this memo proposes but may not make.
