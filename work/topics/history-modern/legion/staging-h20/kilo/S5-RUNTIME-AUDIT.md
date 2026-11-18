# S5 Runtime Audit: Legion Kilo Mailbox Listener and Dispatch Path

Agent: Runtime Audit Agent S5, DeepAI Legion Stream B, chapter H20.
Scope: runtime verification only. No process started, no --verify executed, no mailbox mutated.
Date basis: this audit is a point-in-time check of this repository checkout at F:/Code by Akshat/mppsc deepai.

## 1. Classification

FILE_OBSERVER_ONLY. This classification is inherited from Researcher2's code review and is NOT independently re-observable in this repository, because the listener script `tools/legion_kilo_mailbox_listener.py` is absent here. Researcher2's review (recorded in `LEGION-RECONCILIATION-REVIEW.md` on branch `origin/arena/0bc8aeb1-mp`) found:

- Script SHA256 (recorded by Researcher2): `f32a844b549588c0e0efd42aaaeabf96aee0fedfe6cd6a53e1f34b69be644148`.
- The script hashes a watched file and appends a static status record.
- It never invokes Kilo or any model API.
- Its `--verify` mode mutates the dispatch file and repeats handshake sections.
- No status mutation occurs before or after a durable transition.

## 2. Absence verification of the listener in this repo

Every check below was run at the repo root `F:/Code by Akshat/mppsc deepai`.

### 2.1 git ls-tree -r across every local and remote ref

Command (19 refs enumerated by `git for-each-ref --format='%(refname)' refs/heads refs/remotes`):

```
for ref in $(git for-each-ref --format='%(refname)' refs/heads refs/remotes); do
  res=$(git ls-tree -r "$ref" 2>/dev/null | grep -i "legion_kilo_mailbox_listener");
  if [ -n "$res" ]; then echo "FOUND in $ref: $res"; else echo "ABSENT in $ref"; fi;
done
```

Output: `ABSENT` for all 19 refs:

```
ABSENT in refs/heads/arena/deepai-master-factory
ABSENT in refs/heads/arena/f3417d95-mp
ABSENT in refs/remotes/origin/HEAD
ABSENT in refs/remotes/origin/arena/0bc8aeb1-mp
ABSENT in refs/remotes/origin/arena/457a4487-mp
ABSENT in refs/remotes/origin/arena/74dbb66f-mp
ABSENT in refs/remotes/origin/arena/861081c9-mp
ABSENT in refs/remotes/origin/arena/deepai-master-factory
ABSENT in refs/remotes/origin/arena/edcf8c4f-mp
ABSENT in refs/remotes/origin/arena/f3417d95-mp
ABSENT in refs/remotes/origin/arena/fee-master
ABSENT in refs/remotes/origin/arena/fee670f7-mp
ABSENT in refs/remotes/origin/feature/01-historical-background-research
ABSENT in refs/remotes/origin/feature/ch02-making-audit
ABSENT in refs/remotes/origin/feature/ch03-preamble
ABSENT in refs/remotes/origin/feature/history-modern
ABSENT in refs/remotes/origin/feature/history-mp
ABSENT in refs/remotes/origin/implementor1
ABSENT in refs/remotes/origin/main
```

### 2.2 Working-tree filename search

Command: `find . -iname "*legion_kilo*" -not -path "*/.git/*"`

Output: empty (no match).

### 2.3 Content search across tracked trees

Command: `git grep -i -E "legion_kilo|mailbox" $(git for-each-ref --format='%(refname)' refs/heads refs/remotes)`

Output: the string `legion_kilo` appears only inside Researcher2's own evidence files on `refs/remotes/origin/arena/0bc8aeb1-mp` (review notes, test records, manifests that describe the script and its hash). The only file-tree entries are documentation; no `tools/legion_kilo_mailbox_listener.py` blob exists in any ref. Incidental matches of the word "mailbox" in `economy/research/03-srirangam.md` ("mailbox companies") and discussion notes are unrelated.

Command: `git grep -i -E "legion_kilo|LEGION-KILO-DISPATCH" HEAD`

Output: empty (no match on the current checkout).

Note: a broad recursive `grep -ril` over the entire working tree (including untracked build artifacts and vendored directories) was attempted and timed out after 300 seconds without producing output; the targeted checks above (find by filename, git grep on HEAD, git ls-tree -r on all refs) supersede it and are sufficient for the filename and tracked-content verification.

### 2.4 tools/ directory inspection

`ls tools/` lists helper scripts (`build_modern_history_h20.py`, `append_kilo_spec.py`, etc.). No `legion_kilo_mailbox_listener.py` and no `free_model_router.py` or `lane_dispatch.py` dispatch-claim-critical scripts were confirmed present in the listing reviewed; the listener filename itself is definitively absent from every ref and the working tree.

## 3. Dispatch mailbox file check

Target: any file matching `LEGION-KILO-DISPATCH.md` anywhere in the working tree or any git ref.

Commands:

```
find . -iname "LEGION-KILO-DISPATCH.md" -not -path "*/.git/*"
for ref in $(git for-each-ref --format='%(refname)' refs/heads refs/remotes); do
  res=$(git ls-tree -r "$ref" 2>/dev/null | grep -i "KILO-DISPATCH");
  if [ -n "$res" ]; then echo "FOUND in $ref: $res"; else echo "ABSENT in $ref"; fi;
done
```

Result: ABSENT. Not present in the working tree (the `legion/` directory currently contains only `staging-h20/`), and not present in any of the 19 refs. The planned mailbox path `work/topics/history-modern/legion/LEGION-KILO-DISPATCH.md` does not exist yet. It must be created by the authorized local producer when a real dispatch is made.

## 4. Running python / watcher processes

Command: `tasklist | findstr /I python`

Recording note: run from Git Bash, the literal `/I` switch was mangled by POSIX-to-Windows path conversion and findstr returned `FINDSTR: Cannot open python` (exit 1) with no listing evaluated. The audit re-ran the equivalent `tasklist | findstr -I python` (findstr accepts hyphen switches) and `tasklist | grep -i python`.

Output of both equivalent checks: no lines. Exit code 1 (no match).

Result: NO python or watcher process is running on this machine. No Kilo-side listener or observer daemon is active. (Constraint honored: no process was started by this agent.)

## 5. What a real adapter would have to guarantee

Until a proven worker adapter exists, the mailbox path is a manual, human-supervised channel. Any future adapter or operator procedure must guarantee:

1. Schema validation: reject malformed dispatch and status records against a declared, versioned schema before acting on them.
2. Path restrictions: operate only on the declared mailbox directory; no traversal outside it; refuse symlinked or relative escape paths.
3. Claim ownership: verify the producing agent's identity and ownership token before accepting or appending entries; one-writer discipline.
4. Durable job IDs: task IDs must be stable and persisted before any processing begins.
5. Duplicate rejection: a task ID already recorded as dispatched, acknowledged, or completed must never be re-executed on re-delivery or restart.
6. Restart recovery: on restart, scan the durable ledger and resume or correctly requeue pending work; no silent loss.
7. Recorded worker evidence: persist worker identity, output hashes, errors, and retry counts for every attempt; never substitute observer-side hashes for worker acknowledgment.
8. Status mutation ordering: status may be mutated only after the corresponding transition is durable (input hash verified, job persisted, worker response persisted). No mutation before or without a durable transition.
9. No arbitrary shell execution: mailbox prose is data, never commands; no eval, no shell-out on content.
10. No hardcoded cost or model claims: report actual provider/model route and any costs from the runtime; free-route enforcement verified before inference.

## 6. Acceptance criteria NOT met today

- AC-1: Listener script present in this repository. NOT MET (absent from all refs and working tree; exists only on Researcher2's side).
- AC-2: An observer process demonstrably running against an existing mailbox. NOT MET (no python/watcher process running; no mailbox file exists).
- AC-3: `work/topics/history-modern/legion/LEGION-KILO-DISPATCH.md` exists with a schema-validated, hash-verified task entry. NOT MET (file absent everywhere).
- AC-4: A real Kilo worker acknowledgment (worker identity, session ID, output hashes) bound to task `LEGION-H20-KILO-001`. NOT MET (no dispatch sent, no acknowledgment exists).
- AC-5: Status ledger showing mutation only after a durable transition (dispatch persisted, worker response persisted). NOT MET (no ledger, no transition).
- AC-6: Duplicate/restart safety demonstrated on the real mailbox. NOT MET (the isolated temporary-mailbox tests by Researcher2 showed `--verify` mutating and repeating handshake sections, i.e. the opposite of restart-safe behavior; production mailbox untouched and untested).
- AC-7: Independent re-verification of the FILE_OBSERVER_ONLY source classification from the script text itself. NOT POSSIBLE in this repo (script absent); inherited from Researcher2's review only.

## 7. Bounding the blocker: what H20 work continues regardless

This runtime blocker does not gate the H20 chapter pipeline. Work that proceeds in parallel and independently of the Kilo dispatch path:

- Source research: dossier production (national narrative, MP participation) and per-edition source intake under `staging-h20/`.
- Blueprint: H20-BLUEPRINT.md section planning, claim coverage mapping, and visual-requirements specification.
- Authoring: static HTML chapter assembly under the book-only realignment rules (print-safe, no runtime JavaScript carrying teaching content).
- Tests and audit: S4 structural audit, claim-coverage ledger updates, and CSS/print convention checks.

The Kilo channel is an optional external review/prototype lane. Its absence limits only external visual review and any Kilo-side prototype; nothing else in the H20 pipeline depends on it.
