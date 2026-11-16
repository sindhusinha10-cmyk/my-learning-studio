# Kilo: app validation, design and implementation mandate

Read the sibling COORDINATION.md first. It defines shared safety, adaptive criteria, free-tier delegation and communication. Do not rely on inaccessible earlier planning files.

## Your outcome

Make the existing app a demonstrably useful shared book/blueprint workspace. Do not restart from scratch or spend this cycle only proposing another plan. Analyze the actual code, record a bounded design, implement authorized ready work and produce test evidence. Choose your own tools and free-tier subagents.

## Start from repository reality

Confirm actual branch, HEAD, worktree and current register. Inspect `webapp/`, its lockfile/configuration, `subjects/polity/app.py`, backend dependency declarations, existing tests and directives. Record what is implemented versus placeholder, static fixture, broken or untested. Inspect current changes before allocating paths.

Complete the ready TR-01 audit and requested reviews of Arena's finished work within existing ownership. Keep factual gaps pending. Record unavailable source pages as blockers, not verification. Give Arena actionable findings so TR-04 can proceed. Do not let an inaccessible historical source prevent independent app diagnostics.

For app validation, discover executable commands rather than inventing them. Install using the actual lockfile, then run available type, lint, build, backend and route tests. If lint asks for setup, record it and make it deterministic within owned scope. If build requires external fonts, distinguish environment restrictions from application defects and prefer local assets where appropriate.

Start services with managed process tools, bind preview servers to 0.0.0.0, and verify host/origin acceptance. Browser API calls must be relative; server-side loopback proxy targets can be valid and should not be incorrectly reported as browser defects. Never start the same service twice after a timeout without checking state.

## Design grounded in observed gaps

Create role-owned artifacts under `work/next-phase/kilo/`, or use equivalent existing approved locations and report them:
- reality-and-gaps.md: exact revision, commands, failures, priority, evidence, assumptions and unknowns;
- feature-spec.md: user scenarios and task-derived acceptance criteria;
- design.md: current versus proposed architecture, routes, persistence, data contracts, failure states, alternatives and security;
- tasks.md: dependency graph, exclusive paths, author/reviewer and verification steps;
- execution-log.md: actual work and takeover state.

Use Spec Kit for those specifications if installed. Use GSD for bounded execution and durable state. Declare equivalent Markdown fallback honestly. Do not install paid tools or add a framework merely for naming compliance.

Ask design questions conditionally:
- IF an existing endpoint supplies an artifact, what is its schema and source revision?
- IF it returns errors or partial data, how does the UI preserve and explain that state?
- IF agents contribute without API keys, how can they export/import a task packet and attach real results without impersonating a live connector?
- IF persistence is needed, what storage exists, how are concurrent writes rejected or merged, and what backup/restore test proves recovery?
- IF displaying HTML/SVG/Markdown from agents, how are scripts, unsafe links and active markup prevented?
- IF provider settings already exist, do they expose secrets? Keep credentials server-side and defer live calls pending authorization.
- IF the user requests current generation, what actual event source exists? No event source means not connected, not fake activity.

Select the smallest useful provider-free end-to-end slice from COORDINATION.md. Present alternatives and recommendation in the design, but do not pause for routine tool or layout choices already within scope. Escalate only material authorization or canonical-content decisions.

## Implement, test, repair and request review

Kilo owns agreed `webapp/**` paths. Backend changes under `subjects/polity/` or shared test tools require explicit lock expansion in the task register before editing. Do not alter History files owned by Arena. Nominate the register writer before updating shared metadata.

Derive tests from actual risks: route loading, API schema, empty/error/loading/stale states, task/version linkage, input validation, conflict/reload behavior, keyboard access, responsive layout, unsafe content and regression isolation. Inject backend-down and malformed-response cases. Test assertions themselves: can a deliberately invalid fixture fail the relevant check?

Record commands, exit codes, versions and retained outputs. Browser checks require a real browser; if unavailable say NOT RUN and give reproducible steps, not a fabricated pass. Keep source correctness and pedagogy review separate from HTML validity.

Continue implementation/fix/retest until the selected criteria pass or a documented blocker prevents progress. Commit explicit owned paths and push only your actual authorized current branch. Send Arena the full commit SHA, changed paths, spec/criterion IDs, test evidence, preview instructions and open risks. Address Arena's findings and request retest at the new revision. Keep independent review pending until it actually occurs.

## Finish this cycle with evidence

Return what changed, what works, what failed, what's blocked, exact tested and pushed commits, preview URL if running, next ready task and owner questions. Do not claim the whole project complete because one slice passed. Leave a reproducible startup and recovery path for the next agent.
