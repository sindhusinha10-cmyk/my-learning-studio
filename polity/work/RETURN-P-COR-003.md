# Return. P-COR-003, an exemption that waives only its own reason. Branch `arena/fee670f7-mp`

## 1. The order it printed

    STORY     P-COR-003
    AS A      a candidate reading tools/check_plates.py
    I WANT    an exemption that waives only its own reason
    SO THAT   the label floor, and nothing else
    WHERE     tools/check_plates.py
    TODAY     probe returns ACCEPTED today, a banned raster passes
    ACCEPT    an exempt plate carrying a raster or a numeral bank fails the gate
    COMMAND   python3 tools/probes/plate_exemption_probe.py --root <tree>
    NEGATIVE  the probe must report REFUSED, not ACCEPTED

## 2. What the gate did

`plate_gate` had this, and only this, for an exempt plate:

    if key in EXEMPTIONS:
        why = []
        stands = 'exempt'

Every reason the band computed was thrown away, not just the one the exemption
names. The exemption is written for `ch01-simon-hub`, and what it names is the element
count against the label floor: 10 labels by element, 19 by what a reader sees. A raster
slipped into that plate, or a plate with its numerals removed, was cleared by the same
two lines, even though neither has anything to do with the element count.

## 3. What it does now

    if key in EXEMPTIONS:
        why = [r for r in why if not r.startswith('labels ')
               or 'below the floor' not in r]
        stands = 'exempt' if not why else 'FAIL'

The exemption now clears the reason it names, the label floor, and keeps every other
reason. A plate short of numerals still fails; a plate carrying a raster still fails.

## 4. The acceptance, and the two negatives

    python3 tools/probes/plate_exemption_probe.py --root <tree>
      before: clean tree bad=0, exempt plate plus a raster bad=0
              ACCEPTED. The exemption clears more than its own reason.   exit 1
      after:  clean tree bad=0, exempt plate plus a raster bad=1
              REFUSED. The exemption is narrow: the raster was caught.  exit 0

The probe seeds the raster. The numeral half of the acceptance is not something the
probe seeds, so it was run here, in memory, wrapping the same plate generator:

    numerals stripped from ch01-simon-hub:  bad=1
    clean tree, unchanged generator:        bad=0

and the gate's own printed table still reads

    | `ch01-simon-hub` | hub | 10 | 18 to 30 | 18 | 8 | none | exempt |
    0 plate(s) outside the budget, 1 drew an exemption, 0 drawn but used on no page.

## 5. What it cost elsewhere

    python3 tools/check_plates.py:  exit 0, PASS, one exemption, none unused, no plate drawn
      and used on no page
    run_all_gates.sh --no-write:    exit 0, twelve of twelve; plates 0, plate context 0
    representation_audit --root:    1451 over 45 words, unchanged; this story draws nothing

Only `tools/check_plates.py` changed, and only inside the exempt branch. No band, no
floor, no plate, no exemption reason edited.

STATE: **DEV_DONE**.
