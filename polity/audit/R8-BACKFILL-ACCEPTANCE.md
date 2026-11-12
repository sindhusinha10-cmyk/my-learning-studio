# R8 backfill: the acceptance the image deletion commit has to meet

**Written at R3, so that the deletion commit of the end of R8 has a checklist waiting and not a
discussion.** The 57 files in `polity/audit/REPORT-IMAGES-01.md` under `retired, deletion scheduled: end
of R8` are deleted in **one commit that contains nothing else**, and that commit is allowed only when all
three gates below are green at the commit before it.

## 1. The three gates

1. **`check_plate_context.py --strict --all` is green on every plate a retired row names as the carrier.**
   This is the whole argument for a deletion: the picture goes only when its fact is provably on the
   plate, and provably means the plate declares WHAT, WHO, PRODUCED, NUMBER and WHY and prints them. At
   R3 the tool reads 234 plates, 8 declared, 226 undeclared, so this gate is red and the pictures stay.
2. **Chapter 01's surgery is done.** `p3-s6` holds the words the surgery divides, and a divided station
   may need a picture that a deletion would have removed.
3. **`check_images.py` is green**, so a page that still points at a deleted file fails the build instead
   of shipping a broken picture. It is green at R3.

If any gate is red at the end of R8, the deletion moves to the round that turns it green, and the report
says which gate held it. That is not a new deferral: it is the same commit with its date moved by a named
blocker.

## 2. What the deletion commit itself must carry

1. **57 deletions, each with its sha256 and its reason line**, the reason quoted from
   `REPORT-IMAGES-01.md` and not paraphrased.
2. **The ledger row changes in the same commit**, from `retired, deletion scheduled: end of R8` to
   `deleted, <commit>`, so the row and the file move together and neither can be true without the other.
3. **Nothing served and nothing held is touched**, and the report prints the served and held counts
   before and after.
4. **The bytes survive in git history**, and the report names the commit at which each file was last
   present.
5. **A file with no sha256 recorded is not deleted.** A file nobody can identify is a file nobody can
   restore.

## 3. What this does not license

A deletion buys no new picture, the four orphan facts stay R-38 with the researcher, and `Bhognadih`
stays as printed. A file name need not match a printed place name.
