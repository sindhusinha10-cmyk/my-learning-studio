# Verification: what actually landed on the implementor's branch

**Run.** 29 October 2026, against `arena/fee670f7-mp` at **`cc96870`**, fetched into this checkout with `git fetch origin arena/fee670f7-mp`.
**Why this file exists.** Seven audits have been written in this branch. Not one of them had ever been checked against the tree the implementor actually ships from, and the implementor has just shown that my counts and theirs do not agree. So the first thing to fix is the method, and the second is the record.

---

## 1. Two corrections to my own work, stated first

**C-01. My picture count for chapter 01 part 2 was taken from the wrong tree.** I reported 10 generated pictures on `01b-company-rule.html`. The implementor reports 2. Their branch at `6891f55`, before this round's fix, carries **2 pictures and 39 plates in 14,305 words**; the copy in this branch carries **10 pictures and 24 plates in 16,897 words**. Both counts are honest and they are of **different files**. The implementor is right, and the fault is mine: I measured `polity/book/` on the audit branch, which is a stale copy, instead of fetching the branch that builds the pages.

Consequence for F-05 of `AUDIT-CH01B-01.md`: **the finding is void**, because five of the ten pictures I listed do not exist on their page. The Room plate list survives on its own merits but it is no longer a cleanup of ten pictures, it is the addition of four rooms.

**C-02. My phrase greps were raw HTML greps and they lied twice in one afternoon.** Searching for `the reference is pending` on the implementor's page returned zero, because the phrase is split by an inline tag. Stripped of tags, the same page says it plainly. Every phrase check in this file was therefore run on tag-stripped prose, and every count in the audits from here on must be.

**C-03. The implementor's own claim about the prose date is wrong, and it is a small thing but it matters for the method.** They write that "the prose on this page carried no date for it at all", and that the wrong day lived only in the drawings. On their own tree at `6891f55`, tag-stripped prose carries **`18 December` once**, in the sentence about Fox's Bill. The wrong date lived in the prose **and** in two plates. They have fixed all three at `cc96870`, where the prose now reads 17 December once and 18 December zero times. The fix is complete; the description of the fault is not, and a defect that is remembered as smaller than it was is a defect that comes back.

---

## 2. What has landed, checked one finding at a time

Read against `cc96870`, tag-stripped.

| Audit | Finding | State on their branch | Evidence |
|---|---|---|---|
| CH16 | F-01, the judge count | **not fixed, reworded** | "the vacancy in the state's court stood at **twenty**, against a sanctioned strength of fifty three", and "the **twenty vacancies** that make the law slow" in the opening paragraph. 53 less 20 is 33, so the old error is now a vacancy count. The page nowhere says 38 serving or 15 vacant. |
| CH11 | F-01, the reference printed as pending | **not fixed** | "the reference is pending and is the first use of the advisory jurisdiction on this question" survives verbatim, twice in the station. |
| CH14 | F-01, the judicially enforceable route | **not fixed** | "judicially enforceable" still on the page. |
| CH14 | F-02, the largest majority since 2003 | **not fixed** | "largest any party" still on the page. |
| CH18 | F-01, the entry counts | **fixed, and better than my instruction** | see section 3 below |
| CH18 | F-02, eighteen states | **fixed** | "Eighteen states" is gone from the page. |
| CH10 | F-01, six dates where six tests belong | **not fixed** | the word "purse" still appears nowhere on the page. |
| CH01C | F-02, the keyed inversion | **fixed** | "41 are elected" is gone; "104 elected" is on the page once. |
| CH01C | F-01, the coaching source | **fixed** | "Ghatna" appears zero times on the page. |
| CH01C | F-03, the Wagon Tragedy date | **half fixed, and the other half is a new problem** | see section 4 below |
| CH01B | F-01, the 1765 plate | **fixed** | 53 lakh now reads as paid to the Nawab; the ratio is nine per cent; the Awadh indemnity is out of the chart. |
| CH01B | F-02, 17 December 1783 | **fixed** | prose and both plates corrected. |
| CH01B | F-03, the missing eleventh station | **fixed** | `p2-s11` exists, eleven stations. |
| CH01B | F-04, the famine stated six times | **fixed** | they report one statement, at `p2-s2`. |

Six of thirteen landed, one landed better than asked, one landed halfway, five not yet touched. **The five are the four chapters still in their queue and the chapter 16 blocker**, and only the last of those is a surprise, because chapter 16 was the first item in the queue and it was reported done.

---

## 3. Chapter 18: they beat the instruction, and the State List needs a block

My instruction was to print 100 and 61 with a rule, and to mark the State List to verify. They went further and got the second half right on their own:

> The Union List has **100 numbered and lettered positions**: 97 numbered entries, plus 2A, 92A and 92B, which were inserted. Two of the numbered positions stand omitted, so the Union List has **98 live entries**. Both figures are correct and a candidate should be able to give either and say which he is giving.

and, of the State List:

> That is 66 less six. Every table in print says **61**, which is the correct count for the years between 1976 and 2016, and a candidate should give the examiner 61 and know that the amended Schedule carries **60**: to verify, 29 October 2026, because no research block carries it.

The reasoning is sound and it is the same distinction applied consistently: **entry 52 of the State List, the entry tax on goods entering a local area, was omitted by the 101st Amendment in 2016**, the sixth removal after the five moved by the 42nd in 1976. So the State List has 61 positions and 60 live entries, exactly as the Union List has 100 positions and 98 live entries. My audit said 61 and stopped, and their page teaches the pair.

**This is now a research ask of the highest priority**, because the page is carrying a "to verify" on the most examined number in the chapter: a block that gives the State List's omitted entries, by number and by amendment, and the two counts, in one place.

---

## 4. Chapter 01 part 3: the plate still carries the date the prose has abandoned

The prose of the Malabar station now reads **20 November 1921, three times**, which is right. Two places still carry the old date:

1. the plate's own accessible label: "One hundred squares for the prisoners in the wagon that **left Tirur on 10 November 1921**, sixty four dead on opening and six more in hospital";
2. a label inside the plate: "The district record gives **10 November 1921** for the journey and the railway record 19 and 20, as the Chauri Chaura ...".

Number 2 is a new and worse problem than the one it replaced. It frames 10 November as a **record that disagrees**, when the fact is that 10 November is **a known wrong date** which this project already logged. A page that presents a wrong date as one of two records has not corrected anything; it has preserved the wrong date and given it a footnote.

**The fix.** The prose stands at 20 November. The plate's label changes to 20 November. The "district record gives 10" label is **deleted**, not qualified, unless the researcher produces the district record and it says 10. If such a record exists, it goes to the researcher as a discrepancy, and the page prints the correct date and cites the record's error in one clause, in the prose, never as a peer of the truth in a drawing.

---

## 5. The gate they built, and what to do with its 17 hits

`check_keys.py --plates` was written before the fix and caught the page's own blocker in two lines, which is the right way to introduce a gate. Its 17 hits on the other pages are reported and not verified, which is also right.

**Two of the 17 are worth a reader today** and I will take them in order:

1. **`01c p3-s6`**: a plate states 25 per cent where its own numbers give 23.5, and 30 where they give 31.9.
2. **`12-union-executive`**: a label says "gave" where the sentence says "received". Note that the station id in their report, `p3-s14`, does not exist on that page, which has stations `s11-0` to `s11-13`; the gate's station resolution needs a check before its report is trusted to name a station.

The Finance Commission hits are probably the ratio coincidence they describe, and I agree with reporting them rather than discounting them, for the reason this whole file exists: an unverified dismissal is how a defect survives.

---

## 6. What changes in the method from here

1. **Every audit is run against `arena/fee670f7-mp`, fetched, and the file is named with the tree and the commit.** An audit that does not say which tree it read is a claim about a file that may not exist.
2. **Every phrase check runs on tag-stripped prose.** Raw HTML greps produce false zeroes, and a false zero in an audit is worse than a false positive.
3. **The plate reads the prose and the prose reads the plate.** Part 3 now has prose right and plate wrong; part 2 had prose right and plate wrong in the other direction; chapter 16 had both wrong. Three of three means this is not an accident, and the implementor's two-line gate is the right instrument for it.
4. **A fixed finding is not a fixed station.** Chapter 16's judge count moved from "33 judges" to "twenty vacancies" and became harder to see, and the numeral gate would not flag either, because 20 is a word in the prose and the research contains the word twenty.
