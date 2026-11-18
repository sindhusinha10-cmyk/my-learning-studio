# Tasks: Crown Rule 1858

Status: ACTIVE

Topic: `history-1858`

## Completed

| Task | Owner | Output | State |
|---|---|---|---|
| Evidence intake and schema conversion | Pod 1 | `work/topics/history-1858/evidence/` | COMPLETE |
| Independent source and locator review | Auditor 1, Qwen family | `reviews/auditor-1-source-review-r1.md` | COMPLETE, verdict HOLD_PRIMARY_SOURCE |
| Metadata correction from review | Main Architect | packet, gaps, charter, README | COMPLETE |
| Cold-start and planning records | Main Architect | `speckit/...` and `work/factory/` | COMPLETE |
| Author bounded static draft r1 | Pod 2, DeepSeek family | `content/draft-r1.html`, `content/draft-r1-claims.yaml` | COMPLETE. SHA `0edd436b...` before Main Architect patch; reviewed r1 SHA `5fd8410e...` |
| Phase architect planning review | Qwen family | `reviews/phase-architect-planning-r1.md` | COMPLETE, verdict `CHANGES_REQUESTED` with PA-1 to PA-8 |
| Teaching and transfer review r1 | Auditor 2, Qwen family | `reviews/auditor-2-teaching-r1.md` | COMPLETE, verdict `CHANGES_REQUESTED` at SHA `5fd8410e...` |

## Active

| Task | Owner | Allowed paths | Output | State |
|---|---|---|---|---|
| Apply planning PA-1 to PA-8 and teaching patches 1 to 11 | Main Architect | `speckit/...`, `content/`, `decisions/`, `charter.yaml` | `draft-r4.html`, `draft-r4-claims.yaml`, decision record | COMPLETE THROUGH R4 |
| Studio integration plan | Main Architect | `work/factory/` | `STUDIO-INTEGRATION-PLAN.md` | COMPLETE, not implemented |
| Teaching re-review r4 | Auditor 2, Qwen family | read-only `draft-r4`, `reviews/` | `auditor-2-teaching-r4.md` | COMPLETE, `ACCEPT_FOR_SOURCE_AND_TECHNICAL_CLOSE` |
| Technical checks on r4 | Auditor 3, Qwen family | read-only `draft-r4`, `reviews/` | `auditor-3-technical-r4.md` | COMPLETE, checks pass; screen reader NOT RUN |
| Progression gate | Phase Architect, Qwen family | read-only `draft-r4`, records | `phase-architect-progression-r4.md` | COMPLETE, `RECOMMEND_APPROVAL` of progression only |

## Not started

| Task | Owner | Gate |
|---|---|---|
| Place draft at `history/book/src/17b-crown-rule-1858.html` | Main Architect after technical intake | Draft must pass structural checks |
| Studio reader binding | Implementor | Static page must exist and be stable |
| Route and navigation registration | Implementor and owner | Accepted static page, not draft |
| Release record | Owner | Primary Act, Proclamation, rights, all review lanes |

## Dependencies

1. The r2 repair depends on the phase architect and Auditor 2 records, not on new sources.
2. Auditor 2 r2 and Auditor 3 both depend on the same frozen r2 SHA.
3. Studio binding depends on a stable static artifact and technical acceptance.
4. Navigation registration depends on acceptance, not only existence.
5. Release depends on primary sources and rights.

## Authorized paths

Pod 2 may write only under:

```text
work/topics/history-1858/content/
```

Pod 2 must not edit:

- `work/topics/history-1858/evidence/`
- `work/topics/history-1858/reviews/`
- `history/book/`
- `webapp/`
- any PDF source
- any architecture file

## Route admission

- Primary author route: `deepai/deepseek-v4.1-flash`, free by owner constraint.
- Reviewer route: `deepai/qwen-3.8-flash`, free by owner constraint.
- No paid fallback.
- No third model without a recorded price and permission check.

## Blockers

- Primary Act absent.
- Primary Proclamation absent.
- Section 41 absent.
- Rights unresolved.
- Three visual rows unsupported.
- No learner tests.
- No technical checks yet.

## Next safe action

The reviewed r4 tree is committed at `305fb84b075960902e86f411d8e36d63281a8b36`. Keep `history/book/src/` and `webapp/public/book/` unpopulated until release clearance. The owner must obtain a provenance-bearing Act and Proclamation and decide rights. The assistive-technology screen-reader proof remains outstanding.
