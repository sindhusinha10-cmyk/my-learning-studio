# Git Playbook

Status: ACTIVE DESIGN RECORD
Date: 2026-11-18 (IST)
Parent: `00-CHARTER.md`
Raw evidence: `records/git-recon-2026-11-18.txt`

This playbook is the only sanctioned way this workstream touches git. It is deliberately narrow. Every command here is either read only, or a write that the owner has authorised in writing.

## 1. Two classes of command

### 1.1 Always permitted, read only

These mutate nothing and may be run at any time:

```bash
git rev-parse <ref>
git rev-list --left-right --count A...B
git merge-base A B
git merge-base --is-ancestor A B
git log -1 --format='%h %ci %s' <ref>
git show <ref>:<path>
git cat-file -p <type> <object>
git cat-file -e <ref>:<path>
git ls-tree -r --name-only <ref> -- <path>
git diff --name-status <ref> <ref>
git diff --stat <ref> <ref>
git merge-tree <base> <ours> <theirs>
git status --porcelain
git rev-parse <ref>:<path>
```

`git merge-tree` is included deliberately. It computes a merge result in memory and writes no ref. It is the correct way to preview conflict risk without merging.

### 1.2 Forbidden without an explicit written owner instruction

```bash
git commit          git merge           git push
git reset           git checkout        git switch
git branch <name>   git tag             git stash
git clean           git add             git rebase
git cherry-pick     git revert          git filter-branch
git update-ref
```

`git update-ref` appears here even though section 3 uses it. Section 3 is a protocol for a moment the owner has already authorised. Until then, `update-ref` is forbidden.

## 2. Read-only branch reconnaissance

Run in this order. Record the command and its exact output. Never paraphrase a hash.

### 2.1 Identify the tips

```bash
git rev-parse HEAD
git rev-parse origin/arena/deepai-master-factory
git rev-parse origin/arena/f3417d95-mp
git for-each-ref --format='%(refname) %(objectname:short)' refs/remotes
```

Observed 2026-11-18:

| Ref | Tip |
|---|---|
| `HEAD` | `0ffc7bf3f2a118628b56f22e9a2dc50c2347442d` |
| `origin/arena/deepai-master-factory` | `6f9aedad1808b218cd609968e646167db520bd7d` |
| `origin/arena/f3417d95-mp` | `f3cb4d1670b7e4712c52562050f98fbf9b832a23` |

### 2.2 Establish ancestry before assuming any

```bash
git merge-base A B
git merge-base --is-ancestor A B ; echo $?
```

`--is-ancestor` is the only trustworthy test. A `git log --oneline A..B` that prints commits proves B has commits A lacks. It does not prove A is an ancestor of B. Always run both directions.

Observed: `merge-base(HEAD, origin/arena/deepai-master-factory)` is `6e1e89773f09faff7bffe54d0dfec0a03f17eac6`, and `--is-ancestor` returns exit 1 in both directions. The two tips are disjoint after the shared base.

### 2.3 Count divergence

```bash
git rev-list --left-right --count HEAD...origin/arena/deepai-master-factory
```

The three-dot form is required. The two-dot form gives a misleading single number.

Observed: `4	19`. Left is local only, right is remote only.

### 2.4 Read a file on another branch without switching

```bash
git show <ref>:<path>
```

Never `git checkout <branch>` to look at a file. Never `git stash` to look at a file. Both mutate state for a read.

### 2.5 Verify frozen bytes at every ref of interest

Read the blob, count its bytes, count CRLF pairs, and hash it. The reference script:

```bash
python - <<'PY'
import hashlib, subprocess
refs = ["0ffc7bf3", "305fb84", "6f9aeda", "f3cb4d16", "524885b"]
for r in refs:
    for p in ["work/topics/history-1858/content/draft-r4.html",
              "work/topics/history-1858/content/draft-r4-claims.yaml"]:
        try:
            b = subprocess.run(["git","show",f"{r}:{p}"],
                               capture_output=True, check=True).stdout
            print(r, p.split("/")[-1], len(b), b.count(b"\r\n"),
                  hashlib.sha256(b).hexdigest())
        except subprocess.CalledProcessError:
            print(r, p.split("/")[-1], "ABSENT")
PY
```

Note on a trap: piping `git show` into `tr -d -c '\r' | wc -c` counts carriage returns, which on a CRLF file equals the CRLF count. It is not a byte count. Use Python for byte counts and hashes. Shell pipelines on Windows can silently alter line endings.

## 3. The commit protocol

### 3.1 Why the plumbing path exists

A normal `git commit` has hung in this workspace on a lazy fetch of object `85a36d61...` in this partial clone (blob filter, `--filter=blob:none`). A hung commit is worse than a failed one because it blocks the index.

The plumbing path writes a commit without triggering the lazy fetch, because it never needs to materialise blobs it does not already have.

### 3.2 The plumbing sequence

Only after the owner has authorised a commit, and only from the designated release seat:

```bash
# 1. Stage exactly the intended paths.
git add -- <path> <path>

# 2. Confirm what is staged. Never skip this.
git diff --cached --name-status

# 3. Write the tree, tolerating objects this partial clone has not fetched.
git write-tree --missing-ok

# 4. Create the commit object against the intended parent.
git commit-tree <tree> -p <parent> -m "<message>"

# 5. Only now move the branch ref.
git update-ref refs/heads/<branch> <new-commit> <old-commit>

# 6. Verify.
git rev-parse refs/heads/<branch>
git log -1 --format='%H %P %s'
```

`--missing-ok` is not a licence to commit a broken tree. It tolerates missing blobs in a partial clone. It does not tolerate a missing path. Verify `--cached --name-status` at step 2 and verify the tree contents at step 3 with `git ls-tree -r <tree> -- <path>`.

`git update-ref` takes the old value as a third argument for a reason: it makes the ref move compare and swap. If the branch moved underneath the seat, the update fails instead of clobbering. Always pass the old value.

### 3.3 Messages

Format: `<type>(<scope>): <imperative summary, lower case, no trailing period>`

Types in use: `feat`, `fix`, `docs`, `chore`, `test`, `refactor`.

Rules:

1. Zero em dashes and zero en dashes in the message.
2. No claim of approval in the message. `feat(factory): close 1858 r4 teaching and technical review` is a factual statement of what the commit records. `feat: approve 1858` is not permitted.
3. If the commit moves frozen bytes, the message must name the expected SHA-256. The arena line did this correctly at `6f9aeda`.

## 4. CRLF and byte preservation

### 4.1 The rule

The frozen pair is stored and retrieved as CRLF. Any commit, checkout, or tool that normalises them has destroyed the reviewed artifact.

Frozen state:

| File | Bytes | CRLF | SHA-256 |
|---|---:|---:|---|
| `draft-r4.html` | 53,257 | 937 | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` |
| `draft-r4-claims.yaml` | 25,399 | 634 | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` |

### 4.2 The two `.gitattributes` rules in the repository

The two lines disagree, and this is the single most dangerous difference between them.

Local line, at `0ffc7bf3`, blob `d652d59a`:

```text
# Preserve exact reviewed bytes for the frozen teaching artifacts.
work/topics/history-1858/content/*.html -text
work/topics/history-1858/content/*.yaml -text
```

Arena line, at `6f9aeda`, blob `6d0b7213`:

```text
# Preserve reviewed CRLF bytes for content files
work/topics/history-1858/content/draft-r4.html -text
work/topics/history-1858/content/draft-r4-claims.yaml -text
```

Behavioural difference, derived from the two texts:

1. The local glob covers r1, r2, and r3 as well as r4. The arena form covers only the frozen pair.
2. Both forms protect the frozen pair. The frozen hashes therefore survive a merge under either rule.
3. The local form would, on the next `git add` of r1 to r3, store CRLF blobs for them. That changes their stored bytes from the current LF form. r1 to r3 are not frozen and are not reviewed, so this is a storage change rather than an integrity failure, but it is a visible diff of roughly 900 lines per file and it will look like a content change in review.
4. The arena form leaves r1 to r3 normalised to LF, which matches their current stored bytes on the arena line.

Neither form is wrong. The choice is the owner's, and it belongs to the canonical line decision.

### 4.3 Verification after any write

Never trust that bytes survived. Measure.

```bash
python - <<'PY'
from pathlib import Path
import hashlib
for p in [Path("work/topics/history-1858/content/draft-r4.html"),
          Path("work/topics/history-1858/content/draft-r4-claims.yaml")]:
    b = p.read_bytes()
    print(p.as_posix(), len(b), b.count(b"\r\n"), hashlib.sha256(b).hexdigest())
PY
```

Run this:

1. Before touching the directory.
2. After any staging operation.
3. After reading the file back out of the commit with `git show`.
4. Before any push proposal.

If any of the six numbers moves, stop and report. Do not repair by re-normalising. Report the divergence.

### 4.4 A known trap

`core.autocrlf` and `.gitattributes` interact. With `-text` set, `core.autocrlf=true` does not normalise the path. With `-text` absent, it may. Do not assume; measure with the script above. A checkout on a machine with `core.autocrlf=true` and no `-text` rule would produce CRLF on disk and LF in the object store, which is exactly the `524885b` and `f3cb4d16` failure mode.

## 5. Hash verification

### 5.1 What a hash proves

A SHA-256 proves that two byte sequences in this workspace are the same sequence. It proves nothing else:

1. It does not prove the file came from the publisher it names.
2. It does not prove the content is factually correct.
3. It does not prove a review ran at the commit that stores it.

Record the limit next to the number, every time.

### 5.2 Blob hash versus content hash

`git rev-parse <ref>:<path>` returns the git blob ID, which is a SHA-1 over a header plus the bytes. It is not the file SHA-256. Report both, labelled.

Observed example: `decisions/DR-1858-002-PROGRESSION-R4.md` has git blob `f3c37a6c` at both `0ffc7bf3` and `6f9aeda`. That is a same-blob proof and it is legitimate, but it is not a SHA-256 and must not be quoted as one.

### 5.3 Review binding

A review is valid only for the exact hash it names. A review naming `dfb01b45` is valid for a file whose SHA-256 is `dfb01b45` regardless of which commit carries it. That is why the freeze register binds to hashes and not to branch tips.

The inverse is not true. A commit carrying the right hash does not inherit a review that was run somewhere else. The frozen pair at `6f9aeda` has valid byte binding and no commit-level review provenance. Both statements are true at once and both must be recorded.

## 6. Push conditions

A push requires all of the following. It is not a checklist of preferences.

1. The owner has named the canonical r4 line in writing. Decision 1 of the knowledge transfer master is unanswered today, so this condition fails now.
2. The canonical placement commit exists locally and carries both frozen hashes.
3. The freeze register, artifact, reviews, decision records, checkpoint, and gaps are in one commit, as the pilot gate review requires in its next action 8.
4. The pre-push byte verification script has been run and printed the expected six numbers, and the output is in `records/`.
5. The full test matrix section required for the release gate is not `NOT_RUN` for anything that the gate names as blocking.
6. The owner has authorised the push itself. Authorising the canonical line is not authorising a push.
7. No file over 100 MB is in the pushed range.
8. The recipient ref is named explicitly. A bare `git push` that pushes all branches is never permitted.

Until all eight hold, the answer to a push request is no, with the failing condition named.

## 7. Conflict reporting

### 7.1 Preview, do not perform

```bash
git merge-tree $(git merge-base A B) A B
```

The output is the truth about conflict risk. Run it before proposing any merge. It writes nothing.

### 7.2 Observed conflict profile between `0ffc7bf3` and `6f9aeda`

Real output recorded in `records/git-recon-2026-11-18.txt`, section 8. A merge of these two tips would conflict in:

| Path | Type | Consequence |
|---|---|---|
| `.gitattributes` | added in both, different blobs | The byte preservation rule itself is contested |
| `.gitignore` | changed in both, different blobs | Ingest scope is contested |
| `draft-r1.html`, `draft-r1-claims.yaml` | added in both, different blobs | Line ending only, content equal |
| `draft-r2.html`, `draft-r2-claims.yaml` | added in both, different blobs | Line ending only, content equal |
| `draft-r3.html`, `draft-r3-claims.yaml` | added in both, different blobs | Line ending only, content equal |

Additional asymmetry that a merge would silently resolve by taking one side:

| Path group | Local | Arena |
|---|---|---|
| `work/topics/polity-art136/**` | present | absent |
| `work/factory/COLD-START-CHECK.md` | present | absent |
| `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md` | absent | present |
| `prompts/consultation/**`, `work/researcher-1/**`, `work/researcher-2/**` | absent | present |
| `check_subtopics.py`, `fix_dashes.py`, `run_backend.bat`, `test_backend.py` | absent | present |
| `work/section10_verbatim.txt`, `work/rag-claude-reply-prompt.md` | absent | present |

A merge is therefore not a byte operation. It is a set of content decisions about which Article 136 posture and which helper scripts survive. That is a content and ownership decision, not a git decision.

### 7.3 The reporting format

Every conflict report this workstream produces carries:

```text
CONFLICT REPORT
base:        <sha>
ours:        <sha> (<branch>)
theirs:      <sha> (<branch>)
command:     git merge-tree <base> <ours> <theirs>
conflicted:  <count>
paths:       <path> <ours blob> <theirs blob> <base blob> <classification>
content-equal-after-lf-normalisation: yes|no|not-tested
silent-resolutions: <path> (present on one side only)
recommendation: none. Owner decision required: <decision id>
```

The recommendation line is always `none` at this stage. This workstream reports conflicts. It does not resolve them.

## 8. What this workstream has not done

Recorded so no future reader mistakes absence for compliance:

1. No commit was made.
2. No ref was written.
3. No merge was performed.
4. No push was performed.
5. No branch was created or switched.
6. No frozen byte was modified. Verified before and after: see `records/frozen-hash-check-2026-11-18.txt`.
