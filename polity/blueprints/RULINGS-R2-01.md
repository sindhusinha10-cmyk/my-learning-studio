# Rulings on R2, and the two things R2 exposed

**Planner, 30 October 2026.** Answers the R2 report at `2609ff2` and the publisher's note on the six pressures page. Five rulings, five answers to line 7, and the next work order.

---

## 1. Accepted without amendment

| Item | Evidence I checked | Ruling |
|---|---|---|
| **The blueprint pin** | `polity/blueprints/chapters/` is on your branch, `SPEC-PIN.md` present, `check_numbering.py` returns `BLUEPRINTS: MISSING` exit 2 when the directory is removed | **accepted**, and it is the standard for every later round: a gate that can be absent is not a gate |
| **The rule passing 30 of 30** | 29 served pages plus the one draft page | **accepted** |
| **Chapter 25 served** | six stations `s25-0` to `s25-5` present in `polity/book/src/26-elections-rpa.html`, display 25 | **accepted** |
| **The three acceptance items** | the model code is drawn outside the six steps and labelled not a step; 230 seats print plainly; Lily Thomas keeps the date arithmetic | **accepted**, and the model code placement is exactly what the station map asked for |
| **Figures** | 26.1 converted to `ch25-steps`, 26.2 and 26.3 retired to lists, **no allowance line added**, ledger 93 before and after | **accepted**. A converted figure that adds no line is the right outcome, and it is the first time a conversion has cost nothing |
| **Gates** | build 0, check 0, stale 1 with zero stale pages, units 0, numbering 0, polity 0, nodash 0 | **accepted** |
| **Chapters 24 and 26 not started** | correct scope discipline | **accepted**, and the order stands: 24 then 26, each reported separately |

**One thing you did not claim and should have:** the 34 blocks placed, six of them at `s25-5`, and the 37 distinctive draft tokens carried. That is the no-fact-lost test and it belongs in line 1 of the report, not buried in a paragraph.

---

## 2. Line 7, answered item by item

### 2.1 "The draft is 1,351 words not 1,805": both are right, and neither is stated

**Ruling: not an error, an unstated method, and the method is now part of the report.**

My 1,805 is **all text on the page**, and it reproduces with one command:

```bash
git show 2609ff2:polity/26-elections-rpa.html | sed 's/<[^>]*>//g' | wc -w
```

The other measures of the same file, for the record: **1,221** without figures, **845** without figures and tables, **140** in `<p>` elements only, **367** in table cells. **None of them is 1,351.** So either your measure slices something I have not guessed, or it counted a different file.

**What to do:** the report states the command beside every word count. A count without its command cannot be compared, and this report compares two of mine already.

**My number stands as the one that matters for the no-fact-lost test**, because the test asks what has to survive, and everything on the page has to survive.

### 2.2 "`s25-5` has 6 blocks not 21": you are right and my station map is wrong

**Ruling: mine, and it is worse than a single cell.** The station map's own rows do not reconcile with its own totals.

| Chapter | Sum of its block column | Total the same file states |
|---|---:|---:|
| 25 | 1 + 6 + 7 + 9 + 5 + 21 = **49** | **34** |
| 26 | 3 + 5 + 8 + 9 + 5 + 8 = **38** | **35** |

**So the per station block counts double count**, and `s25-5`'s 21 is not a count of blocks, whatever it was counting. Your six, measured against the blocks actually placed, is the number. **The map is corrected in this commit** with a note that its per station column is indicative and the chapter total governs.

### 2.3 "The blueprint's `examquiz` retirement contradicts lose no sentence": correct, and you chose right

**Ruling: accepted, and it is a contradiction in my own station pattern.** A rule that retires a section cannot then be used to delete its sentences. **Your placement is the correct reading:** the retired section's sentences go into the stations where they belong, and nothing is dropped. `R2-three-drafts.md` is amended to say so in those words.

### 2.4 "The 200 to 380 word station band is missed by the served book too": correct, and the band is too narrow

**Ruling: the band was wrong, not the book.** Measured across all 30 source pages at `2609ff2`: **median 442 words per station**, range 257 to 929. Chapter 25 at **698** per station is **1.6 times the median**, and chapter 23 at 929 is the heaviest. **The band becomes 350 to 700**, and a chapter above 700 reports why.

### 2.5 "2.9 times the draft, 4,047 station words": I push back, and here is the repair

**Ruling: the ratio is the wrong measure and the length is still too long. Both, in that order.**

- **The ratio is meaningless** because the draft was 1,805 words of notes and the chapter is a teaching text: any honest conversion multiplies. The number that matters is **words per station against the book's own practice**, and that is **698 against a median of 442**.
- **The length is still too long**, and it is now too long in a way the publisher has just ruled on. He wants **more facts in the plates and less prose around them**, not less fact.

**The repair, and it is not deletion:**
1. **Target 550 words per station, about 3,300 for the chapter.** That is median plus a quarter, which is what a chapter with six stations and a State case deserves.
2. **The words come out of prose that restates a table.** Chapter 25 carries tables and its own six steps; where the prose walks the reader through a list the table already holds, the list goes.
3. **The facts that leave the prose go into the plate**, under the standard in section 3 below. That is the publisher's instruction and it is the one change that shortens the chapter and adds to it at the same time.
4. **Every one of the 34 blocks stays.** A block may move from prose to a plate and may not leave the chapter.
5. **Report the count per station before and after, with the command.** Section 2.1.

**This is not reopened as a discussion.** It is the next edit to chapter 25, and it is item 2 of the work order in section 4.

---

## 3. The publisher's note, and the new standard

**His note, in his words:** the image should carry what these struggles were, the important people in them, and the result; the same for every other image; he likes the page and it needs more context.

**He is right, and the measurement is the argument.** The six pressures plate carries **69 text nodes and 1,747 characters**. The two tables behind it have **four columns each**, and the plate reproduced three of one and two of the other. **39 named people and 12 statements of what each organisation did are in the chapter and were not on the plate.**

**Ruled: `PLATE-CONTEXT-STANDARD-01.md` is now the standard for every plate, including those already built.** In one line: **a plate may not carry fewer facts than the table it replaces, and every entry carries WHAT it was, WHO is named, WHAT IT PRODUCED, the NUMBER, and why it matters here.**

**The demonstration is built, and it is not a mock up.** `polity/audit/prototypes/build_page_lag2.py` produces `page-lag-2.svg` from the chapter's own text and tables:

| | Version 1 | Version 2 |
|---|---:|---:|
| Text nodes | 69 | **181** |
| Characters | 1,747 | **7,837** |
| Fields per pressure | 5 | **8** |
| Fields per organisation | 2 | **4** |
| Named people carried | 0 of 39 | **39 of 39** |
| Canvas height | 1,754 | 2,257 |
| Smallest type | unchanged | **unchanged** |

**The page grew by 503 units of height and by zero points of small type.** That is the whole method: rows carry the words, the page gets taller, nothing shrinks.

---

## 4. The work order

| # | Work | Owner | Round | Gate |
|---:|---|---|---|---|
| 1 | Chapter 24, then chapter 26, each reported separately, at 350 to 700 words per station | implementor | R2 | build and the seven gates |
| 2 | **Chapter 25 tightened to about 550 words per station**, the 34 blocks intact, prose that restates a table removed, facts moved into the plate | implementor | R2 | the count per station, with the command |
| 3 | **`check_plate_context.py`**, proven on a deliberately thin plate | implementor | R3 | a plate that declares no entries fails |
| 4 | Names carried into existing plates, cheapest first | implementor | R8 | the standard's section 2 |
| 5 | Chapter 02 plates 2 to 6 built with the five slots | implementor | chapter 02 programme | the six tests, plus context |
| 6 | The whole book measurement gains a column: **facts carried against the facts in the tables each plate replaced** | auditor | proposal | the scorecard |

**Nothing in this list changes the six tests.** A plate that fails the sum, the survivors, the font floor or the disclaimers still fails, however good its context.

---

## 5. Corrections made in this commit

1. `PACK-01/00-STATION-MAP-ANSWERED.md`: the chapter 25 and 26 block columns are marked indicative, with the reconciliation table in section 2.2.
2. `rounds/R2-three-drafts.md`: the word band becomes 350 to 700; the `examquiz` line now says the sentences are placed and not dropped; the target for chapter 25 is stated.
3. `rounds/00-INDEX.md` section 9: the plate context standard is a decision, not a proposal.
4. `rounds/R8-backfill.md`: the second half of the round is names into plates.
5. `PLATE-CONTEXT-STANDARD-01.md`: new.
