# Sync protocol, how the implementor takes the auditor's files without merging

Settled 27 October 2026. The implementor cannot merge `arena/edcf8c4f-mp`. It can read files
from that branch. This file replaces every earlier instruction that said merge, including
step 0 of `ch01-round-4.md`.

The rule in one line: **no merge, no branch switch, no `git add -A`. Fetch the ref, read the
file, materialise only the file you need, and prove it arrived byte for byte.**

---

## 1. Why not merge, and why this is safer

A merge moves the whole tree. In this repository the two branches disagree about which files
exist, because the chapter split into `01a`, `01b` and `01c` happened on the implementor
branch only. A merge therefore drags 67 chapter files across, and every merge is a chance to
lose a chapter edit to a conflict resolved in the wrong direction.

A file read takes exactly one file, from exactly one path, at exactly one commit. It cannot
touch anything else. It is not a downgrade; for this project it is the correct instrument.

What the auditor branch is for: audit reports, instruments, dispatches, work CSVs. What the
implementor branch is for: the chapter. They should overlap in almost no paths, and where
they do the auditor's copy is the reference and the implementor's copy is the working file.

## 2. Fetch once

```
git fetch origin refs/heads/arena/edcf8c4f-mp:refs/remotes/origin/arena/edcf8c4f-mp
```

A plain `git fetch origin` can leave the remote ref stale in this workspace. The explicit
refspec is the one to use. Confirm the head:

```
git rev-parse origin/arena/edcf8c4f-mp
```

## 3. Read a file without writing it

```
git show origin/arena/edcf8c4f-mp:polity/audit/AUDIT-09-research-01.md
```

Use this for reports, dispatches and instruments you are only reading.

## 4. Materialise a file you must consume

For a CSV or a script that a tool will read, put it in the tree:

```
git checkout origin/arena/edcf8c4f-mp -- polity/work/01/33-absent-facts-research.csv
```

Name every path. Never name a directory, and never `git checkout <ref> -- .`, which is the
same failure as `git add -A` in a different disguise.

If `git checkout` is unavailable, this is byte equivalent for text files:

```
git show origin/arena/edcf8c4f-mp:polity/work/01/33-absent-facts-research.csv \
  > polity/work/01/33-absent-facts-research.csv
```

## 5. Prove it arrived

The blob hash is the receipt. Two commands, and the two lines must be identical:

```
git rev-parse origin/arena/edcf8c4f-mp:polity/work/01/33-absent-facts-research.csv
git hash-object polity/work/01/33-absent-facts-research.csv
```

If they differ, the file did not arrive and nothing downstream may be trusted. This is the
whole reason the protocol exists: "I read the register" is a claim, and a hash is not.

## 6. What to take, as of `9b785ec`

| Path | Why |
|---|---|
| `polity/work/01/33-absent-facts-research.csv` | the 24 adjudicated facts, with verdicts and corrections |
| `polity/audit/AUDIT-09-research-01.md` | the reasoning behind each verdict |
| `polity/audit/AUDIT-08.md` | the verification of `77f700e`, rubric 84 |
| `polity/audit/RULING-01-panels-vs-prose.md` | a converted page replaces the station prose |
| `polity/audit/prototypes/fact_coverage.py` | the number gate, run it, do not edit it |
| `polity/audit/prototypes/clarity_scan.py` | now empty safe, run it, do not edit it |
| `polity/prompts/ch01-round-4.md` | the pilot dispatch |
| `polity/prompts/ch01-page-system.md` | the panel grammar |

`clarity_scan.py` and `fact_coverage.py` are instruments. Materialise them under
`polity/audit/prototypes/`, run them, and never edit them. If one is wrong, report it and I
fix it at source, which is what happened with the empty chapter crash.

## 7. What never crosses

- The chapter files `01a`, `01b`, `01c`. Your branch owns them; mine carries stale copies
  and a `git checkout` that named a directory once swept 67 of them. Name files, always.
- Any generated CSV that both branches write to the same path. My scans go to dated names,
  `31-clarity-scan-at-22ed03f.csv`, for exactly this reason.
- Git history. Never cherry pick, never rebase onto mine.

## 8. If the fetch fails

Report the error, do not fall back to copying text out of a chat message. A register retyped
by hand is a register with new errors in it, and this project has already paid for that once:
16 of 24 rows in the last delivery were malformed on arrival.
