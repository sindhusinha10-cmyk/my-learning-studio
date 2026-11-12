# Return, second packet. Order 53, branch `arena/fee670f7-mp`

Instruments re-pinned at `f3c022e` on `arena/edcf8c4f-mp`, and every number below is that pack's
own output, run in this tree. Where a figure comes from a clone at an earlier commit it says so.

## 1. The three correctives the queue handed over

| Story | What was wrong | The command | Before | After | State |
|---|---|---|---|---|---|
| P-COR-002 | page 24 printed `id="s23-17"` twice, on 23.5 and on 23.20 | `census_built_surface --root polity/book --check DV01` | 1 finding, exit 1 | 0 findings, exit 0 | DEV_DONE |
| P-COR-003 | `plate_gate` threw every reason away for an exempt plate, so a raster or a numeral shortfall passed | `tools/probes/plate_exemption_probe.py --root <tree>` | ACCEPTED, exit 1 | REFUSED, exit 0 | DEV_DONE |
| P-COR-001 | still one count without a base, `01c` station `p3-s7` | `check_units.py` | 1 | 1 | blocked, D-76 |

P-COR-002 renamed the current affairs station to `s23-20`, which was the only free id on the page,
and moved the cross page link in the regulatory chapter with it; the child rights station keeps
`s23-17`, which is what its `data-subject-home` says it is. Seeding a duplicate id in a copy of the
built book brings DV01 back, so the check fires and the duplicate is what went.

P-COR-003 now drops the label floor reason and nothing else. The probe refuses the seeded raster;
stripping the numerals from the same plate in memory also fails the gate, `bad=1`, against `bad=0`
for the clean tree.

P-COR-001 cannot close here. The last finding is the locator defect recorded as D-76, with a control
pair that reproduces it: `/tmp/unitctl/locator.html` returns 1, `/tmp/unitctl/locator_control.html`
returns 0, and the two pages differ only in the words before the count.

## 2. The station visual wave, 48 stations and no prose lost

The census asked for a figure, table or image in every station section that runs past 120 words.
Forty eight stations now carry one, drawn from what the station already said. The prose is the prose
it was: no sentence, actor, gloss, consequence or case was deleted, and no word count in the audit
moved.

    census_built_surface --root polity/book --check SV01
      at the start of this packet: 121 findings, exit 1
      now:                          73 findings, exit 1

Pages that now return no SV01 finding at all: 02, 03b, 03c, 05, 06, 07, 09, 10, 12, 14, 15, 18,
19, 22, 23, 24.

    page  station  what the table carries
    02    s2-3     208, 73 and 15 out of the 296, with each share
    02    s2-10    the Dominion Legislature and the Provisional Parliament, and a decision from each
    02    s2-12    the argument of 15 November 1948 and what became of each objection
    02    s2-13    the two originals, the calligraphers, and the 37 years before Article 394A
    02    s2-14    who supplied the frame, the settlements, the procedure and the drafting
    02    s2-16    the six members from the province, and the four units of 1956
    03b   s3b-1    the three answers to charge one and the weight of each
    03b   s3b-3    the provisions the answer to charge three rests on
    03b   s3b-4    charge four in days, 165 sat and 114 on the Draft
    03b   s3b-5    what the absence of the League changed
    03b   s3b-6    charge six, each fact with the instrument that answered it
    03b   s3b-9    what the Assembly got wrong, and each repair with its year
    03c   s3c-1    the marking note out of fifteen
    03c   s3c-3    the state the reorganisation made, and the men the region sent
    03c   s3c-5    pass one, the twelve dates in order
    05    s4-7     the Hindi text in four dates
    05    s4-9     the words in the Preamble and the article each question wants
    06    s5-7     the Accord, the two cases, and the register of 2019
    06    s5-8     four cases and the question each answers
    06    s5-10    where the border is, and where Madhya Pradesh is not
    07    s6-0     the two reasons for the word Union
    07    s6-5     what the judgment of 11 December 2023 settled
    07    s6-7     the state made by Article 3 in 1956 and reduced by it in 2000
    09    s8-0     two kinds of promise and the reason for the difference
    09    s8-4     five cases in which a directive decided something
    09    s8-8     the directives in Madhya Pradesh, article by article
    10    s9-0     three constitutions and the same tension
    10    s9-5     the three words of 1976 and what the Court did with each
    10    s9-8     where the state touches the amending power
    12    s11-20   privy purses: covenant, order, amendment, and the case at each step
    12    s11-13   the vacancy of 2025 in sequence, and the two colleges side by side
    14    s13-1    the six reasons for refusing an elected Governor
    14    s13-2    the office in its terms against what the record made of them
    14    s13-8    Raj Bhavan in the state, provision by provision
    15    s14-4    membership: qualification, disqualification, and who decides
    15    s14-5    the officers, the sessions and the six month rule
    15    s14-7    a money bill, step by step
    18    s17-0    the chapter at the moment of its making, objection and reply
    18    s17-8    Article 360 in its own terms
    18    s17-9    the three emergencies and the 44th Amendment element by element
    19    s18-16   the articles the sixteen recall sentences turn on
    22    s21-3    the Fifth Schedule, the ten States, and paragraph 5
    22    s21-9    the special provisions, article by article
    22    s21-10   an autonomous district and an autonomous state side by side
    23    s22-20   Article 335, its two amendments and the case behind each
    23    s22-6    the nine errors the chapter is built to prevent
    24    s23-17   the child rights commission in its own terms
    24    s23-18   the minorities commission in its own terms

Two of these took a second pass because the anchor sentence wrapped in the source and the first
attempt matched a paragraph belonging to the station before. The nine errors table on page 23 was
lifted out of 22.6 and put back inside 22.7 before the census would clear it, which is the check
doing its job on a table in the wrong section.

## 3. The board, and what has not moved

    representation_audit --root <tree>
      212572 words, 4341 paragraphs, 1451 over 45 words
      ul 123, ol 51, tables 278, figures 400, stations 436
    RP01 1451, RP02 29, RP03 1, RP04 27, RP05 85, RP06 11, RP07 39, RP08 38, RP09 40, RP11 0

Not one of those figures rose. Tables went 226 to 278, which is the whole of the change.

    run_all_gates.sh --no-write: exit 0, twelve of twelve, GREEN on 2026-11-03
    nodash.py: exit 0
    build_book.py: exit 0
    registers rebuilt from the tree: MATH-DUTY-01 436 / 85 open / 27 worked / 324 not applicable,
      ledger 831 rows, next_work 798 open, 0 dev done, 2 accepted, 31 blocked

## 4. What the queue now hands over, and what it keeps handing over

    W2 hands over 73 open station visual stories, which is the 73 SV01 findings the census
      still prints, 12 of them on the back matter pages 28 and 29
    W1 has 3 open, one of them P-COR-001, which reprints until D-76 is fixed on the side that owns
      the locator
    W3 16, W4 32, W5 3 open and 31 blocked on licence, W6 27, W7 40, W8 604

The asset register is unchanged at 76 source and 7 served, and no asset was served whose licence is
not in the tree. No story and no ledger row is marked DONE or ACCEPTED anywhere in this packet;
DEV_DONE is written in each return and in nothing else.
