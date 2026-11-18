# Sub-Architect Deployment Ledger

Date: 2026-11-18 (IST)
Status: ACTIVE

## Confirmed provider limit

The DeepAI orchestration layer enforces a limit of two active DeepAI subagents or launched threads.

Observed on 2026-11-18 when a third and fourth DeepAI sub-architect were requested:

```text
Unable to create delegated task: Two DeepAI subagents or launched threads are already active. Wait for one to finish before starting another.
```

This is a provider limit, not an internal preference. The earlier two-task rule was correct in effect. The correction is that the limit comes from the orchestration layer, not from the Lead's policy.

A DeepAI child cannot bypass the limit by spawning more DeepAI children. The cap applies to the provider.

## Actually running

| Task ID | Role | Model | Scope |
|---|---|---|---|
| `factory-subarch-visual-20261118-d1` | Sub-Architect Visual and Teaching | `deepai/qwen-3.8-flash` | SVG and twin coverage, teaching contract, accessibility and print test design |
| `factory-subarch-coverage-20261118-d1` | Sub-Architect Whole-Book Coverage and Quality | `deepai/qwen-3.8-flash` | Readiness ledger, book-wide coverage, QA and regression, critic and beta protocols |

Visual and Coverage are active. Content and Engineering are complete.

## Blocked by provider limit

| Planned role | Model | State |
|---|---|---|
| Sub-Architect Whole-Book Coverage and Quality | `deepai/qwen-3.8-flash` | `NOT_DISPATCHED_PROVIDER_LIMIT` |

They are queued, not cancelled. Their dispatch packets are prepared:

- `work/factory/subarchitect-visual/DISPATCH-PENDING.md`
- `work/factory/subarchitect-coverage/DISPATCH-PENDING.md`

## Organisation

```text
Owner
  Lead Architect
    Sub-Architect Content and Research (active)
      History lead
      Polity lead
      Source and fact-check lead
    Sub-Architect Visual and Teaching (queued)
      SVG lead
      Teacher-story lead
      Accessibility and learner-probe lead
    Sub-Architect Engineering, Git and Release (active)
      Git lead
      Build and QA lead
      Accessibility and regression lead
    Sub-Architect Whole-Book Coverage and Quality (queued)
      Coverage lead
      QA and regression lead
      Critic and beta lead
```

## Delegation rules

1. Each sub-architect may dispatch at most three active child leads.
2. Each lead may dispatch at most three active specialists.
3. The DeepAI provider cap still applies across the whole account. A nested lead may be unable to start if two DeepAI tasks are already active.
4. If a nested dispatch fails, the lead must record the exact error and write an UNSENT packet. It must not claim the dispatch happened.
5. No sub-architect may commit, push, merge, reset, or switch branches.
6. No sub-architect may edit the frozen r4 pair.
7. Free models only. No paid fallback.
8. Cline free is allowed only for coding and tooling tasks within the owner route policy. Antigravity is for decision review only.
9. Zero em dashes and zero en dashes.
10. Untested is `NOT_RUN`. Proposed is `PROPOSED`.

## Launch order

When one active task finishes:

1. Launch the Visual and Teaching sub-architect.
2. Keep the Content or Engineering task running.
3. When another slot frees, launch the Whole-Book Coverage and Quality sub-architect.
4. Keep at most two DeepAI tasks active at once.

## Why not use other providers for the queued roles

Antigravity is restricted to decision review by the owner route policy. Cline free is allowed for coding and tooling, not for broad visual or book-coverage architecture. Using an unverified free route for those roles would risk silent paid spillover and lower-quality design. The safe choice is to queue them on DeepAI.

If the owner authorises Cline free for a queued role, the dispatch packet can be retargeted and the route must be recorded as `NOT_TESTED` until the call completes with a known free model.


## Engineering result

Task `factory-subarch-engineering-20261118-d1` completed.

Outputs are in `work/factory/subarchitect-engineering/`.

Key findings:

1. Local `0ffc7bf3` and remote `6f9aeda` are disjoint, with merge base `6e1e8977`, and `4  19` divergence.
2. The frozen pair is byte-identical on both tips, so the branch choice does not risk the reviewed bytes.
3. The static validator passes frozen r4, but its rejection harness is `FAIL (1 of 5)`: a calculated page is not rejected. This is `GAP-ENG-01`.
4. The validator passes r1, r2, r3, and r4 identically, so it cannot distinguish reviewed from unreviewed content. This is `GAP-ENG-02`.
5. A naive merge conflicts on `.gitattributes`, `.gitignore`, and seven line-ending paths. Merge is not a safe default.
6. Five governance records converge at `0ffc7bf3` and `6f9aeda`, and differ at `305fb84`.

Cline free route result:

- `cohere/north-mini-code:free` failed with `Insufficient balance. Your Cline Credits balance is $0.00`.
- `recursive/flint-v1.0:free` completed without an assistant result and wrote no files.
- DeepAI fallback was refused because two DeepAI tasks were active.
- Coding probe outcome: `NOT_RUN`.
- The `:free` suffix did not prevent a zero-balance rejection on this account.

Consequence: Cline is not a usable free extra lane today. Do not retry it as if it were free without a new balance check.

## Current queue

When Content or Visual finishes, launch the Whole-Book Coverage and Quality Sub-Architect from its pending packet.

The engineering packet list `PKT-VAL-01`, `PKT-GIT-02`, and `PKT-BUILD-01` remains ready for a later engineering wave.


## Content result

Task `factory-subarch-content-20261118-d1` completed.

Outputs are in `work/factory/subarchitect-content/`, nine files, 107,614 bytes, all ASCII, zero dashes.

Deliverables:

1. `05-H17-SOURCE-PACK-PLAN.md`
2. `06-POLITY-DISPLAY-01-IDENTITY-MEMO.md`
3. `07-H1858-PRIMARY-SOURCE-ACQUISITION-DOSSIER.md`
4. `08-H16-PAGE-SELECTION-PLAN.md`

Important limits recorded by the sub-architect:

1. Delegation was blocked at the provider cap. Four attempts returned the same two-active error. Zero child tasks were dispatched.
2. The Polity Display 01 identity memo is `SINGLE_MEASUREMENT` and its canonical recommendation is `PROPOSED`.
3. The research ledger records 0 independently reviewed rows and 0 newly `SOURCE_VERIFIED` rows.
4. Owner decisions D1 to D12 remain open in `04-DECISIONS-NEEDED.md`.
5. No gate was claimed as passed.

## Coverage result

Task `factory-subarch-coverage-20261118-d1` is running. It is the last queued sub-architect from the first wave.
