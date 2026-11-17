# AUDIT 10 · Chapter 03, the Preamble · what the books carry that the chapter does not

**Date.** 27 October 2026.
**Audited.** `polity/05-preamble.html` (twelve stations, `s4-0` to `s4-11`, 6,463 words of body text) and its four work files in `polity/work/05/`.
**Against.** Every file in `polity/resource/`: 40 PDF paths, 33 distinct volumes, plus 2 `.docx`.
**Instrument.** Text extraction by pymupdf 1.28, page by page. A "Preamble page" below means a page whose extracted text contains `preamb` and at least 50 words. Counts are from that instrument only.

**One correction before anything else.** The chapter is factually clean. I looked for errors and did not find one in the doctrine, the dates, the case holdings or the Hindi text. Everything that follows is addition, except three items in §5, which are things the chapter says about itself and about the shelf.

---

## 1. Which chapter is 03

You asked whether 03 is the Preamble. In the syllabus, yes. In the files, no. Both facts are true at once, and the site currently shows the wrong one.

| Where you look | What it says 03 is |
|---|---|
| The navigation in `index.html` | "03 The Preamble", pointing at `03-preamble.html` |
| The built files on disk | `03a`, `03b`, `03c` are The Assembly in three parts. The Preamble is `05-preamble.html` |
| The prompt pack | `03-preamble.md` is the live brief. `03-elite-document.md` and `05-preamble.md` each contain one line: "Replaced by". The Assembly was renumbered to 28, the mains lab to 29 |

Three navigation links point at files that do not exist: `03-preamble.html`, `28-elite-document.html`, `29-mains-answer.html`. The reader who clicks the Preamble in the menu gets nothing. That is a five minute fix and it is the first thing to do, because every later naming decision depends on which numbering wins.

**Ruling.** Keep the syllabus numbering. The Preamble is chapter 03. Rename the built file to `03-preamble.html`, move the Assembly to `28-assembly` with `28a`, `28b`, `28c`, delete the orphan `03-elite-document.html`, and let `04-mains-answer` become `29-mains-answer`. Until that is done, no count of "chapters built" means anything.

---

## 2. The shelf, file by file

Every volume, with the verdict. File names are repository data, not citations: no fact in the chapter may be footnoted to a coaching volume. Where a gap in §4 rests only on such a volume, it is re-sourced to the Constitution, Laxmikanth, Basu or a case before it goes in.

| Volume | Pages | Words | Preamble pages | Verdict |
|---|---:|---:|---:|---|
| Laxmikanth 8e (1198 pp) | 1198 | 407,303 | 48 | Read. The backbone of gaps 1, 2, 6, 7, 8, 10 |
| Laxmikant 8th ed (1186 pp) | 1186 | 415,574 | 48 | Read. Same text, second scan, nothing new |
| Indian Polity, Laxmikanth (1646 pp) | 1646 | 379,166 | 50 | Read. Third copy, nothing new |
| PYQ compendium 2026 | 530 | 329,679 | 35 | Read. The only volume with exam years attached. Gaps 3, 4, 5, 9 |
| Indian Constitution, prelims and mains | 521 | 235,650 | 35 | Read. Clean on Berubari, Kesavananda, Article 1 |
| Prelims notes Part 1 | 263 | 118,959 | 34 | Read. Best structured account of the doctrine. Gaps 5, 6, 7 |
| Sampoorna volume 1 | 322 | 188,587 | 26 | Read. Gaps 8, 11 |
| Prelims compendium (Disha) | 220 | 157,991 | 22 | Read. Nothing beyond the above |
| Ufaber/Pathshala | 658 | 118,177 | 18 | Read. Nothing new |
| Udaan 2026 | 158 | 79,638 | 13 | Read. Gap 8 confirmed |
| Smash Mains 2026 | 331 | 164,185 | 10 | Read. Mains framing only |
| AKS Quick Revision | 68 | 35,942 | 6 | Read. Quotes Ambedkar's trinity |
| Judgments digest | 61 | 19,607 | 5 | Read. Case holdings only, all already used |
| IAS Network short notes | 103 | 34,780 | 5 | Read. Nothing new |
| Mindmap volume | 134 | 54,836 | 5 | Read. Image led, nothing new |
| Udaan 500+ | 98 | 46,844 | 4 | Read. Gap 11 confirmed |
| Manuj Jindal notes | 250 | 49,309 | 3 | Read. Nothing new |
| PMF current affairs yearly | 105 | 31,275 | 3 | Read. No Preamble facts |
| Sampoorna volume 2 | 222 | 118,045 | 2 | Read. Nothing on the Preamble |
| IAS Network Hindi | 120 | 38,581 | 1 | Read. One page, nothing new |
| PT-365 2022 | 60 | 23,568 | 1 | Read. Nothing new |
| Prelims notes Part 2, 3, 4 | 241 / 140 / 178 | 120,389 / 71,731 / 88,543 | 0 | Read. No Preamble material |
| Handwritten volume | 96 | 576 | 0 | **Unreadable.** No text layer, images only. It is the same file as "Khan sir" below |
| Basu, 513 pp copy | 513 | 4 | 0 | **Unreadable.** No text layer, images only |
| Basu, 248 pp copy | 248 | 0 | 0 | **Unreadable as a whole.** Twenty two pages survive as OCR in `work/01/ocr/dd-basu-248.txt`, and they are the Philosophy chapter. Gap 12 comes from there |
| JN Pandey | 550 | 161,560 | 0 | **Unreadable.** The text is a legacy Devanagari font that extracts as garbage. Not one usable sentence |
| Khan sir Polity | 96 | 576 | 0 | **Unreadable**, and a duplicate of the handwritten volume by file size |
| Raj Holkar notes | 64 | 192 | 0 | **Unreadable.** Images only |
| Polity and Governance 98 pp | 98 | 0 | 0 | **Unreadable.** Images only |
| Prelims notes Part 1, Part 3, PT-365, 98 pp: second copies | identical | identical | identical | Duplicates in the `vision/` folder |
| Polity Notes.docx | not paged | 1,318 | 0 | Read by unzip. No Preamble content |
| Polity short Notes.docx | not paged | 2,293 | 0 | Read by unzip. The word appears only in its table of contents |

**What this means.** The chapter's ledger says "26 books carry this chapter, 1,910 passages". The passages are real, but the base is thinner than the number suggests: three of the 26 are the same Laxmikanth text, six more are the same four Vision parts, and two authorities you named, Basu and Pandey, contribute twenty two OCR pages and nothing respectively. The Preamble chapter is built on Laxmikanth, Basu's philosophy chapter, one prelims volume and one PYQ compendium. It is adequate. It is not what the ledger implies.

---

## 3. What the chapter already does better than the shelf

Worth recording, because §4 could otherwise read as if the chapter were weak.

1. **The adoption date.** The chapter holds 17 October 1949 and 26 November 1949 apart. The compendium states the Preamble was adopted on 26 November, full stop.
2. **The 1948 refusal.** "Socialist" was moved and refused, then inserted in 1976. No volume on the shelf records the refusal.
3. **Article 394A and the Hindi text.** One volume has a footnote. The chapter has the opening words, the 1987 assent date and the 1950 signing.
4. **The 2024 order.** Every volume predates it, except the compendium's 2026 printing.
5. **The commencement date of the 42nd Amendment.** 18 December 1976 assent, 3 January 1977 commencement. Nowhere on the shelf.
6. **Berubari reconciled with Kesavananda.** Eight of eight volumes that mention Berubari also state the overrule within 600 characters of it. The chapter's ledger says half the books leave the reader with two contradictory sentences. That claim is wrong and is corrected in §5.

---

## 4. The gaps

Fourteen. Each is a fact the shelf carries and the chapter does not. The right hand column says where the sentence belongs, so the fix is insertion, not rewriting.

### Must add: these have been asked

| # | Fact | Where it is | Why it is examinable | Goes into |
|---|---|---|---|---|
| 1 | N.A. Palkhivala called the Preamble "the identity card of the Constitution" | Laxmikanth 8e, p.85 | The standard one line answer to "what is the Preamble" | `s4-1`, one sentence |
| 2 | K.M. Munshi called it "the political horoscope" | PYQ compendium, p.62 and p.63 | Asked directly: IAS Prelims 2017, and again in a 2024 state paper as the explanation | `s4-1` and the item table in `s4-8` |
| 3 | The count: three kinds of justice, five liberties, two equalities, one fraternity | PYQ compendium, p.63 | Asked as a sequence question, UPPCS 2018. Answer 3, 5, 2, 1 | `s4-4`, as a header row on the four promises |
| 4 | The 42nd Amendment followed the Swaran Singh Committee | PYQ compendium, p.64 | Asked in a 2024 state prelims paper as the answer to "which committee" | `s4-6`, on the 1976 card |
| 5 | A.K. Gopalan, 1950: the Preamble cannot be invoked where the provision is explicit | Prelims notes Part 1, p.85, and p.86 | The first rung of the ladder the chapter starts at 1960. It is also the rule that stops the Preamble being used everywhere | `s4-5`, before Berubari |
| 6 | Golaknath, 1967, in the ladder | PYQ compendium, p.62 | Asked as an ordering question, RAS 2018. The chapter jumps 1960 to 1973 | `s4-5`. **Verify the holding before printing**; the compendium's phrasing is loose |
| 7 | The first rung is American: the United States was the first Constitution to open with a Preamble | Laxmikanth 8e, p.85 | One line, and it explains why the chapter's borrowing figure has the United States first | `s4-2` |
| 8 | Article 51A(e), the duty to promote brotherhood, is the machinery of the fraternity clause, with single citizenship | Laxmikanth 8e, p.89; Prelims notes Part 1, p.83 | Asked in 2015 as "where is uphold the sovereignty, unity and integrity provided": Fundamental Duties. The chapter never mentions Article 51A | `s4-4`, on the fraternity box |

### Should add: attribution layer, which the chapter has stripped to nothing

The chapter explains every case but names almost no one who described the Preamble in words an examiner quotes. Nine attributions sit in two books:

| # | Fact | Where |
|---|---|---|
| 9 | Ambedkar's "union of trinity": liberty, equality and fraternity are not separate items | Prelims notes Part 1, p.84; Sampoorna 1, p.30; Laxmikanth, p.89 |
| 10 | Pt. Thakur Das Bhargava: the Preamble is the soul of the Constitution | PYQ compendium, p.63 |
| 11 | "Positive secularism" as the name of the Indian model | Sampoorna 1, p.29; Udaan 2026, p.36 |
| 12 | Basu: the eight clause Objectives Resolution in its own words, Nehru's "a declaration, a firm resolve, a pledge, an undertaking and a dedication", and Radhakrishnan's line that a hungry people cannot be proud of a Constitution | `work/01/ocr/dd-basu-248.txt`, Philosophy chapter |
| 13 | India was a dominion from 1947 to 26 January 1950; Pakistan remained one until 1956 | Laxmikanth, p.91 note 2; Prelims notes Part 1, p.83 |
| 14 | Hidayatullah: "the soul of our Constitution... which nothing but a revolution can alter"; Ernest Barker: the "key note" | Laxmikanth 8e, p.90 |

Two rules for these. Attribute, or drop. The chapter's habit of explaining a case without the sentence the case is remembered for is why it reads as commentary rather than as material for an answer. And one of the nine, the trinity, is also a diagram: three words as three sides of one shape, because Ambedkar's point is that they cannot be separated.

**Not gaps, though they look like gaps.** The Preamble's word count appears in one `.docx` table of contents and is contested across editions, so it stays out. The Preamble's relation to Article 51 and world peace, which Basu draws, belongs to the Objectives Resolution rather than to the Preamble, so it goes in `s4-2` only if the Resolution paragraph is opened out.

---

## 5. Three things in the chapter that are wrong

Not factual errors about the Constitution. Errors about itself and about the shelf.

1. **`s4-11` says the shelf states the Berubari holding without the overrule, "leaving the reader with two contradictory sentences from two pages of the same book".** False. I tested eight volumes: Laxmikanth, the prelims notes, Sampoorna, the Indian Constitution volume, Disha, Ufaber, Smash Mains and the compendium. All eight state Kesavananda as overruling Berubari, all within 600 characters of the Berubari sentence. Delete the claim or replace it with the one shelf error that is real: the compendium dates the Preamble's adoption to 26 November 1949.
2. **"The six words of the identity" (`s4-3`, seven mentions in all).** The description of the state has five words: sovereign, socialist, secular, democratic, republic. Integrity sits in the fraternity clause and was a sixth insertion, not a sixth adjective. Call the station "the five words, and the sixth insertion" or the first prelims item on it will be a correction.
3. **`s4-11` says "That is the opposite of chapter 03".** This chapter is chapter 03. The sentence was written when the Assembly held that number, and now contradicts the navigation. Say "the opposite of the Assembly chapter" instead.

Two smaller ones. The ten items in `s4-8` are invented items with no exam year on them, while the shelf has six real Preamble questions with years (2013, 2015 twice, 2017 twice, 2021) plus two state papers. Tag the real ones. And the 25 November 2024 order is described but not named; it is reported as *Dr. Balram Singh v Union of India*, which I could not verify from anything on the shelf, so it stays out until it is checked.

---

## 6. Verdict

The Preamble chapter is the strongest chapter in the course on doctrine and the weakest on the exam's own furniture. Its case ladder is correct and its dates are careful; it will not mislead anyone. But a candidate who learns only this chapter cannot answer "who called it the political horoscope", "how many kinds of liberty", "which committee", or "where is integrity of the nation enforced", and those four are exactly the shapes this subject is asked in.

The fix is fourteen insertions, about 600 words and one diagram, and no rewriting.

**Not done, and cannot be done from this shelf.** Basu is nine tenths unreadable here, Pandey is unreadable entirely, Austin is not on the shelf at all, and the Constituent Assembly Debates are not on the shelf. The chapter's 17 October 1949 paragraph therefore still rests on the reported extract, as its own ledger says. If you want that closed, the CAD volume ten pages have to come from outside this repository.
