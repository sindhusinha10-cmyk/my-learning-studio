# A1-S-06  Seventeen pages document no trap and no correction

AS A   a candidate who has met the wrong statement somewhere
I WANT a trap pair at each station the audit names, with the correction sourced
SO THAT an examiner's wrong option is killed on the page before it is met in the hall

## SPEC

  RP06 reports 17 displays over 1,500 words with no myth, correction, common error, trap or fact check marker.
  Each gets at least one documented trap, and the trap is entered in polity/audit/FACT-LEDGER-01.tsv with verdict, evidence, source, locator and correction route.

## ACCEPTANCE CRITERIA

  AC-1  python3 tools/representation_audit.py --root <tree> --check RP06  -> EXIT 0
  AC-2  every new trap has a row in the fact ledger with a locator and a source date
  AC-3  02-making-of-constitution.html and 05-preamble.html are named first, because both carry dates an examiner moves

## NEGATIVE TEST

  a trap with no source, or a trap that states the wrong rule confidently, is refused in review by name

## DEPENDENCIES

  A1-S-08

## STATES

  DEV      TODO   (implementor only)
  ACCEPTED TODO   (auditor only, after running the commands on a fresh unpack)
