# Draft dispatch to Kilo — NOT SENT

**Recipient:** Kilo, exact registered session/route to be confirmed by Chief
**Subject:** Feature 006 planning package ready — please check availability and recommend an authorized implementation assignment
**Status:** Draft only. This file is not a mail delivery, receipt, assignment, or execution claim.

## Message

The Feature 006 planning package is ready in the current workspace:

- `mppsc new nov/protocol for ai/option-b-execution-pack/specs/006-mapping-workbench-resume/spec.md`
- `mppsc new nov/protocol for ai/option-b-execution-pack/specs/006-mapping-workbench-resume/plan.md`
- `mppsc new nov/protocol for ai/option-b-execution-pack/specs/006-mapping-workbench-resume/tasks.md`
- `mppsc new nov/protocol for ai/option-b-execution-pack/contracts/mapping-workbench-resume.md`
- `mppsc new nov/protocol for ai/option-b-execution-pack/prompts/AI-E006-IMPLEMENTER-HANDOFF.md` and `templates/BASELINE-RECONCILIATION.md` for a copy-ready, read-only T006-01 start
- `mppsc new nov/protocol for ai/option-b-execution-pack/FILE-IMPACT-MAP.md` for task-by-task file surfaces and the incremental solution shape; production code paths are explicitly TBD until baseline confirmation
- `.planning/phases/006-mapping-workbench-resume/PLAN.md` and `VERIFICATION.md` within the Option B pack

The pack also adds R19-R24, US25-US30, T006-01 through T006-12, and V38-V49. This means the **planning package** is done; implementation is not. No app code changed and no application tests ran. Verification remains `NOT_RUN`. The production app/route/store, authoritative pool TaskID and lease rules, and approved stage crosswalk still need confirmation.

Please:

1. Confirm the actual Kilo identity/route and acknowledge receipt through an authorized channel.
2. Check the authoritative existing pool and report which registered worker/session is genuinely available and conflict-free. If work is assigned, link existing TaskID(s), dependencies, owner, owned paths, reviewer, and checkpoint; do not create a second queue.
3. Consider OpenRouter only if an existing adapter is authorized for this project, its cost/free status and capability are verified, and source rights/context restrictions are satisfied. Do not add credentials to files or use a paid fallback. If that cannot be verified, report `NOT_CONFIGURED` and recommend an available authorized worker instead.
4. Keep the unresolved baseline questions visible: active app/route, TaskID/lease authority, stage vocabulary crosswalk, permitted pilot/source scope, and reviewer/approval roles. Do not treat the draft as implementation acceptance or bypass Owner, rights, independent-review, or release gates.
5. Return the actual assignment or blocker with the existing pool ID, confirmed recipient/session, input revision, ownership/collision plan, and next checkpoint. Do not claim that any worker or provider has started until there is evidence.

## Delivery blocker

This draft was not sent. The local structured coordination store has no `config.json` (so the local `coordination.py send` route is not initialized), this checkout has no legacy `work/mailboxes/kilo/DISPATCH.md`, and the exact authorized Kilo route still needs confirmation. The current branch was synced with its remote-tracking branch at the latest check; the earlier non-fast-forward push issue was resolved by the merge and normal push. No message delivery, receipt, assignment, or implementation start is claimed.
