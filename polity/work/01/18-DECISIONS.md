# Decisions taken before the draft, with what each one changes

Recorded 25 October 2026, from the author's answers to the six questions in
`00-BLOCK-and-QUESTIONS.md`. Every entry below is a decision, not a proposal, and the
consequence line says what it costs so that nothing is discovered later.

## 1. The date range: 1600 to 1950

One range on the chapter; the parts inherit it.

| surface | range |
| --- | --- |
| chapter 01 as a whole | 1600 to 1950 |
| part 1A, Historical Background | 1600 to 1858 |
| part 1B, Crown Rule | 1858 to 1950 |

**Why this range survives its own argument.** 1600 is the charter, which is the first
instrument in ledger A and the reason the chapter can say "the Company was a government
before it was a ruler". 1950 is the commencement of the Constitution, which is where
Chapter 02 takes over. Nothing in the chapter falls outside it: the earliest fact is the
charter of 31 December 1600, the latest is 26 January 1950.

**Consequences.** Reading time badges are recomputed from this range and only this range.
No other date range is to appear on a badge, a plate ruler, a board heading or a
breadcrumb.

## 2. Khilafat and Non-Cooperation: in full, as a plate plus a ledger row

Section 10 of the brief offered a forward reference to Chapter 02. That is refused, for a
reason the no-loss protocol makes unavoidable: a fact that lives only in a forward
reference cannot be receipted, and the chain Rowlatt 1919, Jallianwala, Khilafat,
Non-Cooperation, the Simon boycott 1927, the Round Tables, the 1935 Act is the spine of
part 1B. Break one link and the chapter becomes a chronology again.

**Consequences.** A new plate in part 1B carrying the two movements together: the Khilafat
grievance, the Congress alliance, the withdrawal at Chauri Chaura, and the two things the
movement left behind. One row in ledger B. No two pages of prose: the plate replaces the
prose, it does not sit beside it.

## 3. Word ceiling: none

The author's answer was that no ceiling applies: the facts decide the length, and padding
is the thing to remove, not length. That settles the argument the previous work order
carried, which wanted chapter 01 cut to 1,800 words. That instruction is void: the chapter
is 79,300 words across its two parts and it may grow.

**Consequences.** The ten acceptance tests govern quality, not a word count. Every plate
must still buy back the prose it replaces, or the chapter becomes longer without becoming
clearer. Reading time is reported honestly rather than constrained.

## 4. The 1770 famine: a rough figure, no hedging sentences

The instruction was: give the rough figure if the absolute number is not sound, and cut
the words that hedge instead of the number that informs. So: a rough figure, stated once,
and no sentence explaining why the figure is difficult. Every number in the chapter must
be doing work; a paragraph about the difficulty of counting the dead is not.

**Consequences.** The existing "perhaps a third" line is rewritten to state the proportion
plainly with the source that gives it, and the note about the Company's own returns being
lower moves into the plate's particulars, where it is a fact rather than a caveat.

## 5. Images: fetched, existing and generated, all three

Archive photographs may be searched and used, the 34 images already in
`image repo/01 chapter/` are kept, and new images may be generated where neither exists.
The rules of section 6 of the brief stand on top of that permission:

- a generated image is atmosphere only and is captioned as a reconstruction;
- no generated image carries lettering;
- no named person is ever the likeness target;
- a photograph carries its licence, its file name and its retrieval date in
  `26-image-register.csv`;
- a picture is never the sole carrier of a fact.

## 6. The three working papers: taken from `arena/edcf8c4f-mp`

The brief names three files that are not on any branch:
`polity/audit/PROMPT-01-revision.md`, `polity/audit/PLATE-PLAN.md` and
`polity/audit/charter-1600-v2.svg`. The author's instruction is that they are in
`arena/edcf8c4f-mp`, and this branch descends from it, so no import is needed: whatever
that branch holds is already here.

What that branch actually holds, checked file by file, and the role each now plays:

| document on `arena/edcf8c4f-mp` | what it supplies | stands in for |
| --- | --- | --- |
| `polity/prompts/VISUAL-ASSET-MASTER-SPEC.md` | the form numbers, the scene inventory, the caption-band audit, the zero dash rule, the style guide | `PLATE-PLAN.md` |
| `polity/REBUILD-PLAN.md` | the audit of what is wrong with the figures, the "table with rounded corners" test, the particulars rule, the fact register | `PROMPT-01-revision.md` |
| `polity/MASTER-PLAN.md`, `polity/WORK-ORDER.md` | the chapter's argument, the figure each hole needs | the planning half of `PROMPT-01-revision.md` |
| `polity/assets/lab/01-actors.svg`, `01-delta.svg`, `01-timeline.svg`, `polity/figures/01-parliament-actors-1773.svg` | four drawn specimens of the target grammar, in SVG, readable | the prototype |

The one thing that is genuinely absent is `charter-1600-v2.svg`, a drawn plate of the
charter. It is replaced by `tools/platekit.py` and a fresh drawing of the charter plate,
built to the band grammar in the brief rather than copied from a prototype that is not in
the repository. If that file exists somewhere else, adding it later costs one redraw, not
a rewrite.

## 7. What this unlocks, in order

1. `tools/platekit.py` measures every label before it is drawn. Written and self tested.
2. `19-figure-piles.md` sorts the 139 figures into piles by rule.
3. The fact register (900 to 1,200 rows) is generated from the two sources, then the
   merge receipts, then reconciliation at zero.
4. The five ledgers, one row at a time, each row also placed in the chapter.
5. The plates, pile by pile, each one deleting the prose it replaces.

## 8. The editor's answers, 26 October 2026

Seven decisions, and one of them changes the architecture of the chapter. They
supersede decision 1 of the earlier round, which cut the chapter into two halves
at 1858.

**8.1 The chapter is three parts, not two.**

| Part | Range | The question |
|---|---|---|
| 1 | 1600 to 1757 | a licence becomes a power |
| 2 | 1757 to 1857 | a power becomes a government |
| 3 | 1857 to 1947 | a government becomes a constitution |

The cut at 1757 is Plassey. The cut at 1857 is the transfer. The graft of 1935 to
1950 stays in part 3 as its closing bridge, and the Assembly remains chapter 02's.
The mechanics, the numbering and the migration order are in
`polity/audit/STRUCTURE-01.md`.

**8.2 There is no word ceiling anywhere.** The only limits are no exaggeration and
no repetition: a fact is told once, at its station, and referred to afterwards by
number. The 1858 station may run to 1,500 words.

**8.3 The 1793 land settlement is in scope.** Permanent Settlement, zamindari and
ryotwari enter the revenue pillar, with one plate.

**8.4 The graft wants pictures, not a paragraph.** The four missing articles
(105, 194, 361, 280) are shown on plates P25, P26 and P27: an icon panel wall, a
comparison rail for privilege and immunity, and a purse axis from 1860 to 2026.

**8.5 A movement gets a sheet, not a prose page.** The seven field table is the
spine, the dated beats sit in the table, one plate or map carries what words
cannot, and prose is capped at 250 words, with 400 where a movement produced a
statute. A table with no prose beats prose with no table.

**8.6 The internet is for verification, and books that disagree come to the
editor.** A retrieval date goes in the register row. No coaching site is ever
cited. Where two volumes conflict, the conflict is sent with both readings and the
editor answers in one line, which is recorded here.

**8.7 The handwritten volume belongs to the mains answers.** It is the model for
the shape of a written answer, not for the sketch cards. The sketches come from
the forty five second drill.

The seven answers close the four questions batched in the master brief part 19,
and the master brief now records the answers in place of the questions.
