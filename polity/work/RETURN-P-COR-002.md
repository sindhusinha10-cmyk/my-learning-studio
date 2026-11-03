# Return. P-COR-002, one anchor, not two. Branch `arena/fee670f7-mp`

Instruments re-pinned at `f3c022e` on `arena/edcf8c4f-mp`; every number below is the pinned
instrument's own output, run in this tree.

## 1. The order it printed

    STORY     P-COR-002
    AS A      a candidate reading 24-non-constitutional-bodies.html, station s23-17
    I WANT    one anchor, not two
    SO THAT   none, it is a duplicate id
    WHERE     24-non-constitutional-bodies.html, station s23-17
    TODAY     s23-17 printed twice on one page
    ACCEPT    no station id appears twice on a page
    COMMAND   python3 tools/census_built_surface.py --check DV01
    NEGATIVE  a repeated station id must fail DV01

## 2. What was wrong

Page 24 printed `id="s23-17"` twice: once on 23.5, the National Commission for Protection of
Child Rights, and once on 23.20, Current affairs. Two headings carried one anchor, so the browser
went to whichever came first and the current affairs station could not be linked to at all.

## 3. What was changed

| File | Station | Before | After |
|---|---|---|---|
| `polity/book/src/24-non-constitutional-bodies.html` | 23.20 Current affairs | `id="s23-17"`, `data-station="s23-17"` | `id="s23-20"`, `data-station="s23-20"` |
| `polity/book/src/25-regulatory-quasi-judicial.html` | link in the current affairs block | `data-to="24-non-constitutional-bodies.html#s23-17"` | `...#s23-20` |

`s23-0` to `s23-19` were all occupied, so `s23-20` is the next free id and it matches the
station's own number, 23.20. The child rights station keeps `s23-17`, which is what its
`data-subject-home="s23-17"` on line 1156 says it is. The only cross-page reference to
`#s23-17` besides this one is `L-0008`, which means 23.5 and needed no change; the reference that
did move is the current affairs block, which was pointing at the wrong heading the moment the id
was duplicated.

The built page agrees: the nav now carries `#s23-17` for 23.5 and `#s23-20` for 23.20.

## 4. The acceptance, and the control

    python3 /tmp/instruments/tools/census_built_surface.py --root polity/book --check DV01
      before (worktree at b489ce6):  FAIL DV01 findings=1, exit 1
        24-non-constitutional-bodies.html  s23-17  station ID appears 2 times on the page
      after  (this tree):            0 check(s) failed: none, exit 0

Negative control, run on a copy of the built book with `s23-6` renamed to `s23-17`:

    python3 /tmp/instruments/tools/census_built_surface.py --root /tmp/neg/book --check DV01
      FAIL DV01 findings=1, exit 1
        24-non-constitutional-bodies.html  s23-17  station ID appears 2 times on the page

So the check still fires on a repeated id; it is the duplicate that is gone, not the check.

## 5. Nothing else moved

    representation_audit.py --root <tree>: 212572 words, 4341 paragraphs, RP01 1451,
      RP02 29, RP03 1, RP04 27, RP05 85, RP06 11, RP07 39, RP08 38, RP09 40, RP11 0
    build_book.py: exit 0
    run_all_gates.sh --no-write: exit 0, twelve of twelve
    nodash.py: exit 0
    registers rebuilt from the tree: MATH-DUTY-01 436/85/27/324, ledger 877 rows

STATE: **DEV_DONE**. ACCEPTED is the auditor's word, not mine.
