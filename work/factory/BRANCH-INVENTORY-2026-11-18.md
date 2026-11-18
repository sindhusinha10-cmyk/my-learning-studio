# Branch and Artifact Inventory

Status: COMPLETE READ-ONLY RECONCILIATION
Date: 2026-11-18 (IST)
Producer: delegated research pod, `deepai/deepseek-v4.1-flash`
Task: `factory-wave1-branch-inventory-20261118-d1`
Method: `git cat-file`, `git rev-parse`, `git merge-base`, `git log`, `git ls-tree`, `git grep`, and SHA-256 over object bytes. No checkout, reset, merge, edit, commit, or push.

## Starting facts

| Claim | Result |
|---|---|
| Local HEAD is `0ffc7bf3f2a118628b56f22e9a2dc50c2347442d` | CONFIRMED |
| `origin/arena/deepai-master-factory` is `6f9aedad1808b218cd609968e646167db520bd7d` | CONFIRMED |
| `origin/arena/f3417d95-mp` is `f3cb4d1670b7e4712c52562050f98fbf9b832a23` | CONFIRMED |
| At `6f9aeda`, r4 HTML is 53,257 bytes, SHA-256 `dfb01b45...` | CONFIRMED |
| At `6f9aeda`, r4 claims are 25,399 bytes, SHA-256 `fa0f6569...` | CONFIRMED |

## Branch table

Counts are commits only in `origin/main` versus commits only in the branch.

| Branch | Tip | Date | Subject | vs main | State |
|---|---|---|---|---|---|
| `origin/main` | `6cace184` | 2026-11-12 | Flow AI master images | 0 / 0 | reference |
| `feature/01-historical-background-research` | `61422e9b` | 2026-10-23 | Polity research response | 364 / 0 | merged ancestor |
| `feature/ch02-making-audit` | `dc1eb9f8` | 2026-10-25 | notes.css conflict merge | 247 / 0 | merged ancestor |
| `feature/ch03-preamble` | `655fe2db` | 2026-10-24 | Polity chapter 1 research | 326 / 0 | merged ancestor |
| `feature/history-modern` | `8f07009c` | 2026-11-12 | Historian directives | 32 / 0 | merged ancestor |
| `feature/history-mp` | `8f07009c` | 2026-11-12 | duplicate ref | 32 / 0 | merged ancestor |
| `implementor1` | `d9a13cde` | 2026-11-16 | snapshot all active drafts | 219 / 563 | diverged |
| `arena/0bc8aeb1-mp` | `a8049363` | 2026-11-17 | source accounting and cold-start checks | 0 / 47 | ahead of main |
| `arena/457a4487-mp` | `728d9608` | 2026-11-12 | Squad launch directives | 0 / 7 | ahead of main |
| `arena/74dbb66f-mp` | `b84b28c6` | 2026-11-17 | Auditor 3 producer retest | 0 / 12 | ahead of main |
| `arena/861081c9-mp` | `5ace5fd6` | 2026-11-14 | multi-tier blueprints | 0 / 461 | ahead of main |
| `arena/edcf8c4f-mp` | `6ce4eac7` | 2026-11-17 | Auditor 1 review preserved | 219 / 293 | diverged |
| `arena/fee-master` | `93522482` | 2026-11-06 | Chief reactivation return | 219 / 85 | diverged |
| `arena/fee670f7-mp` | `069750c7` | 2026-11-15 | webapp navigation refactor | 219 / 557 | diverged |
| `arena/deepai-master-factory` | `6f9aeda` | 2026-11-18 | exact CRLF r4 blobs | 0 / 98 | ahead of main; one ahead of f3417d95 |
| `arena/f3417d95-mp` | `f3cb4d16` | 2026-11-18 | preserve CRLF rule | 0 / 97 | ahead of main |

`deepai-master-factory` is `f3417d95` plus exactly one commit (`6f9aeda`). The five feature branches are ancestors of main with zero unique commits. The arena branches split into two families with merge bases `728d9608` and `9bb93b63`.

## Two r4 lines

```
origin/main 6cace184
  |
  +-- 6e1e8977 shared base
        |
        +-- local line:  350bdf3b -> 305fb84 -> 0ffc7bf3
        |
        +-- arena line:  ... -> 524885b -> a01a46cf -> f3cb4d16 -> 6f9aeda
```

- `merge-base(524885b, 305fb84) = 6e1e8977`
- `merge-base(6f9aeda, 0ffc7bf3) = 6e1e8977`
- No ancestor relation exists across the two lines.
- `350bdf3b` is an ancestor of neither arena nor main.

## Frozen hash survival

| Commit | HTML | Claims | Frozen |
|---|---|---|---|
| `350bdf3b` | absent | absent | no |
| `524885b` | 52,320 bytes, 0 CRLF, `0fc3ec7d...` | 24,765 bytes, 0 CRLF, `a2b13a32...` | NO |
| `f3cb4d16` | 52,320 bytes, 0 CRLF, `0fc3ec7d...` | 24,765 bytes, 0 CRLF, `a2b13a32...` | NO |
| `6f9aeda` | 53,257 bytes, 937 CRLF, `dfb01b45...` | 25,399 bytes, 634 CRLF, `fa0f6569...` | YES |
| `305fb84` | 53,257 bytes, 937 CRLF, `dfb01b45...` | 25,399 bytes, 634 CRLF, `fa0f6569...` | YES |
| `0ffc7bf3` | 53,257 bytes, 937 CRLF, `dfb01b45...` | 25,399 bytes, 634 CRLF, `fa0f6569...` | YES |

`f3cb4d16` added the `.gitattributes -text` rule but did not replace the stored LF blobs. `6f9aeda` is the first arena commit whose stored objects match the frozen hashes.

## Review provenance issue

The r4 review records that assert a frozen-hash MATCH are committed at `524885b`, where the tree stores the LF hashes, not the frozen hashes. The records become byte-correct only at `6f9aeda`.

In addition, `auditor-3-technical-r4.md` and `phase-architect-progression-r4.md` state "Branch observed: arena/deepai-master-factory, local HEAD 350bdf3b". At that HEAD the reviewed tree was still untracked, and the review record itself says so. The hash binding is valid for the frozen bytes. The records do not prove that the review ran at `6f9aeda`, and they should not be cited as commit-level provenance for that commit. They are working-tree review records later committed into arena history.

## Artifact presence

| Branch | Whole-book blueprint | Modern History plan | Chapter inventory | Polity blueprints | Article 136 resource | art136 topic pack | r4 | r4 reviews |
|---|---|---|---|---|---|---|---|---|
| `origin/main` | yes | no | yes | no | no | no | no | no |
| `deepai-master-factory` | yes | yes | yes | yes | yes | no | yes | yes |
| `f3417d95-mp` | yes | yes | yes | yes | yes | no | yes | yes |
| `0bc8aeb1-mp` | yes | yes | yes | no | no | no | no | no |
| `861081c9-mp` | yes | yes | yes | no | no | no | no | no |
| `457a4487-mp` | yes | yes | yes | no | no | no | no | no |
| `74dbb66f-mp` | yes | yes | yes | no | no | no | no | no |
| `edcf8c4f-mp` | no | yes | no | no | no | no | no | no |
| `fee-master` | no | no | no | no | no | no | no | no |
| `fee670f7-mp` | yes | yes | yes | yes | no | no | no | no |
| `implementor1` | yes | yes | yes | yes | no | no | no | no |
| `feature/history-modern` | yes | no | yes | no | no | no | no | no |

Key paths:
- Whole-book blueprint: `polity/audit/WHOLE-BOOK-BLUEPRINT-01/` and `book/MASTER-MULTI-AGENT-EXHAUSTIVE-BLUEPRINT-1000LOC.md`.
- Modern History plan: `history/prompts/CHIEF-ARCHITECT-HISTORY-RECONCILIATION-AND-MODERN-PLAN-01.md`; it self-labels an approved ruling but has no reviewer identity or SHA binding.
- Polity plans: `subjects/polity/01-blueprints/canonical/` and `polity/MASTER-PLAN.md`.
- Pilot: `speckit/history/module-17b-crown-rule/` and `work/topics/history-1858/`.

## Review state

Only the 1858 r4 set is real, SHA-bound, and committed:

- `auditor-2-teaching-r4.md`: `ACCEPT_FOR_SOURCE_AND_TECHNICAL_CLOSE`, not release approval.
- `auditor-3-technical-r4.md`: technical and print checks pass at r4; screen reader NOT RUN.
- `phase-architect-progression-r4.md`: progression recommendation only.
- `DR-1858-002`: progression, not acceptance and not release.
- `auditor-1-source-review-r1.md`: `HOLD_PRIMARY_SOURCE`.

No executed review exists for any other Modern History chapter or any Polity chapter. The Polity signoff contract is a template, not an executed signoff.

## Conflicts

1. Frozen-hash violation at `524885b` and `f3cb4d16`.
2. Two unmerged r4-bearing lines; no recorded authority for either.
3. Review records name local-line HEAD `350bdf3b`, where the reviewed tree was untracked.
4. Article 136 remote file self-declares VERIFIED with no URL, page scan, hash, or retrieval date; local gaps still say PENDING_SOURCE.
5. Article 136 gaps metadata names `350bdf3b`, which does not contain the file.
6. Three chapter counts: 29 Displays, 39 chapters, and 42 chapters.
7. Polity chapter 3 numbering conflict: Display 03 is Assembly, not Preamble.
8. Duplicate `feature/history-modern` and `feature/history-mp` refs.
9. The History reconciliation document self-labels approval without a review record.
10. Untracked factory registers are outside all branch histories.

## Decisions required

1. Which r4 line is canonical: local `305fb84` / `0ffc7bf3` or arena `6f9aeda`.
2. Which Polity count is authorised: 29, 39, or 42.
3. Whether the 28-module History list is authorised.
4. How to repair the review-record provenance statement without changing the frozen bytes.
5. Whether Article 136 remains on HOLD until a provenance-bearing official source is registered.

## Proven versus not proven

Proven: all tips, dates, subjects, ancestry, merge bases, ahead/behind counts, artifact presence, byte hashes, the two-line divergence, the `524885b` hash inconsistency, and the competing chapter counts.

Not proven: that any branch is the official integration target, that r4 is approved for release, that Article 136 has an official source, or that any merge or push is authorised.
