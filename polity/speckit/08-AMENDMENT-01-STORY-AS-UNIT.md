# Amendment 01: the story is the unit of work, and the order is generated

**Raised by** the publisher's question on 3 November 2026: *why are we not using the speckit way of implementation, why are we dealing with commands here and there?*
**Status** adopted this round. It amends `00-CONSTITUTION.md` clauses C-03, C-07 and C-11, and the schema in `03-DATA-MODEL-AND-CONTRACTS.md`.
**One sentence** the spec kit was written, and then bypassed by the officer who wrote it: the work was ordered by hand typed P numbers that the ledger could not see, and the ledger was too coarse to be a unit of work.

---

## 1. What was wrong, measured, five failures

### Failure 1: two planners, and the ledger was not one of them

`polity/blueprints/WORK-UNITS-01.tsv` holds 119 hand typed rows, P00 to P98. `polity/speckit/STORY-LEDGER-01.tsv` holds 471 generated rows. **They never reference each other.** Order 53 named P93 to P98; the ledger row that P93 actually was is `P-RP11-29c-mains-models-html`, and neither the order nor the return ever used that name.

So the audit trail of a round lived in a spreadsheet the generator cannot see, and the story the constitution says is "the only place a requirement lives" was a census row nobody opened.

### Failure 2: the ledger's unit was the page, and the work's unit is the station

One row read `P-RP01-01c-crown-and-transfer-h`: 270 findings on one page. The implementor correctly did **nine stations and nine commits**. In the speckit's own language, one story held nine units, so the loop's rule of one story, one commit, one report line was impossible to obey, and the return had to describe stations in prose.

### Failure 3: the queue's order was not the order anyone worked in

`next_work.py` sorted by wave: W1, then W2 with its 121 station visuals, then W3, then W4. **It has never once named the unit that was actually built.** Three rounds went into W8, which the queue placed last. A queue nobody obeys is a report, not a queue.

### Failure 4: delivery state had no home, so the headline number lied

The operating manual requires `DEV_DONE` by the builder and `ACCEPTED` by the auditor. The ledger knew only `TODO` and `DONE`. Result: five units were built and self tested, three were verified by this office, and `--status` said **2 done**, which was true of the gates and false of everything else. The one number the publisher sees could never count a delivered unit, only a vanished defect.

### Failure 5: blockers lived in prose

P90, the rasters, cannot start: 76 assets and **0 licences recorded**. P92 needs a planner register that is not in the implementor's tree. Those facts were in orders, returns and doubt files. The queue could hand out a unit that cannot be done, and a skipped unit left no trace at all.

---

## 2. The amendment, four changes

### A-1. The unit is the station where a finding names one

RP01, RP04, RP05 and RP09 findings now carry the station they sit under, and the builder emits **one story per station**, not per page. RP02, RP03, RP06, RP07, RP08 and RP11 stay page level, because those findings are properties of a page.

Result: **878 stories, of which 587 name a station.** A story id now reads `P-RP01-01a-trading-company-ht-p1-s1`, and its acceptance command is one station wide.

### A-2. Four states, and only one of them is done

| State | Meaning | Handed out |
|---|---|---|
| `TODO` | open | yes |
| `DEV_DONE` | built and self tested by the implementor | no |
| `ACCEPTED` | verified by this office on a fresh unpack | no, and it is the only state that counts as done |
| `BLOCKED` | cannot be built until `blocked_by` clears | no, and it is reported with the reason |

`DONE` is retained as a synonym of `ACCEPTED` so old rows do not break.

### A-3. A blocker is a column, not a paragraph

New sixteenth column `blocked_by`. Where it is set, the row is `BLOCKED` and the queue refuses it. Today **31 rows are blocked**, all on one reason: `licence: no asset licence recorded in the tree`. That number is now on the board where the publisher can see it without reading a prompt.

### A-4. The order is generated, not typed

New tool `tools/order_for.py` prints a complete implementor order **out of the ledger row**: the story, the persona, where it lives, the count today, the acceptance criterion, the command with the tree substituted, the negative test, **the live sample pulled from the instrument**, the ten prohibitions, and the `DEV_DONE` and `ACCEPTED` split.

```text
python3 tools/order_for.py --next --root /tmp/v53 --count 1
python3 tools/order_for.py --story P-RP01-01a-trading-company-ht-p1-s1 --root /tmp/v53
```

From this round on, **no P number is typed by hand.** `WORK-UNITS-01.tsv` is historical: it records what was ordered before the amendment, and it stops growing.

---

## 3. The exit codes, which are the contract

| Exit | Meaning | What to do |
|---:|---|---|
| 0 | units printed | take the first one |
| 2 | the ledger cannot be read | regenerate it, and claim nothing |
| 3 | nothing open and nothing blocked | regenerate; if still nothing, the volume is finished |
| 4 | nothing open, but some blocked | **escalate**: no amount of building clears a blocker |

Exit 4 is new and it exists because of failure 5. A blocked queue is not a finished book, and it must not read as one.

---

## 4. What changed, file by file

| File | Change |
|---|---|
| `tools/representation_audit.py` | RP01 names its station; `--station` filters per check; the finding printer names counts before samples |
| `tools/build_polity_stories.py` | station level rows for RP01, RP04, RP05, RP09; `blocked_by`; blockers on RF01 and RP09 |
| `tools/next_work.py` | four states, blocked rows refused, exit 4, a blocked section on the board, sort by priority then wave |
| `tools/order_for.py` | new: the order generator |
| `tools/tests/test_story_framework.py` | 12 cases, of which 4 are new: a blocked row is refused with exit 4, a `DEV_DONE` row is withheld, exit 3 requires nothing open and nothing blocked, and an order is generated while a missing story exits 5 |
| `polity/speckit/STORY-LEDGER-01.tsv` | regenerated against the implementor tip, 878 rows |

**All three suites green: 12 cases, 11 cases and 19 cases, 0 failures.**

---

## 5. What the amendment does not change

1. **The ledger is still generated from the book.** A fixed defect still deletes its own row, a broken page still adds one, and nobody may tick a row by hand.
2. **`DEV_DONE` is still the builder's word and `ACCEPTED` is still this office's.** The ledger records which, which is the point of A-2.
3. **A gate still may not be edited in the commit that turns it green.**
4. **Nothing measured before today is invalidated.** Every number in the last three reports was produced by these instruments and can be reproduced.

---

## 6. The honest cost of having got this wrong

Three rounds were spent issuing orders that restated what the ledger already held, in prose, with commands typed twice: 15 P numbers, roughly 2,400 words of order, and one round (R52) where a page regressed in a way no ledger row predicted. **The instruments were not the problem and the implementor was not the problem. The planner was:** I wrote a spec kit, then worked around it, and the work still went well because the implementor and this office both checked the surface every time. That is a compliment to the checking and an indictment of the plan.

**The fix is not more discipline. It is that the tool now emits the order, so there is nothing left to remember.**
