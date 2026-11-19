# Team: Content and Research

Status: `PROPOSED`
Owner of this file: Sub-Architect for Content and Research
Date: 2026-11-18 (IST)

This file defines who may touch what. It does not constitute a dispatch. A role is active only when a task ID exists for it in `03-TASK-PACKETS.md` or in the dispatch log at the end of this file.

## 1. Structure

```text
Owner
  Lead Architect
    Sub-Architect: Content and Research   (this workstream)
      Team Lead: History
        Researcher (pages)
        Fact checker
        Gap checker
        Knowledge topper
        Authoring handoff writer
        Reviewer (independent)
      Team Lead: Polity
        Researcher (pages)
        Fact checker
        Gap checker
        Authoring handoff writer
        Reviewer (independent)
```

Two leads, five specialist roles each. Active child leads are capped at 3 for this workstream, so at most History Lead, Polity Lead, and one specialist lane may run at once. Each lead may spawn at most 3 specialists.

## 2. Role table

| Role | May read | May write | May not touch | Independence |
|---|---|---|---|---|
| Sub-Architect (this workstream) | Everything in the repo | `work/factory/subarchitect-content/**` only | Frozen r4 pair, `decisions/`, `work/topics/history-1858/**`, git | Designs, does not accept its own design |
| History Lead | History sources, history ledgers, blueprint records | `work/factory/subarchitect-content/leads/history/**` | Polity files, frozen r4 pair, git, learner copy | May not sign off its own research as verified |
| Polity Lead | Polity sources, Polity inventory rows, Polity chapter surfaces | `work/factory/subarchitect-content/leads/polity/**` | History sources, frozen r4 pair, git, learner copy | May not recommend and confirm the same memo |
| Researcher (pages) | Assigned source file and the source register | Its own page-observation rows in its lead directory | Any other source, any learner copy | Records labels only, draws no conclusions |
| Fact checker | Claim rows and the opened pages behind them | Disposition column only, as a proposal | The claim statement text, the source file | Not the author of the claim row |
| Gap checker | Gap register, claim ledger, blueprint | New gap rows in its lead directory | Claim dispositions, source files | May not close a gap; only the owner or reviewer closes |
| Knowledge topper | Registered sources, already verified claim IDs | Its own retrieval note in its lead directory | The claim ledger, the gap register | Cannot promote a claim by finding a second textbook |
| Authoring handoff writer | Verified claim IDs, charter, gates | The handoff note in its lead directory | Chapter prose, HTML, visual files | Writes constraints, not copy |
| Reviewer (independent) | The packet and the opened pages | A review record in its lead directory | The packet under review, the source files | Different agent and different model family from the producer |

## 3. What each role may assert

1. A researcher may assert only what it observed on a page it opened, and it must record the physical page index and the printed label together.
2. A fact checker may propose a disposition. It may not write `SOURCE_VERIFIED`.
3. A gap checker may add a gap. It may not remove one.
4. A knowledge topper may report that a second textbook agrees. That is corroboration, never independence.
5. An authoring handoff writer may list permitted statements and their claim IDs. It may not write the sentence a learner will read.
6. A reviewer may issue a verdict at one exact evidence revision. A verdict is void at any other revision.

## 4. Independence rules

1. Producer and reviewer must be different agents.
2. Where the master handoff says independence is family-level only, that limitation travels with the review. Two runs of the same model family are not independent verification.
3. A measurement that will be used to recommend a canonical artifact must be reproduced by a second agent, and both measurements must be recorded with their method.
4. A reviewer that finds a defect may not fix it in the reviewed artifact. It files the defect and a separate packet fixes it.
5. If only one agent is available for a lane, the lane's output is `SINGLE_AGENT_UNVERIFIED` and cannot support a gate.

## 5. Shared surfaces and conflict rules

| Surface | Owner | Others |
|---|---|---|
| `work/topics/history-1858/**` | Frozen. Nobody in this workstream. | Read only |
| `polity/book/src/*.html` | Polity authoring (outside this workstream) | Read only. This workstream measures, it does not edit chapter surfaces |
| `history/book/src/*.html` | History authoring (outside this workstream) | Read only. Legacy drafts are raw material, not evidence |
| `history/resource/**`, `polity/resource/**` | Unassigned shelf | Read only. Hashing is allowed; registering requires an owner record |
| `work/factory/subarchitect-content/**` | This workstream | Other workstreams read only |
| `work/factory/subarchitect-engineering/**` | Engineering workstream | This workstream does not write there |

A peer agent was observed working in `work/factory/subarchitect-engineering/` during this session. A second peer was observed working in `work/factory/subarchitect-visual/`. Both are separate surfaces. Neither was touched, and neither overlaps the files in this directory.

## 6. Budget and model rules

1. Free models only. No paid fallback. No automatic spillover.
2. Observed free routes named in the master handoff: `deepai/deepseek-v4.1-flash` for orchestration and authoring, `deepai/qwen-3.8-flash` for review and design.
3. Cline `:free` entries are listed in the live catalog and remain `NOT_RUN` for this workstream.
4. Every task record names the model and the route. A catalog entry is not a quota test.
5. A lane stops on zero allowance or unknown charge instead of downgrading silently.

## 7. Dispatch log

This log records only dispatches that returned a real task ID.

| Dispatch | Role | Model | Task ID | Output | State |
|---|---|---|---|---|---|
| Sub-Architect entry | Content and Research | `deepai/deepseek-v4.1-flash` | `thread:delegated-task:command%3Amcp%3A4fc4a583-c4d8-4999-a701-bb67feda0121%3Adelegate-task%3Afactory-subarch-content-20261118-d1` | This directory | Running |
| Polity Lead, duplicate identity measurement | Polity Lead | `deepai/qwen-3.8-flash` | none | not produced | `UNSENT` |
| History Lead, registered source identity check | History Lead | `deepai/qwen-3.8-flash` | none | not produced | `UNSENT` |
| Polity Lead retry, request id `subarch-content-polity-identity-20261118-r2` | Polity Lead | `deepai/qwen-3.8-flash` | none | not produced | `UNSENT` |
| Same retry repeated, same request id, later in session | Polity Lead | `deepai/qwen-3.8-flash` | none | not produced | `UNSENT` |

### UNSENT dispatch record

Two dispatch attempts were made at the start of the session:

1. Polity Lead, duplicate identity measurement.
2. History Lead, registered source identity check.

A third attempt was made after all deliverables were drafted: the Polity Lead retry, with a distinct request id, so that the memo would stop being a single measurement.

A fourth attempt repeated that same retry request id later in the session, in case capacity had freed. It did not.

All four returned the same orchestrator error, quoted exactly:

```text
Unable to create delegated task: Two DeepAI subagents or launched threads are already active. Wait for one to finish before starting another.
```

That error is a capacity limit, not a permission refusal. No task ID was returned, so no child work exists. The full prompts are preserved in `03-TASK-PACKETS.md` as `UNSENT` packets so that a later turn can dispatch them without rewriting them.

Consequence for this workstream:

1. Every deliverable in this directory was produced by the Sub-Architect itself.
2. No deliverable here is independently verified, because the second measurement could not be obtained.
3. The Polity identity memo is therefore `SINGLE_MEASUREMENT`, not an independently confirmed result. Its recommendation is `PROPOSED` on that basis as well as on authority grounds.
4. This limitation must be recorded in any downstream record that uses these files.
