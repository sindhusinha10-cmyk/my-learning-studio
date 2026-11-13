# Fact validation, first pass across the chapters in the book

Run on 28 October 2026 against the twenty four chapter sources in `polity/book/src/`, the supplied
sources in `polity/corpus/` (28 files of Laxmikanth, D.D. Basu and the Constitution extracts), and the
research in `polity/research/PACK-01/parts/` as read from the auditor branch. This is a first pass, not
a certificate. It records what was checked, what agrees, what conflicts, and what cannot be settled
without opening a primary document.

## 1. What was scanned

| Scan | Method | Result |
|---|---|---|
| Article citations | every mention of "Article N" in all 24 chapters, 6,661 sentences, grouped by article | 106 articles cited more than once; no chapter cites one article for two different subjects |
| Case citations | every SCC and AIR citation with its case name | no case is cited with two different citations anywhere in the book |
| National numbers | Lok Sabha and Rajya Sabha strength, retirement ages, schedules, writs, High Courts, States, Union territories | two conflicts, both below |
| Sources against the text | the examinable figures checked against `polity/corpus/` | all agree except the four items in section 2 |

## 2. Conflicts found, and what was done with each

### 2.1 The Supreme Court prints "thirty four" in four places, and the number is 38

Printed today in `16-supreme-court.html`: the station heading "Thirty four judges, seven statutes and
no constitutional number"; the prose "which gives the present Court of thirty four: the Chief Justice
and thirty three judges"; the current affairs sentence "the Court's strength of thirty four, fixed in
2019, remained unchanged through the period"; and the card, "Thirty four judges since 2019, up from
eight in 1950, the number fixed by Parliament seven times". The strength has been 38 since August 2026.
No source in this repository carries the amending Act, so the whole chapter still prints the old
number. This is the largest single error found in the pass and it is not yet fixed.

### 2.2 The High Courts working strength is given three ways

The research for chapter 16 carries 1,122 sanctioned judges and then three different pictures of the
working strength: 781 in position with 341 vacancies; 818 in position in 2025; and 772 in position with
350 vacancies as at 1 October 2025. Three of those cannot all be true at once. The chapter has not yet
printed any of them, and will not until the Department of Justice statement is opened.

### 2.3 The pre 2018 High Court salaries, where the research and the supplied source disagree

The research block gives the pre 2018 pair as 1,00,000 rupees for a Chief Justice and 90,000 for a
puisne judge. Laxmikanth, corpus 17 lines 74 and 75, gives 90,000 and 80,000, rising to 2,50,000 and
2,25,000 in 2018. The chapter prints the supplied source and notes the disagreement in the commit. The
2018 pair is not in doubt.

### 2.4 A transfer was said to need the consultation of the collegium of four

The served chapter said the Chief Justice consults "the collegium of four" before advising a transfer.
The transfer consultation in the 1998 reference is the Chief Justice of India with the two senior most
judges of the Supreme Court, together with the Chief Justices of both High Courts concerned. Corrected
on 28 October 2026 in station `s16-4`.

### 2.5 Two founding years for the same court

The research specification for chapter 16 puts Punjab and Haryana at 1966. Laxmikanth's table 34.1 puts
it at 1947, with 1966 given to Delhi. The chapter's drawing follows the table, carrying 1947, and the
conflict is left open rather than resolved by preference.

### 2.6 Telangana carries 1954 and 2019 at once

Laxmikanth's table gives Telangana the year 1954, which is the court at Hyderabad, and gives Andhra
Pradesh 2019. The count of High Courts moved from 24 to 25 on 1 January 2019. Both dates are printed on
the drawing in chapter 16 with their different meanings, because printing one alone loses either the
court's age or the count's date.

## 3. What was checked and agrees with the supplied sources

- Rajya Sabha: maximum 250, of whom 238 elected and 12 nominated; at present 245, of whom 225 represent
  States and 8 Union territories (corpus 13, lines 36 to 38).
- Lok Sabha: maximum 550, of whom 530 for States and 20 for Union territories; at present 543, of whom
  524 for States and 19 for Union territories (corpus 13, lines 66 to 68).
- High Court judge retires at 62, raised from 60 by the Fifteenth Amendment of 1963 (corpus 17, line 87
  and line 483).
- A district judge may be appointed directly from the Bar after seven years as an advocate or pleader
  (corpus 17, line 520).
- Allahabad was the fourth High Court, in 1866, and the three Presidency courts are of 1862 (corpus 17,
  lines 9 and 10).
- High Court salary and allowances on the Consolidated Fund of the State, the judge's pension on the
  Consolidated Fund of India, and the pension at half the last drawn salary (corpus 17, lines 183 to
  186 and line 78).
- The Seventh Amendment of 1956 is what authorised a common High Court, and Article 231 is its text
  (corpus 17, lines 13 and 14).
- Article 214, Article 215, Article 217(1) and 217(2), Article 222(1) and 222(2), Article 226(1),
  Article 227(1), Article 231(1), Article 233(1), Article 235 and Article 211 are quoted in chapter 16
  as they appear in the Constitution, and the quotations were compared against the blocks that carry
  them.

## 4. What cannot be settled from inside this repository

Eight items, all carried into the researcher prompt in `polity/prompts/EXTERNAL-PROMPT-VALIDATION-01.md`
with their full context, because each needs a document that is not here: the Supreme Court's present
sanctioned strength and the Act that raised it; the Department of Justice statement on High Court
strength and vacancies; the pre 2018 salary figures; the founding years of Punjab and Haryana and of
Telangana; the naming of the Jammu and Kashmir and Ladakh court; the four medium confidence blocks in
the chapter 12 research; and the two historical dates in chapter 01 that two sources give differently,
the Regulating Act of 1773 and the Hastings and Francis duel.

## 5. What this pass did not do

It did not read all 6,661 sentences against a primary source. It checked the class of facts that fail
mechanically, which is articles, citations, and the national numbers, and it compared the examinable
figures of chapters 12, 15 and 16 against the corpus. Chapters 01 to 11 were scanned for internal
consistency and for the four classes above, and none of them failed. A sentence by sentence reading of
the whole book against Laxmikanth, Basu and the Constitution is a separate pass and is not claimed
here.
