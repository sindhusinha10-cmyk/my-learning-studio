# Shared Coordination Protocol

Status: `ACTIVE`
Version: 1
Date: 2026-11-18 (IST)
Participants: Lead Architect, Researcher 2, Sub-Architect Visual and Teaching, Sub-Architect Whole-Book Coverage and Quality, Content and Engineering lanes.

Purpose: one repository, one branch, separate folders, no overlapping edits, and an asynchronous mailbox that any participant can check at any time.

This file is the single source of truth for how we work together. If another record conflicts with this file on coordination mechanics, this file wins until the Lead updates it.

## 1. Canonical repository and branch

| Item | Value |
|---|---|
| Repository | `https://github.com/sindhusinha10-cmyk/mp.git` |
| Branch | `arena/deepai-master-factory` |
| Lead clone | `F:\Code by Akshat\mppsc` |
| Sub-architect clone | `F:\Code by Akshat\mppsc deepai` |
| Researcher 2 clone | `F:\Code by Akshat\mppsc researcher2` (new) |
| Remote tip when this file was written | `6f9aeda` |
| Frozen pilot commit | `6f9aeda` |

Do not write credentials, tokens, or passwords into any file, commit, message, or prompt. The owner supplies access. The current remote URL contains an embedded token; it must not be copied anywhere. It should be rotated and replaced with a credential helper by the owner.

## 2. New folder setup for Researcher 2

Run these commands once, from a normal terminal:

```bash
cd "F:\Code by Akshat"
git clone https://github.com/sindhusinha10-cmyk/mp.git "mppsc researcher2"
cd "mppsc researcher2"
git checkout arena/deepai-master-factory
git log --oneline -3
```

Rules for the new folder:

1. Use `F:\Code by Akshat\mppsc researcher2` only. Do not work inside the Lead clone or the sub-architect clone.
2. Do not create a new branch unless the Lead asks for one.
3. Do not copy the whole repository into another folder.
4. The origin tip will move as work is committed. Pull before every session.
5. If clone access fails, stop and report the exact error. Do not invent a local copy of the repository.

## 3. Folder ownership

Each participant writes only inside the folders it owns. Reading anything is allowed.

| Owner | Writable paths |
|---|---|
| Lead Architect | `architecture/`, `decisions/`, `work/factory/coordination/`, top-level factory status files |
| Researcher 2 | `work/factory/researcher-2/`, `work/researcher-2/`, `work/factory/coordination/to-lead/`, `work/factory/coordination/STATUS-researcher-2.md` |
| Sub-Architect Visual and Teaching | `work/factory/subarchitect-visual/` |
| Sub-Architect Whole-Book Coverage and Quality | `work/factory/subarchitect-coverage/` |
| Sub-Architect Content and Research | `work/factory/subarchitect-content/` |
| Sub-Architect Engineering, Git and Release | `work/factory/subarchitect-engineering/` |
| Frozen and protected | `work/topics/history-1858/content/draft-r4.html`, `draft-r4-claims.yaml`, `architecture/rag claude for webapp.md`, `architecture/kimi for webapp.md` |

If a participant needs a change outside its folder, it writes a request in the mailbox. It does not edit the file. The owner applies the change.

## 4. Branch, commit, and push rules

1. Start every session with `git fetch origin` and then `git pull --rebase origin arena/deepai-master-factory`.
2. Commit only files inside your own folders.
3. Keep commits small and named for the task, for example `research(r2): add H17 page selection` or `docs(coverage): update readiness ledger`.
4. Push after each completed task, not once at the end of the day.
5. Never force push, never reset a shared branch, never rewrite published history, never merge another participant's local line.
6. If a push is rejected, run `git pull --rebase`, resolve only your own files, and push again. If the conflict touches a file you do not own, stop and write to `to-lead/`.
7. Never commit files larger than 5 MB. Large PDFs stay out of git.
8. Do not commit generated caches, virtual environments, model files, or temporary test output.
9. The branch currently has two disjoint local lines. The Lead owns reconciliation under decision D12. No participant may merge or reset those lines on its own.

## 5. Communication method

The mailbox is part of the repository, so it survives sessions, model changes, and machine restarts.

```text
work/factory/coordination/
  README.md                  this protocol
  STATUS-lead.md             Lead writes, everyone reads
  STATUS-researcher-2.md     Researcher 2 writes, everyone reads
  WORK-QUEUE.md             claimable task list
  CLAIMS.log                append-only claim record
  to-lead/                   messages for the Lead
  to-researcher-2/           messages for Researcher 2
  to-visual/                 messages for the Visual lane
  to-coverage/               messages for the Coverage lane
```

### Message file format

File name: `MSG-YYYYMMDD-HHMM-<from>-<seq>.md`

Example: `MSG-20261118-1530-lead-001.md`

Every message contains:

```text
From:
To:
Date:
Subject:
Priority: P0 | P1 | P2
Status: OPEN | ACK | ANSWERED | BLOCKED | CLOSED
Task ID:
Files touched:
Question or request:
Evidence or exact path:
Reply needed by:
```

Rules:

1. Messages are append-only. Never rewrite a message after writing it.
2. Reply in the other participant's inbox with the same subject and a `RE:` prefix.
3. Do not use chat as the only record. If a decision is made in chat, write it into the mailbox the same session.
4. Do not send a message that says only "check". State the task ID and the exact action.
5. One topic per message. Split unrelated requests.

### Check ritual, any time, about 60 seconds

```bash
cd "F:\Code by Akshat\mppsc researcher2"
git pull --rebase origin arena/deepai-master-factory
cat work/factory/coordination/STATUS-lead.md
ls work/factory/coordination/to-researcher-2/
tail -20 work/factory/coordination/CLAIMS.log
```

Then pick the first `OPEN` task from `WORK-QUEUE.md` that fits the available slot.

### Response expectation

The Lead checks the mailbox at the start and end of each work session. Researcher 2 checks at the start and end of each work session. No participant is required to poll continuously. A message is not approval until it is answered in writing.

## 6. Claim and slot etiquette

1. The Lead can hold at most two active direct DeepAI children at one time. A third direct child was refused with the provider message about two active subagents. Nested lanes have shown their own two-child scope, so do not assume the total across the account is capped at two.
2. A participant that uses a non-DeepAI lane does not consume a DeepAI slot. A participant that deploys DeepAI children does consume one.
3. Before starting a task, append one line to `CLAIMS.log`:

```text
2026-11-18T09:40Z | R2-04 | researcher-2 | CLAIMED
```

4. When finished, append the release line with the commit or file path:

```text
2026-11-18T11:10Z | R2-04 | researcher-2 | DONE | work/factory/researcher-2/R2-04.md
```

5. One participant, one claimed task at a time. Release before claiming the next.
6. If two participants claim the same task in the same minute, the earlier line wins and the later participant takes the next task.
7. If a task needs a DeepAI slot and none is free, mark it `WAITING_SLOT` in your status file and take a no-slot task instead.
8. Never start a third direct DeepAI child in the same scope while two are already active. The provider will refuse it, and a refused call is not a dispatch.
9. The Antigravity GUI lanes (Kilo, Cline, iCline, Antigravity) do not consume a DeepAI slot. They still follow the claim, ownership, and output rules in this file and in `LANE-REGISTER.md`.
10. A GUI lane may run at the same time as the two DeepAI children, but one lane takes one task only. Do not run two lanes on the same task.

## 7. Status vocabulary

Use these exact values. Do not invent softer words.

| Value | Meaning |
|---|---|
| `NOT_STARTED` | No work exists |
| `CLAIMED` | A participant has claimed the task |
| `IN_PROGRESS` | Work exists but is not reviewable |
| `BLOCKED` | A named decision, source, or access is missing |
| `WAITING_SLOT` | Ready, but no DeepAI slot is free |
| `REVIEW` | Work is ready for independent review |
| `DONE` | Work and its stated check are complete |
| `NOT_RUN` | A check was not executed |
| `PROPOSED` | A recommendation, not an approval |
| `UNVERIFIED` | Not checked against an opened source |

Truth rules:

1. Untested is `NOT_RUN`.
2. A recommendation is `PROPOSED`.
3. A producer cannot accept its own work.
4. No gate passes without a named review record.
5. A file existing is not evidence that its content is correct.

## 8. Escalation

1. Missing repository path, missing source, or conflicting instruction: stop and write a numbered question to `to-lead/`.
2. Owner-only decisions D1 to D12 stay open until the owner records a decision. Do not decide them inside a workstream.
3. If a task cannot proceed without a source that is not in the repository, mark it `BLOCKED` with the exact missing artifact and take the next independent task.
4. Do not guess a page number, a source identity, an edition, a rights state, or an approval.

## 9. Non-negotiable invariants for every participant

1. Zero em dashes and zero en dashes in every file, message, and commit message.
2. No calculated page formulas. Every page citation must come from an opened physical page.
3. Static HTML with `@media print` CSS for teaching content. No client-side JavaScript for teaching content.
4. Every SVG visual has an accessible text twin in `<div class="sr-only visual-twin">`.
5. No paid model fallback. No unapproved provider route.
6. No edits to the frozen r4 pair.
7. Every claim about repository state names a path, a commit, or a command output.

## 10. Free GUI lanes

Kilo Code, Cline, iCline, and Antigravity run as separate GUI sessions inside Antigravity. They add capacity without using the two DeepAI slots. The lane table, admission rule, auto-approve rule, and dispatch helper are in `LANE-REGISTER.md`. The prompts are in `prompts/`.

The lanes are not independent reviewers. A free model reviewed by another free model is a same-family review. Every lane output is `PROPOSED` until a named human or a different-family reviewer accepts it.

Dispatch example:

```bash
python tools/lane_dispatch.py --list-windows
python tools/lane_dispatch.py --lane kilo --prompt work/factory/coordination/prompts/PROMPT-KILO-01.md --wait 5
```

## 11. Current participants and lanes

| Participant | Current state | Folder |
|---|---|---|
| Lead Architect | Active, integration and synthesis | `work/factory/coordination/` |
| Researcher 2 | Not yet dispatched, this pack is the dispatch | `work/factory/researcher-2/` |
| Visual and Teaching | Active, run 3 | `work/factory/subarchitect-visual/` |
| Whole-Book Coverage and Quality | Active, run 3 | `work/factory/subarchitect-coverage/` |
| Content and Research | Complete, outputs not yet committed | `work/factory/subarchitect-content/` |
| Engineering, Git and Release | Complete, outputs not yet committed | `work/factory/subarchitect-engineering/` |
| Kilo GUI lane | Ready, not dispatched | `work/factory/lanes/kilo/` |
| Cline GUI lane | Ready, not dispatched | `work/factory/lanes/cline/` |
| iCline GUI lane | Ready, not dispatched | `work/factory/lanes/icline/` |
| Antigravity decision lane | Ready, not dispatched | `work/factory/lanes/antigravity/` |
| Arena GUI lane | `PLANNED`, link not shared yet | `work/factory/lanes/arena/` |

The sub-architect outputs currently live in `F:\Code by Akshat\mppsc deepai` and are not yet on the remote. A fresh clone will not contain them until the Lead commits and pushes. Do not treat their absence in a fresh clone as evidence that the work does not exist.
