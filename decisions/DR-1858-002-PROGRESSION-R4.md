# DR-1858-002: Progression Decision at r4

Status: MAIN ARCHITECT PROGRESSION DECISION, NOT ACCEPTANCE AND NOT RELEASE

Date: 2026-11-18

Topic: `history-1858`

Charter: `G1-1858`

Decision owner: Main Architect

## 1. Frozen artifact

| File | SHA-256 |
|---|---|
| `work/topics/history-1858/content/draft-r4.html` | `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` |
| `work/topics/history-1858/content/draft-r4-claims.yaml` | `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` |

The claim map's `artifact_sha256` equals the HTML hash. The r4 review records name the same pair.

## 2. Independent records considered

| Lane | Record | Result |
|---|---|---|
| Source | `reviews/auditor-1-source-review-r1.md` | `HOLD_PRIMARY_SOURCE`; 17 claims at TEXTBOOK authority; E15 inference only |
| Planning | `reviews/phase-architect-planning-r1.md` | `CHANGES_REQUESTED`; PA-1 to PA-8 and AC-1 to AC-7 applied or recorded |
| Teaching r1 | `reviews/auditor-2-teaching-r1.md` | `CHANGES_REQUESTED` at r1 |
| Teaching r2 | `reviews/auditor-2-teaching-r2.md` | `CHANGES_REQUESTED` at r2 |
| Teaching r3 | `reviews/auditor-2-teaching-r3.md` | `CHANGES_REQUESTED` at r3; two boundary scope lines |
| Teaching r4 | `reviews/auditor-2-teaching-r4.md` | `ACCEPT_FOR_SOURCE_AND_TECHNICAL_CLOSE` at r4 |
| Technical r2 | `reviews/auditor-3-technical-r2.md` | Superseded by r3 and r4 |
| Technical r4 | `reviews/auditor-3-technical-r4.md` | Executable technical and print checks pass at r4; screen reader `NOT RUN` |
| Progression | `reviews/phase-architect-progression-r4.md` | `RECOMMEND_APPROVAL` of the progression step only |

No lane is averaged. Source remains a hold. Teaching and technical are separate results.

## 3. Main Architect decision

Accepted: the phase architect recommendation to record the r4 lane results and commit the reviewed tree.

Highest honest state: `TEACHING_AND_TECHNICAL_CLOSED`, at the r4 hashes only.

This state means:

- both independent r4 lane reviews issued acceptance with no open essential change request on the frozen pair;
- the teaching loop and the executable technical and print checks are closed for r4;
- the assistive-technology screen-reader proof named by the technical lane is the one open technical item;
- review-loop closure does not close any gate.

This is not `ACCEPTED`. The charter is still `DESIGN_CONTRACT_NOT_ACCEPTED`, A1 and A3 are `BLOCKED`, and the author-cannot-accept rule has no successor acceptance.

This is not `RELEASE_CANDIDATE`. A1, A2, A4 and A5 remain open, rights are unresolved, and the technical lane's release-candidate label is scoped out of this decision.

This is not `RELEASED`. No owner release decision exists.

## 4. Closure of the seven phase conditions

1. `checkpoint.json` now records `AUD2-H1858-R4` and `AUD3-H1858-R4`, adds the r3 and r4 review records, retires the in-flight review note and updates the open blockers.
2. `charter.yaml` A4 is now `PARTIAL` with the r4 hashes, the executed checks and the outstanding assistive-technology screen-reader proof.
3. `gaps.yaml` now records G09 as `PARTIAL` with the executed r4 checks and G13 as `OPEN` with the five-plus-three deviation and packet-scoped boundary language.
4. `04-TEST-PLAN.md` now binds X1 to X12 and R4 to the r4 revision where a result exists, keeps X9 and X12 `NOT RUN`, and remains a plan rather than a pass certificate.
5. The technical lane result is recorded as "technical and print checks pass at r4", not as a release-candidate state. The reviewer's label remains in the review record and is not propagated.
6. `auditor-3-technical-r4.md` now says `2026-11-17 UTC` with the local `2026-11-18` date, explaining the apparent date difference.
7. `DR-1858-001` now carries a revision-bound supersession note for print, greyscale and offline at r4. The screen-reader prohibition still stands.

## 5. What may be claimed

- r4 is the current frozen revision and the r3 repairs are applied and verified at the hashes above.
- The teaching loop and the executable technical and print checks are closed at r4.
- The print, greyscale and offline checks were actually executed at r4 and are bound to the technical record.
- The assistive-technology screen-reader proof is the one named open technical item.
- All 17 factual claims remain `SOURCE_VERIFIED` at TEXTBOOK authority at `POST_AUDIT_AUD1-H1858-R1`; E15 remains an inference.
- The reviewed tree may be committed at the r4 hashes.

## 6. What may not be claimed

- That the page is accepted, released or publication-ready.
- That A1, A2, A3, A4 or A5 is closed.
- That the seven-row charter visual requirement is met.
- That territories, troops or Council composition are historically unchanged or that the sources are silent on them.
- That Section 41, Council tenure, exact Act or Proclamation wording, or an imperial-title date is established.
- That any learner probe was administered or any learner result exists.
- That a screen reader, keyboard or integrated build passed.
- That the branch mismatch or the content-only `ef0c2082` import is resolved.
- That model-family separation is institutional independence.

## 7. Branch and import limits

Local HEAD remains `350bdf3b326b92f4402890481fad206a845c2c5c`, which is not the launch baseline `01232f8c2a0ddc38e184e54ba04321877fc61666`. The imported pack commit `ef0c20826039009ec496b7c8dc43320467c9b00b` exists but is not an ancestor of local HEAD. No reset, merge or branch switch is authorised by this decision. These limits must travel to any handoff.

## 8. Commit

The reviewed tree was committed at `305fb84b075960902e86f411d8e36d63281a8b36`, parent `350bdf3b326b92f4402890481fad206a845c2c5c`.

The committed blob hashes were checked after the commit:

- `git show HEAD:work/topics/history-1858/content/draft-r4.html` gives SHA-256 `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b`.
- `git show HEAD:work/topics/history-1858/content/draft-r4-claims.yaml` gives SHA-256 `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b`.

`.gitattributes` marks the content HTML and YAML files as `-text` so the reviewed CRLF bytes are preserved in the commit rather than normalized.

## 9. Next action

Do not copy to `history/book/src/` or `webapp/public/book/` before release clearance. The owner must acquire a provenance-bearing Government of India Act 1858 and Proclamation text, decide rights, and authorise any release. The assistive-technology screen-reader check remains outstanding.
