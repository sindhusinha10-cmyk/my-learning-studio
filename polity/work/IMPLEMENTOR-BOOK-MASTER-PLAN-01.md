# Implementor, whole book working plan

The single working copy for the total remediation directive. Started 2026-11-06 on
`arena/fee670f7-mp`. Every number here was measured on this branch, with the tool named
beside it. Statuses are the Implementor's only: `DEV_DONE` means the work is done and the
evidence is in the report named; `ACCEPTED` is Auditor 1's word and is never written here.

## 0. The contract, and where it actually is

The directive cited a master contract at `polity/prompts/POLITY-IMPLEMENTOR-TOTAL-SIGNOFF-CONTRACT-01.md`,
commit `d977d0d`. It is not on this branch, and not on either supervising branch:

| branch | tip | contract present |
|---|---|---|
| `arena/fee670f7-mp` | `4cd4cde` at the time of checking | no |
| `arena/fee-master` (Chief Architect) | `9352248` | no |
| `arena/edcf8c4f-mp` (Auditor 1) | `b0813a1` | no |

`git fetch origin d977d0d` returns "couldn't find remote ref". This plan therefore works
from the directive text in the message and from the standing handoff
`polity/audit/IMPLEMENTOR-HANDOFF-NEXT-02.md`. **This is reported, not worked around
silently**, and it is repeated in every sign-off return until the file appears.

## 1. The live inventory

Seven verification layers, per the directive, with the present measured state.

| # | layer | state | evidence |
|---|---|---|---|
| 1 | fact and canonical source | in progress, page by page | source blocker table in section 5 |
| 2 | cross book synthesis and coverage | in progress | gap gate TREATED 36, 0 absent |
| 3 | pedagogical architecture | **paragraph ceiling closed**; station ceiling measured, the numbering decision taken and proved, the surplus named station by station | `RETURN-RP01-PARAGRAPH-CEILING-01.md`, `RETURN-SV01-AND-STATION-01.md` |
| 4 | static visuals SV01 | **closed, 64 findings to 0** across 18 pages; MD01 unchanged at 12 and reported | `RETURN-SV01-AND-STATION-01.md` |
| 5 | arithmetic W8 | open | RP05 76 findings |
| 6 | regression gates before each commit | **met for batch one** | GREEN 12/12, 2026-11-06 |
| 7 | sign-off and Doubt Dossier | open, one return per chapter | none filed yet |

### Layer 3, the station ceiling

Measured with `tools/station_words.py`, 2026-11-06. A station is an `<h2>` with an id.

| measure | value |
|---|---|
| stations | 439 |
| over the 650 word ceiling | **119** |
| words in those 119 | 139,729 of 264,856 |

The five stations the handoff named (`s27-2` 2061, `s27-4` 2048, `s18-9` 1786, `s22-2`
1576, `s22-3` ~1570) are real but are not the largest. The largest are `p3-s6` at 7,366,
`p3-s23` at 4,854 and `p2-s7` at 3,822, all in the historical chapters.

Full inventory, worst first: `polity/work/STATION-SIZE-INVENTORY-01.tsv`.

**The numbering decision is taken and proved in the book.** A split station carries a
lettered sub-number (`2.1A`), and full renumbering is rejected because 439 station ids are
cross-referenced by number in prose and some are indexed by id in the plate gate. The
proof is `s2-1` to `s2-1a` in chapter 2: build exit 0, gates GREEN 12 of 12, the numbering
gate clean, and the built contents carrying `2.1A` between `2.1` and `2.2`.

**The plate map the earlier plan asked for is not owed.** `check_plates.py` resolves each
promise to a station `id` and not to a position, and no promise names any station that a
ceiling split would touch. That was measured, not assumed; the evidence is in
`RETURN-SV01-AND-STATION-01.md` section 5.

**The surplus, measured.** Of the five the handoff named, `s27-2` and `s27-4` are item
banks whose length is inside tables and details; `s22-2` (1439), `s22-3` (1419) and `s18-9`
(1008) are prose and are the real surplus. Book wide, 119 stations are over on all text and
86 are over on prose alone. The scope line is stated in section 6 of the return.

### Layer 6, the audit baseline

`representation_audit.py --json` over 42 pages, `index.html` skipped:

| class | before | now |
|---|---|---|
| RP01 paragraph over 45 words | 1365 | **0** |
| RP02 heavy prose, fewer than two lists | 27 | 27 |
| RP03 enumerated prose, no table | 1 | **0** |
| RP04 generic figure | 25 | 25 |
| RP05 arithmetic with no worked sum | 77 | 77 |
| RP06 long display, no trap | 11 | **0** |
| RP07 no raster image | 39 | 39 |
| RP08 no semantic interactive element | 38 | 38 |
| RP09 count without a base | 40 | 40 |

Worst pages before batch one, for the order of work:
`16-supreme-court` 94, `08b-equality-and-freedom` 91, `17-high-courts` 87,
`02-making-of-constitution` 80. Each of these is now at zero RP01.

## 2. What is done, with its report

| batch | scope | result | report | status |
|---|---|---|---|---|
| 1 | RP01 book wide, all 42 pages | 1365 to 0, 3846 paragraphs, 4 structural repairs, 11 hand repairs, 4 quotations to the house block pattern, tool with 6/6 self tests | `polity/work/RETURN-RP01-PARAGRAPH-CEILING-01.md` | `DEV_DONE` |
| 2 | 650 word station ceiling | measured: 439 stations, 119 over, 139,729 words; blocked on the station set | `polity/work/RETURN-STATION-CEILING-01.md` | measured |
| 5 | Reviewer response: Article 23, 24 and 32 to primary text; Doubt Dossier; station relief plan | s3b-3 corrected in 7 places and held at 641 words; primary text opened; dossier filed; map costed | `polity/work/DOUBT-DOSSIER-S3B-3.md`, `polity/work/STATION-RELIEF-PLAN-01.md` | `DEV_DONE` |
| 4 | batch one visuals, nine station figures | 9 figures on 9 stations, 0 out of bounds, 11.00px floor, transcripts 0 problems, RP09 held at baseline | `polity/work/RETURN-BATCH1-VISUALS-01.md` | `DEV_DONE` |
| 3 | RP06 exam traps, RP03 table, copy finding, station tool | RP06 11 to 0, RP03 1 to 0, copy 1 to 0, `split_stations.py` 6/6 and reverted for the plate contract | `polity/work/RETURN-PEDAGOGY-TRAPS-AND-TABLE-01.md` | `DEV_DONE` |

## 3. What is next, in the order it will be done

1. **Stations over 650 words**, five of them, `27` first. Each split keeps every fact and
   lands the parts in the Trigger / Mechanism / Outcome / Exam Trap shape.
2. **SV01 book wide.** Every station carries its own pure vector figure with a declared
   `viewBox`, a minimum 11px font, a linear text twin, print safety, and no raster
   typography. Book rules: zero JS, zero WebGL, zero animation. Measured with real
   DejaVu metrics through `fontTools`, not with an em estimate.
3. **W8 arithmetic**, the 77 RP05 findings, every derivation stated and calculated in
   prose.
4. **RP02 and RP05 together**, which are the same finding from two directions: a long
   display with no list is a long display whose numbers were never worked.
5. **Sign-off returns**, one per chapter, with the Doubt Dossier.

## 4. Standing constraints observed in this plan

* blueprints `polity/blueprints/` pinned `6abada8` are the specification and are read only;
* `polity/audit/**`, `polity/speckit/STORY-LEDGER-01.tsv` and the Auditor's tools are not
  edited; no ledger row is added;
* no fact is invented whose source cannot be opened. The blocker is reported instead;
* Wikipedia, NextIAS and YouTube are not used;
* no rebase, no force push, no push to any branch but `arena/fee670f7-mp`;
* one atomic commit per batch, one report per batch;
* `ACCEPTED` and `FINAL` are never written by the Implementor.

## 5. Source blockers carried forward

Facts that could not be verified against an openable primary text, and are therefore
marked `to verify` in the pages rather than asserted:

| fact | what would close it |
|---|---|
| operative text of Articles 3, 4, 110, 117, 199, 204, 207, 368 | the Constitution PDF in hand carries the CONTENTS only. **Part III is now closed**: arts 14, 15(2), 17, 20, 21, 22, 23, 24, 32, 38, 39, 46 read verbatim from `aptel.gov.in/sites/default/files/constitutionof%20india%20acts.pdf`, 2026-11-06 |
| Waman Rao v Union of India | the judgment text |
| NJAC conclusions, paragraphs 254 to 256 | the judgment text, which truncates before the conclusions |
| Madhya Pradesh Assembly Rules on State Money Bills | the Rules |
| 106th Amendment commencement date | the Gazette notification appointing the date |
| Zonal Council meeting of 24 June 2025 | the Inter State Council Secretariat record |

Settled arithmetic that is not to be reopened: `524 + 19 = 543`; `19 + 4 + 6 = 29`;
`3 + 1 + 4 = 8` and `225 + 8 + 12 = 245`. `s12-1` is not reopened.
