# Return. P-SV-001, a table inside station 2.3. Branch `arena/fee670f7-mp`

## 1. The order it printed

    STORY     P-SV-001
    WHERE     02-making-of-constitution.html, station s2-3
    TODAY     265 words, no figure, table, image or infographic
    ACCEPT    the station section carries a figure or a table and the census returns no
              SV01 finding for it
    COMMAND   python3 tools/census_built_surface.py --check SV01
    NEGATIVE  delete the table from that one section and SV01 must fire on that station id

## 2. What the station already said, and what it now shows

Station 2.3, "The election of 1946, and the League's two decisions", carried three counts in a
sentence: of the 296 British India seats, Congress won 208, the Muslim League 73, and others and
independents 15. Nothing on the page let a reader see those three against the total at once.

The same three counts now stand in a table under that paragraph, with each one's share of the 296
worked out from the counts on the page:

| Group | Seats won | Share of the 296 |
|---|---|---|
| Congress | 208 | 70.3 per cent |
| Muslim League | 73 | 24.7 per cent |
| Others and independents | 15 | 5.1 per cent |
| Total, British India seats | 296 | the three shares read 100.1 together, because each is rounded to one place |

208 + 73 + 15 = 296, which is the total the page already named; 208/296 = 70.27, 73/296 = 24.66,
15/296 = 5.07. The last row states the rounding rather than hiding it.

No sentence was removed, no gloss, actor, consequence or case moved, and the station's prose is
the prose it had. Only the table is new.

## 3. The acceptance, and the control

    python3 /tmp/instruments/tools/census_built_surface.py --root polity/book --check SV01
      before (worktree at de1304d):  FAIL SV01 findings=121, exit 1
        02-making-of-constitution.html  s2-3  station section carries no figure, table or image
      after  (this tree):            FAIL SV01 findings=120, exit 1, s2-3 no longer listed

The check is not green, and it should not be: 120 stations on 42 pages are still bare. What this
story owes is that s2-3 stops appearing, and it does.

Negative control, run on a copy of the built book with the new table deleted:

    python3 /tmp/instruments/tools/census_built_surface.py --root /tmp/neg2/book --check SV01
      FAIL SV01 findings=121, exit 1
        02-making-of-constitution.html  s2-3  station section carries no figure, table or image

## 4. What it cost elsewhere

    representation_audit.py --root <tree>: 212572 words, 4341 paragraphs, 1451 over 45 words,
      tables 226 (225 before), figures 400, stations 436. RP01 stays 1451, RP05 85, RP06 11.
    run_all_gates.sh --no-write: exit 0, twelve of twelve, including figures --strict and
      check_plates
    nodash.py: exit 0
    build_math_duty.py: 436 stations, 85 open, 27 worked, 324 not applicable; the one cell that
      moved is this station's carrier, prose to table, so the register was regenerated
    build_polity_stories.py: ledger rebuilt, 877 rows, this story gone from it

STATE: **DEV_DONE**.
