# The numbers on the pages, checked against the blocks

**Built and run.** 29 October 2026, on `arena/edcf8c4f-mp`, by `polity/research/page_numerals.py`.
**Why.** Four chapters have now been read line by line against their blocks: 16, 11, 14 and 18. Three of the four blockers were **numbers**, and the year scan could not see any of them, because none of them is a year. 33 judges where 38 serve. A superlative that 2013 refutes. 98 and 59 entries where the Seventh Schedule holds 100 and 61. This is the instrument for that class.

**What it does, in one sentence.** It pulls every numeral out of a page's prose, converts numbers written in words to digits, drops the ones that are citations or years or list positions, and asks of each whether the research for that chapter contains the same number **beside the same unit noun**.

---

## 1. What it converts, and what it drops

Converted, because the chapter 16 blocker was written as words: "fifty three posts, thirty three judges" becomes 53 and 33. Every number word from one to ninety nine, and the compounds, in both the page and the research.

Dropped, and the reason:

| Dropped | Why |
|---|---|
| four digit years between 1000 and 2100 | `AUDIT-PAGES-YEARS-01.md` owns them, and doubling the count would only bury both |
| the integers 1 to 12 | a list position far more often than a claim |
| a number after Article, entry, section, clause, schedule, amendment, list, para or question | it is a citation, and a citation is checked by reading the sentence, not by a string |
| section numbering such as 3.1 | the page talking about itself |
| the table of contents, the running heads and the figure numbers | the book's furniture |

And one rule that matters more than the rest: **a number counts as sourced only if it appears in the research with the same unit.** "163 seats" is not paid for by a block that mentions 163 in another connection, and "33 judges" is not paid for by a block that mentions 33 bars. This is what makes the instrument able to see the chapter 16 defect, whose number was present in the pack only inside my own correction block quoting the error, and that block is excluded by name, together with every block that carries a `WRONG_IN` line.

## 2. What it found

**148 quantified claims across 18 pages**, with the count of bare integers beside each page kept but not reported. Eight pages carry no unbacked numeral at all.

| Page | Chapter | Quantified claims with no block |
|---|---|---:|
| `01c-crown-and-transfer.html` | 1 | **32** |
| `19-centre-state-relations.html` | 18 | **27** |
| `02-making-of-constitution.html` | 2 | **21** |
| `12-union-executive.html` | 11 | **12** |
| `01b-company-rule.html` | 1 | **11** |
| `13-union-legislature.html` | 12 | **5** |
| `07-union-and-territories.html` | 6 | **4** |
| `16-supreme-court.html` | 15 | **4** |
| `15-state-legislature.html` | 14 | **4** |
| `11-system-of-government.html` | 10 | **4** |
| `09-dpsp.html` | 8 | **2** |
| `05-preamble.html` | 4 | **2** |
| `17-high-courts.html` | 16 | **2** |
| `18-emergency.html` | 17 | **1** |
| `14-state-executive.html` | 13 | **1** |
| `01a-trading-company.html` | 1 | **1** |
| `10-amendment-basic-structure.html` | 9 | **0** |
| `06-citizenship.html` | 5 | **0** |

The same two pages lead this list as led the year list, and that is the useful part: chapter 01's long pages are the two that were written before their research existed, and both instruments say so independently.

## 3. What it catches, tested against the chapters I read by hand

This is the only honest way to describe an instrument, so here it is against the four known blockers.

| Blocker | Caught? |
|---|---|
| chapter 16, 33 judges and 20 vacancies, written as words | **yes**, once word conversion and the correction-block exclusion were added |
| chapter 18, 98 and 59 entries | **yes**, flagged on the first run |
| chapter 14, "the largest any party had won since 2003" | **not by the number pass**, because 163 is true and backed; caught only by the separate superlative pass, which reports a superlative the chapter's research never uses |
| chapter 11, "the reference is pending" | **no**. No number, no superlative. A tense is invisible to every instrument in this repository. |

So the instrument finds **unsourced**, and unsourced is one step short of **false**. Its precision on the pages I have read by hand is high and its recall on this class is high; what it cannot do is judge. Of the twelve numerals it flags on chapter 11, I checked all twelve when I audited that page and **all twelve are true**: 700 votes to an MP, 10,86,431 for the college, 403 members of the Uttar Pradesh Assembly, 131 for a Madhya Pradesh member, 30,130 for the state, 528 and 452 in the two Vice-Presidential elections, 6,76,803 for the President. A page can be flagged twelve times and be right twelve times.

## 4. What a hit must become, and the three outcomes are the year scan's

1. **A block**, if the number is a fact the chapter needs. This is the common case and the researcher's work: a page cannot be entailed against a number nobody wrote down.
2. **A deletion**, if the number is decoration. "In about 40 articles" on chapter 18's first page is decoration; "in about 40 articles" could be 38 or 44 and nothing in the chapter turns on it.
3. **A to verify**, if the number is real but the source is not in the pack, printed with the date of the search.

Nothing else. In particular a number is not kept because it looks plausible, and it is never kept because a neighbouring sentence is right.

## 5. What this does not measure, stated plainly

- **A true number under a false claim.** Chapter 14's 163 is real; the sentence around it was not. Only the superlative pass touches that, and only when the superlative word is absent from the research.
- **A tense.** Chapter 11's blocker, and chapter 14's second one. Nothing mechanical finds a live case described in the present.
- **A substituted list.** Chapter 10's page gives four reasons where the research gives three, five clauses where it gives six, and replaces the analytical six tests with six historical occasions. The numbers 4, 5 and 6 are all below the reporting floor and all internally consistent, so the instrument sees nothing while the stations say the wrong thing. This was found by reading, and it is the fifth chapter.
- **Word numbers above ninety nine**, which the converter does not attempt: "two hundred and thirty" is not counted. Rare in this book's prose, common in its plates.

## 6. The order it sets, which is now the reading order too

1. **`01c-crown-and-transfer.html`**, 32 and 43. The worst page on both instruments, and the least read.
2. **`02-making-of-constitution.html`**, 21 and 6.
3. **`19-centre-state-relations.html`**, 27, already audited: 2 of its 27 were the blockers and the rest are the eight Article 252 and 253 statutes and the current affairs figures.
4. **`01b-company-rule.html`**, 11 and 19.
5. **`13-union-legislature.html`**, 5, then 6, 15, 14, 10.

The instrument is a pointer, not a verdict, and it has now earned its place beside the year scan for one reason: it found the defect that the year scan's single flag on chapter 16 hid, and it found the two numbers on chapter 18 that I would otherwise have read past because the surrounding sentences were right.
