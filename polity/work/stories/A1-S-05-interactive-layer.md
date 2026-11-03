# A1-S-05  The book has no interactive element at all

AS A   a candidate on a phone who wants the table behind the plate, or the answer behind the question
I WANT the three patterns of INTERACTIVE-SVG-SPEC-01, each with a no-script twin
SO THAT a reader can read one view and revise from another without losing a fact

## SPEC

  Zero details, zero buttons, zero inputs across 42 displays, measured.
  Pattern 3, the expandable station row, is the cheapest and goes first: every Prelims item and every Mains question opens where it stands.
  Patterns 1 and 2 follow on the seven scene plates and the plates whose table exists.

## ACCEPTANCE CRITERIA

  AC-1  python3 tools/representation_audit.py --root <tree> --check RP08  -> findings fall to the pages that legitimately need no control, each named in writing
  AC-2  a no-script run shows every fact: the twin is in the DOM, proven by stripping script and counting the facts
  AC-3  the native patterns only: details and summary for the rows, a button with aria-pressed for the toggle
  AC-4  check_annot.py and the twelve gate suite  -> EXIT 0

## NEGATIVE TEST

  a pattern whose fact lives only in the panel MUST be refused; the checker strips script and looks for the fact

## DEPENDENCIES

  A1-S-09

## STATES

  DEV      TODO   (implementor only)
  ACCEPTED TODO   (auditor only, after running the commands on a fresh unpack)
