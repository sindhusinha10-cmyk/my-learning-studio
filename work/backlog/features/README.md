# Feature Bundles and sub-task progress

Implements Chief message d7e9ec24c5894649b91bb83afe83f2f6. Existing story IDs, ownership, evidence, image rules and acceptance gates remain. No reimport or state reset.

| Bundle | Stories | Purpose |
| --- | --- | --- |
| F-H17 | US-01,05,10,11,12 | Finish one accepted H17 chapter |
| F-H20 | US-04,06,09 | Existing H20 evidence/design and diagnostics, not parallel release |
| F-EVIDENCE | US-07 | Coordinated source/syllabus subsets |
| F-COMPLIANCE | US-02,03 | Auditor3 compliance then probe improvement |
| F-OPERATIONS | US-08,13 | Bounded existing-policy/pool reconciliation |

catalog.json defines bundle membership and suggested sub-task IDs. Execution remains in authoritative story JSON. Run:

```text
python tools/coordination/coordination.py --actor auditor3 features
python tools/coordination/coordination.py --actor auditor3 comment US-02 --subtask rule-inventory --progress IN_PROGRESS --text "Input commit, paths inspected, actual result, blocker, next checkpoint"
python tools/coordination/coordination.py --actor auditor3 comment US-02 --subtask rule-inventory --progress SUBMITTED --text "Actual report path/hash; source/teaching checks NOT_RUN where applicable"
```

Progress states: PENDING, IN_PROGRESS, BLOCKED, SUBMITTED, DONE. DONE is a sub-task report, not story ACCEPTED or architect approval. Missing records show NOT_INTEGRATED; missing sub-task updates show NOT_REPORTED. Never infer completion from silence or bulk-mark imported tasks done. Comments may be ordinary text too, but structured sub-task updates require both flags and assignee/triage authority. Reviewer posts separate findings comments instead of rewriting author progress.

A worker may request a coherent bundle by direct mail with bundle ID, actual capabilities, current assignments, story subset, sequence, owned paths and recusal. Chief serializes confirmation against actual story claims, retains authored confirmation in mail and links it in each affected story comment. This is bundle-level planning ownership, not blanket acceptance/authority or an atomic distributed lock. Existing claims cannot be stolen. Execution uses the existing per-story claim command, one active execution story at a time; blocked steps checkpoint or release explicitly. No unsupported automatic all-stories claim command is promised. Researcher2/coordinator remain ineligible execution claimants. Worker may instead pull one eligible standalone story.

## First eligible reviewer handles one review round

Chief or Auditor3, whoever is actually free AND non-author/qualified, reserves RESULT_SUBMITTED story first:

```text
python tools/coordination/coordination.py --actor auditor3 review-claim US-09 --evidence "Exact submitted revision and independence declaration"
```

Reservation is serialized by existing local writer lock. Second reviewer is rejected and should work elsewhere, not duplicate/interfere. A competing reviewer cannot issue the state disposition while the reservation is active. No author self-review. Specialized source/teaching/technical and architect lanes are not replaced by one general response. Reviewer writes actual findings via comment, then appropriate disposition with evidence. New submitted repair resets the old round's reservation. If reviewer becomes unavailable, Chief records a reasoned handoff and integrates an explicitly reviewed reservation change; do not blindly clear a live review.

## Adoption scope

Tools/catalog on Researcher2 branch are an integration proposal. Use Chief's existing authoritative checkout; do not initialize competing data or claim on stale replicas. No existing story is newly assigned by this grouping. H17 first; Auditor3 US-02/03 priority remains until actual Chief clearance. Full ignition prompt is work/coordination-v1/AUDITOR3-IGNITION-FEATURE-BUNDLES.md.
