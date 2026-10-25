# Chapter 01: what this round changed, measured

One page. Numbers measured on the tree, not taken from a commit message.

## Done

| Stage | What was done | Evidence |
| --- | --- | --- |
| 1. Fact register | 1,136 rows extracted mechanically from the two served pages, every row found again on its page | `20-fact-register.csv`; `fact_register.py --check` reports 0 not found |
| 1. Receipts | seven receipts, including the two moved tables, the famine rewrite, the caption correction and the three orphaned files | `21-merge-receipts.md` |
| 1. Reconciliation | retained 1,078, relocated 20, reworded 1, added 37, **dropped 0** | `22-reconciliation.md` |
| 4. Images | all 51 images carry the verbatim clause, real width and height, lazy loading and alt text, applied in the renderer so a new picture cannot skip it | `26-image-register.csv`, 51 rows |
| 4. Orphans | three unreferenced derivatives deleted, each event carried by a registered scene | receipt R6 |
| 6. Defect 1 | the Joint Select Committee caption now gives the chair to Linlithgow and the bill to Hoare | `grep` for the old sentence returns 0 |
| 6. Defect 2 | badges recomputed from the pages at 180 words a minute first read, 320 a revision pass: 133 and 280, plus 14 minutes of revision apparatus | `reading_time.py`; index reads "01 · 133 min first read" |
| 6. Defect 3 | the ladder and the demand audit moved out of 1A into a new section 1B §1.18D, verbatim; 1A keeps the six aspect comparison and its verdicts | receipt R1, R2 |
| 6. Defect 4 | the famine proportion stated once with its basis in the same sentence, the duplicate hedged statement removed | receipt R4 |
| Pen drill | new section 1B §1.32, six sketches with strokes, labels, marks and the questions each answers, plus the six minute drill | `01b-crown-rule.html` |

## Acceptance, run

| # | Test | Result |
| --- | --- | --- |
| 1 | `python3 tools/nodash.py` | **pass**, no dashes on the seven served surfaces, and none on any of the 35 pages |
| 2 | `python3 tools/check_polity.py` | **pass**, 35 pages, 574 diagrams, all clean |
| 3 | `python3 tools/platekit.py --test` | **pass**, 7 checks |
| 4 | Reconciliation dropped | **pass**, 0 |
| 5 | Every ledger row resolves to a section | **not yet**, the five ledgers are not written |
| 6 | Every plate of 5.2 exists and its deleted prose is recorded | **not yet**, no plate of the fifteen is built |
| 7 | Every img has alt, width, height, lazy, clause | **pass**, 51 of 51 |
| 8 | The chair statements agree, the Hoare caption corrected | **pass** |
| 9 | The badges match the word counts | **pass**, computed from the pages in the build |
| 10 | The eleven women and the ten MP events each appear with a date | **not yet**, this is the ledger work |

## Outstanding, in the brief's order

1. **Stage 2, the five ledgers.** Ledger A, instruments; B, movements and demands; C, women;
   D, Madhya Pradesh; E, exclusions. E is written (`23-exclusions.md`); A to D are not.
   Every row must also be placed in the chapter, which means new prose and new plates.
2. **Stage 3, the plates.** Fifteen figures named in 5.2, built on the four bands with
   `platekit`, the prose they replace deleted and receipted, `25-plate-register.csv` filled.
   The register is created with its header and no rows.
3. **The three duplicate merges of the image clusters.** Ten events are still shown two or
   three times; the pile sort named them, the merges are not made.

## What the chapter is, now

23,996 words in part 1A and 54,995 in 1B; 47 and 92 figures; 51 images; 56 tables; 1,136
register rows; no dashes; no coaching attribution; every picture labelled for what it is.
