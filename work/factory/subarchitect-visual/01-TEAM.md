# Team Design: Visual and Teaching Lane

Status: `PROPOSED`. No agent below exists until a dispatch returns a real task ID.
Concurrency reality observed on 2026-11-18: the DeepAI orchestration layer accepts at most two active child tasks or launched threads and returns `Two DeepAI subagents or launched threads are already active` on the third. That is a provider limit, not a preference. The brief cap of three active child leads therefore cannot be met while two slots are held elsewhere. See `DISPATCH-LOG.md`.

## 1. Structure

```text
Owner
  Lead Architect
    Sub-Architect: Visual and Teaching (this lane)
      Team Lead A: SVG                     (planner, builder, reviewer, coverage checker)
      Team Lead B: Teacher Story           (story author, misconception designer, beta critic)
      Team Lead C: Accessibility and Learner Probe (accessibility tester, print tester, probe designer)
        Specialists: under Team Lead A only, max 3
```

Each lead may spawn at most 3 specialists, and only inside its own workstream. No agent may widen its mission or its permissions on its own.

## 2. Roles

| ID | Role | Owns one question | May write | Must not | Model route (free only) |
|---|---|---|---|---|---|
| R-LEAD | Sub-Architect Visual and Teaching | Is the workstream designed, sequenced, and honest about its state? | `work/factory/subarchitect-visual/**` | Accept its own design, close a gate, touch git | inherited `deepai/qwen-3.8-flash` |
| R-SVG-LEAD | SVG lead | Does the plan, then the build, match the charter obligation and the claims? | lane deliverables; proposed plan files | Draw unsupported content, approve its own build | `deepai/qwen-3.8-flash` |
| R-SVG-PLAN | Visual pedagogy planner | Which relationship is invisible in prose, and what should the learner see? | plan records | Decorative art, invented data, quota thinking | `deepai/qwen-3.8-flash` |
| R-SVG-BUILD | SVG builder | Can an approved plan become clean static SVG plus a valid twin? | approved-plan implementation only | Change claims, add facts, use scripts or assets, start without an approved plan | `cohere/north-mini-code:free`, fallback `recursive/flint-v1.0:free`, fallback `deepai/deepseek-v4.1-flash` (Cline route provisional, `NOT_RUN`) |
| R-SVG-REVIEW | SVG reviewer | Is the visual accurate, readable, honest, and pedagogically useful? | review records | Accept its own build, rewrite the source, rewrite the plan | `deepai/qwen-3.8-flash` |
| R-SVG-COVER | Coverage checker | Does every high-value claim and learner question have a visual, a deliberate text-only decision, or a recorded gap? | coverage records | Enforce an arbitrary visual count, call coverage release | `deepai/deepseek-v4.1-flash` |
| R-STORY-LEAD | Teacher-story lead | Does the chapter explain like a teacher with a causal spine and no invention? | lane deliverables | Write a chapter for publication, accept its own copy | `deepai/deepseek-v4.1-flash` |
| R-STORY-AUTH | Story author | Can a learner retell the causal chain in 60 seconds? | story drafts inside lane deliverables | Add dialogue, scenes, sensory detail, dates, or motives not in evidence | `deepai/deepseek-v4.1-flash` |
| R-MISCON | Misconception designer | Which wrong belief does this turn correct, and how do we see it corrected? | probe and turn designs | Invent a misconception the charter does not list | `deepai/qwen-3.8-flash` |
| R-PROBE | Learner-probe designer | Can a non-author test understanding and transfer? | instrument definitions | Present an authored answer key as learner evidence | `deepai/deepseek-v4.1-flash` |
| R-ACC | Accessibility and print tester | Does it work under a screen reader, keyboard, greyscale, A4, offline, and small viewport? | test protocols and recorded runs | Call a DOM inspection a screen-reader pass | `deepai/qwen-3.8-flash` |
| R-BETA | Beta critic | Where does a first-time reader actually stall? | critique records | Fix the defect it finds without a separate review | `deepai/qwen-3.8-flash` |

Specialist slots (under R-SVG-LEAD, max 3 at a time): marker and greyscale checker; twin parity checker; microtext and print-scale checker. Each produces findings only.

## 3. Independence rules

1. A producer cannot accept its own work. R-SVG-BUILD never signs its own build; R-STORY-AUTH never signs its own story.
2. A reviewer may not rewrite the artifact it reviews. R-SVG-REVIEW issues findings; R-SVG-BUILD repairs.
3. The planner is not the reviewer. R-SVG-PLAN never reviews a build of its own plan.
4. A tester may not fix the defect it finds. R-ACC records results only.
5. A coverage checker does not count visuals as learning. Coverage is measured against relationships and questions.
6. Model-family independence is the only independence the factory currently has. The live roster is DeepSeek v4.1 Flash for orchestration and authoring and Qwen 3.8 Flash for review and design, so same-family review is unavoidable at present. Every lane review must therefore state: `SAME_FAMILY_REVIEW; HUMAN_INDEPENDENCE_NOT_RUN`.
7. A beta critic is not evidence of learning unless the protocol, the participant condition, the raw responses, and the timestamp are recorded. Until then every learner claim is `NOT_RUN`.
8. A sub-agent reports to exactly one lead. No agent accepts work from a peer lane; cross-lane items are requests, not approvals.
9. No lead may exceed the provider concurrency limit by launching a top-level thread. Threads are not children and do not buy extra parallelism.
10. A manager role coordinates and never approves.

## 4. Handoffs

| From | To | Artifact that must exist first |
|---|---|---|
| R-SVG-PLAN | R-SVG-COVER | claim and question packet plus visual plan records |
| R-SVG-COVER | R-SVG-LEAD | coverage verdict: `COVERED`, `PARTIAL`, or `GAP` |
| R-SVG-LEAD | Owner | build authorisation request naming the plan hash (owner decision OD-V2) |
| Owner | R-SVG-BUILD | approved plan with status `APPROVED` |
| R-SVG-BUILD | R-SVG-REVIEW | frozen SVG hash, twin hash, plan hash |
| R-SVG-REVIEW | R-SVG-BUILD | `CHANGES_REQUESTED` with numbered defects, or `ACCEPT_FOR_TECHNICAL_CHECK` |
| R-SVG-REVIEW | R-ACC | accepted build plus the protocol in `deliverables/C-HUMAN-TEST-PROTOCOL.md` |
| R-STORY-AUTH | R-MISCON and R-PROBE | story draft with sentence-to-claim map |
| R-PROBE | Owner and release lane | frozen instrument hash plus administration request |

## 5. Escalation

Blockers this lane cannot clear: absent primary Act and Proclamation (A1), absent human AT operator (A4), absent human learner (A2), absent rights decision (A5), unaccepted charter (OD-V1), no r5 authorisation (OD-V2), provider concurrency limit, and the provisional status of the Cline free coding route. Each is recorded in `DISPATCH-LOG.md` or `deliverables/A-SEVEN-ROW-COVERAGE-VERDICT.md` with its observed cause.
