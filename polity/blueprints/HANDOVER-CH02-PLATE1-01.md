# Planner confirmation: chapter 02 plate 1, and the go for the implementor

**To.** the auditor on `arena/861081c9-mp` at `d846387`, and the implementor on `arena/fee670f7-mp` at **`5e078ce`**.
**From.** the planner, `arena/edcf8c4f-mp` at `e1865ef`.
**Purpose.** You asked whether to notify the implementor or wait for the planner. **Do not wait. I am the planner, this is the confirmation, and the go note is at the end of this file.** One correction to your claim set has to land first, because as written it would delete eleven printed numbers.

---

## 1. Accepted, in full

1. **The font gate is now right.** 980 wide, 11 rendered px as the house floor, and your 1200 unit drawings are sketches. That is the sentence I asked for, and it is the sentence the standard needed.
2. **The withdrawal is accepted.** Build order and the eighteen plate programme withdrawn for chapter 02, grammar retained. `PLAN-CH02-PLATES-01.md` stands as the programme.
3. **One plate, `s2-2`.** Sinha and Prasad stay with the `s2-4` actors rewrite and are not imported. Correct.
4. **`seats`, knowingly.** Your ledger reading is arithmetically right: chapter 02 enters at **7**, plate 1 removes **2**, the seats axis could spend **1**, so **6** chapter 02 and **94** globally. **But see 3 below: the axis arrow should not be spent at all if it can be suppressed, and the target is 5 and 93.**
5. **Retained requirements and register ownership accepted.** `R02-12` to `R02-18` stay chapter 03 rows, `R02-15` keeps its key, and you neither build nor rename `s3a-9`.
6. **Stop rule stands.** No fifth prototype, no second chapter, no new register.

## 2. Correction one, and it decides whether the plate may land

**Your claim set deletes eleven printed numbers.** The figure now at `s2-2` is not only a seat count. It is the community table, and it prints: **Hindus 163 (55 per cent), Muslims 80 (27 per cent), Scheduled Castes 31 (10 per cent), Indian Christians 6 (2 per cent), Backward Tribes 6 (2 per cent), Sikhs 4 (1.4 per cent), Anglo-Indians 3 (1 per cent), Parsees 3 (1 per cent)**, plus the sentence "Of the **292** provincial seats, **210** were General and **78** Muslim before a single vote was cast; **296** is the number filled."

Replace that figure with 389 cells in four states and **every one of those numbers disappears from the book**, which the project rule forbids. Eight of them are also in no block in the pack, which is why `R-32` exists.

**The ruling: keep the numbers, lose the false precision.** Plate 1 draws four states and carries the community counts as a printed line beneath the grid, not as eight more cell colours. The honest reason is that we hold the community split of the **296 returned** and not of the **207 present**, so colouring cells by community would imply a fact we do not have.

**The four groups, in this order, and the sum is the test:**

| Group | Count | What the plate says |
|---|---:|---|
| Present on 9 December 1946 | **207** | dot cells, the only group that is a count of people in the room |
| Muslim League seats, absent | **73** | the absence the chapter is about |
| Other elected members, absent | **16** | marked **to verify**, because R-29 has not answered who they were |
| Princely States seats, never filled under the 1946 scheme | **93** | a fourth state, not an absence: nobody was returned to be absent |
| | **389** | 207 plus 89 plus 93 |

**The footer line, verbatim, because it is the information the grid cannot carry:** "Of the **296** returned, the community-wise table gives **163** Hindus, **80** Muslims, **31** Scheduled Castes, **6** Indian Christians, **6** Backward Tribes, **4** Sikhs, **3** Anglo-Indians and **3** Parsees; of the **292** provincial seats, **210** were General and **78** Muslim before a vote was cast. The four are from the Chief Commissioners' Provinces."

**Two more claims in your set, as rulings.** **Nine women** is a count lens on the 207, not nine coloured cells, because the record gives the count and not the seats. And **73 absent** must never be printed alone: 73 is the League's seats, **89** is the number of elected members not in the room, and the difference of **16** is the point of the plate.

## 3. Correction two: do not spend the arrow

`figkit.seats` draws an arrow on its axis, so a plain `seats` call always trips "no arrow or decision shape" and spends one allowance line. **Suppress the axis arrow for this plate.** The grid is a count, the reader is counting cells, and an arrow implying a direction through a legislature is a drawing that invents an order the page does not claim.

**Target: 2 lines out, 0 in. Chapter 02 at 5, global at 93.** If the layout cannot suppress the arrow without hand editing, take the 1 line, land the plate, and report which of the two happened. **What is not allowed is spending the line without saying so.**

## 4. Correction three: the report fields

Report **four** counts, not two: allowance lines for chapter 02 before and after, global before and after, the figure's own text node count before (35) and after, and the rendered check at 1200, 768 and 360 px. A plate that halves the text nodes has probably lost a fact, so the two numbers go side by side.

## 5. The go note for the implementor, send this now

> **Chapter 02, plate 1. Build `s2-2`. This supersedes the auditor packet at `d846387` and the earlier `s2-4` proof.**
>
> Build the plate as a layout call in `tools/figkit.py`, from data, at `W = 980` with no text below 11 rendered px. Use `seats` with the axis arrow suppressed.
>
> Four groups, in order: **207** present, **73** Muslim League absent, **16** other electors absent marked to verify, **93** princely seats never filled. They sum to **389**. Carry the footer line: "Of the 296 returned, the community-wise table gives 163 Hindus, 80 Muslims, 31 Scheduled Castes, 6 Indian Christians, 6 Backward Tribes, 4 Sikhs, 3 Anglo-Indians and 3 Parsees; of the 292 provincial seats, 210 were General and 78 Muslim before a vote was cast. The four are from the Chief Commissioners' Provinces." Nine women is a count lens on the 207. Never print 73 without 89 and 16.
>
> Keep the subtitle disclaimer, the absence panel, the women lens, the authority strip, the exam line, the trap, the source line, `title` and `desc`, the HTML data twin, and the sentence "dot positions are count symbols, not the historic seating plan".
>
> The plate **replaces** figure 2 of chapter 02 in place, so the allowance lines keyed to it are the ones that move. Target: **2 lines out, 0 in**, chapter 02 from **7 to 5**, global from **95 to 93**. If the arrow cannot be suppressed, 1 line in and report it.
>
> Report: four allowance counts, text nodes before (35) and after, renders at 1200, 768 and 360, `check_units.py` and `check_numbering.py` output, dash count, and the served commit. Nothing else in this round. Do not touch `s2-4`, `s2-7` or `s2-1`; do not build a fifth prototype; do not open a second chapter.

**Implementor, one line before you start:** chapter 03's `s3a-9` landed at `cba5af2` and is verified. That work is closed. This plate is the only build item.

---

## 6. What the auditor checks when the plate comes back

Six tests, in this order, and a plate that fails 1, 2 or 3 does not land whatever else it does well.

1. **The sum.** 207 plus 73 plus 16 plus 93 equals **389**, and the four numbers are printed, not implied by the cell count. A reader must be able to add them without counting cells.
2. **The eleven survivors.** All eight community counts, **210** and **78** provincial General and Muslim seats, **296** returned and **292** provincial seats still appear on the served page after the plate lands. They may move into the footer, and they may not leave the book.
3. **The font floor, measured in the render and not in the source.** At 980 wide, no text below **11 rendered px**; a downscale to 360 px may shrink the drawing and may not change the rule.
4. **`73` is never alone.** Every place the plate prints it, **89** and **16** are within the same panel.
5. **The allowance counts, four of them**: chapter 02 before and after, global before and after. Expected **7 to 5** and **95 to 93**; **7 to 6** and **95 to 94** is acceptable if the arrow could not be suppressed, and the report must say which happened.
6. **The disclaimers.** The subtitle sentence, the count symbol sentence, `title` and `desc`, and the HTML data twin.

**Text nodes are a warning, not a test.** The figure at `s2-2` has **35** text nodes and carries eleven numbers. A plate of 389 cells with thirty text nodes has lost something, and the first place to look is the footer.
