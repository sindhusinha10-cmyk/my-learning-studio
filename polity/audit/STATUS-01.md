# Chapter 01 completion status

**Superseded by `polity/audit/FINAL-AUDIT-01.md`**, the signed scorecard of
26 October 2026: 68 of 100, Reject, thirteen findings, twelve conditions for
re-audit. This dashboard remains as the working history.

Auditor's dashboard, 25 October 2026, on `arena/edcf8c4f-mp` at `b67c9cc`.
Every line below was measured on the tree, not taken from a commit message.

**Answer to the question asked: no. Chapter 01 is not complete.** Seven of the
twelve gates are closed. The chapter is dash clean, honest in its sourcing, and
better furnished with machinery than it was this morning. It is not yet a
chapter that covers the facts it claims to cover, and its images are not yet
compliant or deduplicated.

---

## 1. The twelve gates

| # | Gate | State | Evidence |
|---|---|---|---|
| 1 | Zero dashes on every served surface, enforced in the build | **closed** | `tools/nodash.py` exit 0; 35 root pages scanned, zero codepoints; guard in both builders and the pre-commit hook |
| 2 | No coaching attribution on any page | **closed** | 32 pages carry the Laxmikanth, 1935 Act, CAD line; residue only in `polity/archive/` and `work/archive/superseded/`, neither served |
| 3 | No stray figures in captions | **closed** | the `470.0` was a renderer bug returning canvas height; fixed at source |
| 4 | The branch is one line of work, not two | **closed** | rounds one and two merged as `9d2ec50` and `6658838`; this branch is a superset |
| 5 | Every page renders and validates | **closed** | `check_polity.py`: 35 pages, 574 diagrams, all clean; no broken image references in either chapter page |
| 6 | Plate machinery exists and is tested | **closed** | `platekit.py`, 7 self tests pass; `pile_sort.py`; 139 figures sorted by rule in `19-figure-piles.md` |
| 7 | Decisions recorded | **closed** | `18-DECISIONS.md`, six decisions, each with its consequence |
| 8 | Fact register, receipts, reconciliation | **open** | no `20-fact-register.csv`, no `21-merge-receipts.md`, no `22-reconciliation.md` in the tree |
| 9 | The five ledgers, every row placed in the text | **open** | no ledger files; and see gate 10 for what the chapters still lack |
| 10 | Coverage of the movements, the women and Madhya Pradesh | **open** | measured below |
| 11 | Deduplication and plate conversion | **open** | 139 figures, none merged; nine duplicate clusters still in place; only one new plate drawn this round |
| 12 | Image register and caption clauses | **open** | 106 of 139 captions carry no kind clause; zero `Photograph:` licence lines; no `26-image-register.csv` |

---

## 2. Coverage, measured on the pages

Word counts: 25,558 and 54,419. Figures: 47 and 92. Tables: 15 and 41.

Absent from both pages, counted:

| Missing | Count on the pages |
|---|---|
| Khilafat, the Caliphate question | 0 |
| Champaran, Kheda, Bardoli, Moplah, Eka | 0 each |
| Begum Hazrat Mahal, Annie Besant, Sarojini Naidu, Kasturba, Amrit Kaur, Hansa Mehta | 0 each |
| Tatya Tope | 0 |
| The 1842 Bundela rebellion | 0 |
| S. B. Tambe, the 1919 Central Provinces council | 0 |
| Sunderlal and the 1923 Flag Satyagraha | 0 |
| Mandleshwar, Sarafa Bazar, Ghoda Dongri, 1942 in the Central Provinces | 0 |

Present and fair: Charan Paduka (8 mentions), the jungle satyagraha (4), Tripuri
(2), the Khare and Shukla ministries (5), Bhima Nayak (1), the 1857 Jabalpur
executions with date and manner.

The pattern is a chapter that treats Madhya Pradesh in one consolidated section
and treats the national movement's social base thinly. The editor's instruction
was the opposite: every movement, however small, with its named people.

---

## 3. Images, measured

| Measure | Value | What it means |
|---|---|---|
| Figures in the chapter | 139 | the pile sort says 111 keep, 23 merge, 5 convert |
| Captions with a reconstruction clause | 33 | those are the generated scenes, and the convention is right |
| Captions with a licence line | 0 | no archival photograph has been admitted, so nothing is mislabelled yet |
| Captions with no kind clause | 106 | mostly SVG plates, which need the drawn clause, and 5 boards that are prose in a rectangle |
| Generated images in `image repo/01 chapter/` | 33 | not registered, no prompts recorded, not audited against the house rules |
| Broken image references | 0 | the pages render |

So "all images proper" is not yet true. Two things are missing, not one: the
captions do not tell the reader what kind of picture he is looking at, and the
nine duplicate clusters have not been merged, so the same event is still shown
three or four times.

## 4. The handwritten material

Nothing in either page teaches a candidate to draw. There is no pen drill, no
six sketch card, no timed instruction. Searched: "pen drill", "45 second",
"forty five second", zero hits in both pages. The Mains section has answer
skeletons, which is a different thing: a skeleton is what to write, a sketch is
what to draw in the margin first. One plate, figure 83, is genuinely
sketch-shaped and is labelled as such.

That is the gap the editor asked about, and it is still a gap.

## 5. Defects still live

1. **Figure 55 caption**: "under the chairmanship of Sir Samuel Hoare". Hoare
   was Secretary of State; Linlithgow chaired the committee. One sentence, still
   wrong, and it now contradicts the corrected body text.
2. **Reading-time badges**: the index still says 48 minutes and 40 minutes for
   pages of 25,558 and 54,419 words. Decision 1 said these would be recomputed.
   They have not been.
3. **The four "before and after" boards and the INA bench**: prose inside a
   rectangle, by the pile sort's own finding. Not yet converted or demoted.

---

## 6. What remains, in the order it should be done

1. Fix figure 55. One sentence.
2. Recompute the badges, and label the reference blocks separately.
3. Build the fact register from the two pages, then the merge receipts, then the
   reconciliation at zero. Nothing else is safe before this exists.
4. Write the five ledgers, and place every row in the text. This is the bulk of
   the work and it is where the chapter becomes complete.
5. Merge the nine duplicate clusters with receipts, convert the five boards, and
   draw the charter plate with `platekit`, recording the prose it deletes.
6. Register every image, add the three caption clauses, and audit the 33
   generated images in `image repo/01 chapter/` against the house rules.
7. Add the six sketch card as the pen drill.

When 1 to 7 are done, the chapter can be scored against the ten-category rubric
and given a verdict. On the same rubric today it would score around 74: strong on
analysis and sourcing, weak on social breadth, on deduplication and on the image
discipline the brief requires.
