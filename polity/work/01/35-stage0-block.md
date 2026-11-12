# Stage 0: why it did not start, and the one decision it needs

Written at `b37b6cb`, 25 October 2026. Two plain statements, the baseline, and the measured
block.

---

## Plain statement 1: the sync ran the wrong way, and nothing was reset

The instruction said this branch is an ancestor of `arena/edcf8c4f-mp` and that the merge
would be a fast forward. It is the other way round, and the command proved it without doing
any harm.

    git status --short                 (empty: the tree was clean)
    git fetch origin --prune           (no new commits)
    git merge --ff-only origin/...     Already up to date.
    git rev-parse HEAD origin/...      b37b6cb...  0ea0279...
    merge-base --is-ancestor HEAD origin/...        NO
    merge-base --is-ancestor origin/... HEAD        YES

`arena/edcf8c4f-mp` is `0ea0279`, which is **an ancestor of this branch**. This branch is
five commits ahead of it: the rebase onto the audit branch, the shelf and ledger work, the
gap scan, the plan, and the intake. A `reset --hard` to satisfy the "identical hashes" rule
would have deleted all five, so it was not run. No force merge was run either. Nothing was
lost and nothing needs recovering.

The two hashes cannot be identical without discarding this branch's work, or without the
auditor pushing new commits. If the intent was for the auditor's newest files to arrive, they
have not: `origin/arena/edcf8c4f-mp` is unchanged at `0ea0279`.

## Plain statement 2: three of the four documents to read do not exist

| File to read | State |
| --- | --- |
| `polity/audit/PROMPT-01-MASTER.md` | present, 656 lines, read |
| `polity/audit/STRUCTURE-01.md` | **absent** |
| `polity/audit/MISSED-FACTS-01.md` | **absent** |
| `polity/audit/FINAL-AUDIT-01.md` | **absent** |

Absent means absent from the working tree, from `origin/arena/edcf8c4f-mp`, and from every
commit on every branch: `git log --all --diff-filter=A` returns nothing for any of the three
names. They have not been pushed yet.

`PROMPT-01-MASTER.md` is the master brief already worked to in the previous round. It says
nothing about a three-part split at 1757 and 1857: its part 15 fixes a heading tree of seven
modules, and its part 16 fixes six stage gates, the first of which is the shelf and the fact
register, which are done. The split is specified nowhere in the repository.

## The baseline is green

    python3 tools/nodash.py         exit 0, no dashes on the seven served surfaces
    python3 tools/check_polity.py   exit 0, checked 36 pages, 578 diagrams, all clean
    python3 tools/platekit.py --test  exit 0, 7 checks passed

All three pass at `b37b6cb`, before any change.

## The measured block: 1757 is not a boundary in this chapter

The split has to be a move with the diff as proof of neutrality, which means sections travel
whole and no prose is edited. Measured against that rule, the chapter has no seam at 1757.

**Where the years actually sit.** The two pages hold 41 sections and no internal free text
between them: 10 in part 1A and 31 in part 1B, zero cross-page links, zero in-page anchors, so
an id map of 41 rows is the whole of the mechanical work.

| Year | Where it occurs | Is it a section boundary |
| --- | --- | --- |
| 1757 | six times inside §1.0 and four inside §1.1, always inside a paragraph about Plassey | **no** |
| 1765 | the diwani, the Allahabad treaty, the revenue arithmetic, and the section headed "Why 1772, and not 1765" | no, but it is the chapter's own hinge |
| 1772 and 1773 | §1.1 is the baseline of 1772; §1.2 is the Regulating Act | **yes** |
| 1857 | the revolt, inside §1.10 of part 1B | **yes**, as the top of part 1B |

**What each candidate seam produces.** Words and figures as they stand in the sources, before
the build expands the figure tokens.

| Seam | Part I | Part II | Part III | Neutral |
| --- | --- | --- | --- | --- |
| **1772 and 1773**, the section boundary that exists | 1600 to 1772, 2,393 words, 19 figures (§1.0 and §1.1) | 1773 to 1856, 13,178 words, 28 figures (§1.2 to §1.9) | 1857 to 1950, 38,960 words, 92 figures (all of 1B) | **yes**, sections travel whole |
| **1765**, the chapter's own hinge | 369 words, 3 figures (§1.0 alone) | 15,202 words, 44 figures | 38,960 words, 92 figures | yes, but part I is a third of a chapter |
| **1757**, as instructed | not reachable without moving prose | | | **no**: it requires a paragraph split inside §1.0 |

The 1757 version is the only one that cannot be published as a neutral move. To make 1757
real, the second half of §1.0 has to leave part I: the paragraph beginning "Before the
statutes there is the transaction that made them necessary", the treaty of Allahabad, the
seven hundred word figure that explains it, and the settlement of 1765 in rupees. That is
roughly 950 words and four figures moving across a seam, which is a receipted content change
and a different kind of commit from the one the instruction describes.

**The alternative reading.** If 1757 is meant as the *name* of part I's end rather than its
last fact, then part I is "1600 to 1772" and the chapter's own section title already says so.
That is defensible and it is neutral, but the title would be wrong by fifteen years.

## The decision needed, in one line

**Which seam?**

- **(a) 1772 and 1773.** Part I "1600 to 1772", part II "1773 to 1856", part III "1857 to
  1950". Neutral, one commit, id maps as specified, redirect stubs at both old addresses.
  Executable the moment it is chosen.
- **(b) 1757, with the surgery.** Same three parts, plus a receipt in
  `21-merge-receipts.md` for the roughly 950 words that cross the seam. Not neutral, and it
  needs `STRUCTURE-01.md` if that document fixes a different scheme.
- **(c) Wait for `STRUCTURE-01.md`**, which very probably specifies the slugs, the part
  titles and the id convention, and would settle (a) or (b) without a guess.

The slugs and titles are the second thing the missing document would fix. My proposal, for
the record: `01a-charter-age`, `01b-company-statutes`, `01c-crown-rule`, with the two present
addresses kept as stubs that redirect, and the book manifest carrying the same three.
