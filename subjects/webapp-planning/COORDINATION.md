# Next phase: evidence-led app delivery and reciprocal review

Date: 2026-11-16 UTC
Owner request: separate planning and design for Kilo and Arena AI, using Spec Kit and GSD where useful, with agent-selected free-tier subagents.

## Verified starting point

Read-only remote inspection on this date found `arena/f3417d95-mp` at `a4e084e0303575d2d0ef649651a35f3841eee736`. It contains `webapp/package.json`, `subjects/polity/app.py`, and `book/audit/SHARED-TASK-REGISTER-F3417D95-01.md`.
The register records TR-02, TR-03 and TR-07 as completed with review requested; TR-01 remains ready, TR-04 depends on its findings, and TR-06 depends on app review input. These are register statements, not independently repeated test results.
The app manifest includes Next.js scripts for dev, build, start and lint. This inspection did not install, build, execute or visually test the app.

The handoff is authored on `arena/0bc8aeb1-mp`. Earlier chat references to unpublished `subjects/` documents are not dependencies of this handoff. These files are self-contained.

## Branch and ownership safety

The collaboration target remains `arena/f3417d95-mp`. Each Arena session must obey its actual fixed branch. If a session is attached elsewhere, do not switch, create a branch, or push to f341 from it. Report the mismatch and request the correctly attached session or an explicit file handoff. Inspect other refs read-only.

Keep existing work. Never reset, force-push, overwrite another writer, blanket-merge branches, or blanket-stage the checkout. Fetch before changes, record base SHA, use explicit pathspecs, and handle push rejection by inspecting changed paths before any safe integration. Uncommitted work is not a reason to discard files.

Kilo owns app implementation. Arena owns independent app review and existing content remediation. Do not make both agents writers of the shared register at once: nominate one register writer; the other supplies separate role-owned reports. Add exact paths and expiry/release conditions for each work claim. A stale claim requires reconciliation, not automatic takeover.

## Spec Kit and GSD usage

Discover installed commands and existing project conventions first. Do not claim either framework was executed merely because Markdown headings were written.

Use Spec Kit to make an inspectable feature specification, architecture plan and dependency-linked tasks for the chosen app slice. Include user scenarios, non-goals, data contracts, alternatives, criteria, risks and tests. If tooling is unavailable, use equivalent portable Markdown artifacts and explicitly record that fallback. No paid installation is required.

Use GSD for resumable execution: goal, repository reality, bounded work packet, implementation, verification, review and handoff. Adapt order and packet size to dependencies. These are coordination practices, not compulsory teaching sections or a fixed content workflow. Use actual installed GSD tooling only if available and appropriate.

BDD is optional for user-visible behavior. Unit tests are not substitutes for evidence review, browser checks, or learner comprehension.

## Common adaptive inquiry and acceptance contract

For every analysis, design, implementation or review task, ask:
- What is the desired observable result, and what previous artifact/version constrains it?
- What context, dependency, user decision or evidence is missing?
- IF the input is absent, stale or contradictory, can we safely discover it, or must we ask?
- IF a proposed feature is already implemented, can we validate and improve it rather than rebuild?
- Which routes apply: evidence, data, law, current status, language, executable code, image narrative, accessibility, print, security or persistence? Record why omitted routes do not apply.
- What would make the output misleading even if the mechanical tests pass?
- What independent check could falsify our conclusion?
- What criteria follow from those answers, and how will each be observed?

Give each criterion an ID, parent question, artifact/version, expected result, test method, severity, actual result and evidence path. Freeze criteria before implementation; changes need a rationale and review so failures cannot disappear through weakened tests. Use PASS, FAIL, BLOCKED and NOT RUN distinctly. A justified non-applicable item is not a passing test.

No fixed number of story beats, subtopics, visuals, words, questions, subagents or repair cycles. Any existing fixed chapter contract that conflicts with owner intent must be flagged, not silently enforced or silently removed. Scores are optional summaries of disclosed rubrics, not release authority. Never average away critical factual, security, data-loss or rendering failures.

## Free-tier subagent policy

Each lead chooses whether to delegate, which available subagents to use, and task allocation. Do not prescribe model names. Native Arena intelligence needs no external provider credential.

Only use an explicitly available free entitlement within its terms. Unknown pricing means BLOCKED, not free. No paid fallback, quota evasion, trial-account farming, or cycling credentials to bypass provider restrictions. External upload of books needs separate data authorization even when inference is free. Do not search for, print, copy or commit secrets.

Assign subagents bounded read/write paths, base SHA, input packet, expected artifact, acceptance criteria, resource cap, reviewer and next action. Prefer read-only parallel analysis; keep one writer per file. Lead integrates and checks outputs. A subagent's confident answer is not evidence, and the same author reviewing its own output is not independent review.

## Communication, continuity and stop conditions

Persist actual prompts and responses or safe exact transcripts with redactions, artifact links, UTC timestamps, branch/SHA, task/claim IDs, test commands, exit codes, findings and next action. Never invent missing conversations or metadata. Store role-owned communication files to avoid simultaneous append conflicts; a single writer indexes them.

If no direct communication channel exists, exchange commit-pinned reports through Git; do not claim live coordination or automatic resumption. A session cannot guarantee background work after it ends. Show last update and stale/offline status honestly.

Continue authorized dependency-ready work through fix and retest. Stop for genuine evidence, ownership, rights, budget, safety or resource blockers. If a repair repeats without progress, record attempts, options and recommendation for owner decision rather than looping indefinitely. A blocked content task does not block disjoint app diagnostics.

## First shared vertical slice

Prefer a provider-free path through the existing app:

Existing chapter -> actual blueprint/evidence links -> task packet with owner and criteria -> recorded implementation/test result -> independent finding -> disposition and revision history.

Expose missing blueprints as missing; do not manufacture canonical alignment. Keep books static and print-complete. Put app logic outside book directories. New persistent writes need validated server-side paths, conflict detection and append/history preservation. Until persistence exists, label the UI read-only; do not simulate saved/live activity.

Acceptance examples to refine against code:
- A chapter opens from the existing repository catalog with an exact source revision.
- Missing evidence and backend failure are distinguishable from a valid empty result.
- Browser requests use a same-origin API path; any loopback service address stays server-side.
- Task status survives reload if persistence is in scope; stale updates cannot overwrite a newer revision.
- Review feedback remains linked to the exact version tested.
- Keyboard/mobile/print checks record real results and limitations.
- Provider calls remain zero in this slice.

## Handoff retrieval without switching branches

From either authorized working checkout:

```sh
git status --short
git fetch origin arena/0bc8aeb1-mp
git rev-parse FETCH_HEAD
git show FETCH_HEAD:prompts/next-phase/COORDINATION.md
git show FETCH_HEAD:prompts/next-phase/KILO.md
git show FETCH_HEAD:prompts/next-phase/ARENA.md
```

Record the resolved full SHA. These commands inspect files only and do not copy or overwrite canonical work. Read files through `git show <resolved-sha>:<path>` thereafter to pin the handoff. Do not cherry-pick the entire branch just to obtain prompts.
