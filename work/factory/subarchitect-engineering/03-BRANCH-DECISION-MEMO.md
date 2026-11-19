# Branch Decision Memo: Local `0ffc7bf3` versus Remote `6f9aeda`

Status: MEMO FOR OWNER DECISION. NO RECOMMENDATION IS BINDING AND NO ACTION IS AUTHORISED.
Date: 2026-11-18 (IST)
Author: Sub-Architect, Engineering, Git and Release
Evidence: `records/git-recon-2026-11-18.txt`
Owner decision id: knowledge transfer master, section 17, item 1

## 1. Summary

Two tips carry the frozen r4 byte pair and there is no recorded authority for either. They are disjoint. Neither is an ancestor of the other. This memo states what is observed, what follows from it, and the options with their consequences. It does not choose.

The engineering-relevant new finding in this memo is that the two lines are content-equal for every history 1858 file and for every frozen governance record. They differ in line endings for r1 to r3, in two repository rule files, and in which non-pilot files exist at all. That changes the shape of the decision: this is not a dispute about which bytes are correct for the pilot. It is a decision about which repository contents around the pilot are canonical.

## 2. The two candidates

| | Local line | Remote line |
|---|---|---|
| Branch | `arena/deepai-master-factory` (local ref) | `origin/arena/deepai-master-factory` |
| Tip | `0ffc7bf3f2a118628b56f22e9a2dc50c2347442d` | `6f9aedad1808b218cd609968e646167db520bd7d` |
| Tip subject | `chore(queue): record Article 136 source hold` | `fix(factory): commit exact CRLF blobs for draft-r4 and draft-r4-claims matching frozen SHA-256` |
| Tip time | 2026-11-18 06:07:58 +0530 | 2026-11-18 13:45:09 +0530 |
| Commits after shared base | 4 | 19 |
| Ancestor of the other | no | no |
| Carries frozen pair | yes | yes |

Also on the frozen pair, and both ancestors of `0ffc7bf3`:

| Ref | SHA | Role |
|---|---|---|
| `305fb84b075960902e86f411d8e36d63281a8b36` | ancestor of `0ffc7bf3` | The local commit that first stores the exact CRLF pair |
| `350bdf3b326b92f4402890481fad206a845c2c5c` | ancestor of `305fb84` | The commit the r4 reviews name as local HEAD. It does not contain the r4 files. |

Superseded, not frozen, on the remote line:

| Ref | Frozen pair state |
|---|---|
| `524885b460b9e9987c81adc083f530c2ea3626b7` | LF copies. HTML 52,320 bytes `0fc3ec7d...`, claims 24,765 bytes `a2b13a32...` |
| `f3cb4d1670b7e4712c52562050f98fbf9b832a23` | LF copies, same hashes. Adds `.gitattributes` but does not replace the stored blobs |

## 3. Divergence, observed

```text
$ git merge-base HEAD origin/arena/deepai-master-factory
6e1e89773f09faff7bffe54d0dfec0a03f17eac6

$ git rev-list --left-right --count HEAD...origin/arena/deepai-master-factory
4	19

$ git merge-base --is-ancestor HEAD origin/arena/deepai-master-factory
exit 1
$ git merge-base --is-ancestor origin/arena/deepai-master-factory HEAD
exit 1
```

Shared base: `6e1e89773f09faff7bffe54d0dfec0a03f17eac6`, 2026-11-18 03:11:54 +0530.

Local line after the base:

```text
6e1e8977 shared base
  -> 350bdf3b  04:12:02  chore: initialize DeepAI factory reference ignores
  -> 305fb84b  06:04:08  feat(factory): close 1858 r4 teaching and technical review
  -> 0ffc7bf3  06:07:58  chore(queue): record Article 136 source hold
```

Remote line after the base, in time order:

```text
6e1e8977 shared base
  -> cbea5963  11:03:43  feat(polity): provide canonical official bare text ... Article 136
  -> 524885b4  11:39:29  feat(factory): integrate DeepAI r4 reviewed lesson, decision records, audit proofs
  -> a01a46cf  13:10:52  feat(factory): add multi-provider free model integration architecture
  -> f3cb4d16  13:11:37  fix(factory): preserve exact reviewed CRLF byte hashes
  -> 6f9aeda0  13:45:09  fix(factory): commit exact CRLF blobs matching frozen SHA-256
```

Observation: the remote line reached the frozen pair at 13:45, about seven and a half hours after the local line reached it at 06:04. Both reached the same bytes. The remote line got there by way of two intermediate LF commits that it then corrected. The local line got there in one step.

This is a timing fact, not an authority argument. A later commit is not a better commit and an earlier commit is not a worse one.

## 4. Frozen pair survival

Measured by reading each blob and hashing its bytes. Not by trusting a branch label.

| Ref | `draft-r4.html` | `draft-r4-claims.yaml` | Frozen |
|---|---|---|---|
| `350bdf3b` | absent | absent | no |
| `305fb84` | 53,257 / 937 CRLF / `dfb01b45` | 25,399 / 634 CRLF / `fa0f6569` | yes |
| `0ffc7bf3` | 53,257 / 937 CRLF / `dfb01b45` | 25,399 / 634 CRLF / `fa0f6569` | yes |
| `524885b` | 52,320 / 0 CRLF / `0fc3ec7d` | 24,765 / 0 CRLF / `a2b13a32` | no |
| `f3cb4d16` | 52,320 / 0 CRLF / `0fc3ec7d` | 24,765 / 0 CRLF / `a2b13a32` | no |
| `6f9aeda` | 53,257 / 937 CRLF / `dfb01b45` | 25,399 / 634 CRLF / `fa0f6569` | yes |

Conclusion: on the frozen pair, the two candidates are identical. A decision between them is not a decision about the reviewed bytes.

## 5. Content identity, derived

Every history 1858 content file was read from both tips and retried with CRLF normalised to LF.

| File | Local bytes | Remote bytes | Equal after LF normalisation |
|---|---:|---:|---|
| `draft-r1.html` | 51,849 (922 CRLF) | 50,927 (0 CRLF) | TRUE |
| `draft-r1-claims.yaml` | 24,899 (628 CRLF) | 24,271 (0 CRLF) | TRUE |
| `draft-r2.html` | 52,954 (928 CRLF) | 52,026 (0 CRLF) | TRUE |
| `draft-r2-claims.yaml` | 25,166 (632 CRLF) | 24,534 (0 CRLF) | TRUE |
| `draft-r3.html` | 53,264 (937 CRLF) | 52,327 (0 CRLF) | TRUE |
| `draft-r3-claims.yaml` | 25,390 (634 CRLF) | 24,756 (0 CRLF) | TRUE |
| `draft-r4.html` | 53,257 | 53,257 | TRUE, byte identical |
| `draft-r4-claims.yaml` | 25,399 | 25,399 | TRUE, byte identical |

Every difference between the two tips in `work/topics/history-1858/content/` is a line ending difference on r1 to r3. There is no content difference anywhere in the 1858 content tree.

### 5.1 Frozen governance records converge

Five governance blobs were compared by git blob ID:

| Path | `305fb84` | `0ffc7bf3` | `6f9aeda` |
|---|---|---|---|
| `decisions/DR-1858-002-PROGRESSION-R4.md` | `69676337` | `f3c37a6c` | `f3c37a6c` |
| `work/topics/history-1858/checkpoint.json` | `bae41405` | `26a4b8d5` | `26a4b8d5` |
| `work/topics/history-1858/studio-record.json` | `c034e95b` | `4ccc2cf9` | `4ccc2cf9` |
| `speckit/history/module-17b-crown-rule/03-TASKS.md` | `b73354a7` | `69453cd5` | `69453cd5` |
| `work/factory/PRODUCTION-QUEUE.md` | `9b975186` | `6147179a` | `6147179a` |

Observation: `0ffc7bf3` and `6f9aeda` hold the same governance bytes for all five paths. `305fb84` holds an earlier governance state.

Derived, stated carefully: the local tip advanced the governance records past `305fb84`, and the arena tip reached the same governance bytes by an independent path. This is convergence on bytes, not proof that one side copied the other.

This matters for the decision: the pilot governance records are not a differentiator either.

## 6. What actually differs

`git diff --name-status 0ffc7bf3 6f9aeda`, 32 paths.

### 6.1 Modified in both, differing

| Path | Classification |
|---|---|
| `.gitattributes` | Rule conflict. The byte preservation rule itself |
| `.gitignore` | Rule conflict. Ingest scope. Local excludes `**/resource/**/*.pdf` broadly. Remote excludes three specific `*.pdf` paths plus `_temp/` |
| `draft-r1.html`, `draft-r1-claims.yaml` | Line endings only |
| `draft-r2.html`, `draft-r2-claims.yaml` | Line endings only |
| `draft-r3.html`, `draft-r3-claims.yaml` | Line endings only |

### 6.2 Present only on the local line

| Path | Note |
|---|---|
| `work/topics/polity-art136/charter.yaml` | Article 136 topic pack |
| `work/topics/polity-art136/evidence/README.md` | "
| `work/topics/polity-art136/evidence/gaps.yaml` | "
| `work/topics/polity-art136/evidence/source-register.yaml` | "
| `work/factory/COLD-START-CHECK.md` | "

### 6.3 Present only on the remote line

| Path group | Note |
|---|---|
| `polity/resource/OFFICIAL-BARE-TEXT-ARTICLE-136.md` | The file that self-declares VERIFIED with no URL, page image, hash, or retrieval date |
| `prompts/consultation/` six files | Consultation directives |
| `prompts/deepai/OVERNIGHT-AUTONOMOUS-PIPELINE-P0-TO-P16-EXECUTION.md` | Pipeline directive |
| `work/researcher-1/decision_studio_reference.py` | Researcher 1 artifact |
| `work/researcher-2/knowledge-base/deepai-prompt-design/FINAL-DEEPAI-MASTER-PROMPT.md` | Researcher 2 artifact |
| `work/FACTORY-LANDSCAPE-AND-LESSONS-LEARNED.md` | "
| `work/factory/FREE-PROVIDER-INTEGRATION-ARCHITECTURE.md` | "
| `work/rag-claude-reply-prompt.md` | "
| `work/section10_verbatim.txt` | "
| `architecture/svg representation/svg image representations part 1.txt` | "
| `check_subtopics.py`, `fix_dashes.py`, `run_backend.bat`, `test_backend.py` | Helper scripts |

### 6.4 The Article 136 collision

The local line carries a topic pack for Article 136 that is explicitly `PENDING_SOURCE`. The remote line carries a resource file for Article 136 that self-declares `VERIFIED` without a URL, page image, hash, or retrieval date, and it does not carry the topic pack.

This is not a git problem. It is a content and evidence problem sitting on top of the branch choice. Whichever tip is chosen, the Article 136 posture must be decided by the owner, because one line's tree asserts more than the other line's tree, and neither assertion is supported.

## 7. Merge cost, observed

`git merge-tree 6e1e8977 0ffc7bf3 6f9aeda` was run read only. Real output is in `records/git-recon-2026-11-18.txt`, section 8.

Conflicted paths under a naive three way merge:

| Path | Type |
|---|---|
| `.gitattributes` | added in both, different blobs (`d652d59a` versus `6d0b7213`) |
| `.gitignore` | changed in both, different blobs (`3fec1b8b` versus `0fc063f8`) |
| `draft-r1.html`, `draft-r1-claims.yaml` | added in both, different blobs |
| `draft-r2.html`, `draft-r2-claims.yaml` | added in both, different blobs |
| `draft-r3.html`, `draft-r3-claims.yaml` | added in both, different blobs |

Nine conflicted paths. Two of them are the repository rule files that govern byte preservation and ingest scope. Seven of them are line ending noise.

Silent resolutions a merge would take without asking: the Article 136 files in both directions, and the whole helper script and researcher artifact set.

Engineering assessment, stated as engineering only: a naive merge is a bad instrument here. It conflicts on the two rule files and silently discards one Article 136 posture. A merge is only sensible after the owner has decided the rule files and the Article 136 posture on their merits, at which point the merge is mechanical.

## 8. Options

Each option is stated with its consequence. None is recommended.

### Option A: Declare the local line canonical (`0ffc7bf3`)

What would then be true:

1. The canonical tip is `0ffc7bf3f2a118628b56f22e9a2dc50c2347442d`.
2. The frozen pair is preserved. Verified.
3. `.gitattributes` protects r1 to r4 with the glob form. The next `git add` of r1 to r3 stores CRLF blobs, producing a large diff that must be labelled `line endings only` in review or it will read as a content change.
4. The Article 136 topic pack exists in the canonical tree with `PENDING_SOURCE` claims. The self-declared VERIFIED resource file does not exist in the canonical tree.
5. The six consultation directives, the two researcher artifacts, and the four helper scripts are absent from the canonical tree unless separately restored.
6. `work/factory/COLD-START-CHECK.md` is present.
7. A remote update is required. The remote branch `arena/deepai-master-factory` would need a non fast forward update, which is a force push or a merge commit. Neither is authorised and neither is in this workstream's gift.

Cost: highest remote cost. Requires rewriting a remote branch that other arena branches may have built on, or a merge that reintroduces the nine conflicts.

Risk: the frozen pair is safe under this option. The risk is history shape and the Article 136 file set.

### Option B: Declare the remote line canonical (`6f9aeda`)

What would then be true:

1. The canonical tip is `6f9aedad1808b218cd609968e646167db520bd7d`.
2. The frozen pair is preserved. Verified.
3. `.gitattributes` protects only the frozen pair, which is exactly the reviewed set. r1 to r3 stay LF, matching their stored bytes. No spurious diff.
4. The Article 136 resource file exists in the canonical tree, self-declaring VERIFIED. That claim is unsupported by URL, page image, hash, or retrieval date. Keeping it in the canonical tree while the freeze register and audits say it cannot be promoted would require either an annotation commit or accepting a contradiction in the tree.
5. The Article 136 topic pack is absent from the canonical tree. The local `PENDING_SOURCE` posture is lost unless separately restored.
6. The six consultation directives, two researcher artifacts, and four helper scripts are present.
7. `work/factory/COLD-START-CHECK.md` is absent.
8. Local work at `0ffc7bf3` is reachable only as a local branch. No remote force push is needed. The local branch would be ahead 4 and behind 19, and the four local commits remain referenced.
9. The four local commits are not lost, but they are not on the canonical line. The `305fb84` commit message and `ab2316e4` governance step would sit off the canonical line.

Cost: lowest remote cost. No remote rewrite.

Risk: the canonical tree carries an unsupported VERIFIED claim, and the local Article 136 work is orphaned from the canonical line.

### Option C: Declare a new integration commit built from an explicit file list

What would then be true:

1. A new commit is authored on a named base, taking `6f9aeda` as the parent and applying an owner-specified file list.
2. The frozen pair is taken from `6f9aeda` byte for byte and verified after the write. Both tips carry the same bytes, so source of the pair does not matter.
3. `.gitattributes` is chosen explicitly by the owner rather than by merge default.
4. Article 136 posture is chosen explicitly: keep the resource file with an annotation, drop it, or restore the topic pack alongside it.
5. Helper scripts and researcher artifacts are included or excluded by name.
6. No remote force push is required, because the new commit is a fast forward child of `6f9aeda`.

Cost: one authored commit and one owner decision on every file group.

Risk: lowest content risk, highest authoring care. It requires the owner to decide four things at once instead of one. It also requires a commit, which needs a git seat and owner authorisation.

### Option D: Leave both tips in place and record no canonical line

What would then be true:

1. Nothing is decided. The freeze register continues to bind to hashes, which is already sufficient for review validity.
2. No push, merge, or integration is possible, so release stays blocked on canonical placement.
3. Every future artifact must keep stating which tip it was read from.
4. The contradiction between the two lines stays open and will be rediscovered by every new agent.

Cost: zero now.

Risk: the state does not degrade, but the factory cannot progress past a frozen pilot. This is the honest description of today.

## 9. Decision-relevant facts, ranked

If the owner wants the shortest possible decision aid, these five facts carry most of the weight:

1. The frozen pair is identical on both tips. Verified by SHA-256. The choice does not risk the reviewed bytes.
2. The 1858 content is identical on both tips after line ending normalisation. Verified file by file.
3. The five frozen governance records are identical on both tips by blob ID.
4. The real differences are `.gitattributes`, `.gitignore`, the Article 136 file set, and a set of non-pilot documents and scripts.
5. A naive merge conflicts on `.gitattributes` and `.gitignore`, which are the two files that decide how bytes are stored and what is ingested. A merge therefore cannot be treated as a safe default.

## 10. What this memo does not do

1. It does not merge.
2. It does not reset.
3. It does not check out another branch.
4. It does not choose a canonical line.
5. It does not recommend a push.
6. It does not resolve the Article 136 posture.
7. It does not claim the frozen pair is approved, reviewed at commit level, or releasable.
