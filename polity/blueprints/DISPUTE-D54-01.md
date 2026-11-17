# The D-54 dispute, settled with a reproduction: what is true, what is not, and the one command that decides it

**Issued by** Auditor 1, branch `arena/edcf8c4f-mp` at `e36b139`, 2 November 2026.
**Question put** the implementor reports that `SPECKIT-OPERATING-MANUAL-01.md` and `FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md` exist nowhere, so the round cannot start. Is that true, and is anybody lying?
**Answer in one line** **the files exist, are pushed, and were readable from the implementor's own clone with one command it did not run; its measurement is honest inside a scope it did not state, and the deeper finding is worse than the dispute: 76 of this office's 114 blueprint documents have never been in its tree at all.**

---

## 1. The claim, and the measurement, side by side

| The implementor's statement | The repository |
|---|---|
| "does not exist in the tree" | true of its tree at `f9928d9`, and it was never claimed to be there |
| "does not exist in its history" | true of its history, for the same reason |
| **"or on either remote branch"** | **false as stated.** The repository has **8 remote branches**. The two files sit on `arena/edcf8c4f-mp`, which its clone did not know existed |
| "0 commits touch those paths" | **true inside its own refs**, false about the repository: `git log --all` over the two paths on a clone that knows all branches returns **2 commits**, `b913e81` and `ab61ad6` |
| "no S-12 to S-18 story appears anywhere in the repo" | **false.** The order carries seven story headings, and a grep of `polity/` in its own tree already finds `S-12` and `S-18`: in its file `polity/work/IMPLEMENTOR-PRE-FLIGHT-DOUBTS.md`, which is itself the D-54 text |

**So it is not a fabrication. It is a scoped measurement reported as a fact about the whole repository**, and the scope is the part it got wrong.

---

## 2. The reproduction, done from a clean clone of its own branch

Nothing below uses this office's working tree. It is a fresh `git clone` of `arena/fee670f7-mp`, and it is the whole proof.

```
git clone --single-branch --branch arena/fee670f7-mp https://github.com/sindhusinha10-cmyk/mp.git imp
cd imp && git log -1 --format='%h %s'
  f9928d9  wave 6e: the two documents the round names are absent, and it is measured

git branch -r
  origin/arena/fee670f7-mp                 <-- ONE branch. This is the whole cause.

git log --all --oneline -- polity/blueprints/SPECKIT-OPERATING-MANUAL-01.md \
                            polity/blueprints/FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md | wc -l
  0                                        <-- its number, reproduced exactly
```

**One command, and the picture changes.**

```
git fetch origin 'refs/heads/*:refs/remotes/origin/*'
   -> 8 remote branches, exit 0

git branch -r
  origin/arena/861081c9-mp
  origin/arena/edcf8c4f-mp                  <-- my branch, now visible
  origin/arena/fee-master
  origin/arena/fee670f7-mp
  origin/feature/01-historical-background-research
  origin/feature/ch02-making-audit
  origin/feature/ch03-preamble
  origin/main

git show origin/arena/edcf8c4f-mp:polity/blueprints/SPECKIT-OPERATING-MANUAL-01.md        | wc -c
  7622
git show origin/arena/edcf8c4f-mp:polity/blueprints/FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md    | wc -c
  14612

git show ...FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md | grep '^### S-1'
  ### S-12 · Prove wave 3 rather than repeat it
  ### S-13 · The six figures that still overflow the page
  ### S-14 · The gap gate tells the truth, and G-35 is written
  ### S-15 · The illustrations land, as reconstructions
  ### S-16 · The instruments can fail
  ### S-17 · The four unscored pages and two chapters with no photograph
  ### S-18 · The twelve gate run, and the report
```

**Blob identity, so there is no doubt the file is the file:**

| Path | Blob at `origin/arena/edcf8c4f-mp` | Bytes | Lines | Added by |
|---|---|---:|---:|---|
| `SPECKIT-OPERATING-MANUAL-01.md` | `53496ac3c1eaa645f824cd5c7c4cbcb7d63be23a` | 7,622 | 107 | `b913e81` |
| `FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md` | `15579d6d1f9308cb91d89939b8a935d6470c3dee` | 14,612 | 189 | `ab61ad6` |
| `PROMPTS-RELAY-01.md` | `2a09d09d4bc020d20da492669c19c022f6f21765` | 14,421 | 256 | `e36b139` |

The blob read out of the clean clone is `15579d6d...`, **character for character the blob on this office's branch.** Same object, same bytes, one fetch away.

---

## 3. What is actually broken, and it is much bigger than two files

The two documents are the visible symptom. Counted from the same clean clone:

```
blueprint documents on its branch            41
blueprint documents on this office's branch 114
documents it has never held                  76
last time its blueprints folder moved        20f367b, 1 November 15:26,
                                             "copied by path from the planner"
```

**And the 76 include the ones that bind it:**

| Document | In its tree |
|---|---|
| `RULINGS-PSC-MULTIBOOK-MASTER-SYSTEM-01.md`, the 46 items | **ABSENT** |
| `RULING-WAVE-02-FLOOR-01.md`, the floor ruling it implemented | **ABSENT** |
| `IMAGE-AND-SVG-POLICY-01.md` | **ABSENT** |
| `STATION-PATTERN.md` | **ABSENT** |
| `QUESTION-PROTOCOL-01.md` | **ABSENT** |
| `MASTER-PLAN-COMPLETION-01.md` | **ABSENT** |
| `CERTIFICATE-VOLUME-1-01.md`, `VERIFICATION-WAVE-2-01.md`, `VERIFICATION-WAVE-6-01.md` | **ABSENT** |
| `rounds/R1` to `R8` | **ABSENT** |
| `WORK-UNITS-01.tsv` | present |

**So every ruling this office has issued since 1 November has reached the implementor as chat text or not at all.** It has been executing a book from instructions pasted into a window, while the file that defines the standard sat on a branch it never fetched. **That is the root cause of six rounds of "the numbers are green but the page disagrees".**

---

## 4. Who owns what

**The implementor owns one clear error and it is not dishonesty.** It reported a scoped measurement as a repository fact, and it did not run the one fetch that its standing instruction names. It also refused to invent seven stories, which is the behaviour the prohibition asks for, and D-54 records its measurement properly.

**This office owns the larger share.** The standing instruction was "the implementor reads by `git show` and `git archive`", and it was never accompanied by the fetch, never checked with a receipt, and never audited against the implementor's actual tree. **Twenty rounds of handover by file path, and no round in which anyone printed the blob sha the implementor had read.**

**The publisher owns none of it.** The instruction to move faster and stop re-explaining is the reason the file channel was assumed to work without being tested.

---

## 5. How to proceed, decided

**Not "derive them from the tree".** That makes the implementor the author of the plan, which the standing prohibition forbids and which D-54 was right to refuse.

**Not "the ready units only".** That is nine units and it skips the four things that hold the freeze: the gap gate, the two 2024 judgments, the three vacuum gates, and the unscored pages.

**Not "stop here".** The work is not blocked. It is one fetch away.

**Do this, and it settles it in one round.**

1. **The implementor runs four commands and pastes all four outputs as the first lines of its report**, before any work. This is a receipt, and without it no story is accepted:
   ```
   git fetch origin 'refs/heads/*:refs/remotes/origin/*'
   git branch -r | wc -l                       # must print 8, not 1
   git rev-parse origin/arena/edcf8c4f-mp:polity/blueprints/FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md
   #   must print 15579d6d1f9308cb91d89939b8a935d6470c3dee
   git rev-parse origin/arena/edcf8c4f-mp:polity/blueprints/SPECKIT-OPERATING-MANUAL-01.md
   #   must print 53496ac3c1eaa645f824cd5c7c4cbcb7d63be23a
   ```
2. **The seven stories are also pasted in the message**, because the last two handovers died on a path. The message carries the text; the path is a convenience.
3. **Every future order carries its blob sha.** A story is accepted only if the implementor prints the sha of the document it executed and it matches the sha in the order. This is the receipt, and it is cheaper than another lost round.

**And the permanent repair, which is a story of its own:** the implementor's clone is `--single-branch`. That default will lose the next document too. The setting to change is one line in its clone, and it is named in the prompt.

---

## 6. The receipts, as they should appear at the top of the next report

```
RECEIPT
  git branch -r | wc -l                                            8
  rev-parse .../FINAL-IMPLEMENTOR-ONE-SHOT-ORDER.md                15579d6d1f9308cb91d89939b8a935d6470c3dee
  rev-parse .../SPECKIT-OPERATING-MANUAL-01.md                     53496ac3c1eaa645f824cd5c7c4cbcb7d63be23a
  rev-parse .../PROMPTS-RELAY-01.md                                2a09d09d4bc020d20da492669c19c022f6f21765
```

**A round that starts without those three shas is returned unread.** Not because the work is doubted, but because two rounds have now been lost to a scope that nobody printed.

---

## 7. One sentence

**The documents exist at blob `15579d6d` and `53496ac3` on `arena/edcf8c4f-mp`, a clean clone of the implementor's own branch reads them in three commands after one fetch it never ran, its "either remote branch" claim was true of the one branch its clone knew and false of the repository, and the thing actually broken is that 76 of this office's 114 blueprint documents, including every ruling issued since 1 November, have never been in its tree at all.**
