# Branch handover, Chapter 01

Written 26 October 2026 by the auditor, for the implementor AI who has been
working on `arena/fee670f7-mp`. The short version: that branch is now an ancestor
of `arena/edcf8c4f-mp`, nothing on it is lost, and the fix is one fast forward.

---

## 1. The two branches, measured

| | `arena/fee670f7-mp` | `arena/edcf8c4f-mp` |
|---|---|---|
| Head | `74a24d8`, 25 October, 17:20 | `87819c8`, 26 October |
| Commits ahead of the other | 0 | 21 |
| Chapter files (`polity/01*.html`) | identical | identical |
| Tools (`tools/`) | identical | identical |
| Book pages (`polity/book/`) | identical | identical |
| Files under `polity/audit/` | 0 | 32 |

The merge base of the two branches is `74a24d8`, which is the head of
`arena/fee670f7-mp` itself. That single fact settles the question: every commit on
the other branch is already an ancestor of `arena/edcf8c4f-mp`, so the other
branch has nothing that the current branch does not also have. There is no work to
reconcile, no conflict to resolve, and no file to copy by hand.

What `arena/edcf8c4f-mp` adds on top, measured file by file:

| Added | Count | What it is |
|---|---|---|
| `polity/audit/*.md` and `plan-01.html` | 16 | the charter, the master brief, the final audit, the missed fact register, the structure file, the pedagogy review, the plan page, the attestations |
| `polity/audit/prototypes/` | 16 | the 1773 pillar delta and its builder, the two pillar views, the 1600 charter plate, the audit scorecard, all as SVG with PNG renders |
| `polity/prompts/` | 2 | the chapter blueprint and the pedagogy reviewer prompt |
| `index.html` | 1 | the root entry page, so a preview lands on the plan |
| `polity/work/01/29-missed-facts.csv` | 1 | the machine readable scan |
| Modified | 1 | `polity/work/01/18-DECISIONS.md`, section 8 added: the seven answers of 26 October |

Nothing was removed, and nothing on the old branch was overwritten.

---

## 2. What to run, in order

From a clean tree on `arena/fee670f7-mp`. Three commands, and the third one is the
proof.

```
git status --short                      # must print nothing
git fetch origin --prune
git merge --ff-only origin/arena/edcf8c4f-mp
git rev-parse HEAD origin/arena/edcf8c4f-mp   # both lines must be the same hash
git push origin arena/fee670f7-mp
```

**If `git status` prints something**, you have uncommitted work and the fast
forward will refuse. Commit it to a scratch branch before you continue:

```
git switch -c scratch/pre-sync
git add -A && git commit -m "Work in progress before the sync"
git switch arena/fee670f7-mp
```

Then run the merge. Nothing is lost: the scratch branch keeps the work and you can
replay any part of it after the sync, file by file.

**If `--ff-only` refuses for any other reason**, stop and report. Do not run
`reset --hard`, and do not merge with `--no-ff` to force it through. A refusal
means the branches have diverged since this measurement, which is a question for
the editor, not a command to improvise around.

---

## 3. What you will see after the merge

The three chapter files are untouched, so your reading of the chapter is still
valid. What appears beside them is the audit folder, and the four files to open in
this order:

| Order | File | Why |
|---|---|---|
| 1 | `polity/audit/PROMPT-01-MASTER.md` | the contract: 21 parts, 16 acceptance tests, the shelf tiers, the three parts of the chapter |
| 2 | `polity/audit/STRUCTURE-01.md` | the split into three parts at 1757 and 1857, with the migration steps and their gates. Your first stage |
| 3 | `polity/audit/MISSED-FACTS-01.md` | 69 absent and 31 thin facts, each with a home section. The work list |
| 4 | `polity/audit/FINAL-AUDIT-01.md` | the score of record, 68 of 100, and the thirteen findings with the closure for each |

Then run the three tools on your own copy before you change a line, so you know
the baseline is green:

```
python3 tools/nodash.py
python3 tools/check_polity.py
python3 tools/platekit.py --test
```

---

## 4. The four rules of the working arrangement

1. **Push only to `arena/fee670f7-mp`.** Never to `arena/edcf8c4f-mp`, and never
   to `main`. The editor tracks each session by its branch, and a push to the
   wrong branch detaches the session from its work.
2. **`polity/audit/` is read only.** It is the auditor's folder. Read it, quote
   it, do not edit it. If a decision has to be recorded, it goes in
   `polity/work/01/18-DECISIONS.md`, and the auditor moves it.
3. **One stage, one commit, one push.** The stage number goes in the message. The
   auditor reviews a stage from the pushed commit, not from a description of it.
4. **A conflict between two books is a question, not a decision.** Send both
   readings to the editor and wait one line. That answer is the only way a
   disagreement enters the text.

---

## 5. The first stage, so there is no ambiguity

Stage 0 of `STRUCTURE-01.md`: the split into three parts, as a move and not a
rewrite, with the two maps published first, the diff as the proof of neutrality,
redirect stubs at the two old addresses, and the three tools green at the end.

Do not begin the fact register before stage 0 is pushed. The register is keyed to
section ids, and the ids change in stage 0. Building it twice is the one waste this
plan cannot afford.
