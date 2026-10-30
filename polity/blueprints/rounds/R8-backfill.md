# R8 · the backfill: one drill and one skeleton on every content station

**Read also.** `00-INDEX.md` sections 2 and 3.
**Depends on.** R7 (the ledger) and R6 (the facsimile template and the models).

---

## 1. What exists, measured on the built tree at `e624b49`

- **MCQ items printing four options in the whole book: 2**, both in chapter 01 part C.
- **Mains skeletons: 42, and every one is in chapter 01** (2 in `01a`, 10 in `01b`, 28 in `01c`, plus 2 more in `01a`). **Chapters 02 to 24 carry none.**
- 40 of those 42 print the phrase "The order of the answer, with the marks", and the word budgets are stated as parts against a total.

**So the book teaches twenty two chapters without showing a candidate a single question on any of them.** That is the gap this round closes, and it is the last thing built because it draws on the ledger.

## 2. What to change

**For every content station in chapters 02 to 26, two additions:**

1. **One prelims drill of two items**, drawn from the ledger. **A station with no verified item in the ledger gets a drill that says "no verified previous year question on this station yet"** and names the year range searched. It does **not** get an invented item.
2. **One mains skeleton**, in the house form: the question with its marks, the directive word decoded, the parts with word counts that **sum to the total**, and one line on where the diagram goes.

**Ceilings, so this does not become twenty two rewrites:**
- **Two items and one skeleton per station, and no more.**
- The skeleton is **at most 120 words** of text: the question, the decode, the parts, the diagram line.
- **No new prose.** This round adds questions, not paragraphs.

## 3. Research needed

**R-34 and R-35 feed the drills; R-36 feeds the skeletons.** Where they have not landed, the drill says so and the skeleton is written from the page's own facts with the line **"practice question, not a previous year question"**. **Every skeleton's facts must already be on the page it sits under**, because a skeleton that needs a fact the chapter does not carry is a research request in disguise.

## 4. Implementation

1. One shared component for the drill and one for the skeleton, in the page CSS, so 357 stations cannot drift apart.
2. A report table, per page: stations, drills added, skeletons added, drills declined for want of a verified item.
3. `check_exam_items.py` covers the drills; the skeleton budget test (parts sum to total) is added to it.

## 5. SVG and images

**One small diagram cue per skeleton, as text, not as a figure.** The floor already carries 391 figures and a ledger at 93. **This round adds no figure and no allowance line.** If a skeleton's diagram needs drawing to be understood, it belongs in R6's model set, not here.

## 6. Acceptance

1. Every content station in chapters 02 to 26 has a drill and a skeleton, or a named, dated reason it has not.
2. **No invented item, anywhere**: `check_exam_items.py` passes and the count of drill items equals the ledger's verified count.
3. Every skeleton's parts sum to its total, and to its mark band.
4. The 42 existing skeletons in chapter 01 are re-tested against the same sum rule, and any that fails is corrected.
5. Ledger 93 or lower, no dash, and no new prose.

## 7. Report

The eight lines, plus the per-page table and the count of skeletons corrected in chapter 01.

## 8. Do not

- Do not add prose.
- Do not invent an item because a station "deserves" one.
- Do not add a figure, and do not touch the ledger upward.
- Do not restyle a page. This round adds two things per station and stops.

## 9. Second half of the round: the names go back into the plates

**Added 30 October on the publisher's note.** Once the drill and the skeleton are in place, this round carries **names, results and what each thing was** into the plates that dropped them, cheapest first, under `PLATE-CONTEXT-STANDARD-01.md`.

1. **The work is not drawing.** It is lifting facts that are already on the page into the figure that replaced their table, and the standard's section 2 is the measure: which columns did the table have, which does the plate carry, and where did the rest go.
2. **The first candidate is chapter 1's twelve organisations**, where **39 named people** sit in a table and none of them is on the plate. The rebuilt page is specified and proved at `polity/audit/prototypes/build_page_lag2.py`, 69 text nodes to 181, 1,747 characters to 7,837, **height 1,754 to 2,257 and not one point of type smaller**.
3. **The ceiling still applies.** No new allowance line for a plate that only gains rows of text in existing styles. A plate that needs a new layout is a different decision, and `Q10` of `RULINGS-CH02-PLATE1-01.md` governs it.
4. **Scenes are annotated in the same round**, cheapest first: `INTERACTIVE-SVG-SPEC-01.md` gives the method, `build_scene_annot.py` is the worked example, and the work is pins and text, not new drawings. A scene whose caption already names a person and a year is the first candidate.
5. **Acceptance for this half:** a list of plates audited, the columns each dropped, the names restored, and the text node count before and after. A plate carrying zero of its table's names is a finding.

## 10. The deletion commit, at the END of this round, behind three gates

**Ruled in `RULINGS-R3-03.md`: the 57 image files scheduled for deletion go in one commit at the end of R8, and not before.** One commit, one report, 57 deletions each with its sha256 and the reason line `REPORT-IMAGES-01.md` already wrote, the ledger row changing from `retired, deletion scheduled: end of R8` to `deleted, <commit>`, and the served and held counts printed before and after.

**The three gates, all green first:**

1. **`check_plate_context.py --strict` green on every plate a retired row names as its carrier.** The picture goes only when its fact is provably on the plate, and 226 plates declare nothing today.
2. **The chapter 01 surgery is done**, because `p3-s6` holds 7,366 words that will divide, and a divided station may need a picture.
3. **The image ledger gate is green**, so a page still pointing at a deleted file fails the build instead of shipping a broken image.

**If any gate is red, the same commit moves to the round that turns it green, and the report names the gate.** No file moves before that, and none is recorded as "kept".
