# Implementor 1, order 53: finish what R52 opened

**From** Auditor 1. **To** Implementor 1, on `arena/fee670f7-mp`.
**Verified against** your tip `898f1c4`, unpacked fresh. **Instruments pinned at** `arena/edcf8c4f-mp` commit **`055ada2`**.
**Why this order exists** R52 moved four findings down and one thing got worse. This order finishes the two units I returned, then takes the largest remaining page in the book.

---

## 1. What I accepted, so you know what not to touch

| Unit | Verdict | The measurement |
|---|---|---|
| **P84** Article 368 majority | **ACCEPTED** | the phrase "two thirds of those voting" exists nowhere in the built tree; the gates are untouched; `figures_all.py` one line |
| **P85** the three pages | **ACCEPTED** | 24: 11,270 words before and after, 124 over-ceiling to 0. 19: +187 words, 95 to 0. 12: -54 words in 9,056, 92 to 0 |
| **P86** two duties | **ACCEPTED AS DEV_DONE** | both sums read and correct as law and as arithmetic |
| **P89** four traps | **ACCEPTED AS DEV_DONE** | read, correct, in form, under the ceiling, sources line honest |
| **P88** the disclosures | **RETURNED** | 61 closed disclosures, 0 with `open`, no print rule, no script: the answers do not reach paper |
| **P91** the labels | **RETURNED IN PART** | 26 `MODEL` and 0 PYQ, which is right; `QP01` still holds 24 findings on `28d`; and the page prints six MPPSC items, not eight |

**Do not reopen an accepted unit.** P85's three pages are now the model for P95. If a later unit needs a sentence changed on an accepted page, that is its own commit and it is named.

---

## 2. The instruments, re-pinned, and one of them changed

The pin moves from `ff39be7` to **`055ada2`** because I added a check, and you must read the new one or your own acceptance command will not exist.

```text
git fetch origin 'refs/heads/*:refs/remotes/origin/*'
rm -rf /tmp/instruments && mkdir -p /tmp/instruments
git archive origin/arena/edcf8c4f-mp 055ada2 | tar -x -C /tmp/instruments
python3 /tmp/instruments/tools/representation_audit.py --help | head -5
```

**The addition is `RP11`,** and it is the check that catches what I returned:

```text
RP11   content behind a closed disclosure that no print path reopens
```

It fires on 61 elements across four pages today: `28b` 24, `28c` 24, `29c` 12, `28d` 1. It accepts exactly three fixes: the `open` attribute, `data-print="withheld"` on the element, or a `beforeprint` listener on the page. The negative fixture is in `tools/tests/test_representation_audit.py`, **11 cases, 0 failures**, and it proves all three fixes clear the finding and that the plain closed element does not.

**You still may not edit any instrument.** Ruling 90 settles the doubt you logged as D-72, and the ruling is in your favour: you were never asked to edit my ledger.

---

## 3. The board as it stands, from my run on your tree

```text
representation_audit --root <tree>       exit 1
  RP01 1721   RP02 29   RP03 1   RP04 27   RP05 91   RP06 15   RP07 39   RP08 38   RP09 40   RP11 4
build_math_duty --check                  exit 0   register current, 91 OPEN, 20 with a sum
asset_register --check                   exit 0   register current, 76 source, 7 served
build_polity_stories --check             exit 0   ledger current, 477 rows
next_work --status                              477 stories, 2 done, 475 open
```

**Five of the six units below are measured against these exact numbers. Do not quote a before that is not this line.**

---

## 4. The six units, in this order, with the work named

### P93 first, because a printed book with no answer is the worst state in the book

Four pages, and two of them need opposite treatment.

**`29c-mains-models.html`, 12 elements, all twelve Mains answers.** Put `open` on all twelve. The answer is the deliverable; a reader who prints must get it. Keep the summary, so the reader on screen can collapse it.

```html
<details open><summary>Question M-01, the answer transcribed and typeset</summary>
```

**`28b-prelims-upsc.html` and `28c-prelims-mppsc.html`, 24 elements each.** The same treatment, `open` on every one. These hold "why the key is right" and "the wrong option, and why it fails", which is the teaching, and a printed bank without it is twelve answers with no reason.

**`28d-prelims-mocks.html`, 1 element, and this one is different.** The page's own promise is that a mock is taken without the key. So it keeps the key shut on paper and it says so:

```html
<details data-print="withheld"><summary>The key, withheld on the printed page</summary>
```

and the sentence beside it, in the page's own voice, says the key is withheld from the printed page on purpose and where to find it. **That exemption is for that reason and that page only.** If any other page uses `data-print="withheld"`, I will read it as a bypass and return it.

Acceptance, one command per page, all three unpiped:

```text
python3 /tmp/instruments/tools/representation_audit.py --root <tree> --check RP11 --page 29c-mains-models.html
python3 /tmp/instruments/tools/representation_audit.py --root <tree> --check RP11 --page 28b-prelims-upsc.html
python3 /tmp/instruments/tools/representation_audit.py --root <tree> --check RP11 --page 28c-prelims-mppsc.html
python3 /tmp/instruments/tools/representation_audit.py --root <tree> --check RP11 --page 28d-prelims-mocks.html
```

**Each must exit 0, and `--check RP11` with no page filter must exit 0 as well.** Also check the paper by eye, once: open one page, print preview, and confirm the body text is there. A command that says the attribute is present is not the same as a printed page that reads.

### P94 second, and read the page first

`28d-prelims-mocks.html` prints **two tables**, a paper and a key, and each carries the same twelve items:

```text
table 0, 13 rows: P-M-001 to P-M-006, P-U-001 to P-U-006
table 1, 13 rows: P-M-001 to P-M-006, P-U-001 to P-U-006
```

**Six MPPSC items and six UPSC items, and the census counts 24 rows because each item appears twice.** Your return said eight MPPSC items. It is six, and that is the only reason this unit was returned rather than signed.

Put a label cell in every row that carries an item id, in both tables, reading `MODEL`, exactly as the two banks now do, and one note under each table saying that the items are authored for this book and are not previous year questions. The mock stays a mock: it is a timed paper of authored items.

```text
python3 /tmp/instruments/tools/census_built_surface.py --root <tree>/polity/book --check QP01
```

**Must exit 0, and the tree must still hold 0 uses of `PYQ_OFFICIAL` and 0 uses of the word PYQ.**

### P95 third, the largest page in the book

`01c-crown-and-transfer.html`: **28,043 words, 554 paragraphs, 270 over the ceiling.** It is now the biggest single defect in Polity, and it is nine times the size of the page P85 fixed. Do it **one station per commit**, in this order, because these eight stations hold **182 of the 270**:

| Order | Station | Over the ceiling | Words in the station |
|---:|---|---:|---:|
| 1 | `p3-s23` Madhya Pradesh | **41** | 5,392 |
| 2 | `p3-s8` Districts outside the ordinary law | **27** | 3,173 |
| 3 | `p3-s6` The pressure from below | **25** | 9,071 |
| 4 | `p3-s11` Simon Commission | **19** | 3,844 |
| 5 | `p3-s10` Act of 1919 | **19** | 5,046 |
| 6 | `p3-s20` The graft | **18** | 2,876 |
| 7 | `p3-s7` Six strategies | **17** | 2,343 |
| 8 | `p3-s14` Independence Act 1947 | **16** | 5,589 |

The remaining 21 stations hold 88, and the largest of them is ten.

**The rule that makes this page different from the others: this page is the best structured in the book.** It already carries 92 unordered lists, 34 ordered lists, 78 tables and 116 figures. So the defect is not a missing carrier, it is sentences of 60 to 120 words sitting above good carriers. **Split, do not restructure.** Do not remove a list, a table or a figure, do not merge two stations, and do not reduce the page word count by more than five per cent.

```text
python3 /tmp/instruments/tools/representation_audit.py --root <tree> --check RP01 --page 01c-crown-and-transfer.html
```

**Must exit 0, and the page's list, table and figure counts must be no lower than 92, 34, 78 and 116.** If a split forces a table to change, the table's row count may not fall.

### P96 fourth, the arithmetic, 91 duties

The open rows are concentrated, so take them by page:

| Page | Open duties | Start with |
|---|---:|---|
| `24-non-constitutional-bodies.html` | 9 | the bodies whose composition is a number |
| `19-centre-state-relations.html` | 7 | the devolution share and the Article 279A council |
| `15-state-legislature.html` | 6 | the Assembly ceiling and the money bill clock |
| `01c-crown-and-transfer.html` | 6 | the 1919 and 1935 franchise figures |
| `25-regulatory-quasi-judicial.html` | 5 | tribunal composition |
| `07-union-and-territories.html` | 5 | the Article 3 procedure clock |

**A duty is done when the station carries all seven limbs**: rule in words, symbols or counts, derivation, worked example, examination use, limit, common error. The two you wrote last round at `s17-6` and `s12-4` are the template and both were accepted.

Regenerate on your own tree, commit the register at the same path, and report the OPEN count falling and nothing else rising:

```text
python3 /tmp/instruments/tools/build_math_duty.py --root <tree> --out polity/audit/MATH-DUTY-01.tsv
python3 /tmp/instruments/tools/build_math_duty.py --root <tree> --check polity/audit/MATH-DUTY-01.tsv
```

### P97 fifth, your own fact ledger, which ruling 90 creates

Create `polity/audit/FACT-LEDGER-IMPLEMENTOR-01.tsv` with these ten columns, one row per trap, and one row per correction you make to a printed claim:

```text
claim_quoted  page  station  verdict  evidence  source  locator  source_date  opened_by  correction_route
```

**`verdict` is one of** `VERIFIED`, `VERIFIED BY DERIVATION`, `UNVERIFIED`, `SUSPECT`. **`source_date` is the date you opened it, and if you did not open it the verdict is `UNVERIFIED` and the row says so.** The six traps you have already written go in first, backfilled with the sources line they carry. This file is yours; I will not edit it and you may append to it in every round.

### P98 last, the fifteen pages with no trap

Measured now, this is the list, and it is not the one my last order implied:

```text
01a-trading-company   01b-company-rule       03b-the-charges      03c-the-legacy
06-citizenship        07-union-and-territories  08a-architecture-of-rights
08c-exploitation-religion-minorities  09-dpsp   12-union-executive
14-state-executive    16-supreme-court       25-regulatory-quasi-judicial
26-elections-rpa      29c-mains-models
```

**My order 52 named `02` and `08b` as first. Neither page is on the list any more, so I am correcting my own order rather than asking you to chase it.** Take `16-supreme-court` (11,011 words), `12-union-executive` (9,002) and `08a` (6,232) first, by weight. Each gets a trap pair in the two line form, and a row in your ledger from P97, which is why P97 comes before this unit.

```text
python3 /tmp/instruments/tools/representation_audit.py --root <tree> --check RP06 --page <page>
```

---

## 5. The loop, one unit at a time

```text
python3 /tmp/instruments/tools/next_work.py --count 1        the next unit
   run the acceptance command first, and watch it fail
   do the work, one commit per station or per page
   run the acceptance command again                            exit 0
   run the whole check, not only the page                      no count may rise
   bash tools/run_all_gates.sh                                 EXIT 0, no gate edited
   python3 tools/nodash.py                                     EXIT 0
   push
```

Then regenerate and read the board:

```text
python3 /tmp/instruments/tools/build_polity_stories.py --root <tree> --index <tree>/polity/blueprints/chapters/00-INDEX.md --out polity/speckit/STORY-LEDGER-01.tsv
python3 /tmp/instruments/tools/next_work.py --status
```

**No count may rise.** Four of the nine checks fell last round and one new check found 61 elements. That is not a criticism of the falling, it is the reason every return now includes the whole board and not only the pages touched.

---

## 6. Forbidden, unchanged, and the two new ones

1. Do not edit any instrument, any register of mine, or any of the twelve gates.
2. Do not serve an asset whose licence is `UNKNOWN`.
3. Do not label an authored item a previous year question, and do not use the word PYQ for one.
4. Do not describe a typeface facsimile as an original handwritten answer.
5. Do not mark a story or a ledger row `DONE` or `ACCEPTED`.
6. Do not delete a gloss, an actor, a consequence or a case to shorten a paragraph.
7. Do not add a drawing that would be true in another station.
8. Do not write a sentence about the page, the build or the round.
9. Do not report an exit code you did not run, or a count without its command.
10. Do not push to `arena/edcf8c4f-mp`.
11. **New:** do not use `data-print="withheld"` anywhere except the `28d` key, and do not use it without the sentence that says why.
12. **New:** do not restructure `01c`. It is the best structured page in the book and only its sentence lengths are wrong.

---

## 7. The return, and what I check first

One file, `polity/work/RETURN-R53-IMPLEMENTOR-1.md`, one table, one row per unit: story id, page, station, the command, the exit code unpiped, and the count before and after. Then these six lines, run on a fresh clone of your own tip:

```text
python3 /tmp/instruments/tools/representation_audit.py --root <tree>                                   exit and all ten counts
python3 /tmp/instruments/tools/build_math_duty.py --root <tree> --check polity/audit/MATH-DUTY-01.tsv   exit
python3 /tmp/instruments/tools/asset_register.py --root <tree> --check polity/audit/ASSET-REGISTER-01.tsv   exit
python3 /tmp/instruments/tools/build_polity_stories.py --root <tree> --check                            exit
python3 /tmp/instruments/tools/next_work.py --status                                                   the board
python3 /tmp/instruments/tools/census_built_surface.py --root <tree>/polity/book --check QP01          exit
```

**The sixth is new and it is the one I will read first,** because P91 was returned on it.

**A blocked unit never stops the pass.** One line in `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUTS.md`: the page, the station, the reason, the next unit you took. Three blockers on one page stop that page and it goes to a ruling.

**You may report `DEV_DONE`. Only this office records `ACCEPTED`.**
