# Phase Architect Review R1: Planning Gate

Review ID: `PA-H1858-R1`

Reviewer: Phase Architect, Qwen family

Date: 2026-11-18

Scope: pre-authoring planning package for `history-1858`, charter `G1-1858`

Verdict: `CHANGES_REQUESTED`

Disposition: conditional `PROCEED_TO_BOUNDED_DRAFT`; the draft may not be frozen, scored or advanced until the pre-authoring blockers are applied.

## Revisions reviewed

| File | SHA-256 |
|---|---|
| `architecture/MASTER-UNIFIED-WEBAPP-AND-BOOK-ARCHITECTURE.md` | `56800d48b3429ae87185b44aa3025615f55d4c6355eb20608d3fe9873c86bb74` |
| `work/topics/history-1858/evidence/evidence-packet.yaml` | `3b424cfa010f98c83fe3839db09ecb24f00aacb17e159615d1cd6af2c1ea8183` |
| `work/topics/history-1858/evidence/gaps.yaml` | `dd9ee0581f462a38587f5ffbc814e1e88b20862fe8b62cf5e452342abbe792d0` |
| `work/topics/history-1858/charter.yaml` | `65faa58a1525aadfd60345d51fbaa4078c83d420e95734729868818c0261ae08` |
| `speckit/history/module-17b-crown-rule/01-SPECIFICATION.md` | `419966a095f6860d7d74ea8e14478344a62696bf4809ba8c278b4f4a2841a0ea` |
| `speckit/history/module-17b-crown-rule/02-TECHNICAL-PLAN.md` | `af704f555b9442cbc6b3063d5e97983e97452c7598cab06ce3393f095a2bdd54` |
| `speckit/history/module-17b-crown-rule/03-TASKS.md` | `68a482cf718a113f2a4e87e5f5c90f12cb18105d792790a709247e830cf753b1` |
| `speckit/history/module-17b-crown-rule/04-TEST-PLAN.md` | `38646556a3026bb16743a84612cb1576a5456f2329276d695d413203d14b628c` |
| `work/topics/history-1858/checkpoint.json` | `9d2d820259bc4895ffa0be58c092561bfb932835f70727c48b1e584f1c3a85ba` |

## Findings

### Phase architecture and gates

The package preserves ASK, GATHER, WRITE, CHECK and RELEASE ownership, separate lanes, gates A1 to A5, one writer per artifact, author-cannot-accept, and separate `ACCEPTED`, `RELEASE_CANDIDATE` and `RELEASED` states. It does not collapse into a generic generate-and-score pipeline.

Two caveats were recorded. The plan did not state that the legacy five-step pipeline in `AGENTS.md` section 4 is superseded for this slice. All three review lanes were planned on the same admitted route, so lane independence is family-level only.

### Evidence containment

Most claims were correctly bounded. Two leaks were found in the plan:

1. Section 3 said the Viceroy designation had no statutory authority and cited E07. E07 does not establish that negative. The draft did not copy the wording, but the plan had to be corrected.
2. Section 6 listed six historical negatives and cited only E12 and E18, then told the author to mark the rest as scope limits. That would force either an unsupported claim ID or an uncited factual sentence. The imperial title in particular had no committed claim and no later date.

### Matrix deviation

The five verified rows plus a three-row evidence-boundary table are an honest deviation only if recorded. The charter's seventh row was split: office continuity appears in the matrix, while Council composition appears in the boundary table. Five plus three does not equal seven. Gate A3 stays open and G13 stays open.

### Positive results

The test plan opened with "No result in this file is a pass" and then listed S1 and S2 as `PASS`. The admission matrix and Studio plan also carried unbound positive results. These had to be bound to revision, method, reviewer and limits, or restated as observations.

### Authoring sufficiency

The plan supplied the reader flow, claim map, promise table, twin columns, encoding rules, locators and forbidden content. It was sufficient for bounded authoring after the two leaks and the missing SVG identity text were fixed. It also lacked a canonical path decision between `history/book/` and `history/book/src/`, and a decision on the recap wording.

### Branch and checkpoint

The branch handling was safe. The phase architect independently reproduced the merge base, confirmed the expected baseline was not an ancestor of local HEAD, confirmed the expected baseline was an ancestor of remote head, and confirmed the imported pack commit was not an ancestor of local HEAD. No reset, merge or switch had been performed.

The checkpoint had a state contradiction: it recorded Pod 2 as running while the task list recorded the same authoring task as ready. It did not yet contain the draft artifacts, planning hashes or a lease timestamp.

### Free routes

Exactly two routes were admitted: `deepai/deepseek-v4.1-flash` and `deepai/qwen-3.8-flash`. Metered routes, unknown-cost routes and hidden routers were excluded. The failure path was freeze, preserve, record, switch only to another admitted route, and mark `FREE_CAPACITY_UNAVAILABLE` rather than pay.

## Pre-authoring blockers

- PA-1: remove the unsupported "no statutory authority" wording and its E07 citation from the plan.
- PA-2: state learner-safe wording for each "did not" item, with a claim ID or an explicit scope limit. Forbid any date for the imperial title or the Royal Titles Act.
- PA-3: supply the five-row SVG title, description and IDs; forbid copying the charter's seven-row description.
- PA-4: create a durable deviation record with the row mapping, the split, open A3 and G13, and the may-not-claim list.
- PA-5: name one canonical source tree and state the disposition of the duplicate `history/book/` and `history/book/src/` files.
- PA-6: reconcile the Pod 2 state between the task list and the checkpoint, and add the draft artifacts.
- PA-7: reconcile the step-scoped charter with the bounded draft.
- PA-8: bind or restate S1, S2, the calibration rows and the baseline build observation.

## Acceptance blockers

- AC-1: record nominal independence for lanes sharing one reviewer family, and state whether AUD1 was blind-first. It was not.
- AC-2: decide the recap wording. The page correctly omits Section 41; the plan had to follow the charter.
- AC-3: record that O3 is assessed on paraphrase only.
- AC-4: use E16 or record why it is dropped. The draft uses it, but the plan map did not.
- AC-5: record that `ef0c2082` is content-verified but not commit-pinned to local HEAD.
- AC-6: keep the branch mismatch visible in every handoff until reconciled by the owner.
- AC-7: G01, G02, G03, G05 and G13 remain open and hold release.

## Limits

The phase architect did not open any source PDF. All source and locator findings were inherited from `AUD1-H1858-R1`. It read only selected architecture sections, not the whole document. It did not edit any file, commit, push, switch, reset or merge. It ran no build, print, accessibility or learner test. Its verdict is a phase architect recommendation, not a Main Architect decision, owner decision, rights clearance or release approval.

## Main Architect disposition

Accepted. PA-1 to PA-8 and AC-1 to AC-7 are applied or recorded in `decisions/DR-1858-001-AUTHORITY-AND-DEVIATIONS.md`. The draft was moved to r2 for repair. The review does not close A1, A2, A3, A4 or A5.
