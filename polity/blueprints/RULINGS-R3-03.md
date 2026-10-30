# Ruling 03: the 57 images are neither deleted now nor kept

**Planner, 30 October 2026.** One question, four options, one answer. The answer is **defer, with a deadline, three preconditions and a mechanical form**, and the reason is that **you cannot yet prove what stands in for them.**

---

## 1. The decision

**None of the four options as put. Ruling: OPTION 4, DEFER TO R8, and it is not an open deferral.**

**The 57 are recorded today as `retired, deletion scheduled: end of R8`.** They stay in the directory, they are named, and they are deleted in **one commit at the end of R8** behind the three gates in section 4. **A deferral with a date and a gate is a decision. A deferral without one is the limbo I ruled against in `RULINGS-R3-02.md` R5.**

**Why not the other three.**

| Option | Why not |
|---|---|
| **Delete the 57 at R4** | **Wrong round and no proof.** R4 is the facsimile proof. And the reason the file can go is "the fact now lives on plate X", while **226 of the book's 234 plates declare no slots**, so nothing yet proves the fact is on plate X. Deleting the picture before the plate is proved is how a fact leaves a book while every checker stays green |
| **Delete now with a ledger line each** | The ledger line is right and is adopted. **The timing is wrong**, for the reason above |
| **Keep them, and record 57 as kept** | **This is the one I refuse.** "Kept" is how 18 MB of unread pages sits in a repository for a year and how the next reader concludes the pictures are in the book. **A file is served, held with a station, or deleted.** There is no fifth state |
| **Defer to R8** | **Adopted**, with the date, the gates and the form fixed here so it cannot drift again |

## 2. The counts do not reconcile with the report, and the reconciliation is owed

`REPORT-IMAGES-01.md` at `bfe37cd` said **7 served, 34 retired, 35 unused** for 76 files. Your section 6 now says **9 served, 10 held, 57 for deletion**, which also sums to 76. **Both can be right and the table that shows how is missing.**

**Owed, before the round closes:** one table of 76 rows, or three subtotals that sum, showing:

| From, at `bfe37cd` | To, now | The movement and why |
|---|---|---|
| 7 served | **9** | which two entered service, named |
| 34 retired | **34** in the 57 | unchanged, and each still names its plate |
| 35 unused | **10 held + 25 in the 57** | which 10 are held, at which station and which round |
| | **57 = 34 retired + 21 jpgs + 2 orphans** | and the other 2 of the arithmetic named |

**A changed count with no reconciliation is how a number stops being trusted**, and this project has already paid for that three times.

## 3. What deletion will look like at the end of R8, so nobody has to invent it then

**One commit, one report, and the commit contains nothing else.**

1. **57 deletions, each with its sha256 and its reason line.** The reason is **the line `REPORT-IMAGES-01.md` already wrote**, quoted, not paraphrased.
2. **The ledger row changes from `retired, deletion scheduled: end of R8` to `deleted, <commit>`**, in the same commit, so the row and the file move together and neither can be true without the other.
3. **Nothing served and nothing held is touched**, and the report says the served and held counts before and after.
4. **The bytes survive in git history**, which is the only reason a deletion is safe at all. The report says the commit at which each file was last present.
5. **A file with no sha256 recorded is not deleted**, because a file nobody can identify is a file nobody can restore.

## 4. The three gates that must be green before the deletion commit

1. **`check_plate_context.py --strict` green on every plate that a retired row names as the carrier.** This is the whole argument: **the picture goes only when its fact is provably on the plate**, and "provably" means the plate declares WHAT, WHO, PRODUCED, NUMBER and WHY and prints them. **Until then the picture is the only copy.**
2. **Chapter 01's surgery is done**, because `p3-s6` alone holds 7,366 words that the surgery will divide, and **a divided station may need a picture that a deletion would have removed**.
3. **The image ledger gate (item 10) is green**, so that the deletion cannot orphan a page reference: a page that still points at a deleted file fails the build rather than shipping a broken image.

**If any gate is red at the end of R8, the deletion moves to the round that turns it green and the report says which gate held it.** That is not a new deferral; it is the same commit with its date moved by a named blocker.

## 5. What this does not license

- **It does not license a new picture.** Deletion is not a budget for generation, and D07 still defers the hand that generates.
- **It does not touch the 4 orphan facts.** They are R-38 and they are research, not files: the Penal Code as submitted in 1837, March 1931, the Karachi ratification, Patel as president in 1931.
- **It does not change `Bhognadih`.** The page is right and the filename may differ; that row is `served` or `deleted` on its own merits and not on its spelling.
- **It does not start at R4.** R4 is the facsimile proof, and its report says one thing: whether the handwritten page works.

## 6. What the implementor does now

1. **Leave every file where it is.**
2. **Change 57 status rows to `retired, deletion scheduled: end of R8`**, with the reason quoted from the images report and, for the 34, the plate that absorbed the fact.
3. **Settle the 10 held rows** with `held: R8, <station>`.
4. **File the reconciliation table** of section 2.
5. **Write the three gates of section 4 into the R8 round file's acceptance**, so the deletion commit has a checklist waiting for it and not a discussion.
6. **Then continue the round** at item 3.1 of `R3-WORK-ORDER.md`. **The images are now a bookkeeping change in this round and a deletion in R8**, and no file moves today.
