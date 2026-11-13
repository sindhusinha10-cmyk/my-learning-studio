# SPEC-PIN: the chapter blueprints this tree is checked against

**Branch.** `arena/edcf8c4f-mp`, the planner's branch.
**Commit.** `6abada8e983d0cbc962c0ba3ae28f81aaf108162`, written as `6abada8`.
**Read at.** 30 October 2026.
**Copied into this branch.** `polity/blueprints/chapters/`, all 30 files: `00-INDEX.md`, one file per chapter from `01-historical-background.md` to `28-mains-answer-lab.md`, and `28-handwritten-rule.md`, which is the method file and states no display number.
**Copied by.** `git archive 6abada8 polity/blueprints/chapters | tar -x`, so the bytes are the planner's and nothing was edited on the way in.

## The rule this file records

**The blueprints are the specification.** A served page must print the display number its blueprint states, and it must print it in the page, in the running head, in every station's number and in the contents rail. `tools/check_numbering.py` reads this directory by page file name and fails when a page and its blueprint disagree, and it now also fails when the directory is missing, because a check that silently skips is the check that let twenty pages print a number one too high for four rounds.

**Read only.** This directory is a copy of a specification and not a place to author. Editing a blueprint to match a page is the one repair R1 section 8 forbids, so a disagreement is resolved by changing the page. The planner's branch remains the source of truth: if a blueprint changes there, this directory is re-copied at the new commit and this file records the new hash, or the tree keeps checking against `6abada8` and says so.

**What a later copy must not do.** It must not take a file from a different chapter set, and it must not mix two commits, because the checker compares every page against whichever single directory it is given.

## What requires a re-copy

1. A blueprint's display number changes.
2. A blueprint names a page file that has been renamed.
3. A chapter is added to the blueprints, which would add a page file this tree does not have yet: the checker reports such a page as absent from the check and not as a failure, and it does so by name.

## The state at the pin

| Reading | Value |
|---|---|
| Chapter blueprints | 28 |
| Page files named, in all | 42 |
| Pages this tree serves and the rule checks | 29 |
| Pages the rule passes | 29 |
| Page files named and not yet built | 13 |

The 13 are chapters 24 to 28: the three drafts of this round and the ten lettered files of the two question-paper chapters.
