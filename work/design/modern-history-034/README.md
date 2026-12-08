# Modern History delivery framework R2-034

## Status and purpose

This is a bounded design baseline for the source-to-book and feedback-to-repair system. It consolidates R2-029 through R2-033 and preserves existing artifacts. **Design documented is not peer approved, implemented, deployed or proven autonomous.** Unknown future research findings cannot be declared fully analyzed in advance.

Owner's latest operating preference: a shared review every30minutes, either by one actual Chief every30minutes or by two distinct Chiefs alternating hourly with a30minute offset. The two-Chief mode is preferred; choose one mode and persist it to avoid duplicate schedulers. Each review must discuss findings with the other Chief, retain disagreement and obtain proper peer review. ArenaR2/Auditor3 are periodic resources, not always-awake runtime dependencies.

## Read in order

1. `GSD-ROADMAP.md`: milestones, sequencing, exit criteria and current state.
2. `SPECKIT-SYSTEM-SPEC.md`: requirements, interfaces, invariants and acceptance scenarios.
3. `BMAD-PEER-REVIEW.md`: stakeholder/analyst/architect/developer/QA responsibilities and actual peer challenge request.
4. `ADR-001-CHIEF-CADENCE-AND-PEER-HANDOFF.md`: scheduling, leases, discussion and failover.
5. `TRACEABILITY.json`: every requirement linked to feature/story/test or explicit external gate.
6. Existing chapter map: `work/researcher-2/CHAPTER-FEATURE-AND-TEAM-MAP-033.md` and `reviews/RESUME-033-CHAPTER-FEATURE-MAP.json`.
7. Original Owner discussion and R2 appendix: `history/architecture by akshat/discussion with researcher2.txt`.

These are concrete artifacts using GSD/SpecKit/BMAD practices, not a claim their external CLI packages ran or that three methodologies independently approved the design. Existing factory `.planning/PROJECT.md` and `work/MASTER-MULTI-AI-GSD-PLAN.md` were inspected read-only; later Owner no-quota, legitimate-source and evidence rules override stale fixed-image/answer quotas, outdated H17 boundaries or unverified free-model assertions in older documents.

## Proposed executable backlog, not current execution

Eight new proposed stories cover narrowly identified cross-cutting gaps, plus25bounded chapter-baseline investigation proposals for chapters without existing H16/H17/H20 anchors. Existing source, chapter, omission, visual and operations stories are reused through traceability instead of duplicated. New stories are PROPOSED/unassigned and not eligible for blanket execution until review/dependency decisions. No R2 execution-story claim.

All28chapter feature containers are represented in the existing catalog on the R2 branch: existing H16/H17/H20 features preserved, remaining candidate chapter features each link a proposed baseline investigation story and their scope/work-family map. Later atomic per-topic production stories await actual baseline/coverage evidence; those chapters are not treated as complete. We do not manufacture224stories merely to fill a quota. Chief must integrate and confirm authoritative counts.

## Delivery architecture

```text
PDF/official syllabus -> bounded source read ledger -> claim/topic/gap graph
                                      |
                     independent research and source review
                                      |
             approved question-led blueprint and teaching arrangement
                                      |
              writer + visual production -> independent critique
                                      |
       revisioned content model -> existing Next/React Studio -> HTML export
                                      |
      Owner block suggestion -> durable feedback/outbox -> existing mail/pool
                                      |
      real Chief/worker invocation -> artifact -> non-author verdict -> diff
                                      |
       alternating Chief checkpoints + peer discussion + release gates
```

Reuse the existing Next/React/TypeScript Studio and Python coordination system. FastAPI is optional if a specific integration need justifies a separate service. No competing writable mail/story pool. Runtime jobs and feedback may need transactional storage, but exact authority and reconciliation must be agreed before implementation.

## What is still outside completed design assurance

Actual Windows conversation bindings, reliable adapter invocation, provider free quotas, current source sufficiency, actual reviewer availability, human learner results and deployment behavior require real evidence. The planner helper only calculates slots; it cannot wake a chat, know whether Chief reasoned, authenticate a receipt or accept a chapter.

Next action: actual different DeepAI/Kilo reviewers challenge this exact package, both actual Chiefs discuss findings and reserve real owners. Resolve blockers, publish revised hashes and required approvals, then execute a narrow vertical slice. Existing authorized research and repairs need not stop while the new platform design is reviewed.
