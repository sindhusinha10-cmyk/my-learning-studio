# Chapter 02, plates two to six: buildable specifications

**Continues** `PLAN-CH02-PLATES-01.md`, which sets the order, the ledger arithmetic and plate one, (`s2-2`, the attendance gap).
**Measured against** `polity/book/src/02-making-of-constitution.html` at `aeed28c`. Every fact below is quoted from the served page or from the pack; nothing here is new research, and the two rows that need research say so.
**Rule for all five.** Data in, drawing out. Each is a layout call in `tools/figkit.py`, no hand drawn coordinates, `title` and `desc` on the file, the HTML data twin beside it, no line added to `figure_allow.tsv`, and no font below the floor for the canvas in use.

---

## Plate 2 · `s2-4`, six officers and the two numbers the first day is asked for

**Replaces** the figure now at `s2-4`, which costs **2 allowance lines** (a squeezed label at 10.4px and 10.5px). **Target: 0 or 1.** This is a rewrite of a correct figure, not a correction of a wrong one: the content below is exactly what the page already prints.

**Layout.** `actors` is wrong for six peers and `ladder` is wrong for dates. Use two blocks in one canvas: a **row of six date cells** and a **two lens strip**, which is `stat`'s shape. If figkit cannot compose two layouts in one canvas, then `stat` for the two counts and a `timeline` for the six dates, as two figures, and the line arithmetic moves to **2 out, 2 in, net 0**.

**Data, six cells, verbatim from the page.**

| Office | Name | Date the office was filled | The clause on the cell |
|---|---|---|---|
| Temporary Chairman | Sachchidananda Sinha | 9 December 1946 | oldest member, so he took the chair |
| President | Rajendra Prasad | 11 December 1946 | permanent chairman of the House |
| Vice President | H. C. Mookherjee | 25 January 1947 | the first of two Vice Presidents |
| Vice President | V. T. Krishnamachari | 16 July 1947 | elected once the House allowed two |
| Constitutional Adviser | B. N. Rau | appointed 1946 | drafted the articles for the committees |
| Secretary | H. V. R. Iyengar | from the first sitting | kept the papers of the House |

**The two lenses.** `207` members present at 11 a.m., against `211`, which several books print; and `9` women on the first day against `15` over the life of the Assembly. Both lenses carry the line "both counts from the record of the sitting".

**The footer sentence, which is the plate's whole point:** "The House had a chairman on day one and a President two days later, and the two Vice Presidents were not chosen with him."

**Watch.** `T. T. Krishnamachari` is also one of the nine who served on the Drafting Committee (plate 3), and the two facts must not be merged in the drawing. Same surname as `V. T. Krishnamachari` is a coincidence of the record and the plates must not imply a relationship.

## Plate 3 · `s2-7`, seven on the warrant, nine in the room

**Replaces** the figure now at `s2-7`, which costs **1 allowance line**.

**Layout.** `room(head, seats, result)`, and it is the layout's exact case: who was in the room, what each wanted, what each would not give, what came out.

**Data.** Head: "Drafting Committee, appointed on 29 August 1947, and the two members it lost." Seven rows:

| Member | What he carried |
|---|---|
| B. R. Ambedkar, Chairman | settled the wording of a decision already taken |
| N. Gopalaswami Ayyangar | the Union and the courts |
| Alladi Krishnaswamy Ayyar | the federal clauses |
| K. M. Munshi | rights, and the language of the courts |
| Syed Mohammad Saadullah | the north east, and the Sixth Schedule |
| B. L. Mitter | resigned on health grounds |
| D. P. Khaitan | died in 1948 |

**Result panel**, the two replacements and the reason: **N. Madhava Rau** for Mitter, **T. T. Krishnamachari** for Khaitan. Then the two sentences the page already prints: "Seven members were appointed on 29 August 1947, and nine men served", and "It had no power to decide a question of policy, and every power over the wording."

**Watch.** The page spells the name **Saadulla** in the figure and **Saadullah** is the more usual form. Do not silently change it: this goes in the research ask as a name to settle, and until then the plate prints what the page prints.

## Plate 4 · `s2-1`, fifty one years of asking

**Replaces** the twelve rung figure now at `s2-1` (64 text nodes, **2 allowance lines**). **Content is unchanged**: this is a redraw to the floor, and the test is that every rung, every date and every British answer survives.

**Layout.** `ladder(rungs, ...)` with `rungs = [(year, name, holding, tone)]`, twelve rows, from the Swaraj Bill of 1895 to the Cabinet Mission of 16 May 1946, each with the British answer at that rung. The served figure's own caption is the target: "Twelve rungs from the Swaraj Bill to the Cabinet Mission Plan, with the British answer at each."

**Why the redraw is worth 2 lines.** The figure's smallest label is the word "YEAR" at 10.4px, which is a **header**, not content. A header at 11.5 costs nothing and the two allowance lines go.

**Watch.** `ladder` draws an arrow up the side. That is a structural mark and it is wanted here, because the rungs are a sequence in time. If the check calls it a decision shape, the note on the allowance line must say what the arrow is: time, not a decision.

## Plate 5 · `s2-3`, the League's two decisions. **Research gated, do not build yet**

**Opens** a station that has no figure. Costs **0 lines** if it uses `matrix` or `demand`, both arrow free.

**What the plate says.** The 1946 election gave the League **73** of the **89** Muslim seats; it took office in the Interim Government in October 1946 and stayed out of the Assembly. The number the plate cannot print yet is the **16**: who won them, and what they did. That is **R-29**.

**Build order.** R-29 lands, then this plate. Not before. A plate that prints 73 as though it were 89 is the same failure shape as a heading that counts something else, and this chapter has already been failed once for a count that did not count its own subject.

## Plate 6 · `s2-16`, Madhya Pradesh in the Assembly. **Research gated, do not build yet**

**Opens** the State's case as a drawing. The station already carries the prose and six names: **Ravi Shankar Shukla**, **Seth Govind Das**, **Hari Vishnu Kamath**, **Kazi Syed Karimuddin**, **Panjabrao Deshmukh**, **R. K. Sidhwa**.

**The plate must not repeat the prose.** The prose says who each was and what each touched. The drawing must say something the prose does not: **what each asked for and what the Assembly gave**. That is `demand(rows, ...)`, one row per member with a verdict chip, and it is the only layout in figkit whose whole point is an asked and an answered.

**Rough rows, to be confirmed by R-30:** Hindi as the national language (asked by Govind Das, half answered in 1949 and in Article 343 read with 351); the due process substitution (Kamath and Karimuddin, refused); the detention clauses (Deshmukh, refused); the province's representation in the interim arrangements (Shukla, answered by office); the Sindhi and minority safeguards (Sidhwa, refused).

**Why gated.** Every verdict above is a claim about what the Assembly did, and only the Debates can carry it. R-30 supplies the names, dates and outcomes; a plate drawn from the prose would repeat the prose with boxes around it.

---

## The ledger, all six plates

| Plate | Station | Lines out | Lines in | Net |
|---|---|---:|---:|---:|
| 1 | `s2-2` attendance gap | 2 | 1 | -1 |
| 2 | `s2-4` six officers | 2 | 0 or 1 | -2 or -1 |
| 3 | `s2-7` seven and nine | 1 | 0 | -1 |
| 4 | `s2-1` twelve rungs | 2 | 1 | -1 |
| 5 | `s2-3` the League's two decisions | 0 | 0 | 0 |
| 6 | `s2-16` Madhya Pradesh | 0 | 0 | 0 |
| | | **7** | **2** | **-5** |

**Exit 7, entry 2, and the cap moves from 95 to 93 if plates 2 and 4 hold their target.** The programme's success is that number, and it is reported after every plate.
