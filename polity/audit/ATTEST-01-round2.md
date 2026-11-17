# Audit of round two: the guard, the plate kit, the pile sort, and the six decisions

Auditor's note on commits `1f97098`, `dd5bd62` and `74a24d8` on
`arena/fee670f7-mp`, and on their merge into this branch as `6658838`.

Verification method: the tree was extracted to a scratch directory and the
tools were run, the pages were scanned for dash codepoints, and the claims were
checked against the files rather than against the commit message.

---

## 1. Correction of record: the three working papers do exist

The decisions paper at `18-DECISIONS.md`, section 6, records that
`polity/audit/PROMPT-01-revision.md`, `polity/audit/PLATE-PLAN.md` and the
charter plate "are not on any branch" and that no branch has held them. That is
not correct, and the correction matters because a redraw is about to be paid
for that does not need to be.

They are on `arena/edcf8c4f-mp`, at commit `e7c88f5`, which was pushed before
the round two work began. The blobs, as git records them:

```
74ef4c9  polity/audit/ATTEST-01-round1.md
3f50aaf  polity/audit/CHARTER.md
8591675  polity/audit/PLATE-PLAN.md
806e1d7  polity/audit/PROMPT-01-revision-v2.md
8f6e877  polity/audit/PROMPT-01-revision.md
a5630bd  polity/audit/REVIEW-01-pedagogy.md
0e98ed2  polity/audit/prototypes/build_charter_plate.py
a53dce0  polity/audit/prototypes/charter-1600-v2.svg
6d4bbeb  polity/audit/prototypes/charter-1600-v2.png
```

The likely cause of the error is the branch base. Round two descends from
`2ab5ea1`, the wording pass, which was pushed at 16:47. The audit folder was
committed at 16:37 to 17:00 and merged into this branch as `9d2ec50` and
`e7c88f5`, after `2ab5ea1`. A branch cut at `2ab5ea1` therefore cannot see the
folder, and "not on my branch" was read as "not on any branch".

**Consequence, now that the merge is done.** This branch holds both the audit
folder and the round two work. The charter plate at
`polity/audit/prototypes/charter-1600-v2.svg` is available as the drawn
specimen, and the band grammar in it is the one `platekit` enforces. Before the
fresh drawing, read it: if the platekit version differs, the difference should
be a deliberate decision, not an accident.

The rest of the decisions paper stands. Decisions 1 to 5 are sound and are
recorded as adopted.

---

## 2. Verified: what the round actually fixed

| Claim | Verified how | Result |
|---|---|---|
| The dash rule now lives in the renderers, not a checklist | read `tools/nodash.py`, ran it | correct: no silent substitution, raises with the offending snippet, `soft=True` for check runs |
| Both builders call it and refuse to write a page with a dash | read the diff in `tools/build_polity.py` and `tools/build_book.py` | correct |
| A pre-commit hook runs the same scan | `tools/hooks/pre-commit`, `install.sh` | present |
| The whole site is clean, not just the seven surfaces | codepoint scan of every `polity/*.html` | confirmed: zero dash codepoints in all 35 root pages |
| Seven served surfaces clean | `python3 tools/nodash.py` | clean, exit 0 |
| The coaching line is off all 32 pages, canonical line in its place | scanned every page | correct: 32 pages carry the Laxmikanth, 1935 Act and CAD line |
| Coaching residue remains only outside the book | site-wide search | only `polity/archive/` and `polity/work/archive/superseded/`, which are not served |
| The stray caption number came from a renderer bug | inspected the two surviving `470.0` matches | correct: both are legitimate `y="470.0"` text coordinates, the caption defect is gone |
| Joint Select Committee: Lothian removed | searched for Lothian in 1B | gone, and the body text's Linlithgow line stands |
| `platekit` measures labels before drawing, and self tests pass | `python3 tools/platekit.py --test` | 7 checks passed |
| 139 figures sorted into piles by rule | `19-figure-piles.md`, 235 lines | delivered, and the piles are argued rather than asserted |

The new plate at `1f97098`, London 1772, brings part 1A to 47 figures and the
chapter to 139. It is a fair subject for a plate: it carries the proprietors,
the twenty four directors, Parliament and India in one frame, which is the
double government explained as a picture.

---

## 3. Still open after round two

**One chair statement survives and it is wrong.** Figure 55, "The Joint Select
Committee, 1933", still reads: "A Joint Select Committee of both Houses sits
under the chairmanship of Sir Samuel Hoare, Secretary of State for India, to
consider the White Paper of 1933." Hoare moved the bill and answered for it in
the Commons; the committee was chaired by the Marquess of Linlithgow. The
Lothian error is fixed and this one is not, so the chapter now contradicts
itself in two places instead of three. The caption must read: chaired by the
Marquess of Linlithgow, with Sir Samuel Hoare as Secretary of State.

**Everything else in the round one defect list now stands as fixed**, except
the coverage work, which was never in scope for this round.

**Coverage remains the whole of the outstanding substance.** No fact register is
in the tree yet, no ledger, no women, no Madhya Pradesh events, no Khilafat.
Decisions 2 and 4 commit to these, and the order the round proposes (register,
receipts, reconciliation at zero, then the ledgers) is the right order.

---

## 4. Merge record

`6658838` merges round two into this branch with no conflict. Verified after
the merge, on this branch's tree:

- `python3 tools/nodash.py`: the seven surfaces clean, exit 0.
- `python3 tools/check_polity.py`: 35 pages, 574 diagrams, all clean.
- The audit folder is intact: charter, both briefs, the plate plan, the review,
  the attestation and the prototype plate.
- `tools/`: `nodash.py`, `platekit.py`, `pile_sort.py` and the hook are present.

Two branches are no longer divergent for chapter 01: this branch is a superset.
The round two branch should now be retired or rebased on this one, so that the
next round does not repeat the missing-folder confusion.

---

## 5. Instruction for round three

1. Read the three working papers from this branch, and the prototype plate.
2. Fix the Hoare caption. It is one sentence and it is the last chair defect.
3. Then the fact register, the receipts and the reconciliation at zero, in that
   order, before any new prose.
4. Draw the charter plate with `platekit`, and record in the plate register the
   prose it deletes, which is what the editor's section 1.1 complaint requires.
5. Do not cut length. Decision 3 stands.
