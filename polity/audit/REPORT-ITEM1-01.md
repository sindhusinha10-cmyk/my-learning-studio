# Item 1 report: the truth repair, and the two checkers

```
item                       1 of 14, Return 1
baseline this item starts from    ed371fa   (R4 committed, REPORT-R4-01.md)
commit this report measures       the commit that carries it
prompt read for this item         e366400, polity/blueprints/PROMPT-FINAL-IMPLEMENTOR-01.md
ruling read for this item         e366400, polity/blueprints/RULINGS-HANDWRITTEN-RESOURCE-CURRENT-01.md, sections 5, 6 and 8
auditor finding closed            CA-03, in 04-CURRENT-AFFAIRS-2020-TO-2026-AUDIT.md at f2c1529
```

Read by `git show`, never merged. The planner branch and the auditor branch were read and not fetched
into this tree. No planning document is written here, and nothing outside item 1 is touched: no plate,
no figure, no facsimile, no register, no digest.

## 1. The ten evidence items

**1. Branch and commit.** `arena/fee670f7-mp`, on top of `ed371fa`, one commit, this report inside it.
The hash is in the round's reply and in `git log -1 --format=%h`, because a commit cannot contain its
own hash.

**2. Files changed.**

```
polity/book/src/18-emergency.html            the correction: s17-6, s17-7, s17-12, s17-13
polity/book/18-emergency.html                rebuilt from the source above
polity/book/read.html                        rebuilt, the same text in the reader
polity/work/28/MAINS-MODEL-FROM-CH01C.html   the 1935 model's word label, 250 corrected to 448
tools/check_current_affairs.py               new: the 17 fields of ruling 8.1 and four rules
tools/check_links.py                         new: the 12 fields of ruling 8.2 and five rules
tools/fixtures/current-affairs-clean.html    new: one block, clean, the passing half
tools/fixtures/current-affairs-broken.html   new: seven blocks, seven faults
tools/fixtures/links-clean.html              new: one block, clean, the passing half
tools/fixtures/links-broken.html             new: nine blocks, nine faults
polity/audit/REPORT-ITEM1-01.md              this file
polity/audit/QUESTIONS-ITEM1-01.md           five questions, two of them blocking
```

**3. Findings closed by id.** **CA-03, P0, closed**, on all three of its lines: the false sentence at
`s17-12` is deleted and not softened; the main lesson is written at `s17-6`; the Bommai consequence is
written at `s17-7`. Its fourth line, that the digest summarises the live status, is **not closed here**:
there is no Appendix A on this branch, and the digest row is R9's work (see section 6).

The two gates CA-01 and CA-02 prepared are built here as `check_current_affairs.py`, which holds
`REVIEW_BY` by volatility and the expired row, and `check_links.py`, which holds the target and the
reason. Neither has a block to check yet, by design, and each says so instead of reporting a pass.

**4. Commands and exit codes.** Every line below is the command and the exit code the process returned.
No exit code is taken from a pipe.

```
python3 tools/station_words.py 18-emergency                                       exit 0
python3 tools/check_current_affairs.py                                            exit 0
python3 tools/check_current_affairs.py --page tools/fixtures/current-affairs-clean.html   exit 0
python3 tools/check_current_affairs.py --page tools/fixtures/current-affairs-broken.html  exit 1
python3 tools/check_current_affairs.py --selftest                                 exit 0
python3 tools/check_links.py                                                      exit 0
python3 tools/check_links.py --page tools/fixtures/links-clean.html               exit 0
python3 tools/check_links.py --page tools/fixtures/links-broken.html              exit 1
python3 tools/check_links.py --selftest                                           exit 0
python3 tools/build_book.py                                                       exit 0
python3 tools/check_render.py                                                     exit 1
python3 tools/check_selfcontained.py                                              exit 0
python3 tools/nodash.py                                                           exit 0
python3 tools/check_fonts.py                                                      exit 0
python3 tools/check_facsimile.py                                                  exit 0
python3 tools/check_numbering.py                                                  exit 0
python3 tools/check_markers.py                                                    exit 0
python3 tools/check_images.py                                                     exit 0
python3 tools/check_plates.py                                                     exit 1
python3 tools/check_plate_context.py                                              exit 0
grep -c Manipur polity/book/src/18-emergency.html                                  exit 0, count 6
grep -c "not seriously raised" polity/book/src/18-emergency.html                   exit 1, count 0
```

`check_render` exits 1 and `check_plates` exits 1 **exactly as before this item**. Both were measured
at `ed371fa` in a separate worktree and the output is identical line for line:

```
at ed371fa   326 of 392 figures under the floor, 71 figure(s) carry a line under 11.00, exit 1
at this item 326 of 392 figures under the floor, 71 figure(s) carry a line under 11.00, exit 1
at ed371fa   FAIL: 0 plate(s) under budget, 14 station(s) without a plate, exit 1
at this item FAIL: 0 plate(s) under budget, 14 station(s) without a plate, exit 1
```

`check_selfcontained` reports 209 failures (ABBREVIATION 96, BARE REFERENCE 23, FIGURE WORDS 90) at
`ed371fa` and 209 of the same three kinds here, exit 0 both times. The new prose adds no abbreviation
that is not expanded: `BJP` is written out as the Bharatiya Janata Party every time it appears.

**5. Station word counts, before and after.** Every number is `python3 tools/station_words.py
18-emergency` on `ed371fa` (left) and on this commit (right).

```
page total      4 135 words          4 502 words       +367
s17-6             469                 608               +139   ceiling 650, 42 words left
s17-7             326                 476               +150   ceiling 650, 174 words left
s17-12            286                 343               +57    ceiling 650, 307 words left
s17-13            307                 331               +24    the admits list now names Manipur
```

`Manipur` on the page, before and after: **0 to 6** occurrences on the source and 6 on the served page,
against a gate of at least 2. No station crossed 650 and no station was split, so no station needed to
split before it took a fact.

**6. Figure count and floor result for the touched pages.** Nothing visual is touched. `18-emergency`
carries the same figures before and after, the book carries 392 figures before and after, and the floor
result is the number quoted in item 4: 326 of 392 under the floor at the 739.0px column, unchanged.
The allowance ledger reads 93 problem(s) under 93 lines, cap 93, so it has not grown and nothing was
retired: `python3 tools/build_book.py` printed `ALLOWED: 93 figure problem(s) under 93 allowance
line(s), cap 93, so the list has 0 left to shrink`, exit 0.

**7. Representation map for visual work.** None, because this item draws nothing and moves no plate. The
two gates built here are text gates over the source tree.

**8. Primary sources opened.** Rule 4 is a source opened for every fact, so this is the list, with what
each one actually gave.

```
PIB Release 2118913, Ministry of Home Affairs, 4 April 2025
  opened in full. Imposition of President's Rule on 13 February 2025; the statutory resolution
  moved in the Rajya Sabha and adopted by that House on 4 April 2025.
The Hindu BusinessLine, PTI, 13 February 2025, "President's rule imposed in Manipur"
  opened. The MHA notification under Article 356 quoted; the Assembly put under suspended
  animation; the proclamation four days after the Chief Minister resigned.
India Today, PTI, 3 April 2025, "Lok Sabha confirms President's Rule in Manipur"
  opened. The Lok Sabha adopted the statutory resolution on the Proclamation of 13 February 2025
  under Article 356(1), by voice vote.
The Statesman, 4 February 2026, "Yumnam Khemchand Singh takes oath as Manipur CM"
  opened. The proclamation under Article 356(2) quoted in full from the Gazette of India
  (Extraordinary): revocation with effect from 4 February 2026. The new Chief Minister sworn in
  the same day. The Commission of Inquiry's report due no later than 20 May 2026.
```

No Wikipedia, no coaching material, no YouTube. No judgment is cited in this item, so no judgment had
to be read at source; `S. R. Bommai` (1994) is already on the page and is not re-argued.

**9. Screenshots at phone and print widths.** **Owed, and the reason is recorded rather than dressed
up.** There is no browser binary in this environment and WeasyPrint fails to import for want of Pango,
which is `Q-R4-01` and the R4 finding, unchanged. What is offered instead: the served page and the
source page are both text, `check_render` measures the page's own rules at 739.0px and 697.2px on every
content page, and no CSS, no font and no figure was touched by this item, so the rendering of the
chapter is byte for byte the rendering R4 accepted apart from prose inside paragraphs.

**10. Remaining gaps and stop conditions.** In section 6 below. The stop is taken here: nothing of
Return 2, R11, R9, R10, the pilots, R5, R6, R7, R12, R8F, R8 or R13 is begun.

## 2. The prose, sentence by sentence

**Deleted at `s17-12`, not softened.** The sentence "...and it is the first period of that length since
1977 in which the question of Article 356 was not seriously raised for a state" is gone from the source
and from the served page; `grep -c "not seriously raised"` returns 0 and exits 1, which is the grep exit
for no match. The paragraph now opens on the fact it can support: no national emergency and no
financial emergency in the period.

**Repaired in the same paragraph.** "Since then the longest and the most recent use of Article 356 has
been that one" was false from 13 February 2025, because Manipur was more recent than Kashmir. It now
reads "Until 2025 the longest and the most recent use of Article 356 was that one", and it points the
reader to `s17-6` for the 2025 proclamation. A false sentence next to a deleted false sentence is the
defect arriving twice, so it is corrected in the same commit.

**Written at `s17-6`, the main lesson (CA-03).** One paragraph, 139 words: the MHA notification of
13 February 2025; the President assuming the functions of the government and the powers of the Governor;
the Assembly under suspended animation rather than dissolved; four days after the Chief Minister
resigned; approval inside the two months, the Lok Sabha on 3 April 2025 by voice vote and the Rajya
Sabha on 4 April 2025; and the revocation by a further proclamation under Article 356(2) with effect
from 4 February 2026.

**Written at `s17-7`, the Bommai consequence (CA-03).** One paragraph, 150 words: the last of the six
propositions is the one the 2025 use tested, because the Assembly was suspended and not dissolved, and
Parliament approved in the first week of April; the members of the suspended House were still in office
when the proclamation was revoked, so the legislature party chose its leader and he was sworn in on
4 February 2026, without a fresh election; and the Commission of Inquiry's report is due by 20 May 2026.

**Written at `s17-12`, window two.** "There has been no proclamation under any of the three articles"
was false from 13 February 2025 and is replaced by the dated fact and its two ends. The closing
sentence of the same paragraph, which said that Article 356 had become "the option that a government
avoids", no longer describes a period in which the article was used, and it is rewritten.

**Added at `s17-13`.** The chapter's own list of what is marked as coming from outside the shelf now
names the Manipur proclamation, because a page that marks a fact with `‡` and does not list it is
marking nothing.

No prose was cut to make room. The gloss rule is untouched: no bracket, place, person or abbreviation
left the page, and no fact lost its home.

## 3. The two gates, and what each one actually tests

`tools/check_current_affairs.py`, ruling 8.1. Seventeen fields, each required and each non-empty; `ID`
as `CA-nnnn`; `KIND` from the ruling's eleven and `STATUS` from its seven; `CROSS_SUBJECT` from the six;
`SUBJECT_HOME` and every secondary home resolved against the `h2` ids of the source tree; `DIGEST_HOME`
confined to `sA-0` to `sA-2`; `OLDER_CONTEXT_LINK` either `L-nnnn` or the word `none`; `SOURCE` naming a
body, a year and a page or paragraph, or saying `to verify`; `WHY_IT_CHANGES` at eight words or more,
because a block without it is deleted rather than fixed; `LATER_STATUS` for a judgment. Four rules that
a field list cannot express: **`WINDOW` is derived from the date** and a block that prints a window
other than the derived one fails, window A being 2020 to 2023 and window B 2024 to the as-of date;
**an expired `REVIEW_BY` fails**, and a review date beyond the cycle fails, the cycle being 120 days for
a Bill or a pending reference, 90 for a person in office through an election, and 365 otherwise;
**a Bill never uses held language**; **a referred question is never printed as decided**.

`tools/check_links.py`, ruling 8.2. Twelve fields; `ID` as `L-nnnn`; `FROM` and `TO` as
`page.html#station` resolved against the tree, so a renamed station is a finding and not a warning;
`RELATION` from the eight and no others; `CLAIM` of 25 to 40 words and one sentence, with a claim that
opens "see also" failing on its own name; `RESTATED_IN` resolving to an id on the block's own `FROM`
page, so the reader standing there can see the thing the link names; `STATUS` from held, changed or
doubtful; `EXAM_USE` naming GS1 to GS4 or MPPSC; `SOURCE` opened or `to verify`; `REVIEW_BY` inside 120
days where the link rests on a current fact and 365 where it rests on a doctrine; and **a hand
maintained return fails**, because two blocks pointing at each other are the pair the build is supposed
to generate.

**The fixtures.** `tools/fixtures/` holds a clean page and a broken page per tool, both tagged
`data-fixture` in a comment, neither served, neither in the book. The clean pages pass. The broken pages
trip, by name:

```
check_current_affairs.py --selftest
  SELFTEST clean fixture: 1 block(s), 0 finding(s)
  CA-0002 REVIEW EXPIRED   CA-0003 SUBJECT HOME     CA-0004 WINDOW
  CA-0005 BILL LANGUAGE    CA-0006 REFERRED LANGUAGE CA-0007 SOURCE
  CA-0008 MISSING FIELD    exit 0, seven of seven

check_links.py --selftest
  SELFTEST clean fixture: 1 block(s), 0 finding(s)
  L-0202 TARGET   L-0203 BARE SEE ALSO   L-0204 RELATION   L-0205 CLAIM LENGTH
  L-0206 RESTATED IN   L-0207 REVIEW EXPIRED   L-0208 and L-0209 HAND MADE RETURN
  L-0210 MISSING FIELD   exit 0, eight of eight
```

Each broken block carries **one** fault, so a finding names the rule and not the block. The fixtures
resolve against the book's own stations, which means a renamed station makes a fixture fail louder and
never quieter.

**What the gates do not claim.** On this tree both tools find **zero blocks** and exit 0. They print
`no block in the source tree, so nothing was checked (the placement of the blocks is R9)` and `no link
block in the source tree, so nothing was checked (the placement of the blocks is R10)`. A checker that
reported a pass over an empty corpus would be lying, and the ruling forbids a gate that passes by
counting.

## 4. The 1935 model's word count

The auditor's finding was that the model is labelled 250 words and its body measures 448. Measured here
with the tags stripped from `<div class="body">`:

```
python3 tools/... (inline, recorded below)
div.body words = 448
```

which reproduces the auditor's 448 to the word. The repair is the label and not the prose, per ruling
6, D5: the label now reads `15 marks · 448 words measured · a 250 word budget for the hall`, so the two
numbers are named as two different numbers, and a note under the plan table says that the plan is the
hall's 250-word budget while the typed model measures 448, so a candidate copying it verbatim
overshoots by 198 words. The measurement command, run from the repository root:

```
python3 -c "import re;s=open('polity/work/28/MAINS-MODEL-FROM-CH01C.html').read();print(len(re.sub(r'<[^>]+>',' ',re.search(r'<div class=\"body\">(.*?)</div>',s,re.S).group(1)).split()))"
```

## 5. Dashes, ledger, and the build

```
em and en dashes, byte counted on all ten changed or added files   0 on every file
python3 tools/nodash.py                                           no dashes on the served surfaces, exit 0
python3 tools/build_book.py                                       book built, exit 0, allowance 93 of 93
python3 tools/check_images.py                                     7 served, 10 held, 59 retired, exit 0
```

The ledger did not move, so no plate was made and no line was retired. Nothing was added to
`tools/allow-diff.tsv`.

## 6. Remaining gaps, and what the next item may not assume

1. **The digest row is not written.** CA-03's fourth line asks the digest to summarise the live status,
   and Appendix A (`sA-0` to `sA-2`) does not exist on this branch. R9 writes it. Until then the two
   stations teach the facts and nothing summarises them.
2. **The register row for Manipur is not written.** Ruling 9 gives that change to the planner
   (`CA-REGISTER-01.tsv`, a `window` column derived from the date, and the Manipur row at `s17-6` and
   `s17-7`). The register is not on this branch at all, which is `Q-ITEM1-04`.
3. **The Gazette notification itself was not opened**; the proclamation text was read through the
   Statesman's full quotation of it, and the imposition through the MHA notification as quoted by PTI.
   `Q-ITEM1-03` puts the source class on the record. Neither the ruling nor the audit asked for the PDF,
   and rule 4 is met by a source opened and named, but a return that hid the route would be hiding the
   one thing a reader might want to check.
4. **The window labels on the page are the page's own.** `s17-12` calls its halves "window one, 2020 to
   2024" and "window two, 2024 to today", while ruling D3 fixes window A at 2020 to 2023 and window B
   at 2024 to the as-of date. The register's windows and the page's headings are two different things
   and reconciling them is R9's, `Q-ITEM1-02`.
5. **Two numbers on the 1935 model remain, and both belong to later items.** The plan table allots "45 s"
   to the diagram on a 250-word budget, and the auditor's two-diagram requirement at 15 marks conflicts
   with the one diagram this file and the chapter 28 rule now carry. `Q-ITEM1-05`.
6. **The block markup is this implementor's choice.** The ruling fixes the fields and not the tags;
   these two tools read `<article class="ca">` and `<article class="link">` with the fields as `data-`
   attributes, which is the shape the existing fixtures and gates already use. R9 and R10 place blocks
   in that shape unless the answer says otherwise, `Q-ITEM1-01`.
7. **The two gates are not wired into the build**, and must not be: `check_render`, `check_selfcontained`
   and `build_book --check` are the build-time gates, and these are round gates run by hand and quoted
   in the report. Nothing in this item changes `--check`.
8. **`polity/audit/` stays read only** except this report and the questions file.
