# Fix list for four pages, chapter 08, 13, 05 and 12

**For.** the implementor on `arena/fee670f7-mp`.
**Basis.** `AUDIT-CH08-01.md`, `AUDIT-CH13-01.md`, `AUDIT-CH05-01.md`, `AUDIT-CH12-01.md`, on my branch at `b7821b6`.
**Rule for this round.** Every fix below is a correction of a fact or a join. None of them is a rewrite. If a fix cannot be made without changing a fact this list does not name, stop and write "to verify".

---

## 1. Chapter 08, `08b-equality-and-freedom.html`, station `s7b-1`

**Find the sentence.**

> "In 2017, on 22 August, a bench of five judges in Shayara Bano held the practice of talaq-e-biddat void, with three of the judges resting on the ground that it was manifestly arbitrary and therefore contrary to Article 14."

**Replace with the five judge division, named.**

Nariman J., with Lalit J., held the practice void on manifest arbitrariness under Article 14, Nariman J. also striking down section 2 of the Shariat Act 1937 to that extent. Kurian Joseph J. held it void on a different ground, that the practice has no sanction in the Quran and falls outside what the Shariat Act protects. Khehar C.J.I., with Nazeer J., dissented on Article 25 and asked Parliament to legislate within six months. The majority is 3:2, and the arbitrariness ground commands **two** judges and not three.

**Delete** every use of "three of the judges" and of a count on the arbitrariness ground in this station.

**Check `s7b-12`.** The card says "manifest arbitrariness from Royappa 1974, applied in Shayara Bano 2017". That sentence carries no count and needs no change.

## 2. Chapter 08, `08a-architecture-of-rights.html`, station `s7a-4`

**Find the passage under the heading "Article 32(3), which widened the door."** It says Parliament has used the power "in the Code of Civil Procedure and later in the Acts constituting the tribunals", and that "a district court can issue some writs today and could not in 1950".

**All three statements are wrong and must go.** No law has been made under Article 32(3) in seventy five years. A district court issues no writs. The Code of Civil Procedure 1908, section 9, confers general civil jurisdiction and has nothing to do with Part III.

**Replace with.** Article 32(3) is an unused power: Parliament may by law empower any other court to exercise the writ jurisdiction within its local limits, and it has never done so. In **Ujjam Bai v. State of U.P., 1962** the Supreme Court said in terms that no court or tribunal in India other than the Supreme Court and the High Courts has been invested with jurisdiction over breaches of fundamental rights, though the Constitution reserves the power to Parliament. The point of the clause is therefore what Parliament could do, and the reason the tribunals do not get the writ jurisdiction is **L. Chandra Kumar, 1997**, which is already the next paragraph.

**Then check `s7a-9`.** It asks "how far a tribunal may be given the writ jurisdiction under Article 32(3) without crossing L. Chandra Kumar". Rephrase so that it does not assume such a law exists: the question is whether Parliament could confer it, and what L. Chandra Kumar forbids.

## 3. Chapter 08, `part-07.md`, the blocks

**Line 449** carries the "3 of the judges" sentence. **Line 273**, block F-031, carries the Article 32(3) and CPC section 9 sentence. Both must be corrected in the same round, or the next page edit will restore them.

## 4. Chapter 13, `13-union-legislature.html`

### 4a. Remove the duplication

The three cut motions are stated in full at **12.8** and again at **12.9**. Keep the full statement once, in 12.9, where the money corridor needs it. In 12.8 keep one clause, "the three cut motions are set out at 12.9", and delete the three sentences there.

The three financial committees appear in the title of **12.8** and in the title and body of **12.10**. Keep the title and the body at 12.10, where the sizes are. Change the 12.8 title so that it no longer claims the committees: "The budget, and the word that is not in the Constitution".

**Expected effect.** About 300 words removed, no fact lost, no station deleted.

### 4b. Make the station ids ascend in reading order

Reading order today: `s12-0` to `s12-8`, then `s12-16`, `s12-13`, `s12-15`, `s12-9`, `s12-10`, `s12-11`, `s12-12`.

**Rename exactly as follows, changing the `id` attribute and every internal link to it.**

| Old id | New id | Display number, unchanged |
|---|---|---|
| `s12-16` | `s12-9` | 12.9 |
| `s12-13` | `s12-10` | 12.10 |
| `s12-15` | `s12-11` | 12.11 |
| `s12-9` | `s12-12` | 12.12 |
| `s12-10` | `s12-13` | 12.13 |
| `s12-11` | `s12-14` | 12.14 |
| `s12-12` | `s12-15` | 12.15 |

Display numbers do not change, because display order and reading order already agree. Print the id list before and after in the report.

## 5. Chapter 05, `05-preamble.html`

### 5a. Station `s4-7` and Fig 8, the Hindi text

"authoritative text only from 1987" and "translated in 1987" become: the **58th Amendment** is of 1987, **Article 394A was brought into force on 9 December 1987**, and the President's authoritative Hindi text was **published in 1988**. Do not print 1993, which the pack carries without a source.

### 5b. Station `s4-6`, the 1948 refusal

Ambedkar gave two reasons, and the page keeps only the second. Add the first: the Constitution is a mechanism for regulating the organs of the State and not for installing a social or economic system, and fixing a social organisation in it takes away the people's liberty to decide their own arrangements. Keep the second, that the amendment was "purely superfluous" because Part IV already said it. Then say what the 2024 judgment does and does not reconcile: it reconciles the second, and the first remains in tension with 1976.

### 5c. Station `s4-2`, "Two words were moved and lost"

K. T. Shah moved "**secular, federal, socialist**" on 15 November 1948. Three words were refused. Change "two words" to three, and name federal, because the book has a federalism chapter.

### 5d. Station `s4-5`, the table row, and the card at `s4-11`

The row "Whether it is a source of power or of prohibition" answers "Neither". Add the qualification: no power, no free-standing prohibition, but the values the basic structure doctrine uses to limit Article 368. Add the same line to the card's "What it cannot do".

### 5e. Station `s4-6`, the forty four years

"The amendment was challenged for forty four years" is the interval between 1976 and the filing of the petitions in 2020. Rewrite so that the start is named, and do not leave the sentence reading as a duration ending in 2024.

## 6. Chapter 12, `12-union-executive.html`

### 6a. Station `s11-12`, the office holders

Replace "the Vice President is Jagdeep Dhankhar, in office since 11 August 2022" with **C. P. Radhakrishnan, elected 9 September 2025 and sworn in on 12 September 2025**, and add the fact that triggered it: **Dhankhar resigned on 21 July 2025**. Correct `part-10` line 558 in the same round.

### 6b. Station `s11-8`, the removal of the Vice President

Two errors in two sentences. The fourteen days is **in** the proviso to Article 67(b) and must be stated. The majority is "**a majority of all the then members**" of the Council of States, which is an effective majority, and not "a simple majority of its total membership".

Then rewrite the contrast on its four real differences: the **ground**, a violation of the Constitution for the President against none for the Vice President; the **majority**, two thirds of total membership in each House against a majority of the then members in one House plus agreement of the other; the **mover**, either House against the Council of States alone; and the **form**, a charge that is investigated against a resolution. Notice is not a difference: both need fourteen days.

### 6c. Station `s11-0`, the CAG

"a statute and not the President puts him in office" becomes: appointed by the **President by warrant under his hand and seal under Article 148(1)**, with his tenure and duties governed by the statute and his removal following the judges' procedure. The conclusion stands, the reason changes.

### 6d. Station `s11-0`, Fig 1 and the card, the counts and the ranges

"five offices and thirteen articles" is not a count of the map. Either list the thirteen or drop the number and keep "five offices, and the articles do not run in the order of the offices". Do this in the heading, in the answer in twenty seconds, in the Fig 1 caption and in the card.

The Council's articles are **74, 75 and 78**. **Article 72 is the pardoning power** and belongs with the President's powers, which the same station already says two sentences later.

### 6e. Station `s11-2`, the 2022 numbers

"2,824 votes of a total electoral college value of 10,86,431" mixes a count with a value. Write: 2,824 votes carrying **6,76,803** of the college's **10,86,431**.

### 6f. One new station, the 2025 Vice Presidential election

Add it after `s11-12` as a station of the current affairs window, or extend `s11-12` where the record is kept. It must carry: the **resignation of 21 July 2025**; the election of **9 September 2025**; **452 of 752 valid votes against 300** for B. Sudershan Reddy; the oath on **12 September 2025**; the college of **both Houses**, which is the Article 66 contrast with Article 54; and the vacancy filled within the sixty day window. Every one of those six facts is to verify against the Election Commission return and the Gazette before print, and the station must say so if any is unconfirmed.

## 7. The pack, in the same round

| File | Line | Correction |
|---|---|---|
| `part-07.md` | 449 | Shayara Bano: two judges on arbitrariness, Kurian Joseph J. on the Shariat and Quran ground, Khehar C.J.I. and Nazeer J. dissenting |
| `part-07.md` | 273 | F-031: Article 32(3) unused, no law made, CPC section 9 irrelevant, Ujjam Bai 1962 |
| `part-05.md` | Q6 | Socialist and secular refused on 15 November 1948; only the God clause on 17 October 1949, 41 ayes to 68 noes |
| `part-05.md` | Q10 | Delete 1993 unless a source is produced; Article 394A in force 9 December 1987, text published 1988 |
| `part-10.md` | 340 | CAG appointed by the President under Article 148(1) |
| `part-10.md` | 347 | Drop "13 articles", and put the Council at 74, 75 and 78 |
| `part-10.md` | 558 | Radhakrishnan since 12 September 2025, after Dhankhar's resignation of 21 July 2025 |

## 8. The mechanical no fact lost test

For every station edited, copy the old text and the new text into the report. **Every numeral in the old text must appear in the new text or be named in the correction table.** A numeral may disappear only for one of three reasons: it was wrong, it was a unit mixed with another, or it counted a set that no longer exists. Give the reason against the numeral, or the fix is not accepted.

Then run, and paste the output:

1. `python3 tools/build_book.py` and report the exit code and the figure warnings, which are expected to remain.
2. The station count for each of the four files, which is 40 for the three chapter 08 pages, 16 for chapter 13, 12 for chapter 05 and 14 for chapter 12, or 15 for chapter 12 if the new station is added.
3. The id list for chapter 13, before and after.
4. A grep for `Shayara`, `32(3)` and `Dhankhar` in `polity/book/` and `polity/research/`, with the lines that remain.

## 9. What must not happen

- No em dash and no en dash in any file touched.
- No new fact outside this list, and no fact from this list printed without the article, case or date that supports it.
- No station deleted, and no heading changed except the 12.8 title and the "thirteen articles" headings named above.
- No change to `s7b-9`, `s7b-12`, `s4-0` to `s4-4`, or `s11-1`, `s11-3` to `s11-7`, `s11-9` to `s11-11`, which passed.
