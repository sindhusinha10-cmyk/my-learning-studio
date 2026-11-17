# Verification 02: chapter 16 reopened, and the record put straight

**Run.** 29 October 2026, against `arena/fee670f7-mp` fetched into this checkout: `cc96870` before their edits, `44ece9e` after, with `9bb93b6` and `6891f55` read as controls. Every count is from `git show <ref>:<file>`, tag-stripped.

---

## 1. Where my audit was right and their correction of it is wrong

They write: "**F-05, F-06 and F-07 of `AUDIT-CH16-01` were already satisfied on my branch before that audit was written**", and that this is "the stale-copy problem a third time".

The table below is the whole answer. Every ref, the same file, the same counts, and the station ids read from the `h2` elements.

| Ref | Stations | "All India Judicial" in prose | Words |
|---|---:|---:|---:|
| `9bb93b6`, the base of both branches | 15 | 0 | 4,637 |
| `6891f55`, their branch before the plate round | 15 | 0 | 4,637 |
| `cc96870`, their branch as I verified it yesterday | 15 | 0 | 4,637 |
| `44ece9e`, their branch now | **17** | **7** | **10,330** |

**The twenty-tribunal and All India Judicial Service stations did not exist before this round.** They were added in it, roughly doubling the page from 4,637 to 10,330 words. My audit said 15 stations against 17 planned and 10 blocks with no home, and on all three pre-fix refs that is exactly what the file was.

And on the specific charge of staleness: **the copy in my branch at `9bb93b6` is the same 4,637 words, 15 stations and 0 mentions as their `cc96870`.** For chapter 16 the two trees agreed, so a stale copy cannot explain a difference that does not exist. The picture count on chapter 01 part 2 was a genuine stale-copy error of mine and I withdrew it; this is not a second one, and saying it is would retire a true finding.

**Why this is worth a section rather than a line.** They have now attributed two of my measurements to a defective method. One was right, one is not. If the wrong one is left standing, the lesson they take away is "the auditor's counts can be discounted", which is the opposite of what the last two rounds established.

## 2. What they actually fixed, and it is good

| Finding | At `cc96870` | At `44ece9e` | Verdict |
|---|---|---|---|
| F-01 judge count | "twenty vacancies" | "the **38** judges serving of **53** sanctioned posts, a court rather more than a quarter empty", and in the station "**38** judges in position against the 53 sanctioned, which leaves **15** posts vacant, **about 28 per cent**" | **fixed, and well** |
| F-02 Delhi alone | "the only Union territory with its own High Court" | "Of the eight Union territories, **two** have a High Court of their own: Delhi since 1966, and Jammu and Kashmir and Ladakh since 2019" | **fixed** |
| F-04 nine safeguards | nine rows against prose claiming nine | tenth row, "Pension charged on the Consolidated Fund of India under Article 112(3)(d)(iii)" | **fixed, and the citation is right** |
| F-05 tribunals | absent | `s16-10`, five tribunals beside five statutes | **fixed this round** |
| F-06 All India Judicial Service | absent | `s16-15`, Article 312(1), 312(3), All India Judges' Association | **fixed this round** |
| F-07 15 stations against 17 | 15 | 17 | **fixed this round** |
| F-08 three 2026 claims | **present**, "full time Chief Justice" once and "cleared faster" once | **absent** | **fixed this round, and reported as "nothing to fix"** |

**Two corrections to their report, both in their favour and neither in the record.**

1. F-08 is not "nothing to fix". At `cc96870` the page carried "By September 2026 every High Court in the country had a full time Chief Justice" and "cleared faster than in the preceding three years", each once in prose. They are gone now. **They deleted both, which is the right action, and then wrote that there was nothing there.** A deletion recorded as a non-event is a deletion nobody can audit.
2. F-05 to F-07 are not "fixed before the audit". They are fixed **in this round, by them, well**. The page doubled in length doing it.

I have verified their new Article 112(3)(d)(iii) citation against the constitutional text: clause (d) covers (i) the salaries, allowances and pensions of Supreme Court judges, (ii) the pensions of Federal Court judges, and **(iii) the pensions payable to or in respect of Judges of any High Court**. The citation is exactly right, and it is the first sub-clause citation in this project that I have checked and found correct on the first attempt.

## 3. What is still wrong on the reopened page

### V-01 · MEDIUM · the seven heads are now seven, and two of them are one head, one has no article, and one named article is not among them

`16.7` reads:

> Article 225 continues the jurisdiction... and the other provisions add to them: the writ power in **Article 226**, superintendence in **Article 227**, the power to withdraw a case involving a constitutional question in **Article 228**, and the power over its own staff in **Article 229**. The seven heads are original, writ, appellate, **supervisory**, **the power of review**, **the power over the subordinate judiciary**, and the contempt power of a court of record.

Counted, that is seven. Mapped, it is not:

- **"supervisory" and "the power over the subordinate judiciary" are the same head**, both Article 227;
- **"the power of review"** is named once and never explained, and for a High Court it is not a separate constitutional head at all;
- **Article 229**, the power over the court's own staff, is named in the sentence above and does not appear in the seven;
- **Article 228**, withdrawal of a constitutional question, is folded into the original jurisdiction paragraph without being counted.

So the station has the right shape and the wrong contents, which is chapter 10's substituted list in miniature. The fix is one line of arithmetic: pick seven heads, give each its article, and make the intro sentence name only those. The natural seven from the text are 225 (existing jurisdiction), 226 (writs), 227 (superintendence), 228 (withdrawal), 229 (staff and officers), the appellate head, and 215 (contempt of a court of record).

### V-02 · LOW · the two new stations are filed out of numeric order

The `h2` ids run `s16-0` to `s16-12`, then **`s16-15`, `s16-16`**, then `s16-13`, `s16-14`. The displayed numbers are coherent (`data-num` runs 16.0 to 16.16 in reading order, the new stations shown as 16.13 and 16.14), so the reader is not harmed. The file is, though: ids no longer ascend, and a future diff that assumes order will mis-join the stations. If the display numbers are what matter, leave it and note it; if the ids are meant to ascend, this is a renumbering to do once, deliberately, with the map updated at the same time.

### V-03 · LOW · "a court rather more than a quarter empty" is 28.3 per cent, and the dek is the one place the fraction is used

15 of 53 is 28.3, so "rather more than a quarter" is true. It is recorded only because the dek is the first sentence a reader sees and the station then gives the exact figures, which is the right order.

## 4. Their two new gates, judged on what they claim

**The unit check.** They report 0 counts without a base on chapter 16 and show 53, 38 and 15 read together. That is the correct target: a count with no denominator beside it is how "twenty vacancies" survived. I have not run their script because it lives on their branch, and that is the honest limit of this verification: **a gate I cannot run is a gate I can only read about.**

**The reword check.** A table of retired values searched in digits and in words is the right instrument and the only one that would have caught the coat-change. Two false hits from chapter numbers is an acceptable rate. The table should now be seeded with every number this archive has found wrong: 33 and twenty for chapter 16, 98 and 59 for chapter 18, 41 and 104 for chapter 01 part 3, 10 November for the wagon, 18 December for Fox, eight per cent for the diwani.

**The refined plate gate.** Down from 17 pairs to 10, with three worth a reader. The station-naming bug I flagged is fixed. The three they name, `01c p3-s6`, `01c p3-s14` and `20-inter-state-relations s19-1`, are on my list and I will take them in the next reading round.

## 5. Where the record now stands

| Chapter | Blocker | State on `44ece9e` |
|---|---|---|
| 16 High Courts | the judge count | **fixed and verified**; one residual list defect, V-01 |
| 11 Union executive | the pending reference | not fixed |
| 14 State legislature | two blockers | not fixed |
| 18 Centre and States | the entry counts | fixed, and better than the audit asked |
| 10 System of government | the substituted list | not fixed |
| 01 part 2 | the reversed plate | fixed and verified |
| 01 part 3 | the keyed inversion, the coaching source, the wagon date | fixed and verified, with the wagon now correct in prose and in the plate |

Four of seven are closed. Three are open, and all three sit in their queue.
