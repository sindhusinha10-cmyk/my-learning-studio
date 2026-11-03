# A1-S-03  Ninety eight stations teach a countable rule with no sum

AS A   a candidate facing an arithmetic item on a majority, a share or a clock
I WANT a worked sum at each station the duty register marks OPEN
SO THAT the examiner tests the count, and the count is the thing a candidate forgets

## SPEC

  polity/audit/MATH-DUTY-01.tsv holds 436 stations: 98 OPEN, 13 with a sum already, 325 not applicable with the reason recorded.
  First three: the majority stations on 13-union-legislature.html, the money share stations on 19-centre-state-relations.html, the composition stations on 23-constitutional-bodies.html.
  Each carries rule in words, symbols, derivation, worked example, examination use, limit and common error.

## ACCEPTANCE CRITERIA

  AC-1  python3 tools/build_math_duty.py --root <tree> --check polity/audit/MATH-DUTY-01.tsv  -> EXIT 0 after regeneration, and the OPEN count falls by the number of stations worked
  AC-2  python3 tools/representation_audit.py --root <tree> --check RP05  -> the finding count falls and no new page appears
  AC-3  every worked sum names its base in the same sentence, checked by reading, signed by slug

## NEGATIVE TEST

  a station whose sum is deleted must return to OPEN on regeneration; a sum with no base in the sentence is refused in review

## DEPENDENCIES

  none

## STATES

  DEV      TODO   (implementor only)
  ACCEPTED TODO   (auditor only, after running the commands on a fresh unpack)
