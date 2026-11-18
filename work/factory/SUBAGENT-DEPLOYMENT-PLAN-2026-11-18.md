# Subagent Deployment Plan

Date: 2026-11-18 (IST)
Status: ACTIVE, TWO RUNNING, OTHERS QUEUED
Owner authority: use free tiers; Cline allowed; Antigravity for decision review; DeepAI free tier as default and fallback.

## Hard limits

- Maximum two active delegated tasks at one time.
- No subagent may commit or push.
- No paid fallback.
- A subagent may write only inside its assigned report path, if a write is authorised.
- A model name in a catalogue is discovery evidence, not proof of entitlement.
- Untested means NOT RUN.

## Route policy

| Route | Use | Admission state |
|---|---|---|
| `deepai/deepseek-v4.1-flash` | Research, authoring, structuring | Admitted free route for this workspace |
| `deepai/qwen-3.8-flash` | Independent review, design challenge | Admitted free route for this workspace |
| Cline `:free` models | Tooling and coding specialist when required | Owner-directed provisional use, exact route test still required |
| `antigravity` Gemini 3.8 Flash | Decision review only | Owner-directed, cost and entitlement not independently verified |

## Wave 1: complete

| Role | Provider and model | Task | Status |
|---|---|---|---|
| Branch and artifact reconciliation | `deepai/deepseek-v4.1-flash` | Inventory researcher, implementor, and auditor branches; verify commits, artifacts, review state, and frozen r4 hashes | COMPLETE. Record: `work/factory/BRANCH-INVENTORY-2026-11-18.md` |
| Whole-book blueprint | `deepai/qwen-3.8-flash` | Reconcile Modern History and Polity first three chapters; readiness order; source gaps; proposed visual and assessment plan | COMPLETE. Record: `work/factory/BLUEPRINT-RECONCILED-FIRST-THREE-2026-11-18.md` |

## Wave 2: running

| Role | Provider and model | Task | Status |
|---|---|---|---|
| Source and claim knowledge-base audit | `deepai/qwen-3.8-flash` | Audit `subjects/polity/00-source-vault/knowledge_vectors.sqlite`; determine whether any chunk is evidence-grade; map real source identity, edition, page, and claim locators | RUNNING |
| Pilot gate and learner-probe design | `deepai/deepseek-v4.1-flash` | Audit 1858 r4 against the pilot gates; produce a learner-probe instrument; identify accessibility and print evidence still missing | RUNNING |

## Wave 3: queued

| Role | Provider and model | Task | Entry condition |
|---|---|---|---|
| Cline tooling and validator specialist | Cline `cohere/north-mini-code:free`, fallback `recursive/flint-v1.0:free`, then `deepai/deepseek-v4.1-flash` | Inspect and improve the static validator and build checks without changing reviewed content | Cline route test recorded |
| Accessibility and print specialist | `deepai/qwen-3.8-flash` | Independent review of screen-reader, keyboard, greyscale, A4 print, and visual-twin behaviour | Pilot gate review available |

## Wave 4: queued

| Role | Provider and model | Task | Entry condition |
|---|---|---|---|
| Decision reviewer | `antigravity` Gemini 3.8 Flash High | Compare the reconciled blueprint with the master architecture and decide the production sequence | Blueprint draft and branch inventory available |
| Independent release-gate auditor | `deepai/qwen-3.8-flash` | Recheck frozen hashes, source gates, rights, learner evidence, accessibility, and release claims | All prior review records available |

## Wave 5: queued

| Role | Provider and model | Task | Entry condition |
|---|---|---|---|
| Researcher 2 liaison | No agent discovered | Prepare a bounded evidence and planning handoff; do not claim a reply | Blueprint and source audit ready |
| Webapp and Studio integration specialist | Cline `:free` or DeepAI free | Audit static-reader readiness and `studio-record.json` binding without touching released content | Release gates clear enough for integration work |

## Current evidence boundary

- The 1858 r4 artifact is frozen at commit `6f9aeda` with the verified CRLF hashes.
- Release remains held on primary-source, rights, visual-gate, learner-probe, and accessibility evidence.
- Article 136 remains pending official-source review.
- No generated image may satisfy the 1858 SVG requirement.
- Branch integration is not claimed until the branch inventory and Main Architect review are complete.

## Reporting rule

Each wave must return:
- exact task ID
- provider and model
- files read
- findings with evidence
- what was not tested
- recommendation and blockers

A completed task is not an approval. A review is not a release.
