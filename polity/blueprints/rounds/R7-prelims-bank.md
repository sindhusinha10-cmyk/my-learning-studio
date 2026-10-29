# R7 · chapter 27, the prelims bank

**Read also.** `00-INDEX.md` sections 2 and 3, and `PROMPT-14-EXAM-VOLUMES.md` section 2 for the item rules in full.
**Depends on.** R2 (chapters to link to) and R3 (the item checker).

---

## 1. What exists, and this is the round's central fact

- **The pack's 70 PYQ blocks**: 44 UPSC, 26 MPPSC. **Seventy of seventy say "the exact paper and question number are to verify."** One prints its options. None has an opened official key. **Not one may be printed as an item.**
- **`00-MPPSC-PYQ-REGISTER.md`**: **189** questions, **30** years, 1990 to 2025, **183** compiled keys, **6** with none, **0** rows with all four options, **47** with one, **141** with none.
- **So the buildable stock today is zero items**, and the round is built to say so on the page rather than to fill the page.

## 2. What to change

**Five files, display number 27.** `28a-prelims-how-and-method.html`, `28b-prelims-upsc.html`, `28c-prelims-mppsc.html`, `28d-prelims-mocks.html`, `28e-prelims-ledger.html`. **Nine stations:** `28a-0`, `28a-1`, `28b-0`, `28b-1`, `28c-0`, `28c-1`, `28d-0`, `28e-0`, `28e-1`.

### 2.1 Build these whatever the research says

| Station | Why it is buildable now |
|---|---|
| `28a-0` how to use the bank | the ids, the three tracks, the honesty rule about official keys |
| `28a-1` method | elimination, negative marking arithmetic, the time budget per item |
| `28b-1` how a solution is written | the four line solution: the answer in one, the reason in two, the trap in one |
| `28e-0` the ledger | papers covered, years, items, **and the count of rows that cannot be printed, with the reason** |
| `28e-1` the disputed keys | including the one known wrong key: 2020, "last election under the Act of 1919", compiled answer 1945, correct 1934 |

### 2.2 Build only if R-34 and R-35 land

`28b-0` the UPSC track and `28c-0` the MPPSC track carry **item cards**, and an item card is printed only with: id, year, paper, question number, four options verbatim, official key with URL and read date, the four line solution, and a home link that resolves. **Everything else is a ledger row with `to verify`.** If the papers have not arrived, the pages carry the ledger and the method and report **zero items**.

`28c-1`, the other State commissions, carries one column per commission, and **only for commissions whose papers have been read**.

`28d-0` carries two timed mocks **only if 20 verified items exist per service**; otherwise the structure, the timer and the negative marking arithmetic, with a line saying it fills when the ledger passes 20.

### 2.3 The MPPSC register, used honestly

The 189 rows become ledger rows today, **not cards**. The page prints the ledger with its shape: **189 questions across 30 years, 183 with a compiled key, 6 with none, 0 with four options printed, 1 known wrong key**. That paragraph is the most useful thing in the chapter until the papers arrive, because it tells a candidate exactly what a compilation is worth.

## 3. Research needed

**R-34** (official UPSC prelims papers 2011 to 2025, polity items, with keys) and **R-35** (official MPPSC papers 1990 to 2025, with the options the register lacks). **Both are external. Neither exists in the repository.** The round proceeds without them and reports zero items.

## 4. Implementation

1. The ledger file first: `polity/work/exam/question-ledger.csv` with ids `P-U-YYYY-NNN`, `P-M-YYYY-NNN`, `P-S-<state>-YYYY-NNN`, and a status column.
2. The five pages.
3. `check_exam_items.py` from R3 enforces every field, and **fails the build if a `to verify` row is printed as a card**.

## 5. SVG and images

**Two figures, no more.** `28a-1` the method, as a `flow` or `matrix`: eliminate, mark, time. `28e-0` the ledger, as a `bars` or `matrix`: questions per year, 1990 to 2025, with the years that have no verified item marked hollow. **Both in `figures_all.py`, ledger 93 or lower.**

## 6. Acceptance

1. Five pages, nine stations, ids exact.
2. `check_exam_items.py` passes, and the printed item count equals the ledger's verified count **exactly**.
3. The register's shape is on the page as a printed paragraph with its six numbers.
4. The one known wrong key prints both keys, labelled, in `28e-1`.
5. `read.html` links all five pages, after they build.
6. Ledger 93 or lower, no dash.

## 7. Report

The eight lines, plus: items printed, items `to verify`, per service and per year range; the register's six numbers as printed; and the R-34 and R-35 status.

## 8. Do not

- Do not print an item from a register row without its options. **141 of 189 are in that state.**
- Do not print an item whose official key has not been opened. A compiled key is not an official key.
- Do not fill a bank to make it look complete. **A page that says "zero verified items, here is why" is correct; a page with 40 plausible items is a scandal.**
