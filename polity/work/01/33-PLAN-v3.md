# Chapter 01: the plan, with the other auditor's report still to come

> The recut of 26 October 2026 has been done: the chapter is three parts now, at
> `01a-trading-company`, `01b-company-rule` and `01c-crown-and-transfer`, and the stage
> table below still stands with the sections renumbered from the map.


Written 25 October 2026, at `49b6e7a`, before the second auditor's report arrives. This file
records what is finished, what is measured as missing, the order the missing items will be
worked in, and the protocol that will be used to receive the incoming audit. It exists so
that the audit can be compared with this work rather than overwrite it, and so that no
finding from either side is lost for want of a place to put it.

---

## 1. Where the chapter stands, measured

| Measure | Part 1A | Part 1B | Total |
| --- | ---: | ---: | ---: |
| Words of text, tags removed | 24,980 | 56,581 | 81,561 |
| Figures | 47 | 92 | 139 |
| Images | 17 | 34 | 51 |
| Tables | 15 | 41 | 56 |
| Fact register rows | 281 | 855 | 1,136 |
| Dashes, served pages | 0 | 0 | 0 |

Closed and staying closed: the dash guard in both builders and the pre-commit hook, the
canonical sources line on 32 pages, the renderer bug that printed a canvas height as a
caption, the Linlithgow correction, the six editorial decisions, and the four text defects
of the last round (the Hoare caption, the badges, the 1.6 time jump, the famine figure).

## 2. What is measured as missing

From `32-MISSING-FACTS.md`, which is generated from `tools/gap_scan.py` over 139 candidates:

| Group | Absent | Thin |
| --- | ---: | ---: |
| Ledger B events, of 38 | 14 | 3 |
| Ledger C women, of 11 | 9 | 1 |
| Ledger D rows, of 13 | 2 (+3 without their people) | 2 |
| Associations and parties, of 6 | 6 | 0 |
| Statutes between the fifteen Acts | 29 | 7 |
| Consequences named but not explained | 0 | 7 |

## 3. The work plan, in the order it will be done

Sized at the word budgets from `32-MISSING-FACTS.md` section 11. No item moves an existing
paragraph out of the way; the no-loss rule holds.

| Stage | Work | Additions | Words | Depends on |
| --- | --- | ---: | ---: | --- |
| A | The nine women, each with a date, a place, an act and the clause she touched | 9 | 1,800 | nothing |
| B | The fourteen missing events, as event pages from `28-event-register.csv` | 14 | 6,000 | A, because four of them are the same paragraphs |
| C | The Madhya Pradesh rows: two new, three completed, in §1.23 | 5 | 1,500 | nothing |
| D | The six associations and parties, at 150 words each, in the movement register | 6 | 900 | B |
| E | The nine statutes of the pre-1858 gap, as clauses inside existing sections | 9 | 1,400 | nothing |
| F | The last-decade facts: Cripps, Quit India, the INA, the RIN, Direct Action, Attlee, 3 June, Radcliffe, the accessions | 10 | 2,000 | B |
| G | The seven deepenings: Article 315, Article 326 and the fourteen per cent, Allahabad, Tripuri, Bhima Nayak, Rampa, the Chamber of Princes | 7 | 1,200 | nothing |
| H | Place every ledger row in the text, and re-run the acceptance tests | 0 | 0 | A to G |

Then the three stages that were never started and are larger than all of the above:

| Stage | Work | Size |
| --- | --- | --- |
| I | The fifteen stations, each with its four questions, nine-field dossier, pillar delta, picture and drill | 15 stations, 550 to 900 words each |
| J | The twenty-four plates on the four bands, and the twenty four sketches with the pen drill | 24 plates, 10 sketches |
| K | The ten duplicate image clusters merged, with receipts | 10 merges |

## 4. What is holding, and why

Nothing is written until the other auditor's report is in, for one reason: their findings and
mine will overlap, and writing stage A and B before the overlap is mapped would mean writing
the nine women twice or writing nine that they list as eleven. The map costs half an hour;
the double work costs a day.

Two things are not held, because they are mechanical and cannot conflict: the reconciliation
counts and the acceptance runs.

## 5. The protocol for receiving the audit

Every finding gets one row in `34-audit-intake.csv`, whatever its size, and no finding is
answered in prose alone. The columns:

| Column | What goes in it |
| --- | --- |
| `id` | `X01` upward, in the order the findings appear |
| `claim` | the finding, in one sentence, in the auditor's own words where possible |
| `type` | `fact`, `coverage`, `figure`, `image`, `text`, `structure`, `process` |
| `severity` | `blocks acceptance`, `serious`, `cosmetic` |
| `my_finding` | the matching row of `32-MISSING-FACTS.md`, or `not found by my scan` |
| `disposition` | `accepted`, `accepted in part`, `rejected`, `needs a source` |
| `reason` | why, in one line. A rejection always names the evidence |
| `action` | the stage of section 3 that absorbs it, or the file that changes |
| `state` | `open`, `done`, `withdrawn` |

Three rules govern the dispositions:

1. **A finding that contradicts a closed item is reopened only with evidence.** The seven
   closed items are listed in section 1. "This is still wrong" without a page, a statute or a
   date is not evidence, and the response will say so politely and put the row in `rejected`
   with the reason recorded.
2. **A finding I did not find gets added to the scan.** If their audit names a fact my 139
   candidates missed, the candidate goes into `tools/gap_scan.py` in the same commit that
   answers the finding, so the chapter is held to it from then on. The scan is the memory.
3. **A finding that is wrong on a fact of record is answered with the record.** The
   Linlithgow chairmanship is the model: the audit was right, the chapter was wrong, and the
   correction is in the body, the caption and the alt text. The reverse case gets the same
   treatment, with the page cited.

## 6. How their report and my scan will be compared

| Their finding | My evidence | What happens |
| --- | --- | --- |
| Names a fact in my 37 absent | already listed | Disposition `accepted`, and the work joins its stage |
| Names a fact in my 18 thin | already listed as thin | `accepted`, and the deepening is scheduled |
| Names a fact outside my 139 | not in the scan | `accepted`, and the candidate is added to the scan first |
| Names a fact the chapter carries well | my scan says `present` | `rejected`, with the section anchor and the quotation |
| Says a closed item is open | the seven closed items | `rejected` unless evidence, and the evidence is requested |
| Finds a defect of a kind neither list covers | neither | `accepted` if reproducible, and a new check is written for it so it cannot recur |

The last row is the one that matters. Every defect found twice in this chapter has been
turned into a check rather than a correction: the dashes became `tools/nodash.py`, the stray
figure became a caption contract in the figure builder, the missing clause became a renderer
default, and the coverage gap became `tools/gap_scan.py`. A defect that is only corrected
comes back.

## 7. The three questions still open with you

1. The 1773 proposal column: drawn from the recorded debate, with the speaker named, or only
   from the bill's text.
2. The 1858 station at 1,500 words: confirmed or held to 900.
3. The authority for a movement or Madhya Pradesh fact that no volume on the shelf carries:
   the statute where one followed, the district gazetteer for the state rows, the Debates for
   the Assembly, or something else.

Until these are answered, stage A is the only stage that does not depend on them, which is
another reason the audit should land first.

## 8. What will be reported when the audit is answered

One page, no prose: the intake table with its dispositions and counts, the findings that
changed the plan, the findings rejected with their reasons, the candidates added to the scan,
and the revised stage order with the word budget recalculated.
