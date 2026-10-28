# Audit of the two external returns, 29 October 2026

Two answers arrived from outside the repository on 29 October 2026: eight questions on chapters 22 and 23, and a 24 row table on the absent facts of chapter 01. Both are stored raw and neither is evidence. This file says what each answer is worth, what changed in the pack because of it, and what is still owed.

The rule the audit applies is the standing one. A return is a lead, not a source, until a document is named that can be opened. A name, a date or a number that arrives without an openable document is either dropped or printed with the words "to verify", and it never moves a block to high confidence.

---

## 1. The eight questions on chapters 22 and 23

The raw text is `incoming/ch22-23-raw-external-2026-10-29.md`. The score: three of the eight came back NOT FOUND, and the other five came back at medium or low, every one of them with the same sentence somewhere in it, that the document which would settle the figure had not been read.

| Question | Verdict | Why |
|---|---|---|
| Q1, the Sixteenth Finance Commission | NOT FOUND, accepted | The return could confirm only the constitution on 31 December 2023. It could not confirm the submission date, the 41 per cent or the weights. |
| Q2, the Lokpal | Lead only, not printed | Two chairperson dates were offered, 23 March 2019 and 10 March 2024, with the homepage of the Lokpal as the URL and not the page that carries the dates. A homepage is not a source for a date. |
| Q3, CBI consent | Lead only, not printed | Nine States were listed with years, and the return itself puts the count at "to verify". The list is useful to steer a search and is not a count. |
| Q4, the 2023 Act | Rejected in part | The assent date of 28 December 2023 is consistent with the record, but the Act number offered, "Act No. 10 of 2024", is unverified and must not be printed. The petitions are NOT FOUND, which is the honest answer. |
| Q5, the two information commissions | Rejected on the law | The answer says the sanctioned strength of 11 is fixed by section 12 of the Right to Information Act. It is not. Section 12 provides a Chief Information Commissioner and not more than 10 Information Commissioners, which is a ceiling and not a sanctioned strength. The number 11 is an executive decision and needs a government order, not the Act. |
| Q6, the Madhya Pradesh bodies | Rejected | Four constitution years arrived, all at low confidence, one of them (the State Information Commission in 2005) on the wrong side of the Act that created the office, and none with a notification date. A State body's year is a gazette fact or it is nothing. |
| Q7, the Law Commission | Lead only, not printed | The twenty second Commission is offered as 1 September 2020 with a chairperson from 9 November 2022, and the 275 report figure is offered as unverified. Both stay off the page. |
| Q8, the two committees | Accepted as a distinction, rejected as a citation | The separation of the Surinder Nath remit (performance appraisal and empanelment) from the Hota remit (civil service reform at large) is right and is now the wording of the block. The DoPT order number is unverified and is not printed. |

**The one thing this return proved, and it is worth the whole exercise.** Q1 found that the 41 per cent in my own block C-001 was the Fifteenth Commission's figure, carried forward as though the Sixteenth had retained it. That is the exact failure mode the pack exists to prevent: a number that is true of one document sitting in a sentence about another. Block C-001 has been rewritten, its date changed from the submission date to the constitution date, and its confidence dropped from high to medium. It now says what is known, what is secondary, and what is owed.

**The one thing the return got right that I had wrong.** Nothing else. The other seven answers either confirmed what the blocks already said or added a lead that is still a lead.

**What changed in the pack.** One block, C-001. Two blocks left deliberately untouched: C-005 already says the first chairperson took office in March 2019 and refuses to print a docket figure, which is the correct posture, and F-045 already carries medium confidence and the committee's remit. Nothing else moved. `station_counts.py` still reports 85 blocks in part 18, because the audit rewrote one block and added none.

---

## 2. The eight documents still owed

These are the only things that will move any of the eight questions to high confidence. Until one arrives, the page prints "to verify" and no number.

1. **The Sixteenth Finance Commission report, Volume I.** Settles the submission date, the vertical share, the six horizontal weights and the total grants. One document, five numbers.
2. **The Lokpal annual report, each year since 2019.** Settles the complaints received and disposed. Also needed: the page on the Lokpal site that carries the chairpersons and their dates, which is what Q2 failed to produce.
3. **The CBI's own consent list, or the Ministry of Personnel circular.** Settles the list and the count of States that have withdrawn general consent, with the date of each notification.
4. **The Supreme Court order sheet in the petitions against the 2023 Act.** Settles whether any order has been passed, its date and its terms. If there is no order, the page says there is none, which is a published fact about the state of the challenge and not a gap.
5. **The Central Information Commission's status page and the Madhya Pradesh equivalent.** Settles vacancies against sanctioned posts as on one stated date, and the names of the two chiefs.
6. **The Madhya Pradesh Rajpatra notifications.** Settle the constitution year and the present holder for each of the five State bodies. A notification date is the only acceptable answer here.
7. **The Law Commission's own list of reports.** Settles the total from 1955 and the twenty second Commission's output, and with it the "more than 275" that is now in print in the research file.
8. **DoPT Office Memorandum No. 20034/1/2006-AIS(II), or the consolidated empanelment guidelines.** Settles the order number and the wording, if the number is right at all.

---

## 3. The 24 row table on chapter 01

The return is stored in the chat record and summarised here rather than transcribed, because transcribing 24 long rows by hand is how a second error enters a file, and the rule in `incoming/README.md` says a raw file that has been retyped is no longer raw. What matters is the comparison, and the comparison is not close.

`polity/work/01/33-absent-facts-research.csv` already answers the same 24 rows, written on 26 October 2026, with a named book and an open archive.org URL on almost every row and an adjudicated verdict in the last two columns. That file stands. It is not replaced, not merged and not edited.

Four rows are worth naming, because on three of them the new return is weaker and on one it is simply wrong.

| Row | The file in the repository | The new return | Verdict |
|---|---|---|---|
| 20, the Eka movement | Awadh and Mewar, not Madhya Pradesh, and excluded from the State ledger | Awadh only, not Madhya Pradesh | Both agree on the point that matters. The repository row is richer and stands. |
| 21, the first dyarchy ministry | January 1921, with the Tambe error corrected | January 1921, ministers "to verify" | The repository row carries the correction and the names. It stands. |
| 22, Sunderlal and Nathuram Modi | Jabalpur, March 1923, with their offices | place and date "to verify" | The repository row is the answer; the return has nothing. |
| 23, the Bundela rising of 1842 | Chandrapur and Narhat in Sagar district, early 1842 | Chanderi, low confidence, event unverified | **The return is wrong.** It moved the rising to Chanderi and guessed at its cause. The repository row names the two places and the year. |

**The finding that is worth keeping.** Two independent answers, working from the same brief, put the same three of the five Madhya Pradesh rows in the same place and, on the fourth, disagreed about the district. That is the case for the rule that a State fact is published from a gazetteer or not at all, and the case for keeping the file that has the gazetteer.

---

## 4. What the two returns say about the prompts

The eight question prompt asked for a document per answer and got seven. It also asked for the URL to be exact and got homepages. The next version of that prompt gets one change: the URL must be the page that carries the figure, and if the researcher is on a homepage the answer is NOT FOUND.

The chapter 01 prompt asked for a CSV with fifteen columns and got one, on time, in the right format, with the confidence column used honestly. It also allowed "to verify" in every field, and the answer used it in eleven of twenty four rows. The next version caps the number of "to verify" cells a row may carry at two, and requires the URL column to hold a real link or the row to be dropped.
