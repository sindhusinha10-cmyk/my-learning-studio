# R4 report: the handwritten page, settled on one proof sheet

```
round                     R4, the facsimile proof
baseline this round starts from   3e25bbb   (R3 closed, REPORT-R3-09.md)
commit this report measures       the commit that carries it
planner read for this round       1da5b68, polity/blueprints/rounds/R4-facsimile.md
```

Read by `git show`, never merged. The face was not chosen here: `FONT-DECISION-01.md` settles it, and
this round does the wiring, the page and the gates, and answers five questions that a font decision
cannot answer.

**One file was copied from the planner branch by path and not merged:** `polity/assets/fonts/` (two woff2
files, `OFL.txt`, `README.md`) and `polity/research/FONT-DECISION-01.md`, because the round file states
they are already decided and in the repository, and a face cannot be wired from a description of it. The
copy is `git checkout origin/arena/edcf8c4f-mp -- polity/assets/fonts polity/research/FONT-DECISION-01.md`.
The bytes match the decision to the byte: 22,336 Latin, 109,320 Devanagari, `OFL.txt` 4,541.

## 1. The eight lines

**1. Round, files, commit.** R4. One proof sheet, two new checkers, one new stylesheet file, and
**34 built pages carrying two face rules each, 68 URLs in all**; the served pages changed in their
stylesheet only and not in their text or their figures. Commit `git log -1 --format=%h`.

Files written or changed:

```
polity/work/exam/facsimile-proof.html     the proof sheet, not in the book
polity/assets/fonts.css                   the two @font-face rules, token, one home
polity/assets/notes.css                   the facsimile page block, imported by the build
tools/build_book.py                       reads both blocks, substitutes ../assets/
tools/build_polity.py                     substitutes assets/ and inlines the same rules
tools/onepage.py                          carries the faces as data URIs in the export
tools/check_fonts.py                      new: every face URL resolves from its own page
tools/check_facsimile.py                  new: the page is a document, and the seven marks are there
polity/assets/fonts/                      4 files, copied by path from the planner
polity/research/FONT-DECISION-01.md        the decision, copied by path from the planner
polity/book/*.html                        32 pages rebuilt, CSS only, no figure touched
```

**2. The five answers, each in one paragraph.**

1. **Which face, and under what licence.** Kalam Regular 2.001, SIL Open Font License 1.1, self hosted,
   two script subsets, no Reserved Font Name declared. Not re-argued here; the wiring is the work, and
   the trap the decision names is real: a page holding `{{A}}` looks handwritten through the fallback and
   fetches nothing. `check_fonts.py` is written for exactly that, and its selftest proves both halves:
   `SELFTEST good page: 0 finding(s)`, `SELFTEST bad page: 2 finding(s), one dead file and one token`.
2. **Does it survive a phone.** Computed, at the three widths the round names, from the page's own rules:
   the handwriting is 18px at 1200 and 768, and the narrow rule at 420px sets it to **16px**, so at 360
   the smallest type on the page is 16px on a 26px pitch, and the margin note becomes a static block
   instead of an absolutely placed column, so it cannot overlap the answer. This is arithmetic over CSS,
   not a screenshot: **there is no renderer in this build environment** (no browser binary, and
   WeasyPrint installs but fails to import for want of Pango). `Q-R4-01`.
3. **Is it text.** Yes, and the gate insists on it: `PICTURE IN THE PAGE` fails if an `<img>`, `<canvas>`,
   `<iframe>`, `<object>` or `<embed>` appears inside the facsimile, and the proof carries none. The
   answer is 206 words of selectable text in six paragraphs, which the tool counts itself.
4. **Does the diagram sit where the argument turns.** One hand drawn SVG, in the body, after the audit
   sentence and before the counter view, carrying the three mechanisms as its three labels (the purse,
   the yearly statement, the audit outside it). Wobbly paths, uneven arrowheads drawn as paths, labels in
   the handwriting face. No second diagram, because the question is 10 marks.
5. **Do the seven marks read in under a minute.** They are listed under the page with an `<code>` anchor
   for each, and each is on the page as a `data-mark` 1 to 7. Section 4 below gives the location of each
   as the page prints it.

**3. The three widths.** 1200, 768 and 360, measured rather than eyeballed:

```
python3 tools/check_facsimile.py
FACSIMILE: polity/work/exam/facsimile-proof.html, 7 mark(s), 206 word(s) against a budget of 200,
           0 failure line(s)
THE PAGE: text, ruled in CSS, seven marks found, inside the word band
SELFTEST proof: 206 word(s), 7 mark(s), 16px at 360, 0 finding(s)
```

The tool reads the base size from `.facsimile`, and the narrow size from the `@media (max-width:420px)`
rule, and fails the page if the narrow size falls under 16px. **The screenshot at each width is still
owed, because nothing in this container can take one**, and that is `Q-R4-01` rather than a claim.

**4. The seven marks, with the location the page prints.**

| mark | where it is on the proof |
|---|---|
| 1 | the directive underlined in the opening sentence, `turned the purse into a lever`, with the margin note beside it: "turn: show the mechanism, not the list" |
| 2 | the first sentence, which answers the question by naming the three mechanisms rather than the taxes |
| 3 | the diagram, between the audit sentence and the counter view, labelled the purse, the yearly statement, the audit outside it |
| 4 | the years on the examples: 24 July 1860 for the income tax, 1858 for the transfer of government, 1865 for the lapse |
| 5 | the counter view, named before it is answered: "It is argued that the taxes were small" |
| 6 | the conclusion, returning to the directive: "The lever, then, is publication rather than rate" |
| 7 | the corner, bottom right: 206 words and 8 minutes |

**5. The word count, counted by the tool.** The answer is **206 words** against the 200 the book gives a
10 mark answer, inside the five per cent band of 190 to 210, and the corner prints the number the tool
measured rather than an estimate. The older figures in the chapter's own caption (200 words) and this
page (206) differ by six words, which is inside the band and stated here so nobody has to reconcile it.

**6. The two builds, the prefix and the export.**

```
python3 tools/check_fonts.py                                     exit 0
check_fonts.py: 75 page(s) read, 34 carrying a face rule, 68 URL(s), 0 failure(s)
FONTS: every face URL resolves from the page that carries it
```

The book pages are in `polity/book/` and carry `url(../assets/fonts/...)`; a site page beside `assets/`
carries `url(assets/fonts/...)`. Both are proved by running the checker on a page the build produced:

```
python3 tools/check_fonts.py polity/work/exam/facsimile-proof.html   exit 0   two URLs, both ../../assets/
python3 tools/check_fonts.py <a page written by build_polity.page()>  exit 0   two URLs, both assets/
```

The export carries the faces as data URIs, measured, not estimated:

```
python3 tools/onepage.py 19-centre-state-relations /tmp/ch19-export.html
faces: 131656 byte(s) of woff2 carried as base64, 455615 character(s) in the page
```

**131,656 bytes is the whole family, both scripts**, which is the cost the decision predicted. A page
that shows only English carries 22,336 of that on the wire; the export carries both because the reader
who opens one file may open it on a machine with no site and no cache.

**7. Every checker run, exit codes from the process, no run piped.**

```
python3 tools/check_numbering.py                                  exit 0
python3 tools/check_markers.py                                    exit 0
python3 tools/check_render.py                                     exit 1    392 figures, 9769 runs under 11.00
python3 tools/check_render.py --figures                           exit 0
python3 tools/check_annot.py                                      exit 0
python3 tools/check_selfcontained.py                              exit 0
python3 tools/check_images.py                                     exit 0    7 served, 10 held, 59 retired
python3 tools/check_plate_context.py --strict --since 53d576e     exit 0    226 undeclared, 0 this round
python3 tools/check_fonts.py                                      exit 0    68 URLs, 0 failures
python3 tools/check_facsimile.py                                  exit 0    7 marks, 206 words
python3 tools/book_status.py                                      exit 0    32 pages, 387 stations, 229259 words
python3 tools/build_book.py --check                               exit 0    93 allowances of 93
python3 tools/build_book.py --stale                               exit 0    0 pages behind their source
python3 tools/check_polity.py                                     exit 0    39 pages, 771 diagrams
python3 tools/nodash.py                                           exit 0
python3 tools/migrate_allow.py --from 53d576e                     exit 0    93 at the ref, 93 after
python3 tools/check_plates.py                                     exit 1    14 stations without a plate
python3 tools/check_units.py                                      exit 0    19 counts without a base
python3 tools/check_chapter.py                                    exit 0    31 checked, 23 pass, 8 fail
python3 tools/check_keys.py                                       exit 0    0 keyed answers checked
```

**8. What did not happen.** No image, no canvas, no PDF, no generated illustration, and no typed arrow
anywhere on the proof. The proof is not in the served book and the book build never reads `polity/work/`.
No figure rewritten, no allowance line added, no chapter prose edited, no plate built, nothing deleted
from `polity/assets/img`. The book pages changed in their stylesheet only: `build_book.py --check` and
`--stale` exit 0, and `check_render.py` counts the same 392 figures with the same 71 under the drawing's
own units as at `3e25bbb`.

## 2. The page, to the numbers the round file gives

| the round file asks for | the proof |
|---|---|
| cream paper `#fbf8f1` | set on `.facsimile` and checked |
| ruled lines every 26px, 1px, `#d9e2ea` | a `repeating-linear-gradient` at a 26px pitch, checked for the three numbers |
| red margin line at 64px, 1px, `#e0a0a0` | `.marginline` at `left:64px`, 1px, `#e0a0a0` |
| handwriting at 16 to 19px, line height 26px | 18px base, 16px at 360, `line-height:26px` on the block, not inherited |
| ink `#1c2b4a` | the block's colour |
| question on the spine with year, service, paper, marks | marks, service and paper printed; **the year says the book records none**, because chapter 01 records none for this question, and printing a year would be inventing one |
| two or three struck words | two, and one bracketed insertion, both present |
| one arrow into the margin with a note | the arrow is a drawn path and the note is the margin text beside it |
| word count and minutes in the corner | 206 words, 8 minutes |
| page number bottom corner | 1 |

**One honest gap in the table.** The minutes are the proof's own assumption of 25 words a minute, not a
fact from the book, and the mark panel says so on the page itself. `Q-R4-02`.

## 3. The one thing R4 changed outside its own files, and why

The decision says the two `@font-face` rules may sit in `polity/assets/notes.css`. They cannot, and the
reason is mechanical: **the site build links that stylesheet rather than inlining it**, and a `url()` in a
linked sheet resolves against the sheet's own directory, so no build can substitute a token written
there. The rules therefore live in `polity/assets/fonts.css`, which is only ever inlined, and both builds
substitute their own prefix into it. `notes.css` keeps the page block and carries a comment saying where
the faces went and why. This is a deviation from one sentence of the font decision and it is a finding,
not a preference.

## 4. The site build, named rather than hidden

`python3 tools/build_polity.py` exits 1 at this commit and would rewrite 36 files, because the site pages
are behind their own sources for reasons that predate this round (`03-elite-document.html: no manifest
entry` among them). R4 wires the prefix in that build's template and proves the substitution on a page
that template produced, but **does not rebuild the site**, because that would import 36 files of
unrelated drift into a facsimile round. `Q-R4-03`.

## 5. Dash counts

Everything this round wrote carries zero em and zero en dashes, checked per file. One file this round
**edited** carries one, and it is not this round's: `polity/assets/notes.css` line 2,
`POLITY NOTES  -  design system`, the stylesheet's own title comment, present at `3e25bbb` and untouched.
`python3 tools/nodash.py` exits 0, because the gate reads the served surfaces and not a CSS comment, and
the dash stays where it is rather than being edited in a facsimile round.

## 6. Questions

Three of them, in `polity/audit/QUESTIONS-R4-01.md`, one blocking. The blocking one is the missing
renderer: no browser and no working PDF engine in this environment means the three-width proof is
computed from CSS and the screenshots are owed. The other two are the pace behind the corner's minutes
and the site build that cannot be rebuilt in this round without importing 36 files of drift.
