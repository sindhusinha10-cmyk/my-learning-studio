# Engineering Team: Roles, Ownership and Independence

Status: ACTIVE DESIGN RECORD
Date: 2026-11-18 (IST)
Parent: `00-CHARTER.md`

## 1. Structure

```text
Owner
  Sub-Architect: Engineering, Git and Release
    Team Lead: Release and Git
      Git operator
      Build verifier
      Release gate auditor
    Team Lead: Platform Quality
      Validator developer
      QA
      Regression tester
      Accessibility tester
```

Two leads, six specialist seats. The knowledge transfer master also lists an application designer, developer, coverage checker, and feature checker. Those four belong to the Platform application workstream and are seated only when a webapp change exists. They are `NOT_SEATED` today.

## 2. Seat table

| Seat | May touch | May not touch | Output |
|---|---|---|---|
| Sub-architect | `work/factory/subarchitect-engineering/` | Frozen pair, git refs, `tools/` without a packet | Charter, playbook, memo, matrix, packets |
| Git operator | Git commands listed in `02-GIT-PLAYBOOK.md`, plus `records/` | Any file under `work/topics/`, any ref mutation before owner decision | Recon record, commit plan |
| Build verifier | `webapp/` build invocation, `records/` | `webapp/src/`, any content file | Build record |
| Release gate auditor | `records/`, `05-RELEASE-CHECKLIST.md` as a reviewer | The artifacts it audits | Gate audit, one line per gate |
| Validator developer | `tools/validate_static_topic.py`, `fixtures/`, `lab/` | Frozen pair, existing test fixtures outside its folder | Validator patch, fixture set |
| QA | Read only, plus `records/qa/` | Source under test | Test result record |
| Regression tester | Read only, plus `records/regression/` | Source under test | Regression diff record |
| Accessibility tester | Read only, plus `records/a11y/` | Source under test | AT protocol record |

## 3. Lead responsibilities

### 3.1 Team Lead: Release and Git

Owns the branch graph, the commit protocol, byte preservation, and the release checklist. Runs no test that judges content. The lead is the only seat that proposes a commit plan, and it never executes a push.

Hard limits:

1. May read any ref. May not write any ref.
2. May propose the canonical placement. May not execute it before the owner names the canonical line.
3. Must report divergence, never conceal it.

### 3.2 Team Lead: Platform Quality

Owns the validator, the test matrix, and the accessibility and regression protocols. Converts "this should be checked" into a runnable check with a fixture, or records why it cannot be run.

Hard limits:

1. May edit `tools/validate_static_topic.py` only through a packet with a named reviewer.
2. May not mark a matrix cell `PASS`. May mark `OBSERVED_PASS` with a command and output, or `NOT_RUN`.
3. May not test its own validator change.

## 4. Independence rules

These bind every seat. They restate and localise the factory role rules from the knowledge transfer master, section 11.

1. A producer never accepts its own work. The validator developer writes the patch. A different seat runs the acceptance test. The sub-architect records the result without adopting it as its own verdict.
2. A tester never repairs the defect it finds. The finding goes to the owner of the surface, who fixes it, and the tester re-runs.
3. A reviewer never rewrites the artifact it reviews. If a reviewer rewrites, the artifact must be re-reviewed by a fresh seat.
4. A gate auditor records what exists. It does not manufacture evidence to close a gap.
5. Structural evidence is not factual evidence. A validator `PASS` means the page has a doctype, a print block, a twin, and no script. It does not mean a claim is true.
6. Model family independence is not reviewer independence. A DeepSeek run reviewing a DeepSeek run is same-family. Record the model for every review and do not present same-family review as independent verification.
7. A manager coordinates and does not approve. The two team leads coordinate and do not approve.
8. No seat expands its own permissions. A blocked seat escalates to the sub-architect, which escalates to the owner.

## 5. Delegation rules

1. The sub-architect may delegate to the two leads. Active child leads are capped at 3.
2. A lead may spawn at most 3 specialists inside its own workstream.
3. Nested delegation is used only when the delegate tool is available and the parent seat actually has that capability. If it is not available, the lead writes `UNSENT` dispatch packets to `06-TASK-PACKETS.md` and records the limitation. It does not simulate a dispatch.
4. Every real task ID returned by a delegation is recorded verbatim in `records/` with its model, provider, and terminal state.
5. A failed delegation is a recorded finding, not a silent retry loop.

## 6. Model routing for this workstream

Free routes only, in this order:

1. `cohere/north-mini-code:free` via the Cline provider.
2. `recursive/flint-v1.0:free` via the Cline provider, fallback.
3. DeepAI free tier, `deepai/deepseek-v4.1-flash` for orchestration and `deepai/qwen-3.8-flash` for review and design.

Observed on 2026-11-18: route 1 returned a provider billing error and route 2 returned no assistant result. The claim that a `:free` model ID is actually free is NOT established by a catalog entry. See `records/delegation-attempts-2026-11-18.md`.

## 7. Seats not yet filled

| Seat | State | Reason |
|---|---|---|
| Git operator | `NOT_SEATED` | No delegation slot was available at this design step |
| Build verifier | `NOT_SEATED` | Depends on owner decision 4, the canonical Display 01 family |
| Validator developer | `NOT_SEATED` | Packet written, dispatch not yet made |
| QA | `NOT_SEATED` | Depends on a release candidate existing |
| Regression tester | `NOT_SEATED` | Depends on a build baseline newer than `350bdf3b` |
| Accessibility tester | `NOT_SEATED` | Needs a human operator; the AT run cannot be automated honestly |
| Application designer, developer, coverage checker, feature checker | `NOT_SEATED` | No webapp change is authorised in this task |
