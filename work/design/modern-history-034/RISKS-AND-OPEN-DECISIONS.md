# Risk register and explicit unresolved design decisions

These are tracked acceptance obligations, not reasons to manufacture confidence. Peer review may discover additional risks; no claim that all possible analysis is finished.

| Risk / decision | Required disposition / owner | Evidence before closing |
|---|---|---|
| Shared Chief alias hides identity | Chiefs confirm distinct session identities, invocation and reviewer eligibility | Actual role receipts; same alias not two approvals |
| No event-to-agent invocation | Kilo integrates actual authorized API/CLI or hardened Windows adapter | Real receipt/work pilot, wrong-chat/approval/duplicate/crash tests |
| UI automation interrupts user or leaks drafts | Fail closed, verify exact conversation, protect unsent text and user focus | Supervised negative tests; no clipboard-before-target |
| Timer claims review without reasoning | Scheduler stores queued/overdue separately from executed review | Actual reviewer output, hashes and peer discussion |
| Lease expiry permits stale writes | Single authoritative coordinator, monotonic fence and CAS result write | Duplicate scheduler/crash/stale-fence tests |
| Chief peer unavailable or ineligible | Pending discussion, escalate to eligible actual independent reviewer | Actual reasoned response; no self-peer/signoff |
| New plan changes while work runs | Pin plan/content/source hashes and review affected deltas | Stale result rejection and explicit rebase decision |
| Source library insufficient or unreadable | Actual source specialist inspects metadata/content, regional gaps and OCR limits | Page/claim locators, uninspected intervals and independent sampling |
| AI-generated text mistaken for source | Treat search/model output as leads until actual evidence | Claim/source mapping and qualified independent review |
| Storytelling fabricates history | Preserve evidence bounds, disputed motives and uncertainty | Non-author factual/pedagogical review on current bytes |
| Visual present but misleading/inaccessible | Separate semantics, rights, labels/text twins and actual rendered checks | SVG/image provenance, browser/AT/print evidence |
| Free routes unavailable or not truly free | Approved provider admission, quotas/backoff/no paid fallback | Actual permitted probe without credentials in output |
| Secrets discovered by fallback router | Chief restricts to explicit authorized runtime aliases | Source/security review and no credential-directory scanning |
| Feedback loses source/version or becomes code | Typed IDs, hash checks, sanitization, permission checks and immutable history | XSS/path/command injection, stale edit and restart tests |
| Transaction boundary splits Git and DB truth | Kilo/Chief choose authoritative records and durable outbox reconciliation | Crash at each boundary, no duplicate pool/writers |
| Too many sessions create unreviewed WIP | Actual capacity and reviewer availability govern dispatch | Real team/lease registry and queue age, not target model counts |
| Empty per-topic research disguised by backlog volume | Chapter baselines produce actual scoped topic stories after inspection | Evidence-based decomposition, not fixed8story quota |
| Claimed framework use is decorative | GSD milestones, spec criteria and BMAD findings link to actual stories/tests | Traceability and returned peer findings/dispositions |
| Planning treated as approval | All new records remain PROPOSED/unassigned | Required actual peer review/eligible same-hash approvals |
| Whole-system live proof unavailable here | Delegate bounded real-host tests, retain NOT_RUN | No mocked90minute/screen-reader/learner acceptance |

## Decisions before implementation

1. Confirm scheduler mode and actual Chiefs; choose UTC anchor only after capability/authority confirmed. No active schedule is set by this design.
2. Confirm transaction/store authority and supported worker invocation. Prefer extending existing services; FastAPI is optional and requires justification.
3. Confirm two actual peer reviewers and scopes. R2 cannot accept this authored package. Existing external-tool availability cannot be assumed from role names.
4. Reconcile33newPROPOSEDstories with incoming Chief work before readiness. Existing30factory stories remain as recorded at pinned baseline; no state reset. A proposed chapter baseline is investigation, not release authorization.
5. Decide first eligible live chapter/section and source batch from existing ownership/blueprint state. H17 has a concrete current-byte critic packet; H16 needs canonical reconciliation; H20 has source/section review work. No author/critic collision.

## Completion boundaries

This package can close the bounded design-writing task only after its internal traceability/tests pass. It cannot close independent peer review, actual source/teaching adequacy, live scheduler/Windows/API behavior, final per-topic decomposition for uninspected material, deployment or book release. Those states remain explicit in backlog and must be updated with actual evidence, not erased from the plan.
