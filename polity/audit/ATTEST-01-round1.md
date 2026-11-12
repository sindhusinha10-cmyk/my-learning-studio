# Audit of the Chapter 01 revision round of 25 October 2026

Auditor's note on what the other AI delivered, checked against the brief at
`polity/audit/PROMPT-01-revision.md` and the review at `polity/audit/REVIEW-01-pedagogy.md`.

The work is on the branch `arena/fee670f7-mp`, commit `2ab5ea1`, and on that
branch only. It is not on this branch, and it does not contain the revision
brief. It is a first pass at the defects list, not at the coverage work.

---

## 1. What was delivered, and what it is worth

Twelve files changed, 711 insertions, 250 deletions. The substantive items:

| Item | Status |
|---|---|
| Eight headings and two table columns renamed in plainer words | done, an improvement |
| Five house words (pillar, rung, ladder, ledger, audit) defined at first use, and in a new Lexicon table | done, fixes a real comprehension problem |
| Dyarchy, farman and diwani glossed where they first appear | done |
| Em and en dashes removed from the four built Chapter 01 files | done, verified: zero codepoints in 01a, 01b, book 01a, book 01b, book read |
| The four en dashes inside figures and captions rewritten as words | done, verified: the ranges now read 315 to 323 and 1930 to 1932, and no text node in either chapter overflows its viewBox |
| The Jabalpur executions given a date and manner | done, and correct: 18 September 1857, cannon, at Malgodam Chowk |
| Bhognadih adopted as the primary spelling, with Bhagnadih as the variant | done, and defensible |
| A chapter review at `polity/work/REVIEW-01.md`, 4,491 words | delivered, and largely sound |

The review they wrote is good work. Its per statute table, its list of five
stumbles, and its five missing people (Townshend, Wellesley, Besant, Das,
Hardinge) are all fair, and the five diagram proposals in its section 2.2 are
close to the plate grammar I set out separately.

---

## 2. What was not delivered

### 2.1 The coverage work in the brief is absent

The brief asked for five ledgers and a no-loss protocol. None of it is in this
commit. Checked against the chapter pages on that branch:

| Requirement | State |
|---|---|
| Fact register, merge receipts, reconciliation, exclusions register | absent |
| Movement and demand ledger | absent |
| Women ledger | absent |
| Madhya Pradesh ledger | absent |
| Khilafat and the Caliphate question | still absent, though the chapter covers 1919 to 1922 |
| Champaran, Kheda, Bardoli, Moplah, Eka | still absent |
| Tatya Tope, Begum Hazrat Mahal, Annie Besant, Sarojini Naidu | still absent from both pages |
| The ten Madhya Pradesh events promised in the chapter plan | still absent |

The chapter grew by about 550 words in total (25,155 to 25,277 in 1A, 54,043 to
54,382 in 1B). That is a wording pass, not the expansion the editor asked for.

### 2.2 Four named defects survive untouched

1. **The three chairmen are still there.** The body text says the Marquess of
   Linlithgow, the 1935 plate says Lord Lothian, the 1933 figure says Sir Samuel
   Hoare. I have now confirmed the position from the Parliamentary record: the
   Joint Select Committee on Indian Constitutional Reform was appointed in March
   1933, sat in 1933 and 1934, and was chaired by the Marquess of Linlithgow;
   Hoare, as Secretary of State, moved the bill; Lord Lothian chaired a separate
   committee on financial relations. Linlithgow is correct, and the other two
   statements must go.
2. **The Cossijurah caption is still wrong.** It still reads "a writ against
   Raja Nandakumar's estate at Cossijurah". Nandakumar was hanged in 1775. The
   caption must name the zamindar of Cossijurah, as the body text already does.
3. **The coaching footer is still on every page.** Both chapter pages still end
   with the handout line. This is the invariant the editor ranked first and it
   is on thirty two pages, not two.
4. **The stray figure in the caption is still there.** The plate index entry for
   figure 83 still ends with "470.0".

### 2.3 Two new items

**A. The dash sweep stopped one step short.** `polity/figures.html` still
carries 13 dash codepoints and `polity/scenes.html` still carries 4. They are
served pages, reachable from the index, and they hold the same figures that were
cleaned in the chapter. Commit message says all four built files are clean; in
fact seven surfaces carry the chapter's figures and only five were cleaned.
The `tools/` renderers that emit those figures also need the same replacement,
or the dashes return at the next build.

**B. Three text nodes in Part 1B overflow their viewBox.** Measured against the
SVG width: the INA trials plate label ("Prem Kumar Sahgal, Shah Nawaz Khan and
Gurbaksh Singh Dhillon ...", 394 points past the edge), the Tilak trial plate
label (17 points past), and one line in the answer diagram (6 points past). These
are not dash related and they are not new; they are the reason a plate build
should fail on overflow. The prototype in this folder shows the measuring
technique.

---

## 2.4 Merged into this branch

The editor directed this branch to take the work over. Merged as `9d2ec50`, with
no conflict: the thirteen changed files came across, and the audit folder was
untouched because it exists only on this branch. Verified after the merge:

- `tools/check_polity.py`: 35 pages, 572 diagrams, all clean.
- Chapter pages dash free: 1A zero codepoints, 1B zero codepoints.
- `polity/figures.html` still 13, `polity/scenes.html` still 4, as noted at 2.3.
- Word counts unchanged from the source branch: 25,277 and 54,382.

From this point the branch `arena/edcf8c4f-mp` is authoritative for Chapter 01.
The open items in sections 2.1 and 2.2 are the work of the next round, and the
instruction for that round is `PROMPT-01-revision-v2.md` in this folder.

## 3. Verdict on this round

**Not accepted.** It is a good wording and typography pass and it clears two of
the five blocking defects. It does not touch the coverage work, which is the
part the editor asked for, and it leaves the coaching footer, the chair
conflict, the wrong caption and the stray figure in place.

Two clarifications are needed before the next round:

1. Is the work going to continue on `arena/fee670f7-mp`, or on a branch off this
   one? Two branches editing the same two files will collide, and the brief, the
   review, the plate plan and the prototype are all on this branch.
2. The review on that branch asks the reader four decisions of its own. Those
   and the four in my brief should be answered together, in one reply, before
   the next round of writing starts.
