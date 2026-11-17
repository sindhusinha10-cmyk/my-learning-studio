# A1-S-08  No question on the built surface is an official previous year question

AS A   a candidate deciding what the paper actually asked
I WANT every item labelled, official items with year, paper and key, authored items marked as authored
SO THAT a model question is never mistaken for a past one

## SPEC

  28b, 28c and 28d serve 30 authored items and their own ledger says authored for this book.
  Zero official items are labelled anywhere. The ladders of 24 unlabelled items from the census are the same defect counted differently.
  The Mains bank is 12 authored questions with 12 answers in band, measured independently at 213, 216, 156, 207, 148, 212, 141, 207, 209, 221, 142 and 135 words.

## ACCEPTANCE CRITERIA

  AC-1  python3 tools/census_built_surface.py --check QP01  -> EXIT 0, and every row carries MODEL or PYQ_OFFICIAL
  AC-2  no item is relabelled PYQ_OFFICIAL without a year, a paper and a key provenance line
  AC-3  the facsimile answers are described as transcribed and typeset, never as original handwritten answers

## NEGATIVE TEST

  an item labelled PYQ_OFFICIAL with no year MUST be refused by the check, which is the negative test the census lacks today

## DEPENDENCIES

  none

## STATES

  DEV      TODO   (implementor only)
  ACCEPTED TODO   (auditor only, after running the commands on a fresh unpack)
