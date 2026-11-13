# Handoff 01 reconciled against the tree it now points at

**The handoff:** `polity/audit/IMPLEMENTOR-HANDOFF-NEXT-01.md` at `b0813a1`, branch
`arena/edcf8c4f-mp`, prepared against the implementor tree at `87d2b01`.
**The tree now:** `arena/fee670f7-mp` at `f59d3b5`.
**Why this file exists:** every measured number in the handoff's "current measured position" was
taken before the work it assigned. They are not wrong, they are two commits old, and an auditor who
re-runs against the handoff's expectations will think two of them failed.

## 1. The five numbers, before and after

| Handoff, at `87d2b01` | At `f59d3b5` | Reading |
|---|---|---|
| gates `--no-write` exit 0, twelve of twelve | exit 0, twelve of twelve | unchanged |
| `print_probe` exit 0 | exit 0; page 13 at 9957 on screen, 9957 on paper, 0 withheld, 0 lost | unchanged, this page carries more text |
| SV01 **71 findings**, exit 1 | **70 findings**, exit 1 | one closed, and it is `s12-1` |
| station `s12-1` **577 words**, no figure | **1131 words**, with a figure and a transcript | the prose is kept, the drawing and its linear transcript are added, and the two composition sums are new sentences |
| W2 **71 open rows** | still **71 open rows**, `P-SV-017` still `TODO` | correct, see 3 |

The 577 was not an estimate: counted with the census's own `strip_words` on the base station, the
figure is 577. The same function returns 1131 at the tip. Same instrument, same station, one sprint
apart.

## 2. The one acceptance criterion that has been met, and how to see it

    census_built_surface.py --root polity/book --check SV01
      FAIL SV01 findings=70      exit 1

The exit code is still 1 because 70 stations elsewhere in the book are still bare. That is the whole
book, not this pair. Station scope is the test the story actually carries:

    station s12-1 among those 70 findings      0
    page 13 stations still reported            s12-4, s12-12, s12-13, s12-17, s12-18

    representation_audit.py --check RP05 --page 13-union-legislature.html --station s12-1
      representation_audit: 0 finding(s) on s12-1     exit 0

RP05 is 84 on the board, down from 85, and the one that closed is this station.

## 3. Why the ledger still says TODO, and why that is not a failure

`P-SV-017` and `P-RP05-13-union-legislature-h-s12-1` both still read `TODO` in
`polity/speckit/STORY-LEDGER-01.tsv`, and all 71 W2 rows still read `TODO`. That is the requested
state, not an omission:

    git diff 87d2b01 -- polity/speckit/STORY-LEDGER-01.tsv | wc -l
      0

The handoff forbids the implementor from touching the ledger, and the ledger is the auditor's pen.
So the ledger will keep saying 71 until Auditor 1 writes the acceptance, however finished the station
is. Do not read the ledger's `TODO` as evidence that nothing was done; read the station and the two
instruments.

## 4. The one clause of the handoff the station cannot satisfy

The work order and the pasteable prompt both ask for rows for "composition, election, tenure and
**powers**". Station `s12-1` does not contain the word:

    count of "power" in s12-1: 0

The plate draws the four distinctions the station actually makes, composition, election, tenure and
**representation**. Building a powers row would need material from `s12-6` (Article 249 and 312),
`s12-2`, `s12-12` or `s12-17`, all of them other stations, and the same handoff's second paragraph
forbids importing. This is the identical conflict the handoff itself flags for the Article 16 pair:
pairing by station ID is not enough, and the source has to carry the job. It is returned as a
proposal with three options in section 12.2 of the return, and the plate keeps representation until
the publisher rules.

## 5. What the handoff left to the auditor, and where it is

The handoff says the implementor tree does not carry `census_built_surface.py` or
`representation_audit.py`, and asks that if either is unavailable the return state the commands
actually run. It does not carry them. Both were extracted from `b0813a1` and run against this tree,
and every invocation and its exit code is printed in the audit packet
`polity/work/AUDIT-P-SV-017-P-RP05-s12-1.md` and in sections 12 and 13 of the return. No exit code in
this project's records for this pair is asserted without the command beside it.

## 6. What has not changed

No ledger row edited. No W7 interaction row touched. Nothing marked ACCEPTED. No new story taken up.
The 40 W7 rows remain excluded. Asset provenance and official PYQs remain a publisher dependency, and
nothing here claims them settled.
