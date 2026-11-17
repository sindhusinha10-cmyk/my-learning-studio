# R3 · the two instruments that make R6 and R7 possible

**Read also.** `00-INDEX.md` sections 2 and 3.
**Depends on.** R2. **Blocks.** R4 and everything after it.

---

## 1. What exists

`tools/check_units.py` and `tools/check_numbering.py` both work and both are enforced. There is **no instrument for an exam item and none for a facsimile page**, so the two volumes the publisher cares most about have no gate at all. This round builds the gates before the content.

## 2. What to change

Two new tools, each under 200 lines, each taking `--src` so it can be pointed at any tree, each printing a count and exiting non zero on failure.

### 2.1 `tools/check_exam_items.py`

Every printed item carries an id matching **`P-[UMS]-YYYY-NNN`** or **`M-[UMS]-YYYY-NNN`**, and every one of these fields:

| Field | Test |
|---|---|
| year | four digits, 1990 to the present |
| paper | a non-empty name for the examination and paper |
| question number | an integer |
| the four options | `(a)` to `(d)` all present in the item's own block |
| the official key | one of a to d, plus a URL and a date read |
| the home link | resolves to an `id` in the same tree |

**And the cross check that matters**: every item id printed on a page must appear in `polity/work/exam/question-ledger.csv` with a status that is not `to verify`. **An item whose ledger row says `to verify` and which is printed anyway is a failure**, and so is a `to verify` row that appears on a page.

### 2.2 `tools/check_facsimile.py`

Every facsimile block carries: a spine with year, service, paper and marks; at least one inline SVG diagram; two or three struck words (a `del` or an equivalent class); the corner word count and the minutes; a word total inside the band; and **no `<img>`, no `<canvas>`, no `<object>`, no `<embed>`, no PDF link**. The text must be text: the block's characters count toward the page's word count, and a block whose characters are fewer than its stated word count is a failure.

## 3. Research needed

**None.** Write the tools against the spec, not against data that does not exist yet.

## 4. Implementation

1. Write both tools.
2. **Prove them**: create a deliberately broken sample under `polity/work/exam/` with one item missing its options, one missing its key, one `to verify` row printed, and one facsimile with an `<img>` and no diagram. **Both tools must fail on the sample and print which field is missing.**
3. Delete the sample, or keep it in a `samples/` folder with a comment saying it is meant to fail. **A checker that has never failed has not been tested.**
4. Wire both into `tools/build_polity.py` or the pipeline so a future round cannot skip them.

## 5. SVG and images

**None built.** The facsimile checker must, however, already recognise a diagram: an inline `<svg>` inside the facsimile block, with no `<image>` and no external reference.

## 6. Acceptance

1. Both tools exist, both take `--src`, both print a count.
2. Both **fail** the broken sample, with the field named, and both **pass** an empty tree by reporting zero items rather than crashing.
3. Both are wired into the build.
4. `check_units.py` and `check_numbering.py` still exit 0 on the book.
5. Ledger unchanged at 93.

## 7. Report

The eight lines, plus the two tools' output on the broken sample, pasted, and their exit codes.

## 8. Do not

- Do not write an item or a facsimile page in this round. **Gates first, content after.**
- Do not make the checker lenient to get a pass. If the spec is wrong, report it and stop.

## 9. Two more checkers, added 30 October

1. **`check_plate_context.py`**: every plate entry carries what it was, who is named, what it produced, the number and why it matters, and **no plate carries fewer facts than the table it replaced** (`PLATE-CONTEXT-STANDARD-01.md`).
2. **`check_annot.py`**: every scene pin carries its six fields, pin ids are unique and the key covers them all, every source line is a chapter reference or says `to verify`, the floor is computed as `11 x canvas_width / 980`, the SVG carries no script, and **a run with every script stripped still leaves each pin's label and each key row in the markup** (`INTERACTIVE-SVG-SPEC-01.md`).

**Both are proven on a deliberately broken sample in this round**, on the same principle as the exam checkers: a checker that has never failed has not been tested.

## 10. Item 9, added 30 October on the publisher's instruction

**`tools/check_selfcontained.py`**, proven on a deliberately broken page, per `SELF-CONTAINMENT-STANDARD-01.md` section 4: every abbreviation expanded at first use on the page, no bare reference standing as a whole sentence, every SVG figure carrying a caption of at least fifteen words and a text key or data twin, and a cross reference restated in words.

**Why it is here and not later:** the book uses **120 distinct abbreviations and expands 12**, which is the largest single obstacle to reading it without a search engine, and the fix is a bracket per page.
