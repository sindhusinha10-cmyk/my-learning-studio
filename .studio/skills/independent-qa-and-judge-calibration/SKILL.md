---
name: independent-qa-and-judge-calibration
description: TDD/review rigor + Playwright webapp testing + static security checks with 4-stage Exit Gates; judge calibration benchmark and OWNER_TRIAGE circuit breaker.
version: 1.0.0
applies_to: step5-verification, qa-and-judging
---

# Independent QA and Judge Calibration Skill

Trigger: loading this skill when a task involves writing tests, running QA reviews, calibrating judges, or executing the 4-stage Exit Gates for book or webapp release.

## Core Principles & Non-Negotiable Rules

- **Pairs Superpowers TDD / review rigor** with Playwright webapp testing + static security checks.
- **4-stage Exit Gates**: Gate 0 -> Gate A -> Gate B -> Gate C; no stage skipped.
- **JUDGE-CALIBRATION-BENCHMARK-01.md**: exactly 5 PASS / 5 FAIL fixtures; judge must classify all correctly.
- **Blind S-Transfer learner evaluation**: learner evaluated on unseen transfer material only.
- **Max-2-retry OWNER_TRIAGE circuit breaker**: after 2 retries, escalate to Owner triage; never loop indefinitely.
- **100% API-UI route parity**: every backend route must have a matching UI test coverage and vice versa.
- **Playwright >= 12px SVG font-floor** + visual checks on rendered SVGs.
- **Live 409 / 423 negative tests**: lock collision and human_locked protection verified live.
- **SQLite-to-Neon dialect checks**: queries must work on both SQLite WAL and Neon Postgres.
- **Owner gates**: `step0_accept`, `step1_accept_toc`, `pilot_calibration`, `step5_signoff` remain PENDING; never auto-approved.

## Step-by-Step Execution Workflow

1. Read JUDGE-CALIBRATION-BENCHMARK-01.md (5 PASS / 5 FAIL fixtures).
2. Write Playwright tests covering every backend route (100% API-UI parity).
3. Add static security checks (dependency scan, secrets scan, XSS / SQLi patterns).
4. Verify Playwright SVG font-floor >= 12px and visual checks on rendered SVGs.
5. Run live 409 / 423 negative tests (lock collision, human_locked protection).
6. Run SQLite-to-Neon dialect checks on all DB queries.
7. Execute 4-stage Exit Gates in order: Gate 0 -> Gate A -> Gate B -> Gate C.
8. Run blind S-Transfer learner evaluation on unseen material.
9. If retries needed: max 2 retries, then OWNER_TRIAGE circuit breaker.
10. Confirm all Owner gates remain PENDING; never auto-approve.
11. Produce verification checklist and attach to task report.

## Concrete Anti-Patterns to Reject

- Skipping any Exit Gate stage.
- Judge failing any of the 5 PASS / 5 FAIL calibration fixtures.
- Evaluating learner on seen (training) material instead of blind S-Transfer.
- Retrying OWNER_TRIAGE more than 2 times without escalation.
- Backend route without matching UI test (or vice versa).
- SVG text below 12px in Playwright visual checks.
- Missing live 409 / 423 negative tests.
- DB queries that work on only SQLite or only Neon.
- Auto-approving any Owner gate.

## Verification Checklist

- [ ] JUDGE-CALIBRATION-BENCHMARK-01.md: 5 PASS / 5 FAIL all correctly classified
- [ ] Playwright tests cover 100% of backend routes (API-UI parity)
- [ ] Static security checks passed
- [ ] Playwright SVG font-floor >= 12px + visual checks passed
- [ ] Live 409 / 423 negative tests passed
- [ ] SQLite-to-Neon dialect checks passed
- [ ] 4-stage Exit Gates executed in order (Gate 0 -> A -> B -> C)
- [ ] Blind S-Transfer learner evaluation completed
- [ ] OWNER_TRIAGE retries <= 2 before escalation
- [ ] All Owner gates remain PENDING (auto_signed: false)
