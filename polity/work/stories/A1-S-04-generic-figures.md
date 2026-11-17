# A1-S-04  Eighteen drawings are the same drawing twice

AS A   a candidate who reads two stations and finds one picture
I WANT each station's drawing replaced or extended with its own article, numbers and actors
SO THAT a drawing that could serve another station teaches nothing, and the reader learns to skip it

## SPEC

  RP04 reports 27 findings, 18 of them a label set reused verbatim, for example Margin sketch, four eras on one line at 01a Fig 4, Fig 11 and Fig 15.
  The remaining findings are drawings with no article and fewer than two numbers in a constitutional chapter, for example Three ways a sitting ends at 13-union-legislature.html s12-5.

## ACCEPTANCE CRITERIA

  AC-1  python3 tools/representation_audit.py --root <tree> --check RP04  -> EXIT 0
  AC-2  no two stations in the tree share a label set, proven by the reused_by test inside RP04
  AC-3  every replacement drawing names at least one article or section, or gives a written reason it cannot

## NEGATIVE TEST

  copying one figure into a second station MUST make RP04 fail, and the test fixture proves it

## DEPENDENCIES

  none

## STATES

  DEV      TODO   (implementor only)
  ACCEPTED TODO   (auditor only, after running the commands on a fresh unpack)
