# To the implementor, 30 October 2026: the third fix list, and no plate this round

**Read at.** `arena/fee670f7-mp` = **`aeed28c`**. **Your branch only.** My branch is `arena/edcf8c4f-mp` at `088e0a7`; read it by `git show`, never merge it.

---

## 1. What is now closed, so that you do not do it twice

- **The numbering sweep is closed.** `tools/check_numbering.py`: 29 pages, 369 headings, 0 mismatches, 162 cross references. Do not renumber anything again; if a correction changes a heading, run that tool and paste its line.
- **All seventeen items of `PROMPT-05-FIXLIST-SECOND.md` are verified landed at `aeed28c`.** Ch07's Sikkim sequence, ch15's Article 188 and Nagaland, ch17's ten safeguards and Article 231, ch19's 59 and the two Commission dates, ch20's GST Council, ch23's 316(1A), 318, sixteen Commissions and the 2023 Act, ch22's ten councils, ch24's twenty three and 277. Nothing in those chapters reopens this round.
- Earlier rounds also verified: ch01c's 104 elected and 41 nominated in prose, caption and key; ch12's fourteen days under 67(b), Article 148(1), Radhakrishnan in office; ch13's three cut motions taught once; ch14's 2023 sentence; ch03's 211 box in 3A; ch05; ch11.

## 2. The work: fifteen corrections on three pages

**`PROMPT-07-FIXLIST-THIRD.md` is the whole of it**, with the exact old text and the exact new text. In outline: **six** in chapter 02, **eight** in chapter 03, **one** in chapter 12.

Three of them are the kind that matter most, so they are repeated here:

1. **Chapter 03's eleven amendment table prints division numbers that appear in no part**, and three movers who appear in no part: Naziruddin Ahmad, Hasrat Mohani, Brajeshwar Prasad. Keep the table, mark each unsourced division "to verify" with its date, or drop the number and keep the fate. Do not invent a source, and do not let the heading keep claiming the record while the numbers are unsourced.
2. **The count is eleven, and three summaries say ten.** The 3A dek, the 3B dek and the 3C card must all say eleven.
3. **`s3a-9` is commissioned this round.** Build it from block **F-024** and the twelve row brief in `part-04.md`: a matrix of four columns, feature, textual home, proof in one line, criticism in one line. **The id must be `s3a-9`**, because a plate in another auditor's register is keyed to it and currently resolves to nothing.

## 3. The two rules that will get the round rejected

- **The allowance ledger must end at 95 lines or fewer.** Nothing in this list adds a figure, so no line is needed. If a check starts failing on an existing figure, the fix is the drawing, not a new allowance line, and the cap is full.
- **Zero em dashes and zero en dashes**, in every file touched, including comments in any tool.

## 4. What to report, and it is six lines

1. Old text and new text for all fifteen, station by station.
2. Any numeral deleted, named, with the reason.
3. Station counts: **19** in chapter 02, **9** in 3A plus `s3a-9`, **11** in 3B, **7** in 3C, and chapter 12 unchanged.
4. `tools/check_units.py` and `tools/check_numbering.py`: exit codes pasted, not described.
5. `tools/figure_allow.tsv` line count before and after.
6. Dash count on every file touched.

## 5. What the next round will be, so that you can plan

**One plate**, `s2-2`, generated as a layout inside `tools/figkit.py` from data, replacing the figure already at that station. Sequence, ledger arithmetic and the nine claim IDs are in `PLAN-CH02-PLATES-01.md`. **Do not start it in this round.** A correction round that also builds a figure is a round where neither gets checked.

## 6. What not to do

- Do not write your own research blocks. Where a fact is missing, print "to verify" and the date; the researcher's pack supplies the claim.
- **Four dated readings currently in print came from the page side, not from research** (ch19's State List 59, ch24's 277 reports, ch22's ten councils, ch19's two Commission dates). Leave them exactly as they are. Research is ratifying or striking them, and the round that changes them is not this one.
- Do not touch chapters 05 to 24 beyond chapter 12's one clause.
