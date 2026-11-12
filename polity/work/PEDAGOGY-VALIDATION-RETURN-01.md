# Pedagogy validation: the six field chain and the six question recall

Date: 22 October 2026. Implementor 1, Polity only.
Directive: `prompts/agent-directives/IMPLEMENTOR-1-POLITY-VALIDATION-PROMPT.md`, read from `origin/main` because it is not carried on this branch.

## What was built

Every one of the 42 chapter pages in `polity/book/src/` now carries two blocks, and no page carries either block twice.

| Block | Where it sits | Shape |
|---|---|---|
| The six field chain | inside `div.chapopen`, immediately after `div.settles` | a table with exactly six rows: Demand, Actor, Forum, Instrument, Outcome, Gap |
| The retrieval check | at the end of the page | exactly six questions, three factual and three analytical, followed by a six row answer table |

The blocks are written by `tools/build_pedagogy.py` from the records in `polity/work/pedagogy/`. There are three record files, `01-first.json`, `02-second.json` and `03-third.json`, holding 42 records, 252 questions and about 19,300 words of authored text. The builder is idempotent: it strips its own previous output by the `data-causal="6"` and `data-recall="6"` attributes before writing, so a second run rewrites and does not duplicate.

    python3 tools/build_pedagogy.py            # write the blocks
    python3 tools/build_pedagogy.py --check    # list pages with no record
    python3 tools/build_pedagogy.py --verify   # confirm one of each on every page

`--verify` reports **42 of 42 page(s) carry a six field chain and a six question recall**.

## The four tasks of the directive

1. **The six field chain, chapters 01a to 42.** Done on all 42 pages. Every Gap field is written, names what was refused and when the refusal resurfaced, and is a paragraph rather than a phrase. The shortest Gap field runs to 34 words and the longest to 82. The chain is the argument the sections then evidence, and the Gap is the part an answer is marked on.
2. **Six retrieval checks per chapter, at the end of the module.** Done. Three factual questions, where a date, a number, a clause or a case is the answer, and three analytical questions, where the answer is a relation between two things. Every answer names the section it comes from.
3. **Zero em dashes and zero en dashes.** The served surfaces are clean. See the audit below.
4. **`python -m unittest discover -s polity/work/tests`.** The directory did not exist on this branch and the command failed with `ImportError: Start directory is not importable`. A test suite has now been written for this layer, so the command runs and passes: **12 tests, OK**.

## What the cross check caught

The first draft of the blocks was written from notes and then every claim was checked against the page it belongs to. Twelve claims were wrong or too loose, and all were corrected before the blocks were built. The list is printed because it is a warning about how this kind of layer fails.

| Page | The claim as first drafted | The page |
|---|---|---|
| 16 supreme court | sanctioned strength 34 | 38, the Chief Justice and 37 others, raised from 34 by Act 14 of 2026 |
| 23 constitutional bodies | the 2023 Act selects on a committee of the Prime Minister, the Leader of the Opposition and a Cabinet Minister | the Court's committee of March 2023 was the Prime Minister, the Leader of the Opposition and the Chief Justice; the Act of December 2023 put a Cabinet Minister nominated by the Prime Minister in the place of the Chief Justice |
| 24 non constitutional bodies | the Lokpal's exclusions | the Lokpal's five clocks and the Prime Minister's exception, which is what the page prints |
| 25 regulatory quasi judicial | the Tribunals Reforms Act replaced earlier statutes | the Court struck the 2021 provisions down and Parliament re-enacted the same design in the Tribunals Reforms Act, 2021 |
| 26 elections | the bond judgment struck down disclosure amendments in two statutes | `SBI v. ADR`, 2024: the scheme was struck down under Article 19(1)(a) and disclosure was restored |
| 27 administration | the guarantee statute as an example | the Madhya Pradesh Public Service Guarantee Act, 2010, enacted on 18 August 2010, the first State law to give a service a deadline |
| 28a prelims bank | one hundred questions carrying two hundred marks | the bank holds 30 items; one hundred seconds an item; the time budget is worked for a paper of a hundred items |
| 28b UPSC track | statement, match list and assertion formats | the four instruction words, the limb rule, the four line form of a solution, and twelve Union questions placed on chapters |
| 28c MPPSC track | a general note on State layers | the State vocabulary, Item P-M-001 on Article 243I, and the three tiers under three State laws |
| 28d mocks | a diagnosis by knowledge, time and decision | twelve items in forty minutes, two marks for a right answer and two thirds off for a wrong one, four missed items as the list for the week |
| 29c models | three mark bands | two bands: 120 to 160 words for ten marks and 200 to 260 for fifteen |
| 29e ledger | a check list of my own devising | the six checks of section 28.9, which are the six parts of the marking, with the current affairs window of two items |

Two further corrections were made in the historical chapters. In 08b the question asked which amendment inserted Articles 15(4) and 16(4); 16(4) was in the original Constitution, and the question now asks about 15(4), with the four enabling clauses and their four decades. In 03b the answer to the charge of haste now gives the clock the page gives, two years and eleven months, eleven sessions and 165 days.

## The dash audit

| Surface | Files | Em and en dashes |
|---|---|---|
| `polity/book/src/*.html` | 42 | 0 |
| `polity/book/*.html` | 44 | 0 |
| `polity/work/pedagogy/*.json` | 3 | 0 |
| `tools/*.py` and `polity/work` reports and notes | 54 cleaned | 0 |
| `polity/work/archive/` and `polity/work/quarantine/` | 7 | 410, reported and not touched |

The last row is a decision and it is stated rather than hidden. The archive and quarantine trees hold superseded copies of pages, kept as the record of what was replaced. Rewriting them would alter the record, so they are counted here and left as they stand. Nothing on a served surface carries a dash, and `python3 tools/nodash.py` reports **no dashes on the served surfaces**.

The 54 other files were cleaned mechanically, one dash at a time, and every Python file still compiles. One casualty of the mechanical pass is worth recording: an en dash inside the word non cooperation in a plate label in `tools/sheets_ch01.py` became a hyphen, and the plate guard rejected it, because a plate label may not carry a dash. The label now reads non cooperation.

## The register instrument

Adding 42 chains and 252 questions changed what the register gate measures, because six questions per page are six question marks per page. The gate does not fail on this, but it stopped being a measure of the chapter's voice.

`tools/register_check.py` now masks two things before scoring, on the same principle that already excluded the question bank: the six field chain, which is a table of fields and not prose, and the retrieval check, which is six questions by design. The mask is applied at the top of `prose_of` and not lower down, because the quote stripping regexes rewrite `class="recall"` into `QUOTED` and destroy the attribute before a late mask can see it. That ordering was the bug in the first attempt at the fix.

The effect: mean rate 1.9 per thousand before the pedagogy layer, 4.6 with the layer scored as prose, and **1.5 with the apparatus masked**, with 4 pages above the ceiling of 3.0 against 12 before. The four are 12 union executive at 4.1, 29c mains models at 3.3, 16 supreme court at 3.2 and 08c at 3.2, and their offenders are coaching vocabulary and rhetorical links in the chapter's own text, which is a chapter problem and not an apparatus problem.

## Verification run

    python3 tools/build_pedagogy.py --verify   42 of 42
    python3 tools/build_book.py                book built
    python3 tools/build_polity.py --check      0 page(s)
    python3 tools/nodash.py                    no dashes on the served surfaces
    python3 tools/check_copy.py                42 file(s) scanned, 0 line(s) that talk about the page
    python3 -m unittest discover -s polity/work/tests   12 tests, OK
    GATE_DATE=2026-11-08 bash tools/run_all_gates.sh --no-write   GREEN, twelve of twelve

## What is not claimed

This is the pedagogy layer. It does not claim that any chapter is finished, that any chain is beyond argument, or that the book is certified. The Gap fields are arguments and a reviewer may disagree with one; the record is in `polity/work/pedagogy/` so that a disagreement can be answered by editing one record and rebuilding, rather than by hunting through 42 pages.

Two things in the directive remain as reported blockers rather than as completed work. The dossier at `polity/research/04-complete-polity-current-affairs-and-case-law-2024-2026.md` is on `origin/main` and not on this branch, so its statutory and case law entries were used as leads and checked against the pages, and nothing from it was written into a chain that a page does not already carry. The chapter 28d withheld key was not touched; its own Questions station already existed and the recall block was appended after it.
