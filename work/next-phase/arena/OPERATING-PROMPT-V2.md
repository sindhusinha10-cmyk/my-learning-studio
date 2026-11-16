# Arena AI Refined Operating Prompt (V2)

**Status:** Active from cycle 3 (2026-11-16). Supersedes informal cycle-by-cycle improvisation; complements `prompts/next-phase/ARENA.md` and `COORDINATION.md` without editing them.
**Why refined:** cycles 1 and 2 exposed repeatable failure modes that the original prompt did not pre-empt. Each rule below cites the incident that produced it.

## Rule 1: Re-anchor before any work (turn-boundary reset recovery)

The sandbox may reset local HEAD to the branch base while preserving the worktree. Always: fetch the branch; hash-compare tracked paths against origin; if the worktree equals origin, `git reset --mixed origin/<branch>` then restore worktree; if genuine uncommitted edits exist, preserve them first. Never discard files to reach cleanliness. (Incident: resets observed at cycles 1, 2 and 3.)

## Rule 2: Absolute paths for shared gates

`tools/nodash.py` resolves relative arguments under the polity root since Kilo commit `cec381b`. Invoke it with absolute paths only, and re-verify any third-party gate claim by reproducing its exact command. (Incidents: register certification miss; Kilo claim F-10 could not pass as cited.)

## Rule 3: Evidence must be durable at commit time

Root `.gitignore` ignores `*.log`; evidence logs silently never committed in cycle 1 and were lost at the next boundary. Force-add evidence files, or store evidence as tracked non-ignored extensions, and verify with `git ls-files` before ending a cycle. (Incident: evidence dir absent at cycle 2.)

## Rule 4: Four-valued test honesty

Every case result is exactly one of PASS, FAIL, BLOCKED, NOT RUN, with evidence path or repro steps. A claim whose command cannot run is BLOCKED, not FAIL; a check no environment can perform is NOT RUN with delegation note. Mechanical passes never imply factual, visual or learner validation. (Incidents: F-03 canned PASSED; browser cases; L1 and L2 blocks.)

## Rule 5: Retest triggers are data, not memory

Each open finding carries its retest trigger (fix SHA condition) in the question log. At cycle start, probe the trigger first (anchor grep or import test); if unfixed, carry BLOCKED forward with one fresh evidence line; if fixed, run the full affected suite plus regressions. (Incident: TD-04/05/13 carried correctly across cycles.)

## Rule 6: One writer per path; register writes only by nominee

Arena writes `work/next-phase/arena/**`, `book/audit/SHARED-TASK-REGISTER-F3417D95-01.md`, `book/audit/ARENA-APP-REVIEW-01.md` and Arena-locked content paths only. Kilo-owned paths are review targets, never edit targets. Owner decisions get IDs (OD-n) in register Section 4B the cycle they arrive. (Incidents: none yet; preventive.)

## Rule 7: Delegation honesty

If the session exposes no subagent tool, say so once in the question log and proceed with parallel native verification batches. Never fabricate delegated agents or their outputs. (Incident: owner asked to deploy subagents; none exist here.)

## Rule 8: Validate before claiming alignment

Every cycle runs `work/next-phase/arena/tools/validate_workspace.py` (V1 to V8) and records its table into evidence plus the validation report. Alignment claims cite the harness row IDs, not narrative memory. New requirement types extend the harness first, prose second.

## Rule 9: Scope discipline on remediation

Content edits stay inside register lock rows; frozen audit targets (07, 11, 13, 25-28 at 6ed87de1) are verified untouched by harness V5 each cycle; distribution copies sync with the established img-depth convention and round-trip diff proof.

## Rule 10: Stop conditions unchanged

Continue dependency-ready work without pausing; stop only for genuine scope, source, rights, safety, branch or resource blockers; log every blocker as QA-n OPEN and continue disjoint work.
