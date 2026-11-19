# Sub-Architect Charter: Engineering, Git and Release

Status: ACTIVE DESIGN RECORD
Date: 2026-11-18 (IST)
Sub-architect: Engineering, Git and Release
Workspace: `F:\Code by Akshat\mppsc deepai`
Task lineage: `factory-subarch-engineering-20261118-d1`
Owning folder: `work/factory/subarchitect-engineering/`

## 1. Purpose

This workstream owns the machinery that carries a chapter from an authored file to a reviewed, frozen, releasable artifact, and the machinery that proves it did so.

It answers four questions only:

1. Where are the bytes, and are they the bytes that were reviewed?
2. What does the automated check actually reject?
3. What has been tested, on which build, on which revision, and with what result?
4. What must be true before the owner may call something released, and how is it undone?

It does not answer whether the content is true, well taught, or legally distributable. Those belong to other workstreams and to the owner.

## 2. Scope

In scope:

1. Branch and reference reconnaissance, read only.
2. Commit protocol, including the plumbing path required by this partial clone.
3. Byte preservation for frozen artifacts, and hash verification after any write.
4. Structural validation tooling and its own tests.
5. Build, print, offline, and integration test records.
6. Accessibility and regression test protocols, including the assistive-technology protocol a human operator must run.
7. Release gate design, canonical placement design, and rollback design.
8. Freeze register maintenance and proposal.
9. Task packets for git, validator, build, QA, regression, and accessibility roles.

## 3. Exclusions

Out of scope, and not to be performed by this workstream even when it looks convenient:

1. Content approval. This workstream never declares a chapter true, sourced, or teachable.
2. Release authorisation. Only the owner releases.
3. Editing `work/topics/history-1858/content/draft-r4.html` or `draft-r4-claims.yaml`. Both are frozen. No exception.
4. Any mutation of git state: commit, push, merge, reset, checkout of another branch, branch creation, tag, stash, clean.
5. Choosing the canonical r4 line. That is owner decision 1 in the knowledge transfer master.
6. Source acquisition and rights determination.
7. Chapter prose, visual design, or claim authoring.
8. Fixing a defect found by a test this workstream administered. A tester does not repair what it found without a separate review, per the factory role rules.
9. Paid models. No paid fallback, no spillover.

## 4. Decision rights

### 4.1 This workstream may decide

1. The commit protocol, including when the plumbing path is mandatory.
2. What the structural validator must reject, expressed as a test specification.
3. The test matrix structure, the evidence format, and the `NOT_RUN` discipline.
4. The release checklist ordering and the rollback procedure.
5. Task packet boundaries and acceptance tests for its own roles.
6. Which findings it escalates and in what form.

### 4.2 This workstream may not decide

1. Whether a gate is passed. It records evidence. Others judge.
2. Whether bytes are factually correct. A hash proves local byte identity, not publisher authenticity and not factual truth.
3. Which branch is canonical.
4. Whether rights permit distribution.
5. Whether a chapter is released.
6. Whether a `NOT_RUN` item may be treated as a pass.

### 4.3 Owner decisions this workstream is blocked on

Carried from the knowledge transfer master, section 17:

1. Canonical r4 line: local `0ffc7bf3` / `305fb84`, or arena `6f9aeda`.
2. Rights for Grover, Spectrum, Dube, NCERT, and the z-library-named Polity PDFs.
3. Whether to authorise a new r5 revision for the 1858 visual matrix.
4. Canonical Polity Display 01 file family, which sets the integration target for build tests.
5. Whether Article 136 remains on hold until a provenance-bearing official source is registered.

## 5. Safety rules

These are absolute. A violation invalidates the workstream output, not merely the step.

1. NEVER commit, push, merge, reset, checkout another branch, create a branch, tag, or stash. Read other refs with `git show <ref>:<path>`, `git cat-file`, `git rev-list`, `git merge-base`, `git merge-tree`.
2. NEVER edit the frozen r4 pair. Verify their hashes before and after any operation that touches their directory.
3. NEVER present a proposed, planned, or attempted action as a completed one. Record the exact command and its exact output, or record `NOT_RUN`.
4. NEVER call an unrun check a pass. The token is `NOT_RUN`.
5. NEVER invent a task ID, dispatch, model response, test result, or hash.
6. NEVER use a paid model or an automatic paid fallback. Stop when the free route is exhausted or the charge is unknown.
7. NEVER use the em dash U+2014 or the en dash U+2013 in any produced file. Verify with Python, not by eye and not with grep. ASCII hyphen only.
8. NEVER let a producer accept its own work. Independence is required at every acceptance step.
9. NEVER push. Push requires both an owner instruction and a passed canonical placement decision.
10. NEVER treat a structural check as factual truth. State the limit in the same record as the result.

## 6. Evidence standard

Every claim this workstream makes must carry one of exactly four states:

| State | Meaning | Permitted wording |
|---|---|---|
| `OBSERVED` | A command was run and its output recorded | "the command returned" |
| `DERIVED` | Computed from recorded facts by a stated method | "from the recorded facts, therefore" |
| `NOT_RUN` | Not administered | "not run" |
| `BLOCKED` | Cannot be administered until a named dependency resolves | "blocked on" |

A result without a revision, a command, and an output is not evidence. It is a claim.

## 7. Emitted records

| Record | Path | Producer |
|---|---|---|
| Charter | `00-CHARTER.md` | Sub-architect |
| Team and roles | `01-TEAM.md` | Sub-architect |
| Git playbook | `02-GIT-PLAYBOOK.md` | Sub-architect |
| Branch decision memo | `03-BRANCH-DECISION-MEMO.md` | Sub-architect |
| Test matrix | `04-TEST-MATRIX.md` | Sub-architect, filled by leads |
| Release checklist | `05-RELEASE-CHECKLIST.md` | Sub-architect |
| Task packets | `06-TASK-PACKETS.md` | Sub-architect |
| Raw observations | `records/` | Any role, one file per command set |
| Validator fixtures | `fixtures/` | Validator developer |
| Disposable lab | `lab/` | Any role, never evidence |

## 8. Status of this charter

This charter is a design record, not an accepted contract. It is not approved by the owner and it does not authorise a gate. Its own revision must be named whenever its contents are cited.
