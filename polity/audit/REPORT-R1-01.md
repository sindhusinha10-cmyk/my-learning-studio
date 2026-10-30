# R1 report: the twenty chapters whose number was one too high

**For.** the user and the planner, auditing `arena/fee670f7-mp`.
**At.** parent `e624b49` (plate 1 at `s2-2`). This round is one commit on top of it, and the hash is in the PR comment that carries this report, because a file cannot print the hash of the commit that adds it.
**Amended.** The two counts of items on `01c-crown-and-transfer` in lines 4 and 7g were wrong in the first version of this report, which said two four option items where the page has four. Nothing else changed and no page, tool or figure was touched by the amendment.
**Scope.** R1 alone. No page, no station, no figure, no item, no anchor and no file name was created, deleted or moved. R2 was not started.

---

## 1. The eight lines

**1. Round.** R1, the numbering sweep. Created: `polity/audit/REPORT-R1-01.md`. Edited: `tools/check_numbering.py`, `tools/build_book.py`, and 22 pages under `polity/book/src/`; the build then rewrote the 30 served pages, `polity/book/index.html` and `polity/book/read.html`. Commit: one, on `arena/fee670f7-mp`, parent `e624b49`.

**2. The baseline, re-run before anything was changed.** The four commands of `PROMPT-15` section 1, on this tree:

```
git log --oneline -3
e624b49 Plate 1 at s2-2: 389 seats planned, 296 filled, 207 in the room
5e078ce Third round, addendum: two corrections, the 1952 vote and the count in Article 21
cba5af2 Third fix list: fifteen corrections on chapters 02, 03 and 12, s3a-9 built, four pointers reworded

python3 tools/check_numbering.py | tail -3
TOTALS: headings 370, plain visible number 370, lettered 0, disagreeing 0
REFERENCES: 158 tokens, 143 point at a station, 15 are decimal magnitudes and not references,
            0 carry an old label only, 0 point nowhere
SWEEP: labels and references agree with the metadata          exit 0

grep -c '^[^#]' tools/figure_allow.tsv
93                        (chapter 02 holds 5 of them)

grep -o '<figure' polity/book/*.html | wc -l
782                       (see line 7, item a: read.html embeds the whole book)
grep -oh 'id="s[0-9]*[a-z]*-[0-9]*"' polity/book/src/*.html | sort -u | wc -l
357
```

Three of the four numbers match the plan exactly. The figure command does not, and line 7 says why. On the 30 built pages, which is the measured tree the plan means, the count is **391 figures and 357 stations**.

**3. Stations.** **357** unique station ids before and after, so no id changed, as R1 section 6.5 requires. The 23 blueprints that name a built page sum to **348** stations, which is the number they were measured at on `9ec1943`; the tree has added nine since. No station's text is `to verify` only. Every station on all 29 pages carries a `data-num` that is now the same as its blueprint chapter.

**4. What this round was meant to produce.** Nothing but the mapping: no page, no item, no model, no plate. Produced: 0 of each. The book still prints the six items of the drill on `01c-crown-and-transfer`, four of which carry four options and a key (items 2, 3, 5 and 6), one of which is a statements item answered "(i) and (iii)" with no options printed (item 1), and one of which is a fill in the blank (item 4). **0** items carry a paper, a year, a number, four options and an official key. That count is unchanged by this round and is what R7 is for. An amendment to this report corrects the count first written here, which was two.

**5. Checkers, exit codes pasted.**

```
python3 tools/build_book.py                    exit 0   ALLOWED: 93 figure problem(s) under 93 allowance line(s), cap 93
python3 tools/build_book.py --check            exit 0   book checks out
python3 tools/build_book.py --stale            exit 1   STALE: 0 page(s) behind or ahead of their own source
python3 tools/check_units.py                   exit 0   UNIT CHECK: 19 count(s) without a base on 29 page(s)
python3 tools/check_numbering.py --blueprints DIR  exit 0
    BLUEPRINT RULE: 29 of 29 page(s) print the display number their blueprint states
    TOTALS: headings 370, plain visible number 370, lettered 0, disagreeing 0
    REFERENCES: 158 tokens, 143 point at a station, 15 are decimal magnitudes, 0 old label, 0 nowhere
    SWEEP: labels, blueprints and references agree
python3 tools/check_polity.py                  exit 0   checked 40 pages, 774 diagrams, all clean
python3 tools/nodash.py                        exit 0   no dashes on the served surfaces
```

`--stale` exits 1 while printing zero stale pages; that is how the tool has always exited, and the plate report records the same.

**6. `figure_allow.tsv`: 93 before, 93 after.** No line added, none removed, none edited. `git status` does not list the file.

**7. Numbers in the plan that this tree contradicts.** Eight of them, named.

a. **The figure command.** `grep -o '<figure' polity/book/*.html | wc -l` prints **782**, not 391, because `read.html` is the whole book in one file and carries every one of the 391 a second time. The 30 chapter pages carry 391. The plan's number is right and its command double counts; the command should exclude `read.html`.

b. **"one to chapter 26".** No reference in the book points at chapter 26. The only `chapter 26` in the tree is `the shelf's chapter 26`, the Laxmikanth chapter cited at `16-supreme-court` line 794. The seven references to chapter 27 exist and are resolved below. The count in R1 section 2 is eight; the tree has seven.

c. **"23 of 23 pages".** The blueprint rule reports **29 of 29**, because the 23 blueprints of chapters 04 to 23 name 22 pages and the 3 blueprints of chapters 01 to 03 name the other 7. 23 is the number of chapters, not of pages. The 13 page files the blueprints name and this tree does not have are absent from the check, not failed, exactly as R1 section 6.2 asks.

d. **`polity/blueprints/chapters/` is not on this branch.** R1 section 4.1 says to read the blueprints by file name, and `PROMPT-13` section 4 says a page whose blueprint is missing is a failure. The directory exists only on the planner branch, and the standing rule is that I do not copy the planner's files into this branch. So the checker takes `--blueprints DIR`, prints a named NOTE when the directory is absent, and this round ran it against a read only extraction of `auditor-tmp` at `6abada8` in `/tmp`, which is not part of the tree. Before the mapping was applied the rule failed **22 of 29 pages across 22 blueprints**; after it, 0. If the rule is to gate this tree rather than be run by hand, the 27 chapter blueprint files have to be added here deliberately. That is your call, not mine, and it is the one thing this round leaves half done.

e. **The contents rail still prints a bare `28`.** `tools/build_book.py` carries `('28-elite-document', '28', ...)` as a planned entry, so `index.html` shows a row numbered 28 for a page that does not exist, while blueprint 28 is the Mains Answer Lab. `polity/blueprints/chapters/00-INDEX.md` says that slot must go because that content is display 03. It is outside the twenty pages, so I did not touch it. It is the last number in the contents that the blueprints contradict.

f. **Two tracked served pages no source builds.** `polity/book/01a-historical-background.html` and `polity/book/01b-crown-rule.html` are in git, print `Chapter 01`, and are not in `BOOK`, so `--stale` and the build never look at them. They are leftovers of an older file naming. Not deleted in this round.

g. **"2 MCQ items" is four in this tree, and "0 verified PYQ items" cannot be re-derived.** Four items carry four options and a key, all on `01c-crown-and-transfer` (items 2, 3, 5 and 6), and two more items on the same page carry a key without four options. Zero items carry a paper, a year, a number, four options and a key together, so nothing can be counted as verified: that zero is not a measurement yet. R3 is the round that makes both counts a measurement.

h. **`PROMPT-13` section 6.4 says the ledger is 95.** It is 93, because the plate round removed two lines and lowered the cap. `PROMPT-13` was written at `5e078ce`, three rounds ago.

**8. Dashes.** 0 em dashes and 0 en dashes in each of the 53 changed files and in this report: the 22 source pages, the two tools, the 30 rebuilt pages, `index.html`, `read.html` and this file. Counted as U+2013 and U+2014.

---

## 2. The twenty chapters, old number and new number

Twenty chapters, 22 files, because chapter 7 is three parts. Chapters 1, 2 and 3 did not move: `01a`, `01b` and `01c` are chapter 1, `02` is chapter 2, and `03a`, `03b` and `03c` are chapter 3, and the blueprints give them 1, 2 and 3.

| Page files | Printed | Prints now | Blueprint |
|---|---:|---:|---|
| `05-preamble.html` | 5 | **4** | `04-preamble.md` |
| `06-citizenship.html` | 6 | **5** | `05-citizenship.md` |
| `07-union-and-territories.html` | 7 | **6** | `06-union-and-territory.md` |
| `08a-architecture-of-rights.html` | 8 | **7** | `07-fundamental-rights.md` |
| `08b-equality-and-freedom.html` | 8 | **7** | `07-fundamental-rights.md` |
| `08c-exploitation-religion-minorities.html` | 8 | **7** | `07-fundamental-rights.md` |
| `09-dpsp.html` | 9 | **8** | `08-dpsp.md` |
| `10-amendment-basic-structure.html` | 10 | **9** | `09-amendment-and-basic-structure.md` |
| `11-system-of-government.html` | 11 | **10** | `10-system-of-government.md` |
| `12-union-executive.html` | 12 | **11** | `11-union-executive.md` |
| `13-union-legislature.html` | 13 | **12** | `12-parliament.md` |
| `14-state-executive.html` | 14 | **13** | `13-state-executive.md` |
| `15-state-legislature.html` | 15 | **14** | `14-state-legislature.md` |
| `16-supreme-court.html` | 16 | **15** | `15-supreme-court.md` |
| `17-high-courts.html` | 17 | **16** | `16-high-courts.md` |
| `18-emergency.html` | 18 | **17** | `17-emergency.md` |
| `19-centre-state-relations.html` | 19 | **18** | `18-centre-state-relations.md` |
| `20-inter-state-relations.html` | 20 | **19** | `19-inter-state-relations.md` |
| `21-local-government.html` | 21 | **20** | `20-local-government.md` |
| `22-uts-scheduled-tribal-areas.html` | 22 | **21** | `21-uts-and-tribal-areas.md` |
| `23-constitutional-bodies.html` | 23 | **22** | `22-constitutional-bodies.md` |
| `24-non-constitutional-bodies.html` | 24 | **23** | `23-non-constitutional-bodies.md` |

`data-chapter` across the book, printed as a list, one value per built page in book order:

```
1 1 1 2 3 3 3 4 5 6 7 7 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23
```

1 to 23 with no hole. The visible running head reads `Chapter 1 · Part 1` through `Chapter 23`, and the contents rail in `read.html` reads the same numbers, because both are built from the same two places I changed: `data-chapter` on the page and the `num` field of `BOOK`.

**What moved with the number.** On each page: `data-chapter`, the `chapno` span, every station's `data-num`, every station's visible `<span class="n">`, the nav labels the build writes from `BOOK` (`Ch. 4 →`), and for pages 7A, 7B, 7C the contents entry `7A`, `7B`, `7C`. Nothing else in the markup was touched: no id, no anchor, no file name, no `data-station`, no `data-nav`, no `data-group`.

**Sixty six station references moved with their stations.** A station written as `21.3` inside chapter 21 is a reference to that page's own station, so it had to move too or it would have pointed at another chapter's station after the shift. Counted as old numbers found and replaced, per page: 05 one, 08a four, 08c four, 09 one, 10 one, 12 one, 13 three, 14 one, 16 three, 17 three, 18 one, 19 five, 21 eleven, 22 eleven, 23 six, 24 ten.

**Three cross page station references in chapter 02** pointed at the Preamble, `section 5.6` twice and `section 5.7` once; they now read `4.6` and `4.7`.

**One false pointer removed, named here as the rule requires.** `01c-crown-and-transfer` said the Shariat Application Act 1937 "is dealt with in chapter 6, where personal law belongs". No chapter of this book has a station on personal law: the word does not appear as a heading anywhere. Under the new numbering chapter 6 is the Union and its Territory, so the clause would have become false twice over. The sentence now ends at "Act 1937." and the pointer is deleted rather than moved.

**Three pointers in `24-non-constitutional-bodies` that pointed at nothing.** The questions station said `See 24.1 and 23.12`, and twice more with `23.11` and `23.9`. Those numbers were never stations of chapter 23, which prints 23.0 to 23.7; `check_numbering` never saw them because its reference rule only counts a number that a reading keyword introduces, and the bold tag in front of each hides it. After the shift they would have pointed at this page's own stations. Each now reads, for example, `See 23.1, and the ledger of the constitutional bodies in chapter 22.` This is the one place where the shift would have created a wrong pointer that was not wrong before, so it is fixed here.

---

## 3. The references, each named

Seven to a chapter that does not exist yet, resolved here. The eighth that R1 counts, the one to chapter 26, is not in the tree; line 7 item b.

| Page | Printed | Resolved to |
|---|---|---|
| `01c-crown-and-transfer` 4076 | "The question bank for this chapter is chapter 27." | "is the prelims question bank, chapter 27 of this book, which is in preparation." |
| `21-local-government` 309 | "built with the papers of **chapter 27**" | "the papers of **the prelims question bank**, chapter 27 of this book, which is in preparation" |
| `22-uts-scheduled-tribal-areas` 295 | the same sentence | the same resolution |
| `23-constitutional-bodies` 228 | "the official paper bank for this chapter lives in chapter 27" | "lives in the prelims question bank, chapter 27 of this book, which is in preparation" |
| `23-constitutional-bodies` 498 | "the paper bank for this chapter lives in chapter 27" | the same resolution |
| `23-constitutional-bodies` 553 | "built in **chapter 27**, where the papers are kept" | "built in **the prelims question bank**, chapter 27 of this book, which is in preparation. That chapter is where the papers are kept" |
| `24-non-constitutional-bodies` 816 | "the rest of the papers in **chapter 27**" | "in **the prelims question bank**, chapter 27 of this book, which is in preparation" |

Each names the subject, each says the chapter is in preparation, and none invents a chapter, an author or a paper.

Two more references were wrong because the chapter they named moved, and they are not among the eight:

| Page | Printed | Resolved to |
|---|---|---|
| `02-making-of-constitution` 413, 476, 497, 583, 590 | "Chapter 5, The Preamble" | "Chapter 4, The Preamble", in all five places, links unchanged |
| `11-system-of-government` 276 | "Chapter 14 takes the State side of this" | "Chapter 13 takes the State side of this" |
| `08b-equality-and-freedom` 627 | "Not ... belongs to chapter 22." | "Not ... belongs to a chapter on the environment." No chapter is numbered 22 for that subject under either numbering |

---

## 4. What this round did not do

1. R2 was not started. No page was created, so no `s24`, `s25` or `s26` anchor exists.
2. `figure_allow.tsv` was not opened for writing.
3. `polity/blueprints/chapters/` was not copied into this branch; see line 7 item d.
4. The contents row numbered 28, and the two orphan served pages, were left as they are; line 7 items e and f.
5. No blueprint was edited to match a file name. The blueprints are the specification and the pages were moved to meet them.
