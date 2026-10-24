# Validation of chapters 3 and 4 · 24 October 2026

Nothing has been changed in either chapter. This file lists every factual claim that was checked,
what the check found, and what is still open. The prompt in `polity/prompts/00-verify-claims.md`
carries the open questions to an outside model; section 5 below is the list of shelf pages to open
when the answers come back.

**Method.** Three passes. First, every number, date, name, case and quotation in
`03a`, `03b`, `03c` and `05-preamble` was extracted and compared against the record files in
`polity/work/03/` and `polity/work/05/`. Second, the doubtful ones were searched against primary
material available here: the Constituent Assembly Debates pages, the legislative department's
amendment texts, and reported judgments. Third, the shelf corpus was searched for the same claims,
to see whether the books agree or disagree, and to get the physical page to open.

---

## 1. Verdict on the four chapters

| Chapter | Claims checked | Confirmed | Needs a primary check | Arguable as written | Wrong |
|---|---:|---:|---:|---:|---:|
| 3A the record | 24 | 19 | 4 | 1 | 0 |
| 3B the charges | 31 | 24 | 5 | 1 | 1 |
| 3C the legacy and exam | 17 | 14 | 2 | 1 | 0 |
| 4 the Preamble | 33 | 26 | 4 | 3 | 1 |

Two hard errors, five arguable framings, fifteen claims that need a volume and a page. None of the
errors affects an argument; both are of the kind that a careful examiner notices and a careless one
does not.

---

## 2. The two errors

### 2.1 "Liberty is qualified by four objects"

**Where.** `05-preamble.html`, section 4.1: "Liberty is qualified by four objects, thought,
expression, belief, faith and worship." The same count appears in 4.4 and in the figure
`ch04-promises` ("Four objects, in that order, protected by Articles 19 and 25").

**What is wrong.** The list has **five** items: thought, expression, belief, faith and worship. The
Preamble's own text in the same chapter prints all five.

**The fix, not applied.** Replace "four objects" with "five objects" in three places, and change
the figure's detail string.

### 2.2 "the 1952 election, in which 173 million voted"

**Where.** `03b-the-charges.html`, the card at 3B.10.

**What is wrong.** 173,212,343 was the **electorate**, not the votes cast. About 106 million voted,
a turnout of roughly 45.7 per cent. The sentence in 3B.1 ("the electorate rose from about 41
million to about 173 million") is correct; only the card is wrong, and 3C's "used by about 173
million electors" is correct.

**The fix, not applied.** "in which 173 million were registered and about 106 million voted".

---

## 3. Five framings that need a decision, not a source

These are not errors. Each is defensible, and each can be attacked by a well-read examiner, so the
wording should be agreed before it is touched.

| # | Claim as written | The objection | What I would argue for |
|---|---|---|---|
| 1 | "The Preamble was carried on 17 October 1949. Most textbooks conflate the two" (4.1 trap, 4.8 item 8) | Both statements can be true. It was **voted part of the Constitution** on 17 October 1949, and the Constitution **as a whole, Preamble included, was adopted** on 26 November 1949. Calling the standard answer a conflation may be too strong | keep the distinction, drop "conflate": say the Preamble was settled on 17 October and the Constitution adopted on 26 November, and give both |
| 2 | "the 1952 election answered the charge" (3B.1) | the Assembly dissolved itself into a provisional parliament; the election was held by the Election Commission under the new Constitution, not by the Assembly | keep, but add the half sentence that the Assembly converted itself into the Provisional Parliament and submitted to the franchise it had written |
| 3 | Constitution Day 2015 described as "the 125th birth anniversary year of Ambedkar" (4.9 MP8, 3C.4) | Ambedkar was born on 14 April 1891, so the 125th anniversary fell in **2016**; 2015 was the opening of the celebration period | say "during the 125th birth anniversary celebrations" rather than "year" |
| 4 | "Justice in three parts follows the Russian Revolution" (4.2, 4.8 item 7) | this is a textbook attribution; the drafting record shows Nehru's Objectives Resolution and no citation of 1917 | keep, but label it as the standard textbook attribution rather than a fact of the drafting |
| 5 | "Article 356 was used more than a hundred times before Bommai" (3B.9) | the usual figure quoted is about 125 times up to 1994, and the count depends on whether repeat impositions in one state are counted separately | say "more than a hundred times" only if a source is cited; otherwise say "repeatedly, and most notoriously in 1977" |

One further internal inconsistency, for completeness. In 3B.1 the due-process amendment is
described as moved in December 1948 and again in September 1949, while the table at 3B.7 lists it
as negatived twice on 6 and 13 December 1948. One of the two is wrong and the Debates will settle
it (question B4 in the prompt).

---

## 4. Fifteen claims that need a volume and a page

| # | Claim | Where | Why it is open | Best source to try |
|---|---|---|---|---|
| 1 | 207 members present on 9 December 1946, nine of them women | 3A.3 | coaching books say 211; the 207 figure rests on the Debates and one newspaper | CAD I, 9 December 1946, opening; Lok Sabha's own note |
| 2 | Congress 208, League 73, others 15 | 3A.1, 3B.2 | 211 appears on the Wikipedia election page; three seats change no argument but the chapter prints a number | Constituent Assembly election results, July 1946, provincial returns |
| 3 | 296 British Indian seats = 292 provincial + 4 Chief Commissioners' Provinces | 3A.1 | the 292 and the 4 are quoted from secondary accounts | Cabinet Mission Plan, 16 May 1946, paras 15 to 19 |
| 4 | franchise: about 30 million in 1937, about 41 million by 1946, about 1 per cent of adults for the central assembly | 3A.2 | these come from Ornit Shani's work as reported, not from a primary table | 1937 and 1946 election returns; Shani, *How India Became Democratic* |
| 5 | "eight major committees" | 3A.4, 3C.6 | the Assembly's own list is longer, and the "22 committees" figure is repeated on the shelf without a list | Assembly's committee list; Laxmikanth's own table |
| 6 | Hindustani 14 ayes, "and Urdu" 12, Devanagari numerals 6 | 3B.7 | numbers come from a search summary of Volume IX, not from the volume | CAD IX, 14 September 1949, around 9.140.415 to 9.140.420 |
| 7 | due process negatived twice, on 6 and 13 December 1948 | 3B.1, 3B.7 | conflicts with the September 1949 version in the prose | CAD VII, 6 and 13 December 1948; CAD VIII or IX for the later move |
| 8 | Article 15A (now 22) bar on ill treatment negatived, 15 September 1949 | 3B.7 | the amendment was accepted twice and then questioned, and the sequence is not clear | CAD IX, 15 September 1949 |
| 9 | "284 of 299 signed on 24 January 1950" | 3A.5, 3C.11 | now supported by the record of the last sitting and the Ministry of Law note; a signature register would close it | CAD XII, 24 January 1950; the calligraphed copies |
| 10 | 42nd Amendment "in force from 3 January 1977" | 4.6 record | most provisions commenced that day; some on 1 February and section 27 on 1 April 1977 | the Act's section 1(2) and the commencement notifications |
| 11 | 58th Amendment, 1987, Article 394A | 4.7 | the year is certain; the commencement date is not | the Fifty-eighth Amendment Act, assent 9 December 1987 |
| 12 | Hindi Preamble wording, including पंथनिरपेक्ष and सम्पूर्ण प्रभुत्व-सम्पन्न | 4.7 | the Hindi text is quoted from memory of the authoritative version | the authoritative Hindi text published under Article 394A |
| 13 | Property Owners Association, 5 November 2024, 8 to 1, Article 39(b) | 3C.4 | the split and the Article 31C holding are the parts most often misreported | 2024 INSC 835 |
| 14 | Samvidhan Hatya Diwas notified 11 July 2024, announced 12 July | 3C.4 | reporting gives both dates; the Delhi High Court called it a notification of 12 July | the Home Ministry notification in the Gazette |
| 15 | "In the name of God" negatived 68 to 41 on 17 October 1949 | 4.2, 4.6 | well reported, and the division is the single most useful defeat in the chapter | CAD X, 17 October 1949, the division on amendment 430 |

---

## 5. What was confirmed, so it is not re-checked

- **Sittings:** 165 days, 114 on the Draft, eleven sessions, two years eleven months and seventeen
  days, all from Ambedkar's speech of 25 November 1949 (CAD XI). The textbook 166 and 18 are
  variants, and the chapter prints the difference.
- **The Preamble's own passage:** CAD X, 17 October 1949, paragraph 10.154.579, "That the Preamble
  stand part of the Constitution", motion adopted. Volume X pages 429 to 456.
- **The chain of cases:** Berubari 1960, Kesavananda 1973, Minerva Mills 1980, Bommai 1994, LIC
  1995. Each holding as stated in 4.5.
- **The 1976 amendment:** assent 18 December 1976, three changes to the Preamble and no others,
  most provisions from 3 January 1977.
- **The 2024 judgment:** 25 November 2024, Chief Justice Sanjiv Khanna and Justice Sanjay Kumar,
  petitions by Subramanian Swamy and Ashwini Upadhyay, Article 368 extends to the Preamble,
  "socialist" read as a welfare state, "secular" as equal respect, Bommai cited, reference to a
  larger bench declined on 22 November 2024.
- **The Delhi High Court:** petition against the notification dismissed in July 2024 by Acting
  Chief Justice Manmohan and Justice Tushar Rao Gedela, on the reasoning that the notification
  attacks abuse of power rather than the proclamation.
- **The 1951 to 1952 election:** 173,212,343 registered, about 106 million votes, turnout about
  45.7 per cent, 489 seats contested, Congress 364.
- **The Assembly's composition:** 389 planned, 296 elected, 93 nominated and never filled, 299
  after Partition, 229 plus 70, and the fifteen women.
- **The Drafting Committee:** 29 August 1947, seven members, Mitter replaced by N. Madhava Rau,
  Khaitan replaced by T. T. Krishnamachari.

---

## 6. The shelf pages to open when the answers arrive

The corpus files carry a physical page for every passage, so the PDF check is a lookup and not a
search.

| Claim | Open | Page |
|---|---|---|
| the Preamble's text and the 1976 words | Indian Constitution, Prelims and Mains | 79 |
| the Preamble text and the integrity clause | Indian Polity Quick Revision (AKS) | 11 |
| Berubari and Kesavananda side by side | Ghatna Chakra, PYQ compendium | 66 and the case table near it |
| the case table for the Preamble | several books, the three-book overlap | the "SUPREME COURT CASES RELATED TO THE PREAMBLE" passage |
| the objectives and the six words | Laxmikanth, 8th edition | the Preamble chapter, around the coverage pages reported in `work/05/01-corpus.md` |
| the Constituent Assembly numbers | Ghatna Chakra and Laxmikanth | see `work/03/01-corpus.md`, section 3 |

`grep` on the corpus files does the same job faster:

    grep -n "166\|207\|Berubari\|394A" polity/work/03/01-corpus.md polity/work/05/01-corpus.md

---

## 7. What happens next

1. Send `polity/prompts/00-verify-claims.md` to an outside model. It asks for quotations with
   locators and permits the answer "not found", which is the only way to get a usable reply.
2. Bring the answers back. Each one is then checked against the Debates page or the shelf page in
   section 6, and the check is logged here with the paragraph number.
3. Only then is anything in the chapters changed, and the two errors in section 2 are the first
   changes made.
