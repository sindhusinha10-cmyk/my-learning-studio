# Questions for item 1, five of them, two blocking

Written at the end of item 1, per the question protocol, in the branch the work is in. The `sha` field
names the parent `ed371fa` and says plainly that the questions travel in the commit that carries this
file, because a commit cannot contain its own hash. Every question has a default, and each default was
applied where the answer was needed to finish the item.

---

## Q-ITEM1-01

| field | value |
|---|---|
| `id` | Q-ITEM1-01 |
| `sha` | the commit that carries this file, on top of `ed371fa` |
| `question` | The ruling fixes seventeen fields for a current affairs block and twelve for a link, and fixes no markup. Is `<article class="ca">` and `<article class="link">` with the fields as `data-` attributes the shape R9 and R10 must write, or does the planner want another one? |
| `evidence` | `RULINGS-HANDWRITTEN-RESOURCE-CURRENT-01.md` 8.1 and 8.2 name the fields, their values and their rules, and name no tag. The audit's `04-CURRENT-AFFAIRS-2020-TO-2026-AUDIT.md` names the finding and not the shape. The two tools in this commit read that shape, their eight fixture pages are written in it, and every finding they print is keyed to a `data-` attribute: `MISSING FIELD data-why-it-changes` is the fixture's CA-0008 line. The house style elsewhere is the same, `<section class="byhand" id="byhand-s22">` and `<div class="box card" data-card="s17-13">`, so the choice is the existing convention and not a new one. |
| `options` | **(a) this shape stands:** R9 and R10 write the blocks as both tools read them, and the ruling's field names carry the `data-` prefix on the page because that is what makes them attributes rather than text. **(b) a printed block is also a card:** the same fields are read from a `<div class="box card">` as well, so a block that a reader sees as a card and a block that a gate reads are one element rather than two, which widens both tools and no field. **(c) a sidecar file:** the blocks live in a tsv beside the page and the page is generated from it, which moves the truth out of the page and is the arrangement ruling 8 refuses for the digest. |
| `default` | **(a)**: it is the shape the tools read, the shape the fixtures prove, and the shape the source tree already uses for machine readable blocks; (b) remains open without breaking anything, because a second selector is a two-line change in each tool and no field moves. |
| `blocking` | **blocking**: R9 places about 163 rows and R10 places three to five links on thirty chapters, and the shape has to be settled before the first one is placed rather than after. |
| `needed by` | R9, the current affairs placement, and R10, the cross links |

## Q-ITEM1-02

| field | value |
|---|---|
| `id` | Q-ITEM1-02 |
| `sha` | the commit that carries this file, on top of `ed371fa` |
| `question` | `s17-12` prints its two halves as "window one, 2020 to 2024" and "window two, 2024 to today". Ruling D3 fixes window A at 1 January 2020 to 31 December 2023 and window B at 1 January 2024 to the as-of date. Which set of boundaries is the book's, and who moves? |
| `evidence` | The page's heading has said "2020 to 2024" since before the ruling, and its window one paragraph narrates the pandemic and the Jammu and Kashmir proclamation, so its 2024 is a rounding of the end of the period rather than a claim about a date. The ruling derives the window from the block's own date and the tool does the same arithmetic: `CA-0004 WINDOW  the block prints window A and its date derives B` is the fixture line for a hand set window. Nothing in item 1 required the heading to move, so it did not. |
| `options` | **(a) the page keeps its headings until R9:** the headings are the chapter's prose and the ruling's windows are the register's field, the two are reconciled when the blocks are placed, and R9 prints the count by window so the difference is visible. **(b) the heading moves now:** "window one, 2020 to 2023" and "window two, 2024 to today", which is a one word change in the next commit and makes the page agree with the register before the register arrives. **(c) the ruling's windows are renamed** to match the page, which changes a ruling to fit a heading and is refused as a method. |
| `default` | **(a)**: no reader has been misled, because 2020 to 2024 describes the period the paragraph narrates, and a heading changed twice, once now and once when the digest is written, is a heading that will be changed a third time. |
| `blocking` | **not blocking**: the page is true either way and only the heading's last number moves. |
| `needed by` | R9, which writes the windows into blocks and prints the count by window |

## Q-ITEM1-03

| field | value |
|---|---|
| `id` | Q-ITEM1-03 |
| `sha` | the commit that carries this file, on top of `ed371fa` |
| `question` | The Gazette notification of 13 February 2025 and the revocation proclamation of 4 February 2026 were read through reports that quote them in full, not through the Gazette PDF, which this environment cannot reach. Is a report that quotes an executive notification verbatim an opened source for the fact, or must the sentences carry `to verify` until the PDF is opened? |
| `evidence` | Four pages were opened and are listed in `REPORT-ITEM1-01.md` section 1 item 8: PIB 2118913 in full; the PTI report of 13 February 2025 quoting the MHA notification; the PTI report of 3 April 2025 for the Lok Sabha resolution; and the report of 4 February 2026 quoting the revocation proclamation from the Gazette of India (Extraordinary) word for word. The prohibition in rule 5 is on a newspaper summary **of a judgment**, and none of these is a judgment. Rule 4 asks for a source opened for every fact, and each of these facts has one. What is missing is the last step: the gazetted text itself, and the two-month clock of Article 356(3) as a primary record rather than a report of it. |
| `options` | **(a) the sentences stand as written:** the facts are dated, the instrument is named, the route by which the text was read is recorded in the report and in `WHY_IT_CHANGES` when R9 writes the block, and the Gazette is an acquisition gap. **(b) the sentences carry `to verify` in the page's own text,** which prints a working note to a reader and is not the house style for prose. **(c) the revocation comes off the page** and only the imposition stays, which would leave a 2026 book describing a state of affairs that ended on 4 February 2026 and repeating the very defect this item was sent to close. |
| `default` | **(a)**: the alternative that removes the fact re-creates CA-03 in the opposite direction, and the alternative that prints `to verify` in prose tells a reader something the book does not tell them anywhere else. The gap is named in the report and becomes an acquisition row when R11 next touches the shelf list. |
| `blocking` | **blocking**: it decides whether the two paragraphs written in this commit are admissible as they stand, and both R9's digest row and R6's models will follow whichever answer is given. |
| `needed by` | R9, which writes the digest row for the same fact |

## Q-ITEM1-04

| field | value |
|---|---|
| `id` | Q-ITEM1-04 |
| `sha` | the commit that carries this file, on top of `ed371fa` |
| `question` | `polity/current-affairs/CA-REGISTER-01.tsv` and the research block tree exist on `arena/edcf8c4f-mp` and not on this branch, so item 4 cannot start from a register that is not here. Does the implementor copy the register by path when R9 begins, or does the planner publish it into the implementor tree first? |
| `evidence` | `git ls-tree -r --name-only origin/arena/edcf8c4f-mp` lists `polity/current-affairs/CA-REGISTER-01.tsv`, `CA-CHAPTER-GRID.md`, `CA-FACSIMILE-PLAN.md` and `REPORT-CA-01.md`; the same command on this branch lists none of them, and `ls polity/current-affairs/` fails. The ruling's section 9 gives the register's `window` column and the Manipur row to the planner, so the copy has to be of a file the planner has finished with, not one that moves under the copy. R4 set the precedent for the narrow case: `polity/assets/fonts/` was copied by path because the round file said the decision was made. |
| `options` | **(a) copy by path at R9:** `git checkout origin/arena/edcf8c4f-mp -- polity/current-affairs/`, single files by explicit path, recorded in the R9 report with the planner sha the copy came from, never a merge. **(b) the planner publishes it:** R9 waits for the register to appear in this tree, which puts a round on the other branch's schedule. **(c) R9 builds its own register,** which is a second source of truth for the same 163 rows and is refused. |
| `default` | **(a)**: it is the precedent R4 set, it copies and does not merge, and the report names the sha so a later reader can see which version was placed. |
| `blocking` | **not blocking**: it decides nothing this item printed, and it is answered before the first line of R9. |
| `needed by` | R9, the current affairs placement |

## Q-ITEM1-05

| field | value |
|---|---|
| `id` | Q-ITEM1-05 |
| `sha` | the commit that carries this file, on top of `ed371fa` |
| `question` | The 1935 model is now labelled 448 words measured against a 250 word budget, and its plan table still allots one diagram at 45 seconds. The auditor's 4.3 asks for two distinct diagrams at 15 marks, and this file's plan says one. Which is right, and does the model get rewritten to the budget or left as salvage? |
| `evidence` | `polity/work/28/MAINS-MODEL-FROM-CH01C.html` is source material for chapter 28 and not a served page. Its body measures 448 with the tags stripped, reproduced by the command in `REPORT-ITEM1-01.md` section 4. The auditor's `01-HANDWRITTEN-MAINS-AUDIT.md` 4.3 says the file is useful salvage and not an R4 proof, and asks for two diagrams that each earn marks. Ruling 6, D5 sends only the word label to this item, and the diagram count to the round that writes the models, which is R5 and R6. |
| `options` | **(a) the label repair stands alone:** 448 measured and 250 budget are both printed, the diagram count and the 45 second allotment stay as they are, and R5 resolves the one against two diagrams when it writes the twelve facsimile models. **(b) the model is rewritten to 250 words now,** which is a chapter 28 rule change and a new answer, and belongs to R5 by the order in section 6. **(c) the plan table is deleted** and the model stands alone, which loses the hall's own budget and is a cut of prose. |
| `default` | **(a)**: this item was sent to correct a count and not to write a model, and the label now says which number is which, so nothing on the page is false while R5 decides the rest. |
| `blocking` | **not blocking**: the number is corrected, and only a future model's shape depends on the answer. |
| `needed by` | R5, the display 28 method half, and R6, the twelve facsimile models |
