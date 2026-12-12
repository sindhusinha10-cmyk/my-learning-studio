---
name: multi-agent-git-and-release-ops
description: Coordinate parallel agents across zero-overlap git branches and worktrees, gate external patches safely, and enforce hook discipline for releases.
version: 1.0.0
cluster: A
triggers: git branching, worktree setup, merging agent patches, release steps, hook changes, Drive sync approval
applies_to: release-ops, multi-agent-coordination
---

# Multi-Agent Git and Release Ops

## 1. Purpose & When to Load

Load when coordinating multiple coding agents, creating branches or worktrees, merging external patch bundles, or preparing a release. Skip when working solo inside one branch with no merges.

Load examples: creating lane/claude-mcp worktree, receiving a `.patch` bundle from Aniket, applying a `.zip` from Mak, running `tools/sync_drive.py` after Owner approval, updating `pre_tool_use.py` hook logic.

Skip examples: editing a single file in an existing branch, running local tests, writing a new chapter, adjusting CSS animations.

## 2. Non-Negotiable Rules

- Parallel work uses zero-overlap branches and worktrees, strictly outside live Google Drive sync: `lane/claude-mcp`, `lane/deepai-backend`, `lane/researcher2-ui`, `lane/kilo-qa`.
- Each lane owns disjoint files. Two lanes never touch the same file in the same window.
- Gemini-hosted tasks (Aniket, Mak, aksfile) are read-only on Drive. They submit `.zip` or `.patch` bundles only.
- Claude is the local Merge Gatekeeper: apply patches with `git apply --3way`, then run tests, a no-dash scan, and a secret scan before committing.
- `tools/sync_drive.py` runs only after explicit Owner approval. Never sync on your own initiative.
- Hook discipline: `pre_tool_use.py` validates before writes, `post_tool_use.py` emits heartbeats. Keep both deterministic (same input, same decision).
- Never force-push shared branches, never skip hooks, never rewrite published history.

## 3. Step-by-Step Workflow

1. Confirm the target lane branch and that your worktree is outside Drive sync.
2. Check `git status` before any operation that could discard work; stash uncommitted changes if needed.
3. Receive the external bundle (.zip or .patch) and inspect its file list before applying.
4. Apply with `git apply --3way`; resolve conflicts by reading both sides, never by discarding.
5. Run the test suite, the no-dash scan, and a secret scan on the applied diff.
6. Review `git diff` and stage only the intended files.
7. Commit with a message explaining why; keep atomic commits per fix.
8. If Drive sync is needed, present the exact change set and wait for Owner approval.
9. Push the lane branch; open or update its PR when asked.
10. Verify no-dash scan passes on all staged files (zero en-dash, zero em-dash).
11. Run secret scan on diff; fail if any API key, token, or credential detected.
12. Confirm `pre_tool_use.py` and `post_tool_use.py` execute deterministically on the diff.
13. Tag the lane merge commit with a release candidate version if promoted.
14. Archive the applied patch bundle and scan reports for audit trail.
15. Validate worktree path does not intersect any Drive sync folder.
16. Confirm lane file ownership map is current before accepting a patch.
17. Record the merge decision (accept/reject) with rationale in the audit log.
18. Verify no uncommitted changes remain after merge and commit.
19. Confirm the lane branch history is linear with no merge commits from other lanes.

## Concrete Anti-Patterns to Reject

- Parallel work uses zero-overlap branches and worktrees, strictly outside live Google Drive sync.
- Two agents editing the same file.
- Working inside a live Drive sync folder.
- Applying a patch without inspecting its contents.
- `git checkout .`, `git reset --hard`, or `rm -rf` to clear conflicts.
- Committing or pushing without running tests and scans.
- Running `sync_drive.py` without explicit Owner approval.
- Hook scripts with nondeterministic decisions.
- `--no-verify` or `--no-gpg-sign` to get past a hook.
