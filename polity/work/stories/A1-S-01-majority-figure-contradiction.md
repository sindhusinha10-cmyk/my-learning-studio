# A1-S-01  The Article 368 figure states the special majority wrongly

AS A   a candidate revising the amending power from display 10
I WANT one statement of the special majority, in the figure and in the prose, using the article's own words
SO THAT the candidate cannot memorise two different rules from one page

## SPEC

  s9-1 figure label reads: a majority of the total membership of that House and not less than two thirds of the members present and voting.
  The prose at s9-3 keeps its present wording.
  The two statements use the same four words for the base: total membership, and present and voting.

## ACCEPTANCE CRITERIA

  AC-1  python3 tools/representation_audit.py --root <tree> --check RP04 --page 10-amendment-basic-structure.html  -> the drawing carries Articles and numbers
  AC-2  a new check, RP10, finds the phrase two thirds of those voting anywhere in the tree  -> EXIT 1 before the fix, EXIT 0 after
  AC-3  python3 tools/nodash.py  -> EXIT 0
  AC-4  the twelve gate suite  -> EXIT 0, and no allowance line grew

## NEGATIVE TEST

  RP10 is run on a fixture carrying the phrase a majority of the House and two thirds of those voting and MUST report it

## DEPENDENCIES

  none

## STATES

  DEV      TODO   (implementor only)
  ACCEPTED TODO   (auditor only, after running the commands on a fresh unpack)
