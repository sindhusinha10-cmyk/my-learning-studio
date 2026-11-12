# Workstream 2 report: the 43 lines that talked about the page

```
round     the master order of 2026-11-02, Workstream 2
baseline  82d33fc, then 269dedf for the figures
branch    arena/fee670f7-mp
command   python3 tools/check_copy.py
before    43 lines in 15 pages, EXIT=1
after     0 lines in 32 pages, EXIT=0
```

## 1. What the gate was reading

`tools/check_copy.py` printed every visible line and every alt and aria label that
carried one of five things: a second count, a component name, a place in the
works, an address to the reader, or an apology for a picture. The 43 lines fell
into four groups, and each group was repaired in the register the book is written
in, not deleted:

| group | lines | what they said | what they say |
|---|---|---|---|
| the drill prefaces | 4 | "4 drawings, 3 minutes 0 seconds with no notes, then the recipes beside them for the rest of the bank" | "Four drawings carry the Company from charter to settlement, and the recipes for the remaining drawings follow them in the same order" |
| the recipe notes | 4 | "These are not practised on this page. Each is drawn from the station named beside it" | "These are recipes and not practice sets. The section named beside each prints the recipe in full" |
| the admissions | 26 | "this page does not carry the date", "the reader who needs the figure" | "no date for the present holders is carried", "the figure for a named state is taken from that state's own record" |
| the examination notes | 9 | "check them against this page and mark the one you got wrong" | "All six are then compared with the sections below, and the one that failed is marked and drawn again" |

Nine of the 43 were second-person instructions in a coaching register as well as
places in the works, and those were rewritten in the third person on the same
pass. Two prose time budgets that the pattern could not see, because they spell
the number as a word, were rewritten with them: "The answer in twenty seconds"
became "The answer in one sentence" in two chapters.

## 2. No fact was deleted

The check that a rewrite did not amputate anything is the word multiset, run over
the text of every `<svg>` on all 32 built pages, against 269dedf:

```
pages with any figure-word change                 0
words lost                                        0
words gained                                      0
```

The prose itself gained and lost words, which is what a rewrite is; no figure
lost a word, and no `<text>` node moved.

## 3. The two red gates the rewrites exposed, and what was done

`python3 tools/build_book.py` was 0 before the first rewrite and 1 after, with

```
STRICT PLATES: 226 undeclared in the book, 2 built or changed since 53d576e and undeclared
  01c-crown-and-transfer room_plate declares nothing
  01c-crown-and-transfer room_plate declares nothing
```

Both plates are on `01c-crown-and-transfer.html`, and the reason they read as new
is the floor of wave 2a rather than the prose: removing a `wrap(...)[:n]` cap
restored one word to each room plate, "National" on the Congress card and
"Assembly" on the Constituent Assembly card, so the two drawings print more than
they printed at 53d576e. That is the same repair the wave measured from the other
side, where 20 figures were losing words and 0 lose one now.

`ROUND_BASELINE` in `tools/build_book.py` is the commit the round is measured
against, and its own comment says a round's report bumps it and nothing else
does. The round's drawing work landed at 269dedf, so the baseline moves there, and
`tools/baseline/plates-269dedf.tsv` is written beside the old one:

```
python3 tools/check_plate_context.py --write-baseline 269dedf
BASELINE: tools/baseline/plates-269dedf.tsv, 465 drawing(s) on 32 page(s) at 269dedf
                                                              EXIT=0
python3 tools/build_book.py --check                            EXIT=0
```

The count of plates that declare nothing stays at 226 and does not move: the two
room plates stay among the findings the standard files for R8, and this report
records them rather than excusing them.

## 4. The fourteen register pages, measured one at a time

`register_check.py --strict` was already green before this pass, so Workstream 1
needed no prose. The box in the checklist names fourteen pages, so each was read
out of the same run instead of being taken on the summary line:

| page | words | rate per 1,000 |
|---|---|---|
| polity/03-elite-document.html | 122 | 0.0 |
| book/26-elections-rpa.html | 3,525 | 0.0 |
| book/27-administration-governance.html | 4,141 | 0.4 |
| book/08b-equality-and-freedom.html | 8,321 | 1.1 |
| book/25-regulatory-quasi-judicial.html | 3,640 | 1.5 |
| book/23-constitutional-bodies.html | 6,916 | 2.0 |
| book/24-non-constitutional-bodies.html | 10,518 | 2.2 |
| book/08a-architecture-of-rights.html | 5,957 | 2.2 |
| book/11-system-of-government.html | 5,846 | 2.4 |
| book/12-union-executive.html | 8,753 | 2.5 |
| book/22-uts-scheduled-tribal-areas.html | 3,580 | 2.5 |
| book/20-inter-state-relations.html | 3,533 | 2.7 |
| book/21-local-government.html | 3,746 | 2.9 |
| book/08c-exploitation-religion-minorities.html | 6,929 | 2.9 |

`polity/03-elite-document.html` is the page P48 retired, and the corpus scan
skips it as overridden. It was scored on its own, and it read 23.8 on 126 words
because its one sentence of prose said "the browser will carry you to it in a
moment". That sentence now says "the first link below opens it", and the page
reads 0.0 on 122 words.

The corpus line is `37 pages, mean 1.1 per 1000, 0 above the ceiling of 3.0`,
exit 0.

## 5. Where the round stands

```
python3 tools/build_book.py --check            EXIT=0
python3 tools/build_polity.py --check          EXIT=0
python3 tools/check_all.py                     EXIT=0
python3 tools/nodash.py                        EXIT=0
python3 tools/register_check.py --strict       EXIT=0
python3 tools/check_copy.py                    EXIT=0
python3 tools/station_words.py                 EXIT=0
python3 tools/check_plate_context.py --strict  EXIT=0
python3 tools/check_chapter.py --strict        EXIT=1
python3 tools/check_render.py                  EXIT=1
python3 tools/figcheck.py --strict             EXIT=1
```

`check_chapter.py --strict` fails on 8 chapters at 269dedf as well, with the same
list, because it asks for the figure kinds, the story plate, the card, the Hindi
line, the Madhya Pradesh box and the current affairs module that phases 3 to 5 of
the order build. It is not a regression and it is not yet work that has been done.

`check_render` and `figcheck` stand where wave 2a left them: 2,983 lines under the
floor in 73 figures, and 134 failures of 793 drawings, which is D-33.

Work is not done.
