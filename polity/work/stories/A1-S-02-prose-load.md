# A1-S-02  A page reads as three thousand words of paragraph

AS A   a candidate reading any chapter on a phone
I WANT paragraphs cut to the 45 word ceiling at the stations the audit names first
SO THAT a rule, an exception and a consequence become three sentences a reader can answer from

## SPEC

  24-non-constitutional-bodies.html, 124 paragraphs over the ceiling, is first.
  19-centre-state-relations.html at 95 and 12-union-executive.html at 92 follow.
  A sentence is split, never deleted: no gloss, actor or consequence leaves the page.

## ACCEPTANCE CRITERIA

  AC-1  python3 tools/representation_audit.py --root <tree> --check RP01 --page 24-non-constitutional-bodies.html  -> EXIT 0
  AC-2  the same command for the other named pages  -> EXIT 0
  AC-3  the page's word count does not fall by more than five per cent, so nothing is cut away
  AC-4  bash tools/run_all_gates.sh  -> EXIT 0

## NEGATIVE TEST

  the check is run on a fixture holding one 46 word paragraph and MUST report it; a split that deletes the gloss is refused in review

## DEPENDENCIES

  none

## STATES

  DEV      TODO   (implementor only)
  ACCEPTED TODO   (auditor only, after running the commands on a fresh unpack)
