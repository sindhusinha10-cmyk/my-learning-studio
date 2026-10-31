# Gap analysis 04, the implementor branch: what is done, what is left, and in what order

**Planner, 31 October 2026. Measured on a fresh archive of `arena/fee670f7-mp` at `3af7782`, never merged. Every number below came from a command run in this session, unpiped.**
**Planner branch at `e366400`. Auditor branch at `f2c1529`.**

## 0. The answer in one line

**Fourteen items were commissioned. Two and a bit are done, eleven and a bit remain, and the branch is exactly where the plan says it should be: honest, gated, and short of most of the work.**

| | |
|---|---:|
| Items commissioned | **14** |
| Items complete | **3** (R3, R4 English, item 1) |
| Items part done | **1** (R4's Hindi half is owed) |
| Items not started | **10** |
| Served pages | **32 of 49 at press** |
| Display chapters | **26 of 29** |

## 1. What the branch measures, gate by gate, at `3af7782`

**Fifteen tools, run by me, exit code from the process:**

| Gate | Exit | What I measured |
|---|---:|---|
| `check_markers` | **0** | 0 markers |
| `check_numbering` | **0** | no display number held twice |
| `check_render` | 1 | **392 figures, 326 below 11.00 at the 739.0 column**, 0 unmeasured. Expected: R8F |
| `check_units` | **0** | |
| `check_keys` | **0** | **0 keyed answers checked**, never "pass" |
| `check_plates` | 1 | **14 resolved: 8 to draw in R8, 6 withdrawn with a reason, 0 unrecorded** |
| `check_plate_context` | **0** | the 226 undeclared counted, not failed |
| `check_annot` | **0** | proves itself with no argument |
| `check_images` | **0** | every file has a status, every reference resolves |
| `check_fonts` | **0** | Kalam wired |
| `check_selfcontained` | **0** | reported, not failed, as ruled |
| `check_facsimile` | **0** | the one English page, **7 marks, 206 words against 200** |
| `check_current_affairs` | **0** | **0 blocks scanned**, the tool is new and correct |
| `check_links` | **0** | **0 link blocks scanned**, the same |
| `byhand_check` | **0** | the three byhand rules hold |

**Two of those zeros are the important ones, and they are not victories.** `check_current_affairs` and `check_links` exit 0 because **nothing of their kind exists yet: 0 blocks, 0 links.** They are instruments waiting for R9 and R10, and both were proved on broken fixtures in this commit: seven rules tripped on the current affairs fixture, eight on the links fixture. **A gate that has never seen a real violation is a gate, not a proof.**

## 2. What item 1 actually delivered, verified

| Claim | My check |
|---|---|
| the false sentence is gone | **yes.** `s17-12` no longer says Article 356 was never seriously raised. The sentence is deleted, not softened |
| Manipur at its two stations | **yes.** "Manipur" appears **6 times** on `18-emergency.html`, at `s17-6`, at `s17-7`, and in the digest |
| the fact is right | **13 February 2025, Article 356, assembly in suspended animation**, four days after the Chief Minister resigned. I checked it independently; it is sound |
| a revocation date is also printed | **4 February 2026**, which I could not open myself. **It is carried by `Q-ITEM1-03` and it stays `to verify` until the Gazette is read** |
| the two tools exist with fixtures | **yes.** `check_current_affairs.py` 361 lines, `check_links.py` 356 lines, eight fixture pages, and both selftests exit 0 |
| the 1935 model repaired | **yes**, relabelled to 448 words measured against a 250 word budget, and reviewed in `Q-ITEM1-05` |
| questions filed, not asked in chat | **yes, five, two blocking, every one with a default** |

**Item 1 is accepted.** It is the best returned item so far: the finding is closed by evidence, the instruments are proved on broken pages, and the one fact that could not be opened is named rather than asserted.

## 3. What is left, item by item, with the number that says how much

| # | Item | State | The size of it |
|---:|---|---|---|
| 1 | truth repair and two checkers | **done** | 1 page, 2 tools, 8 fixtures |
| 2 | **Hindi facsimile proof** | **not started** | 1 page, 2 fixtures, 1 conjunct read |
| 3 | **R11 shelf closed** | **not started** | **374 rows to triage, 859 OCR pages, 1 coverage map** |
| 4 | **R9 current affairs placement** | **not started** | **163 blocks, 122 of them `to verify`, about 183 dated paragraphs** |
| 5 | **R10 cross links** | **not started** | **30 chapters, 90 to 150 links, each with 12 fields** |
| 6 | **R8F figure floor** | **not started** | **326 figures: 125 by re-basing, 179 more by a 1.5 scale, 21 by hand, 13 hand plates decided** |
| 7 | Pilot A, display 24 | **not started** | 5 stations split to 7, **3 plates**, 1 representation map |
| 8 | Pilot B, display 12 | **not started** | 1 room plate, 16 stations already in band |
| 9 | R5 display 28 method | **not started** | **4 stations, 1 new page** |
| 10 | R6 display 28 banks | **not started** | **4 pages, 12 models** |
| 11 | R7 display 27 prelims | **not started** | **5 pages, 9 stations, 0 buildable item cards** |
| 12 | R12 chapter 04 | **not started** | **7 pages, 31 stations, 503 entries, 8 plates** |
| 13 | R8 residual and the deletion | **not started** | backfill, chapter 01 surgery, 59 images deleted |
| 14 | R13 press audit | **not started** | no content, 11 gates |

**The three largest single numbers left, in order: 374 register rows, 326 figures, 163 current affairs blocks.** Everything else fits inside them.

## 4. The hole nobody has counted, and it is the biggest one

**98 of 387 stations are over the 650 word rule, and the plan's own number was 43 over 1,000.**

| | |
|---|---:|
| Stations | **387** |
| Station words | **233,415** |
| **Stations over 650** | **98** |
| Over 1,000 | **more than 20** |
| Worst | **`p3-s6` of `01c`, 7,374 words** |
| Second | **`p3-s23` of `01c`, 4,868 words** |

**Chapter 01 alone holds nine of the ten largest stations in the book.** The visual first contract requires every station over 650 to split **before it takes another fact**, and R9 is about to add a fact to every content station. **So the split work is not R8's backfill. It is a precondition of R9**, and it is the thing most likely to make R9 slip.

**My ruling, and it is in this file because it is a gap and not an opinion: the 98 splits are R9's first step, not R8's.** They are cheaper to do before 163 current affairs blocks are inserted than after, and doing them after means moving the blocks twice.

## 5. What the branch does not have that the plan assumes

| Missing | Why it matters | Who supplies it |
|---|---|---|
| **`polity/current-affairs/CA-REGISTER-01.tsv`** | item 4 cannot start from a register that is not on the branch | **planner**, by `git show`, as the implementor's `Q-ITEM1-04` already assumes |
| **`polity/research/MISSING-FACTS-REGISTER-01.md`** | item 3's 374 rows are not on the branch either | **planner** |
| **`polity/research/ARTICLE-LEDGER-01.tsv`** | item 12's 503 rows are not on the branch | **planner** |
| **`polity/research/sources/ocr/`** | 859 pages of OCR, **absent from every branch** | **researcher**, and the Vision 98 corpus sits in the auditor's workspace, not in the repository |
| **Chapters 04, 27, 28** | 21 of the press's 49 pages do not exist | implementor, items 9 to 12 |
| **11 of the press gates** | only markers, numbering, units, images, keys, fonts and annot are green today | items 4, 6, 7, 12, 13 |

**The pattern is worth saying plainly: four of the ten remaining items cannot start until planner files are copied into the implementor's tree by path.** That is not a merge and not a push; it is a `git show` and a commit, and it should be the first line of item 3's report so nobody waits on a file they think they have.

## 6. The two blocking questions, answered here so the next item is not idle

**`Q-ITEM1-01`, the markup of a block. Answer: (a), the shape stands.**

`<article class="ca">` with the seventeen fields as `data-` attributes, and `<article class="link">` with the twelve. **A field that is an attribute is checkable and a field that is only a sentence is not**, and both tools already read that shape and both fixtures prove it. **One addition: every block also carries `data-id` and a visible printed id**, so a reader can cite a block and a report can close it by id. **Option (b) stays open**, a second selector on a card, and it is a two line change when the design wants a visible card.

**`Q-ITEM1-03`, a report three levels removed from the Gazette. Answer: (a) and (b) together, in this order.**

**A report that quotes the notification in full is a locator, not a source.** So the Manipur block prints **`to verify: Gazette of India, MHA notification, 13 February 2025`** with its date, **and the two paragraphs that carry it may be printed**, because the fact is a public proclamation and its text is quoted. **But the revocation date of 4 February 2026 carries the marker too**, and no digest row and no plate may print either date as settled until the Gazette PDF or the eGazette copy is opened. **`to verify` with a date is a pass. An assertion from a report that quotes the source is not a source.**

**`Q-ITEM1-02`, `Q-ITEM1-04`, `Q-ITEM1-05`: the defaults stand.** Headings move when the blocks arrive; the register is copied by path; the 1935 model keeps one diagram at 15 marks until the auditor's 4.3 question is settled with a named rule, **and the two diagram rule is not adopted today**, because it changes an accepted page for a preference.

## 7. The order for the next five items, given what is actually on the branch

1. **Finish R4's Hindi half** (item 2). It is one page and it unblocks R5.
2. **Copy the four planner files in by path** and commit them, so items 3, 4 and 12 have their inputs.
3. **R9's first step: the 98 splits.** Not the blocks. The splits.
4. **R9 proper:** 163 blocks, 122 closed or dated, digests, nil returns.
5. **R10:** links, after the blocks, so no link points at a station that moved.

**R8F moves in front of nothing and stays where it is**, because the type scale touches every page and a page that is about to be split is a page that would be scaled twice.

## 8. The honest percentage

| Dimension | Weight | Now | After the fourteen |
|---|---:|---:|---:|
| Content written and served | 40 | **26 of 29 chapters, 32 of 49 pages, 71 per cent of the words** | 100 |
| Evidence: register, coverage, current affairs | 20 | **0 per cent: 0 blocks, 0 links, 0 rows triaged** | 100 |
| Instruments | 15 | **100 per cent: fifteen gates, every one proved on a broken page** | 100 |
| The two tail products | 15 | **0 per cent** | 85 |
| Plates, figures, images | 10 | **17 per cent: 66 of 392 figures clear the floor at the column** | 90 |
| **Weighted** | 100 | **about 34 per cent of the plan** | **about 97** |

**So: the book is a third of the way through its own plan, and the third that is done is the third that makes the rest measurable.** The instruments are finished. The evidence has not started.

## 9. The one sentence

**Nothing is broken and nothing is missing that the plan does not already name; what is left is 374 rows, 326 figures, 163 blocks, 98 splits, 21 pages and one Hindi proof, and the branch is waiting on two blocking answers that this file has now given.**
