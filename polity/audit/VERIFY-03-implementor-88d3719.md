# Verification 03: the fixes are in the source and not on the page

**Run.** 29 October 2026, against `arena/fee670f7-mp` at **`88d3719`**, fetched into this checkout, with `44ece9e` and `cc96870` as controls. Their fixes this round are good. **The page that ships does not carry most of them, and their own gate cannot see that.** That is the finding.

---

## 1. What they fixed, checked one by one

| Item | State at `88d3719`, in `polity/book/src/` | On the published page `polity/book/*.html` |
|---|---|---|
| ch16 `16.7`, the seven heads | **fixed.** "original, writ, appellate, supervisory under Article 227, the withdrawal of a constitutional question under Article 228, control over the court's own staff under Article 229, and contempt, the power of a court of record under Article 215" | **not there.** The page still prints "supervisory, the power of review, the power over the subordinate judiciary, and the contempt power of a court of record", which is the defect V-01 of `VERIFY-02`, unchanged |
| ch01 part 3, the wagon | **deleted**, as asked. The sentence now ends "opened at Podanur on 20 November 1921." and the "district record's 10 November" clause is gone | **still there**, with the 13 words that were cut |
| ch11, the 2025 opinion | **added**, a new block of about 250 words | **there**, because this is the one page they rebuilt |

So the ruler is simple from here: **a fix is not delivered until the published page carries it.** For chapter 16 it does not, and the page a reader opens still says the wrong thing while the source says the right one.

## 2. The book is between one clause and 5,523 words behind its own sources, chapter by chapter

I copied their tree, replaced every published page with a sentinel, ran `python3 tools/build_book.py`, and compared what the build produces with what they committed. Every page was written by the build except the two redirect stubs, so this is not a skip: it is a set of pages committed before their sources were finished.

Tag-stripped word counts, committed page against the same page freshly built from their own source, both at `88d3719`:

| Page | Committed | Built from src | Difference |
|---|---:|---:|---:|
| `16-supreme-court` | 5,003 | 10,526 | **+5,523** |
| `08b-equality-and-freedom` | 4,330 | 8,969 | **+4,639** |
| `08c-exploitation-religion-minorities` | 3,570 | 7,644 | **+4,074** |
| `08a-architecture-of-rights` | 3,285 | 6,639 | **+3,354** |
| `11-system-of-government` | 3,975 | 6,348 | **+2,373** |
| `13-union-legislature` | 4,478 | 6,106 | **+1,628** |
| `02-making-of-constitution` | 6,362 | 7,557 | **+1,195** |
| `01a-trading-company` | 3,344 | 3,738 | **+394** |
| `03b-the-charges` | 4,948 | 5,039 | +91 |
| `03a-the-assembly` | 3,022 | 3,081 | +59 |
| `17-high-courts` | 10,330 | 10,363 | +33 |
| `01c-crown-and-transfer` | 57,372 | 57,359 | **-13** |
| `read.html`, the whole book in one file | 170,745 | 237,358 | **+66,613** |

The negative sign on `01c` is the wagon clause: the page is **ahead** of its source in the wrong direction, carrying text the source has deleted.

**Consequence.** Nine chapter pages a reader can open are older than the work. The largest is chapter 15, the Supreme Court: the source carries the 2026 Act, the eight strengths, the 38 judges and ten thousand words; the page carries five thousand and the words "Thirty four".

## 3. Chapter 15, checked against the record, because 38 is a large claim

The source says the Court is now of **38 judges**: "the Supreme Court (Number of Judges) Amendment Ordinance, promulgated on 16 May 2026, replaced thirty three with thirty seven in section 2 of the Act of 1956", then Act 14 of 2026, assent **11 August 2026**, published the same day, repealing the ordinance and deemed in force on 16 May 2026.

Checked: **true**. The sanctioned strength went from 34 to 38, the puisne count from 33 to 37; the ordinance came in mid May 2026, the Lok Sabha passed the Bill on 3 August 2026, the Rajya Sabha on 5 August, assent on 11 August. The sequence of strengths, 8 in 1950, 11 in 1956, 14 in 1960, 18 in 1978, 26 in 1986, 31 in 2009, 34 in 2019, 38 in 2026, is eight strengths and seven increases, exactly as the source says. The two dates most notes get wrong, 1978 and 2009, are right here.

**Two things to block.** The Act number "Act 14 of 2026" is not in any report I can find and needs an official source. And the ordinance date is given as 16 May here and 17 May by some reports (the Supreme Court Observer places the promulgation on the Saturday, which is 16 May); the page should print both dates with the discrepancy named, not one of them.

## 4. Chapter 11's new block is accurate except one number

The block on the **opinion of 20 November 2025** is the best current-affairs writing in the book so far. Checked against the primary record, `2025 INSC 1333`, Special Reference No. 1 of 2025:

- **20 November 2025 is right.** The five judges are Gavai, Surya Kant, Vikram Nath, Narasimha and Chandurkar. One coaching site dates the opinion to 25 November; it is wrong, and the page should not "correct" itself towards it.
- **Fourteen questions is right.** Reserved on 11 September 2025 after ten days of argument.
- **8 April 2025 is right**: Pardiwala and Mahadevan, deemed assent for the ten Tamil Nadu Bills, three month outer limits.
- **No deemed assent, no judicial timelines, three options for a Governor, limited review of prolonged inaction, no obligation on the President to refer every bill**: all correct.
- **The Article 75(3) block is correct**, including that the Council is responsible to the House of the People and not to Parliament, and that Bommai tests a majority on the floor.

**One number is wrong.** The block says "the Court declined to answer **three** of the fourteen questions as outside the scope of a reference". The opinion returned **questions 12 and 14** unanswered: 12 on whether the proviso to Article 145(3) compels a five judge reference, and 14 on Article 131. Question 13, on Article 142 and directions contrary to the Constitution, drew a narrow answer rather than a refusal. **Two, not three**, and the two have to be named, because a candidate who writes "three" cannot say which three.

## 5. The wagon, now that the second record is gone

The source reads: "20 November 1921 · the wagon: about a hundred prisoners sealed into a goods wagon at Tirur, and 64 of them dead when it was opened at Podanur. Six more died in hospital, 70 in all. The wagon left Tirur on 19 November and was opened at Podanur on 20 November 1921."

The removal is right and the morning-after dating is **better supported than what it replaced**. The detailed local account has the train leaving Tirur at seven in the evening on 19 November and the wagon opened at Podanur at half past midnight on 20 November; several references date the tragedy to 19 November outright.

**But the station now carries two dates for the same sealing.** The heading line dates the sealing "20 November 1921", and the sentence under it says the wagon left on 19 November. Pick one form and use it twice: the wagon was sealed at Tirur on the evening of **19 November** and opened at Podanur after midnight on **20 November**, and the tragedy carries both dates in the record. The toll needs a block too, because the sources give **56 dead when the doors opened and 6 on the platform**, **64**, **67** and **70**; the page settles on 64 at the door and 70 in all, which is defensible, but it must say which return it follows.

## 6. Their gate cannot see any of this

`tools/build_book.py --check` reports figure problems and writes nothing. I verified that it does not compare the committed page with the source: the file is untouched byte for byte, and it reports nothing about a page that is five thousand words behind. A full non-check build of their tree **exits 1** with **101 figure problems across 10 pages**, 35 of them "no arrow or decision shape" and 66 of them smallest font between 8.4 and 10.6 pixels. So "build_book --check no problem on either page" describes the check mode, and the build itself is not clean.

**The gate to add, and it is twelve lines:** build each chapter in memory exactly as `build_book.py` does, and compare the result with the file on disk; report every page that differs, with the word delta. Call it `--stale`. Until it exists, no round can claim that a fix is on the page.

## 7. The reword table catches its own author

The table they built to catch retired numbers in words now needs the numbers this round retired: the old seven-heads list is retired, so the strings "the power of review" and "the power over the subordinate judiciary" belong in it, and the table would have shown that the page still prints both after the source stopped.
