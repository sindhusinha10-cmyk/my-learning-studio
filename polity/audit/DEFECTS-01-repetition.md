# Defects 01, repetition in chapter 01 at `77f700e`

Method: every station split out, sentences of nine words or more compared after normalising
case and punctuation, plus a ten word phrase pass across stations. Boilerplate was excluded
first: the answer box label, the caption template, and the figure index lines. What remains
is below, and it is short.

## A. Four sentences printed twice inside their own section

Exact repeats, same words, same station. These are the ones to fix first because they are not
a judgement call.

1. `p3-s8` (3.8) **He was taken and hanged at Bhagalpur in 1785.** twice.
2. `p3-s13` (3.13) **Each prince could therefore wait, and waiting was free.** twice.
3. `p3-s20` (3.20) **Article 372 keeps every Act that was in force, and Article 395 repeals
   the statute that had made them.** twice.
4. `p3-s20` (3.20) **Nothing is copied and nothing is lost, so the body of law looks
   inherited while the authority that stands behind it does not.** twice.

Fix: keep the first, delete the second, and the paragraph should close on a fact rather than a
restatement.

## B. One caption printed six times in one section

`p3-s6` (3.6, 6,317 words and nine figures) prints **Drawn by this course from the dates and
figures stated in the sheet, no geodata and no generated lettering.** under six of its
figures. Once per section is honest; six times is clutter in the densest station in the book.
Put it in the section note and delete the six repeats.

## C. Captions sitting in the wrong section

`p2-s10`, the Charter Act of 1853, carries the caption text of sketches that belong to 2.3,
2.4, 2.5 and 2.6: Cossijurah 1779, the pyramid of courts, the Lords in December 1783, 1793 as
two masters, and Cornwallis and the override of 1786.

The sentence **Dual control made permanent, and the emergency power of 1786 written into the
office.** appears in six stations: `p1-s2`, `p2-s5`, `p2-s6`, `p2-s10`, `p3-s20`, `p3-s25`.

Two readings, and the editor should choose. Either `p2-s10` hosts the figure index for part
2, in which case label it as an index and keep it, or five of those captions are stranded in
a section that does not own the drawing.

## D. Reuse that is deliberate and should not be touched

`p3-s15` to `p3-s19`, `p3-s20`, `p3-s30` and `p3-s31` restate facts already stated, in a
different cut. That is the revision apparatus the editor asked for, and a candidate revising
in April needs the same fact in the comparison and in the lineage table. Not counted here.

The line between C and D: a recap that cuts the facts a different way is apparatus; the same
sentence in the same words on two pages is waste.

## E. Numbers that disagree with themselves

`tools/numbers_agree.py --strict` reports 13 label collisions, 0 of them new. Read one by one,
twelve are different referents sharing a noun: three lists of 59, 54 and 36 subjects; 296 and
389 members before and after partition; articles 163, 194, 226 and 231. The one worth a
second look is `p3-s10`, where `members` carries 12, 120 and 108 in the same station, all
three belonging to the Chamber of Princes. Make sure they are labelled so the reader knows
which is which, or the cell will look like an error.
