# Critic and Beta Protocols

Date: 2026-11-18 (IST)
Task: `factory-subarch-coverage-20261118-d1`

## 1. Roles kept separate on purpose

| Role | Reads | May say | May not |
|---|---|---|---|
| Structural critic | one artifact at named bytes, the scorecard, the charter | `HOLD`, `REVISE`, lane observations | Rewrite the artifact; approve release; see the author's intent notes first |
| Beta learner | the artifact as a learner sees it, plus probe instrument only | answers, times, confusions | consult the claims ledger, source register, or critic notes during a session |
| Probe administrator | both | protocol compliance findings | grade recall against out-of-boundary expectations (the pilot T1 to T8 defect class) |

## 2. Critic protocol

1. Target lock. Record the path, byte size, and SHA-256 (or the frozen hash
   pair for the pilot) before reading. A critic result names the target
   bytes. Stale target, void result.
2. Rubric pass. Score lanes L1 to L6 as observations 0 to 4, then list K1
   to K13 exposures with file and line references.
3. Boundary check. Every strong statement in the copy either traces to a
   ledger row or is quarantined as an objection, not rewritten by the
   critic.
4. Verdict grammar only: `HOLD`, `REVISE`, `EVIDENCED_PARTIAL`. No
   `ACCEPT`, no `APPROVE`, no `RELEASE`.
5. Independence. A critic who authored any part of the artifact, the probe
   key, or the visual it appraises must abstain. Prior critic notes are
   withheld until the pass is complete.
6. Recording. One file per pass: `qa-runs/CRITIC-<target>-<date>-rN.md`,
   containing target bytes, rubric, K exposures, omissions found, and the
   named critic task ID.

## 3. Beta learner protocol

1. Instrument first. Probe keys are frozen before any session, and every
   expectation in the key must lie inside the page and evidence boundary.
   At r4 only F2, F3, and F6 dispositions are learner-administrable; the
   owner must rule on F1, F4, F5, F7, F8. Administering an out-of-boundary
   probe invalidates the session result.
2. Session shape. One chapter, 60 minutes, no assistive or authorial help,
   then the eight teaching-quality questions from the master transfer
   section 10, each recorded verbatim: retell in 60 seconds, why not list,
   mechanism versus outcome, one misconception corrected, transfer to a new
   case, traceability spot check, visual clarifies the weak point, one
   admitted unresolved question.
3. Sample honesty. Beta is not evidence of learning unless recorded with:
   learner identifier band (never personal data beyond consent), date,
   artifact bytes, probe version, administrator, and raw answers. n less
   than 3 per chapter is `PILOT_FEEDBACK`, not a gate result.
4. A2 gate rule. A2 may only move off `NOT_RUN` through this protocol at
   the current revision, administered by a non-author. Two agreeing
   textbooks, or one agreeing beta reader, is still not verification.
5. Recording. `qa-runs/BETA-<chapter>-<date>-sN/` containing the frozen
   probe sheet and the raw record. The scorecard consumes summaries only
   if the folder exists.

## 4. Limits (stated plainly)

1. No critic or beta result has been administered in this workstream as of
   2026-11-18. All such lanes read `NOT_RUN`.
2. Sub-agent model output may serve as a structural critic observation,
   never as a beta learner (a model is not a learner), and never as
   approval.
3. Screen-reader and keyboard results require a human operator with named
   AT software and version. Model-run accessibility claims are prohibited.
4. Beta sessions must not cite the quarantined KB store, coaching handles,
   or memory-of-models as authority when grading answers.
