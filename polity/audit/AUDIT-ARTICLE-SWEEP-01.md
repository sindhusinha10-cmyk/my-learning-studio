# The article sweep, first pass, 30 October 2026

**What this is.** `RESEARCH-ASKS-2026-10-29.md` R-25 asked for a sweep of every sentence in the book that names an article or a section, checked against the provision itself. This is the sweep, mechanised and started. It is the highest yield item on the board because four of the book's findings in the last two rounds were exactly this shape: a statute compressed into a sentence.
**Measured at.** `arena/fee670f7-mp` = **`aeed28c`**.

---

## 1. The instrument

`tools/article_sweep.py` extracts every sentence that cites an Article, with the page, the article, whether the sentence carries a number besides the article number, and whether it states a rule. It makes no judgement and writes a CSV. Run:

```
python3 tools/article_sweep.py                        # writes polity/audit/article-sweep.csv
python3 tools/article_sweep.py --src <dir> --out <csv> # against another tree
python3 tools/article_sweep.py --top 40               # prints the first 40 rows
```

**Result at `aeed28c`: 774 sentences on 27 pages, citing 213 distinct articles, of which 535 carry a number besides the article number.** The CSV at `polity/audit/article-sweep.csv` is the complete checklist: nothing that cites a provision is outside it.

**Read it in this order.** Number bearing first, and within that, the articles that carry the most weight: **356, 226, 21, 32, 19, 3, 13, 15, 368, 14, 31C, 372, 300A, 148, 143, 316, 318**. Those seventeen account for the bulk of the 535.

## 2. What the first pass found

### SW-01 · HIGH · chapter 3B prints a turnout that its own source contradicts, and the arithmetic is two sums apart

`03b-the-charges.html`, charge one, the answer in twenty seconds:

> "Answered by Article 326 and the 1952 election, in which **173 million** were registered and about **106 million voted**."

Two independent checks say the second number is wrong.

1. **The pack's own block**, `part-04.md` F-025: "an electorate of about **17.3 crore**, of whom **about 45 percent voted**". 45 per cent of 173 million is **about 78 million**, not 106 million.
2. **The Election Commission's own series**, which the standard accounts reproduce: electorate **173.2 million**, turnout **45.7 per cent**, so **about 79 million** votes polled. The second source I checked, an established account of the first election, prints 45.8 per cent against 173.2 million voters, which is the same number within a decimal.

106 million is **61 per cent**, which is a turnout figure from a much later election, and it is exactly the kind of number that reads as sourced because 173 million beside it is right.

**The correction is one clause**, and it is the only place in the book where the turnout is printed: "173 million were registered and about **79 million** voted, a turnout of **45.7 per cent**". If the implementor prefers to keep a round figure, it is "about 80 million", and the percentage must be printed beside it, because 106 against 173 is the kind of pair a candidate can check on a calculator.

**Why this is HIGH.** It is the proof sentence of the first charge, which is the charge the whole of 3B is built to answer. A wrong number inside the proof of an argument is worse than a wrong number anywhere else.

### SW-02 · MEDIUM · "Article 21 is seventeen words" against the page's own quotation of eighteen

`08b-equality-and-freedom.html` prints the count three times: in a heading ("Article 21: seventeen words, and the ladder that grew out of them"), in the prose ("Article 21 is a single sentence of seventeen words, "No person shall be deprived of his life or personal liberty except according to procedure established by law""), and in an **exam item** ("(i) Article 21 is seventeen words").

**Count the quotation the page prints.** No, person, shall, be, deprived, of, his, life, or, personal, liberty, except, according to, procedure, established, by, law: **eighteen**.

Eighteen, counted. So the page prints a quotation and a count that disagree, and it keys the count as an answer. **The fix is one of two, and the page must choose and say which**: either the count becomes **eighteen**, or the page says "seventeen words apart from the opening 'No person'", which is how the shorter count is arrived at. What it may not do is leave a reader able to count to eighteen under a heading that says seventeen.

### What the first pass did not find, stated plainly

I read the number bearing claims on the priority articles across chapters 01a to 24, including every claim about Articles 105, 123, 148, 244A, 270, 280, 311, 326, 352, 356, 368, 372, 21, 31C and 300A. Apart from the two above, they hold: the 1935 section ancestors (123 from section 42, 311 from section 240, 356 from section 93) are right, the 24th Amendment's 13(4) and 368(3) are right, the 44th Amendment's 20 June 1979 repeal of 19(1)(f) and 31 is right, and the 25 November 2024 judgment on the Preamble is right in date, bench and holding.

**That is a sample, not a clearance.** 774 sentences is the checklist and I have read the number bearing ones on the priority list. The rest of the CSV is the work still owed, and it is now a list rather than a task.

## 3. What to do with this file

- **The implementor** takes SW-01 and SW-02 in the third round, as corrections 16 and 17 of `PROMPT-12-ADDENDUM.md`.
- **The researcher** takes the CSV as the worklist for R-25, in the article order in `PROMPT-08-RESEARCHER.md` section 3, and reports against sentence, not against article: a provision atlas that does not say which sentence it clears has not cleared one.
- **The planner** re-runs the tool after each implementor round, because a correction round that adds a sentence citing an article adds a row, and the row count is the coverage measure.

---

## 4. Second pass, 30 October 2026: the rest of the hot set

**What was read.** Every number bearing sentence that cites one of **68** articles: the seventeen from the first pass plus 51 more on the same reasoning, being the articles where a wrong sentence costs a mark rather than a nuance (Articles 5, 13, 14, 19, 21, 32, 44, 105, 108 to 112, 122 to 124, 137, 141, 142, 143, 145, 148, 163, 164, 200, 213, 217, 226, 231, 233, 241, 243A, 243D, 243K, 243O, 239AA, 249, 250, 252, 263, 279A, 280, 300A, 316, 318, 324, 326, 334A, 338, 338A, 338B, 341, 342, 350A, 352, 356, 360, 361, 361A, 365, 368, 370, 371A, 372). **278 rows.**

**Result: no new defect of the first pass's kind.** The claims that matter most are right, and they are right in the detail a candidate is tested on:

- **Article 148(4)**, six years or 65, whichever is earlier. **Article 316(2)**, six years or 62 for a State Commission and 65 for the Union Commission, whichever is earlier. Both exact.
- **Article 217(1)**, 62, and the sentence that makes it memorable: three years before a Supreme Court judge retires at 65.
- **Article 368(4) and (5)** struck down in Minerva Mills in 1980, and **Article 31C**'s extension to every directive struck down in the same case, with the 2024 Property Owners judgment narrowing **39(b)** and, with it, 31C's reach. Correct on all four.
- **Article 324(2)**, the number of Commissioners left to the President, with the three member Commission from 1 October 1993 and the March 2023 Constitution Bench on appointments. Correct.
- **Article 338** split by the 89th Amendment 2003 into 338 and 338A, and **338B** inserted by the 102nd in 2018. Correct.
- **Article 358** suspending Article 19 by itself only on war or external aggression since 1978, and **356** first used in Punjab in 1951. Correct.
- **Article 13** with Golaknath's eleven judges and six to five, and the 24th Amendment's 13(4) and 368(1) and (3). Correct.

**Two sentences go to research rather than to the fix list**, because I cannot settle them from the text alone and a wrong correction is worse than none:

1. **`16-supreme-court`, Article 370.** "On 11 December 2023 a five judge bench in In re Article 370 upheld the abrogation, holding that Article 370 was a temporary provision and that **the Union's power under Article 356 could be used to amend it**." The first two limbs are right. The third needs the paragraph of the judgment it comes from, because the route the Court actually upheld was the President's power under **370(3)**, and 356 appears in the judgment in the different context of the temporary assumption of the State's functions. **Ask: the exact holding, and the paragraphs.** If 356 is not the route, one clause changes.
2. **`16-supreme-court`, Article 137.** "Review under Article 137 lies to the same bench and must be filed **within thirty days**." The thirty days is right and it is not in the article: it is **Order XLVII Rule 1 of the Supreme Court Rules, 2013**. The sentence should name the rule, because this is the chapter that teaches the difference between a power and a procedure.

**Coverage, stated honestly. 278 of 774 sentences read, which is 36 per cent**, and the 278 are the ones where a defect would cost a mark. **496 remain**, and they are the second order articles. The tool re-runs in a second against any tree, so coverage is now a decision about time and not about ability.

## 5. What the next pass looks like

Run `python3 tools/article_sweep.py --src <tree> --out <csv>`, then read the rows for the 496 uncovered sentences in article order, and record each as cleared or as a finding. **The target is a column in the CSV that says "read on <date>"**, so that coverage stops being a claim in prose and becomes a field in the file.
