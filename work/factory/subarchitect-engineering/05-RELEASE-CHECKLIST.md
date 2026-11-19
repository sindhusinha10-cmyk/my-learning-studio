# Release Checklist

Status: NOT A RELEASE RECORD. THE PILOT IS NOT RELEASABLE TODAY.
Date: 2026-11-18 (IST)
Parent: `00-CHARTER.md`
Target artifact: the frozen r4 pair, HTML `dfb01b45...`, claims `fa0f6569...`
Current highest honest state: `TEACHING_AND_TECHNICAL_CLOSED`

## 1. What this checklist is for

A chapter may not be called released until every item below carries evidence bound to a named revision and a named artifact hash. This checklist is the engineering half of that requirement. It does not itself release anything, and it does not judge content.

The release gate belongs to the owner. This workstream assembles the evidence and states plainly which items are missing. It never closes an item it cannot evidence.

## 2. Reading rule

| Marker | Meaning |
|---|---|
| `EVIDENCED` | An artifact exists, is named, and is bound to the hash under release |
| `MISSING` | No artifact exists |
| `NOT_RUN` | A check was supposed to run and did not |
| `BLOCKED` | Cannot be closed until a named dependency resolves |

An item is closed only when it is `EVIDENCED` and a seat that did not produce the evidence confirms the binding. A producer cannot close its own item.

## 3. A1 to A5 gates

### 3.1 A1, source gate

| item | Requirement | State | Evidence or blocker |
|---|---|---|---|
| A1.1 | A provenance-bearing Government of India Act 1858 is registered with a hash and an opened page record | `BLOCKED` | Primary Act absent. Content workstream owns acquisition |
| A1.2 | A provenance-bearing Proclamation is registered with a hash and an opened page record | `BLOCKED` | Same |
| A1.3 | Section 41 question resolved or explicitly quarantined in learner copy | `BLOCKED` | No Section 41 rule may appear in learner copy until resolved. Structural scan confirms none appears today |
| A1.4 | London Council composition question resolved | `BLOCKED` | Content workstream owns |
| A1.5 | Auditor 1 verdict re-issued at the current evidence revision, or a status-only diff recorded | `MISSING` | Auditor 1 is bound to a superseded packet. Pilot gate review next action 2 |
| A1.6 | Every claim carries source id, path, file hash, physical page, printed page, method, tier, rights, status, review | `MISSING` | Partially present. Not complete for all 18 claims |

Engineering note: A1 cannot close by adding a primary source alone. The current packet hash is `3b424cfa...` with semantic hash `cd5b7215...`, while Auditor 1 reviewed `640972e7...` with semantic hash `d1ef3efd...`. Any A1 closure must name which revision it closes.

### 3.2 A2, teaching gate

| item | Requirement | State | Evidence or blocker |
|---|---|---|---|
| A2.1 | T1 to T8 re-keyed and the probe instrument frozen | `MISSING` | Inherited key contains five items beyond the page and evidence boundary. Pilot gate review next action 3 |
| A2.2 | Owner dispositions for F1, F4, F5, F7, F8 | `MISSING` | Pilot gate review next action 4 |
| A2.3 | Learner probes administered by a non-author | `NOT_RUN` | No human learner session exists |
| A2.4 | Misconception correction demonstrated | `NOT_RUN` | Requires A2.3 |
| A2.5 | Transfer probe result recorded verbatim | `NOT_RUN` | Requires A2.3 |

Engineering note: A2 is not an engineering gate. This workstream records it because a release claim without A2 is false, and because its `NOT_RUN` state is the reason the pilot cannot be called released.

### 3.3 A3, visual gate

| item | Requirement | State | Evidence or blocker |
|---|---|---|---|
| A3.1 | Seven row institutional matrix present | `BLOCKED` | Page has five matrix rows plus a three row boundary table |
| A3.2 | Unsupported rows R1 and R5 visibly marked unsupported | `MISSING` | Visual planner coverage: R1 `UNSUPPORTED`, R5 `UNSUPPORTED` |
| A3.3 | R6 Governor-General in Council composition | `MISSING` | Visual planner coverage: `PARTIAL`, office only |
| A3.4 | Six column visual twin with Question, Before, After, Changed or carried over, Source IDs, Qualifier | `NOT_RUN` | Not checked by any tool. GAP-ENG-06 |
| A3.5 | Greyscale safe, direct labels, no colour-only encoding | `NOT_RUN` | Not administered at the current revision |
| A3.6 | No Section 41 edge implied by the visual | `BLOCKED` | Depends on A1.3 |

### 3.4 A4, technical gate

| item | Requirement | State | Evidence |
|---|---|---|---|
| A4.1 | Frozen pair byte identity | `EVIDENCED` | `records/frozen-hash-check-2026-11-18.txt`, both hashes match |
| A4.2 | Structural validator pass | `EVIDENCED` | `records/validator-frozen-r4.stdout.txt` |
| A4.3 | Zero em and en dashes | `EVIDENCED` | Same record, em 0 en 0 |
| A4.4 | No script, inline handler, JS URL, external link or external asset | `EVIDENCED` | Same record |
| A4.5 | `@media print` block present | `EVIDENCED` | Same record |
| A4.6 | Validator rejects missing twin, script tag, em dash | `EVIDENCED` | `records/validator-rejection-test-2026-11-18.txt` |
| A4.7 | Validator rejects a calculated page number | `MISSING` | GAP-ENG-01. The validator accepts it |
| A4.8 | Print render to PDF inspected | `NOT_RUN` | GAP-ENG-04 |
| A4.9 | Screen reader run, NVDA | `NOT_RUN` | Pilot gate review states NOT RUN |
| A4.10 | Keyboard confirmation | `BLOCKED` | No interactive controls. Not applicable, not tested. Must not be recorded as pass |
| A4.11 | Landmark structure, `main` and `contentinfo` | `NOT_RUN` | Two structural defects observed in review, not re-tested |
| A4.12 | Twin announcement not duplicated with SVG description | `NOT_RUN` | Depends on A4.9 |
| A4.13 | Responsive reflow at 360 px | `NOT_RUN` | |
| A4.14 | Integrated build serves the page | `BLOCKED` | No route exists |

A4 is `PARTIAL` and must stay `PARTIAL`. Six structural items are evidenced. Eight are not run or blocked, and one of the eight is a rejection requirement the tool cannot meet today.

### 3.5 A5, release gate

| item | Requirement | State | Evidence or blocker |
|---|---|---|---|
| A5.1 | Rights decision for every cited source | `MISSING` | Owner decision 2 |
| A5.2 | Edition and distribution decision | `MISSING` | Owner |
| A5.3 | Owner release approval in writing, naming the artifact hash | `MISSING` | Owner |
| A5.4 | Canonical placement commit | `BLOCKED` | Owner decision 1. See section 5 |
| A5.5 | Freeze register committed alongside the artifact | `MISSING` | The register is currently untracked and absent at `6f9aeda`. Pilot gate review, A5 finding 5 |
| A5.6 | Stale `ACCEPT_FOR_RELEASE_CANDIDATE` label annotated in `AUD3-H1858-R4` | `MISSING` | Pilot gate review next action 1 |
| A5.7 | Rollback rehearsed | `NOT_RUN` | See section 6 |
| A5.8 | Release note states the limits of the evidence | `MISSING` | Not authored. Must not overclaim A1 to A4 |

## 4. Rights

Rights is not an engineering artifact and is not closable here.

| Source | Rights state | Blocker |
|---|---|---|
| Grover | undecided | Owner decision 2 |
| Spectrum | undecided | Owner decision 2 |
| Dube | undecided | Owner decision 2 |
| NCERT | undecided | Owner decision 2 |
| Polity PDFs named via z-library | undecided and provenance-uncertain | Owner decision 2, plus a provenance question |

Engineering rule that follows from this: a release candidate may not be assembled, packaged, or handed to a distribution channel while any cited source is undecided. Assembling a distribution artifact is itself a rights action.

## 5. Canonical placement

Canonical placement is the single commit that holds, together, the artifact, the reviews, the decision records, the checkpoint, the gaps, and the freeze register, at the frozen hashes.

Current state: `BLOCKED` on owner decision 1.

| Requirement | State |
|---|---|
| Owner names the canonical r4 line | `MISSING` |
| Both frozen hashes verified in the placement commit | `NOT_RUN` no such commit exists |
| Reviews name the artifact hashes, not a branch tip | `EVIDENCED` byte binding valid |
| Reviews prove commit level provenance | `MISSING` no review names `6f9aeda` |
| Freeze register included | `MISSING` register is untracked |
| Placement commit parent is the canonical line | `BLOCKED` |

Placement options and their costs are analysed in `03-BRANCH-DECISION-MEMO.md`. This checklist takes no position on which line is chosen. It requires only that the choice be recorded in writing before a placement commit is authored.

## 6. Rollback

Rollback must be designed before release, not after a bad release. Nothing in this section has been rehearsed, so the whole section is `NOT_RUN` and is a release blocker.

### 6.1 What rollback must be able to undo

| Scenario | Undo target | Method | Rehearsed |
|---|---|---|---|
| A bad chapter is published | Previous released chapter hash | Re-place the previous frozen pair, verify hashes | `NOT_RUN` |
| The canonical line is found to be wrong after placement | The other candidate tip | Re-place from the other tip, verify hashes | `NOT_RUN` |
| A frozen byte is corrupted by a tool | The frozen pair, from any ref that carries the hash | Restore from `305fb84`, `0ffc7bf3`, or `6f9aeda`, all carry the same bytes. Verify sha256 | `NOT_RUN` though four refs are confirmed to carry the bytes |
| A `.gitattributes` change re-normalises stored blobs | The LF or CRLF blob as intended | Re-add with the intended rule, verify the stored blob, not the worktree file | `NOT_RUN` |
| A push lands on the wrong branch | The previous remote tip | Revert commit, not force push, unless the owner explicitly authorises a force push | `NOT_RUN` |
| A release note overclaims | The correction record | Publish a correction naming the exact overstated claim | `NOT_RUN` |

### 6.2 Rollback preconditions

1. The previous released artifact hash is recorded in the freeze register before the new release.
2. At least two refs are confirmed to carry the previous frozen bytes.
3. The rollback command sequence is written down and rehearsed on a disposable branch before it is needed.
4. The owner has authorised the rollback, because a rollback is a release action.

None of the four is satisfied.

### 6.3 What must never be used as rollback

1. `git reset --hard` on a shared branch.
2. `git checkout <file>` from another branch without verifying the restored bytes.
3. A force push.
4. Re-normalising line endings to "fix" a byte mismatch. This destroys the evidence of what went wrong.

## 7. Freeze register

The freeze register is the contract between engineering and review. It binds a review to a hash, not to a branch.

Current state, from `work/factory/FROZEN-ARTIFACT-REGISTER.md`:

| Property | State |
|---|---|
| Frozen hashes recorded | `EVIDENCED` |
| Verification command recorded | `EVIDENCED` |
| Superseded refs recorded | `EVIDENCED` |
| Review binding caveat recorded | `EVIDENCED` |
| Release boundary stated | `EVIDENCED` |
| Register committed to the canonical line | `MISSING` untracked, absent at `6f9aeda` |
| Register names the canonical placement commit | `MISSING` blocked on decision 1 |

Engineering requirement: the register must be committed in the same commit as the artifact it describes. A register that lives only in a working tree cannot be cited by a future reader without trusting that tree.

## 8. Release decision record, to be filled by the owner

Not to be pre-filled by this workstream. Fields the owner must complete:

```text
RELEASE DECISION
artifact html sha256:   dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b
artifact claims sha256: fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b
canonical tip:          <owner to state>
A1 state:               <owner to state>
A2 state:               <owner to state>
A3 state:               <owner to state>
A4 state:               <owner to state>
rights state:           <owner to state>
known limits to publish:<owner to state>
decision:               <RELEASE | HOLD | AMEND>
owner name and date:    <owner>
```

Until that block is completed in writing, the artifact is not released, and no seat may act as though it were.

## 9. Checklist verdict

The pilot is not releasable. This is not a judgement about quality. It is the arithmetic of sections 3 to 7.

| Gate | State | Count of missing or unrun items |
|---|---|---|
| A1 source | `BLOCKED` | 6 of 6 open |
| A2 teaching | `NOT_RUN` | 5 of 5 open |
| A3 visual | `BLOCKED` | 6 of 6 open |
| A4 technical | `PARTIAL` | 6 evidenced, 8 open |
| A5 release | `NOT_RUN` | 8 of 8 open |

Highest honest state remains `TEACHING_AND_TECHNICAL_CLOSED` with A4 partial on assistive technology. Not accepted. Not a release candidate. Not released.
