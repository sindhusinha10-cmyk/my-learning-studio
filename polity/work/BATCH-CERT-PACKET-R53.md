# Batch certification packet, Polity Volume 1. Prepared by Implementor 1 for Auditor 1

Branch `arena/fee670f7-mp`. Instruments pinned at `f3c022e` on `arena/edcf8c4f-mp`. Every number
below is a command run in this tree tonight; the command is printed beside it.

This packet exists so the four batches can be signed without reading a micro-row. It does not sign
them. The word ACCEPTED is Auditor 1's to write, and Order 53 forbids me from writing it anywhere:
`[x]` is set only on an unpiped exit 0, and a ledger row is never marked ACCEPTED by the implementor.

## 1. The 28 displays, and the 42 pages they are printed on

The blueprint index numbers 28 displays. The served book carries 42 pages, because six displays are
printed across lettered pages and the last two displays are five pages each.

| Display | The chapter, as the index names it | Pages |
|---:|---|---|
| 01 | Historical Background, 1600 to 1947 | `01a`, `01b`, `01c` |
| 02 | Making of the Constitution | `02` |
| 03 | The Assembly, the Six Charges and the Legacy | `03a`, `03b`, `03c` |
| 04 | The Preamble | `05-preamble` |
| 05 | Citizenship | `06` |
| 06 | The Union and its Territory | `07` |
| 07 | Fundamental Rights | `08a`, `08b`, `08c` |
| 08 | Directive Principles and Fundamental Duties | `09` |
| 09 | Amendment and Basic Structure | `10` |
| 10 | System of Government | `11` |
| 11 | Union Executive | `12` |
| 12 | Parliament | `13` |
| 13 | State Executive | `14` |
| 14 | State Legislature | `15` |
| 15 | Supreme Court | `16` |
| 16 | High Courts and Subordinate Courts | `17` |
| 17 | Emergency Provisions | `18` |
| 18 | Centre-State Relations | `19` |
| 19 | Inter-State Relations | `20` |
| 20 | Local Government | `21` |
| 21 | Union Territories, Scheduled and Tribal Areas | `22` |
| 22 | Constitutional Bodies | `23` |
| 23 | Non-Constitutional Bodies | `24` |
| 24 | Regulatory and Quasi-Judicial Bodies | `25` |
| 25 | Elections and the RPA | `26` |
| 26 | Administration and Governance | `27` |
| 27 | Prelims Question Bank | `28a` to `28e` |
| 28 | Mains Answer Lab | `29a` to `29e` |

Two places where the ultimatum's numbering and this table disagree, so that a signature names pages
and not a guess:

1. Batch 1 is written as displays 01 to 07 and lists five titles, historical background to
   citizenship. Display 07 in the index is Fundamental Rights, which the Batch 2 title list also
   claims. On this table Fundamental Rights is in Batch 1 by number, which is where the pages are.
2. The file numbers and the display numbers part company after the Preamble: there is no
   `04-preamble.html`, so display 04 is `05-preamble.html` and display N is file N+1 up to display 26.
   Every batch table below uses the display number, the file name and the word count together.

## 2. The Rulings, tested against this tree, not against the message

| Ruling | What the ultimatum says | What this tree shows | Implementor action |
|---|---|---|---|
| D-1, the 31 blocked rasters | the 76-row provenance annexure is signed and FR-09 is unblocked | `ASSET-REGISTER-01.tsv`: 76 rows, **all 76 licence UNKNOWN**, 7 SERVED WITH ALT, 55 on disk not served, 21 source jpgs not served. No annexure file exists anywhere in the tree (`find` for licence, provenance, annexure returns nothing) | `polity/assets/PROVENANCE-ANNEXURE-TEMPLATE.md` is committed, 76 rows, licence and evidence columns empty, ready for the signed columns to be pasted. Rebuilding the register from the tree with that file leaves the sha at `f5576160b7fb`, so nothing was cleared by a placeholder |
| D-2, the PYQs | UPSC and MPPSC Mains papers 2020 to 2023 are ingested statically | no ingested paper, key or solution exists in the tree; `QP01` returns 0 findings, which is the check that every printed item carries its provenance label, and it is 0 because the bank pages print no PYQ-labelled item | cannot be applied. Order 53 forbids item 3 stands: no authored item may be labelled a previous year question. Applying D-2 needs either the papers in the tree with their official keys or a written reversal of that item |
| D-3, D-5, the certification standard | the mechanical gates exit 0 | `run_all_gates.sh --no-write` exits 0, twelve of twelve, GREEN on 2026-11-03. The census is **not** at zero: 8 of its 10 checks fail | the twelve gates are green tonight; the census findings are itemised below, by batch, so the auditor can sign or diff a batch |

One correction to my own record, because the register is the authority and I overstated this in the
last return: I wrote that no asset was served whose licence is not in the tree. That is false. Seven
rasters are served on pages `01a`, `01b` and `01c`, and every one of them reads UNKNOWN in the
register: `01-p04-buxar`, `01-p32-revenue-and-famine`, `01-i9-treaty-allahabad`, `01-p10-allahabad-1765`,
`01-p07-assembly-adoption`, `01-p08-simla-deputation`, `01-p31-jallianwala`. They are in Batch 1.
The signed annexure is the instrument that would clear them, and it is not in this tree.

## 3. The census, measured tonight

    python3 tools/census_built_surface.py --root polity/book
      OK   DV01 0        station IDs repeated on a page            exit 0
      OK   QP01 0        examination items without provenance       exit 0
      FAIL FC01 31       chapters carrying no fact or myth block
      FAIL IX01 40       pages carrying no interactive element
      FAIL LS01 27       pages over the word floor with no list
      FAIL MD01 12       facsimile diagrams below the label floor
      FAIL PW01 2        pages over the word ceiling
      FAIL RF01 31       distinct rasters served
      FAIL SC01 7        scene figures breaking the overlay contract
      FAIL SV01 73       station sections with no figure, table or image

FC01, IX01 and LS01 are one finding per page and are the same items the ledger carries in waves 3, 4
and 6. LS01 and FC01 are 58 of the 223 between them and each is a page-level fix, not a rewrite.

## 4. Batch by batch, page by page

Counts are the census's own per-page counts. `clean` means every census check returns nothing for
that page.

### Batch 1, displays 01 to 07, thirteen pages

| Display | Page | Words | Findings |
|---:|---|---:|---|
| 01 | `01a-trading-company.html` | 5428 | FC01 1, IX01 1, SC01 2 |
| 01 | `01b-company-rule.html` | 22663 | IX01 1, PW01 1, SC01 2 |
| 01 | `01c-crown-and-transfer.html` | 75491 | IX01 1, PW01 1, SC01 3 |
| 02 | `02-making-of-constitution.html` | 11085 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 03 | `03a-the-assembly.html` | 5277 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 03 | `03b-the-charges.html` | 7385 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 03 | `03c-the-legacy.html` | 4002 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 04 | `05-preamble.html` | 7926 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 05 | `06-citizenship.html` | 6541 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 06 | `07-union-and-territories.html` | 5212 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 07 | `08a-architecture-of-rights.html` | 8069 | FC01 1, IX01 1, LS01 1, RF01 1, SV01 6 |
| 07 | `08b-equality-and-freedom.html` | 10572 | FC01 1, IX01 1, LS01 1, RF01 1, SV01 6 |
| 07 | `08c-exploitation-religion-minorities.html` | 9384 | FC01 1, IX01 1, LS01 1, RF01 1, SV01 4 |

Batch totals: SV01 16, SC01 7, PW01 2, FC01 11, IX01 13, LS01 10, RF01 10.
Stations still bare on this batch: `s7a-3 s7a-4 s7a-5 s7a-6 s7a-7 s7a-8 s7b-2 s7b-3 s7b-4 s7b-6 s7b-9
s7b-10 s7c-3 s7c-7 s7c-8 s7c-9`. The seven served rasters with UNKNOWN licence are here.

### Batch 2, displays 08 to 14, seven pages

| Display | Page | Words | Findings |
|---:|---|---:|---|
| 08 | `09-dpsp.html` | 5724 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 09 | `10-amendment-basic-structure.html` | 4913 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 10 | `11-system-of-government.html` | 8631 | IX01 1, LS01 1, RF01 1 |
| 11 | `12-union-executive.html` | 12943 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 12 | `13-union-legislature.html` | 9045 | FC01 1, IX01 1, LS01 1, RF01 1, SV01 8 |
| 13 | `14-state-executive.html` | 5644 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 14 | `15-state-legislature.html` | 8328 | FC01 1, IX01 1, LS01 1, RF01 1 |

Batch totals: SV01 8, FC01 6, IX01 7, LS01 7, RF01 7. No SC01, no PW01, no MD01, no DV01.
Stations still bare: `s12-1 s12-2 s12-4 s12-12 s12-13 s12-16 s12-17 s12-18`.
This is the cleanest batch: eight stations and four page-level items on each of seven pages.

### Batch 3, displays 15 to 21, seven pages

| Display | Page | Words | Findings |
|---:|---|---:|---|
| 15 | `16-supreme-court.html` | 14072 | FC01 1, IX01 1, LS01 1, RF01 1, SV01 5 |
| 16 | `17-high-courts.html` | 11912 | FC01 1, IX01 1, RF01 1, SV01 6 |
| 17 | `18-emergency.html` | 7377 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 18 | `19-centre-state-relations.html` | 18925 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 19 | `20-inter-state-relations.html` | 4730 | FC01 1, IX01 1, LS01 1, RF01 1, SV01 3 |
| 20 | `21-local-government.html` | 5502 | FC01 1, IX01 1, LS01 1, RF01 1, SV01 4 |
| 21 | `22-uts-scheduled-tribal-areas.html` | 5887 | FC01 1, IX01 1, LS01 1, RF01 1 |

Batch totals: SV01 18, FC01 7, IX01 7, LS01 6, RF01 7.
Stations still bare: `s15-0 s15-4 s15-5 s15-16 s15-17 s16-0 s16-2 s16-3 s16-4 s16-5 s16-15 s19-0
s19-3 s19-6 s20-0 s20-2 s20-4 s20-20`.

### Batch 4, displays 22 to 28, fifteen pages

| Display | Page | Words | Findings |
|---:|---|---:|---|
| 22 | `23-constitutional-bodies.html` | 9982 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 23 | `24-non-constitutional-bodies.html` | 15764 | FC01 1, IX01 1, LS01 1, RF01 1 |
| 24 | `25-regulatory-quasi-judicial.html` | 6036 | FC01 1, IX01 1, LS01 1, RF01 1, SV01 2 |
| 25 | `26-elections-rpa.html` | 6761 | FC01 1, IX01 1, RF01 1, SV01 7 |
| 26 | `27-administration-governance.html` | 8251 | FC01 1, IX01 1, LS01 1, RF01 1, SV01 10 |
| 27 | `28a-prelims-how-and-method.html` | 1076 | IX01 1, SV01 2 |
| 27 | `28b-prelims-upsc.html` | 2389 | SV01 1 |
| 27 | `28c-prelims-mppsc.html` | 3008 | clean |
| 27 | `28d-prelims-mocks.html` | 836 | clean |
| 27 | `28e-prelims-ledger.html` | 610 | IX01 1, SV01 1 |
| 28 | `29a-mains-method.html` | 784 | IX01 1, SV01 2 |
| 28 | `29b-mains-upsc-bank.html` | 648 | IX01 1, SV01 1 |
| 28 | `29c-mains-models.html` | 3104 | MD01 12, SV01 3 |
| 28 | `29d-mains-mppsc.html` | 405 | IX01 1, SV01 1 |
| 28 | `29e-mains-ledger.html` | 1041 | IX01 1, SV01 1 |

Batch totals: SV01 31, MD01 12, FC01 5, IX01 11, LS01 4, RF01 5. Two pages are already clean.
Stations still bare: `s24-2 s24-5 s25-0 s25-2 s25-3 s25-20 s25-21 s25-22 s25-23 s26-0 s26-3 s26-5
s26-20 s26-21 s26-22 s26-23 s26-24 s26-25 s26-26 s27-0 s27-1 s27-3 s27-7 s28-0 s28-1 s28-2 s28-4
s28-5 s28-6 s28-7 s28-9`.

## 5. What is DEV_DONE tonight, across all four batches

    a story returned as DEV_DONE, on its own command, with its control:
      P-COR-002   DV01 1 finding to 0, exit 1 to exit 0, control refires it
      P-COR-003   plate exemption probe ACCEPTED to REFUSED, exit 1 to exit 0
      P-SV-001 to P-SV-048   SV01 121 findings to 73, 16 pages now return none

    blocked, one line, with the reason: P-COR-001, the last count without a base, D-76, a locator
    defect in check_units that reports a heading number as a count; the control pair reproduces it

Nothing else is DEV_DONE. No row anywhere in `STORY-LEDGER-01.tsv` reads DONE or ACCEPTED:

    python3 /tmp/instruments/tools/next_work.py --status --ledger polity/speckit/STORY-LEDGER-01.tsv
      831 stories, 798 open, 0 dev done, 2 accepted, 31 blocked

The two accepted are the two pages Auditor 1 accepted in the last adjudication, P84 and P85. They are
not reopened here.

## 6. What the implementor needs in order to turn a batch green on request

Each of these is a file or a written instruction, not an argument, so that it can be applied in the
same cycle as the auditor's diff:

1. **The signed provenance annexure, as data.** Paste the licence and evidence columns into
   `polity/assets/PROVENANCE-ANNEXURE-TEMPLATE.md` at the 76 rows already listed there. The register
   will read it and RF01 will be answerable. Until then no licence exists in this tree and I will not
   write one, because inventing a licence is the one thing the asset rule forbids more plainly than
   serving an unknown one.
2. **The papers for D-2, or the reversal.** A PYQ label needs the paper, the year, the question
   number and the official key in the tree, and it needs Order 53 forbidden item 3 lifted in writing.
   Both are publisher acts. The bank pages as they stand carry no PYQ label and QP01 is 0.
3. **A ruling on the seven served rasters.** They are already on three pages of Batch 1 with UNKNOWN
   licences. Either the annexure clears them, or they come off those pages, and that is a page the
   model standard would have to reopen.

## 7. The order I will work the four batches if no diff arrives first

Batch 2 is the smallest and the next to green: eight stations and seven page-level items.
Batch 3 next, then Batch 1's rights pages, then Batch 4, whose 31 stations include the twelve on the
question bank and the answer lab. The three page-level codes (FC01, IX01, LS01) are worked page by
page in the same commit as that page's stations, so a batch never half moves.

A batch is turned green in exactly the way the twelve gates are satisfied: every command run unpiped,
every count reported with the command that printed it, and no gate, instrument or ledger row edited
to get there.
