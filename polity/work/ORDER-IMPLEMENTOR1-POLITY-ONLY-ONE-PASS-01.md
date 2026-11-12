# Order: Implementor 1, Polity only, one pass

**Issued:** 8 November 2026
**For:** Implementor 1
**Supersedes:** every earlier Implementor 1 order, and the all-books order. Every earlier scope is closed.
**Status of the book at issue:** builds clean, twelve gates GREEN, `4d1cfa8`; the chapter 10
copy repair is applied and the copy instrument is clean (section 5, P2).
**Amended 8 November 2026 by the Chief Architect's binding ruling:** the 650 word
station ceiling is **abolished**. Fact completeness supersedes it. Read section 5 P1
before you touch a long station.
**The ceiling was never a gate.** `tools/station_words.py` is one of the instruments
run and reported, not one of the twelve, and the twelve call it with no `--max` flag,
so no threshold is enforced by the run. Abolishing it changes no gate result. The
twelve were GREEN before the ruling and are GREEN after it.

This file is committed so that it can be opened. Three earlier orders were written
in conversation and never committed, and each time the implementor was asked to
execute a file that did not exist on any ref. Read this section, then work.

---

## 0. The one rule about this document

If this file is not on your branch, stop and say so. Do not reconstruct it from
memory, do not accept a paraphrase in a chat message as the order, and do not
begin work on a scope you were told about but cannot open. The order is the file.
Everything else is a summary of the file.

---

## 1. Scope: Polity only

Your assignment is the Polity book on this branch. Nothing else.

**In scope**

- `polity/book/src/*.html`, 42 pages, the chapter sources.
- `polity/figures/`, `polity/assets/` and the plates those pages declare.
- `polity/CURRENT-AFFAIRS-REGISTER.md` and the current affairs blocks inside pages.
- The PSC surface: `28a` to `28e` (prelims) and `29a` to `29e` (mains).
- `polity/work/`, for your own reports and proposals.
- `tools/` only where a gate is implementor owned and broken.

**Out of scope, closed, not yours**

- Economics. Referred to Auditor 2 separately.
- English. Referred to Auditor 2 separately.
- `economy/`, `english/`, the Economy and English branches, and the researcher packets behind them.
The Economy and English books carry their own failings and their own gate set. They are
not a reason to touch Polity and they are not a reason to stop. If you are asked to
pick them up, refuse and cite this line.

---

## 2. The tree that counts

Two source trees exist. Only one is live. Do not measure the other one.

| Path | State | Use |
|---|---|---|
| `polity/book/src/` | live, 42 pages, 2.47 MB | the only tree you edit |
| `polity/book/` | built output | generated, rebuild, never hand edit |
| `polity/src/` | retired stubs, 44 files, 18 under 2 KB | ignore entirely |

The reason this matters: `tools/audit.py` reads `polity/src/`, the retired tree. It
will tell you a chapter has `0/12` blocks and `0` words when the live page for that
chapter is 21 KB. Its block coverage, word count and scale columns are measurements
of a tree nobody ships. **Do not quote `tools/audit.py` as progress, and do not
repair anything it reports.** The live measure is the twelve gates below, which read
`polity/book/src/`.

`tools/build_book.py` sets `ROOT` to `polity/book` and reads `polity/book/src/`. That
is the build. `python3 tools/build_book.py` writes the served pages.

---

## 3. Non-negotiable rules

Carried forward. They are not renegotiable and a conflict with any of them is a
blocker, not a judgment call.

1. **The blueprints are the specification.** `polity/blueprints/`, pinned `6abada8`,
   read only. When a page disagrees with a blueprint, the page is repaired.
2. **Do not invent a fact whose source cannot be opened.** Report the dependency and
   continue with the rest. If an official source cannot be opened, remove or
   neutralise the unsupported wording and report the exact source blocker.
3. **Banned sources:** Wikipedia, NextIAS, any coaching material, YouTube. A link in
   an order is a lead, not evidence, until it is opened.
4. **Never write `ACCEPTED` or `FINAL`.** New content findings are disposed of by
   Auditor 1. Prior station level acceptance records are history: do not overwrite,
   revise or revoke them.
5. **Auditor owned, read only:** `polity/audit/`, `polity/blueprints/`,
   `polity/speckit/STORY-LEDGER-01.tsv`, the Auditor tools and instruments. Propose
   changes in `polity/work/`. Do not add ledger rows. That ledger has 830 rows and
   none of them are yours.
6. **No fact is trimmed, compressed or deleted to reach a word count.** There is no
   word ceiling. A station may run to 1,000, 2,000 or 5,000 words if the subject
   requires it. Length is read through scaffolding, not through subtraction: see P1.
7. **Blockers are resolved by real remedy.** Trimming the requirement, lowering a
   threshold or deleting the check is not a remedy.
8. **Do not change Auditor owned test tools.** If a gate is wrong, say so in
   `polity/work/` and leave the gate alone.
9. **Preserve the arithmetic.** The counts that add up in the pages, including the
   nine features of basic structure and the by-case sum, are checks and must keep
   adding up.
10. **Do not touch the withheld answer key** on `28d-prelims-mocks.html`. Three
    sentinel lines mark it withheld. Leave them.
11. **Do not reopen `s12-1`.** Do not touch the W7 rows, other chapters, or the
    global print CSS.
12. **Own branch, scoped commits, no push.** Commit on your assigned branch. One
    atomic commit per chapter. Do not push. Do not rebase. Do not force push.
13. **Do not stage unrelated worktree changes.** Commit what you changed and nothing
    else.
14. **No approval request between steps.** Complete the pass.

---

## 4. Where the book actually stands

Measured on `c382168` by the tools in `tools/`, not estimated. Re-run these before
you trust them; the commands are in section 6.

**Build and gates**

- `python3 tools/build_book.py` exits 0, writes 42 pages plus index, and leaves the
  worktree clean. The build is byte identical to the committed output.
- `bash tools/run_all_gates.sh` exits 0. Twelve of twelve GREEN.
  figures 818/818 pass, chapters 29/29 pass, gaps 36 treated and 0 absent, parity 7
  rules and 0 findings, render clean, markers none surviving, numbering agrees, keys
  30 keyed answers and 12 mains items with 0 disagreements, images resolve, plates
  carry their slots, dashes none.
- Reported and not counted in the twelve, all currently passing except one:
  current affairs, links, plates, annot, fonts, self containment, facsimile, station
  words, register, by hand, transcripts (854 figures on 46 pages, 44 marked, 0
  problems). The exception is **copy**, which exits 1 on two lines. See P2.

**Scale, by the station counter**

`python3 tools/station_words.py --all` gives:

- 42 pages, **440 stations**, **273,533 station words**.
- 124 stations are above 650 words, 28 per cent, and ten pages sit wholly under that
  figure. **Under the ruling these are not defects.** The list below is where the book is
  dense, which is where a reader most needs subheadings, tables and plates. It is a
  scaffolding plan, not a repair list.
- The unit is the page in `polity/book/src/`, `<svg>` is removed before counting, and
  a station is an `h2` with an `id` running to the next `h2`. Two people counting
  the same page get the same number.

The densest stations, so you can sequence the scaffolding:

| Station | Words | Page |
|---|---|---|
| `p3-s6` | 7366 | 01c-crown-and-transfer |
| `p3-s23` | 4854 | 01c-crown-and-transfer |
| `p2-s7` | 3822 | 01b-company-rule |
| `p3-s8` | 2883 | 01c-crown-and-transfer |
| `p3-s14` | 2721 | 01c-crown-and-transfer |
| `p3-s10` | 2605 | 01c-crown-and-transfer |
| `s27-2` | 1923 | 28b-prelims-upsc |
| `s27-4` | 1906 | 28c-prelims-mppsc |
| `s22-2` | 1439 | 23-constitutional-bodies |
| `s22-3` | 1419 | 23-constitutional-bodies |
| `s18-6` | 1418 | 19-centre-state-relations |

Pages by number of stations over 650 words: `01c` 27 of 29, `19` 11 of 20, `16` 9 of
18, `17` 6 of 17, `23` 6 of 10, `24` 6 of 21, `01b` 5 of 11, `08b` 4 of 14, `08c` 4
of 13, `13` 4 of 19, `25` 4 of 6, then `03b`, `10`, `12` at 3, then the tail.

**Sources**

- Every page carries a Sources block. 40 current affairs blocks carry a
  `data-source` label, 39 of them distinct and specific, naming an instrument, a
  judgment, a notification or a record. That is the citation discipline in use.
- `polity/research/sources/register.json` is a stub: three entries, one verified
  against Article 117(3), two marked unverified with `"url": "to fetch"` (articles
  262 and 263). It is not the book's source of truth and it is not wired to a gate.
  Either finish it or record it as retired. See P4.
- `polity/facts/` holds 27 candidate files, chapter by chapter. `polity/corpus/`
  holds 28. `polity/audit/FACT-LEDGER-IMPLEMENTOR-01.tsv` has 15 rows and is Auditor
  owned; read it, do not extend it.

**Current affairs**

`polity/CURRENT-AFFAIRS-REGISTER.md`, standing "as of" date **23 October 2026**,
Window A 1 January 2020 to 31 December 2024 and Window B 1 January 2024 to today,
overlapping on purpose. Flags are `V` verified, `v` verified from a document in this
repo, `?` known but not re-verified and therefore not published, `X` superseded. 28
pages carry current affairs blocks in the source; 40 blocks in the built pages carry
the full field set. The gate passes. Anything you add must carry all seventeen
fields, a derived window and a live review date.

---

## 5. Work items

Each item carries its own acceptance test. An item is done when the test passes on a
fresh gate run, not when the edit is made.

### P1. CANCELLED. Readability scaffolding, and not one fact removed

**The item as first issued is cancelled by the Chief Architect's ruling of 8 November
2026.** The 650 word ceiling is abolished. No station is to be truncated, compressed or
mechanically squeezed to a number. The book is an exhaustive civil service reference and
every chapter is to be as comprehensive as Laxmikanth, D.D. Basu, J.N. Pandey and Ghatna
Chakra require. No substantive fact, constitutional debate, case law or statutory
provision may be cut.

The design intent that the number stood for still holds, and it is now the item. A long
station must not read as an unbroken wall of prose. The remedy for that is structure,
never subtraction.

**What to do on a long station**

1. Give the station `h3` and `h4` subheadings at the real joints in its argument, so a
   reader can see the shape before reading the words.
2. Turn enumerations that are genuinely lists into structured bullets, and parallel
   facts that are genuinely parallel into a comparative table.
3. Move the part that is a picture into a plate with a transcript that reads the picture
   in order. A plate buys legibility; it does not remove the fact.
4. Split the station at a real seam where the seam exists, each half taking its own `h2`
   and `id`, and register the new station.
5. Where the argument is a sequence, let the sequence show: numbered steps, a ladder, a
   timeline.

**Acceptance:** every one of the twelve gates exits 0; the figure count does not fall and
the transcript count does not fall; no heading, no transcript sentence, no case name, no
article reference and no statutory provision that exists today is missing afterwards; and
`polity/work/` carries the before and after station count so that a reviewer can see that
the words were reorganised and not removed.

**Explicitly forbidden:** deleting a paragraph of substance, deleting a transcript,
deleting a current affairs block, shortening a quotation, dropping a case citation, or
merging two facts into one sentence to save a line. If a station is 5,000 words because
the material runs to 5,000 words, leave it at 5,000 words and scaffold it.

**On the instrument:** `tools/station_words.py` stays as a measuring tool and its count is
still worth reporting, because a reader can see where the book is dense. It is not a
defect list. Do not run it with `--max` and do not treat its band as a target.

### P2. The two copy lines in chapter 10. DONE this pass

`python3 tools/check_copy.py` exited 1 on two lines in
`10-amendment-basic-structure.html`, both flagged for pointing at the page as an object.
Both are repaired in the source and the instrument is clean: 42 files scanned, 0 lines
that talk about the page.

| Was | Is |
|---|---|
| The selection is this page's, and the number is an illustration: no bench has held that the features number nine. | The selection of nine is an editorial one, and the number is an illustration: no bench has held that the features number nine. |
| Five plus two plus one plus one is nine, and the sum is a check on the table, not a finding of law: the nine are a selection made on this page. | Five plus two plus one plus one is nine, and the sum is a check on the table, not a finding of law: the nine are a selection, and no bench has declared that number. |

Both caveats survive and both are stronger, because the second now says what the limit
is rather than where the selection was made. No fact, case, article or count was
removed; the station `s9-13` went from 608 to 614 words and the page from 6,578 to
6,584, so the repair added words rather than taking them. The transcript kept its four
bars, its four cases and its sum.

**Acceptance met:** `python3 tools/check_copy.py` exits 0; `check_transcripts.py` still
reports 854 figures on 46 pages, 44 marked, 0 problems.

### P3. Current affairs review discipline

The register's standing date is 23 October 2026. Forty blocks carry a review date in
the built pages. Check that no block is past its own `data-review-by`, that every
block's `data-source` names something a reader could go and open, and that no item
flagged `?` has reached a page.

**Acceptance:** `python3 tools/check_current_affairs.py` exits 0, and a written count
in `polity/work/` of blocks by flag and by review date.

### P4. Resolve the source register stub

`polity/research/sources/register.json` holds three entries and two of them say
`"url": "to fetch"`. That is a stub that reads like a register. Either:

- finish it for articles 262 and 263 against the Constitution, with the retrieved
  text, the must-match terms and the never terms, and bring it into line with the
  labels the current affairs blocks already use; or
- retire it in `polity/work/` with a line saying the citation discipline lives in the
  `data-source` labels and the facts files, and that this file is not a gate input.

Either answer is acceptable. A third entry marked "to fetch" left in place is not.

**Acceptance:** the file has no `to fetch`, or a retirement note exists and says why.

### P5. The open finding classes

Five classes are open and unchanged from the last audit cycle: `RP02` 27, `RP04` 25,
`RP05` 76, `RP07` 39, `RP08` 38, `RP09` 40. They are the open work now that the ceiling is
gone, and they are taken in that order. Each finding is repaired in the page, not in the
finding. A finding you believe is wrong is
answered in `polity/work/` and left open; it is not closed by you.

**Acceptance:** a fresh count of each class in `polity/work/`, with the delta, and no
class repaired by deleting the passage that carried the defect.

### P6. Keep the visual and transcript surface green

854 figures on 46 pages, 44 marked as requiring a transcript, zero problems. 818
figures pass `figcheck --strict`. No displayed figure is below the 11 px floor; the
render gate measures a 19 px root and a 47 rem page and reports the worst case at
697.2 px on three pages and forty figures.

**Acceptance:** those five numbers do not get worse. A new plate carries a declared
slot set, a transcript, and a `data-source`.

### P7. The PSC surface

`28a` to `28e` and `29a` to `29e` are in scope and two of them hold the largest
stations in the book. `28d-prelims-mocks.html` holds a withheld key: do not open it.
`28e` and `29e` are ledgers; check their rows agree with the pages they point at.

**Acceptance:** the keys gate reports the same 30 keyed answers and 12 mains items
with zero disagreements, and no answer key is exposed.

### P8. Report

One report in `polity/work/`, dated, carrying the gate table before and after, the
station count before and after, the finding class deltas, every blocker with the
source that would clear it, and an explicit statement that no whole book
certification is claimed. Auditor 1 reruns the checks independently and records
acceptance. Open blockers mean no whole book certification, and that is your line to
repeat, not to soften.

### P9. The chain, on the historical spine

Added 9 November 2026 after the pedagogy research in
`polity/work/RESEARCH-STEP-BY-STEP-LEARNING-01.md`. This is the step-by-step layer the
four phase invariant in the master blueprint already requires and Polity has not
applied.

A chapter's chain is six fields, placed above its first station, and it changes no
station:

| Field | The question |
|---|---|
| Demand | what was asked for, in whose words |
| Actor | who asked, and who refused |
| Forum | where it was asked, and who could grant it |
| Instrument | the exact section, article, proviso or clause that answered it |
| Outcome | what changed, for whom, with the number |
| Gap | what was asked for and not granted, and where it came back |

The Gap field is never empty. A chain that ends "the demand was granted" is a summary;
a chain that ends with the half that was refused, and the year it returned, is an
answer.

Do it in this order: `01a`, `01b`, `01c`, `02`, `03a`, `03b`, `05`. Then the current
affairs chapters, if the seven work.

**Acceptance:** for each of the seven, a reader who reads only the chain can state the
chapter's argument in six lines; every field points at a station in the same page; and
every Instrument and Outcome line carries a date and a text, not a generalisation.

### P10. Retrieval, twelve chapters

Six questions per chapter, answers one scroll below, drawn **only** from material
already on the page. Twelve pages in the first pass, the twelve most examinable. This
is the cheapest learning gain in the book and there are currently zero recall blocks in
42 pages.

**Acceptance:** every answer is findable in the page's own text; the keys gate still
reports the same 30 keyed answers and 12 mains items with zero disagreements; no
question introduces a fact the page does not already carry.

### P11. Your own research, and then disagree with mine

You are asked to do the research for P9 yourself, not to adopt mine. Open Austin,
*The Indian Constitution: Cornerstone of a Nation*, and one of Kothari, *Politics in
India*, or Khilnani, *The Idea of India*. Take one chapter, write its six field chain
from those sources, then compare it with the chain in the research memo and report
**the disagreements**.

Where we disagree, that disagreement is the finding, not a defect in either of us. Send
it to the Chief with both chains side by side.

**Acceptance:** one chapter, two chains, a named list of disagreements, and for each
disagreement the passage that settles it.

**What you may not do in P9 to P11:** cut a word from a station, add a recall question
whose answer is not already on the page, or cite a book you have not opened. A source
you cannot open is a blocker to report, not a citation to write.

---

## 6. The commands

Run from the repository root.

```bash
python3 tools/build_book.py                      # exit 0, "book built", worktree clean
bash tools/run_all_gates.sh --no-write           # exit 0, VERDICT: GREEN, twelve of twelve
python3 tools/station_words.py --all             # 440 stations, a density map, no threshold
python3 tools/check_copy.py                      # exit 0, 42 files, 0 lines about the page
python3 tools/check_transcripts.py --book polity/book   # 854 figures, 44 marked, 0 problems
python3 tools/check_render.py --book polity/book        # figures, floor 11 px
python3 tools/figcheck.py --strict               # 818 pass, 0 fail
```

`GATE_DATE=YYYY-MM-DD bash tools/run_all_gates.sh` writes
`polity/work/GATE-RUN-<date>.tsv`. `--no-write` runs without writing it. A gate piped
into something is not a gate result; read the exit, not the echo.

---

## 7. Commits

- One atomic commit per chapter. Message states the chapter, what changed and the
  before and after gate state.
- Do not commit generated output unless the build changed it and the change is the
  point.
- Do not commit `polity/work/GATE-RUN-*.tsv` unless you are quoting it.
- Do not push. Do not rebase. Do not force push. If your branch is behind, fetch,
  verify, and report rather than rewriting history.
- Do not stage anything you did not change.

---

## 8. What you may not conclude

You may not write `ACCEPTED`, `FINAL`, or any equivalent. You may not claim a volume
is complete, a book is certified, or the Polity work is finished. The open work is the
finding classes in P5, the source register in P4, and the scaffolding in P1, and none of
them is closed by a word count. A book is not certified because it is short, and it is
not certified because it is long.

---

## 9. If you are blocked

Say what is blocked, what you tried, what the source is that would clear it, and what
you did instead in the meantime. Then continue with the next item. A blocker on one
item does not stop the pass. Three cycles have now been lost to an order that could
not be opened and to work that stopped at the first refusal; the remedy for both is
in section 0 and in this paragraph.
