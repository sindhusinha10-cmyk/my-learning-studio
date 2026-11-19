# Lane Status: Visual and Teaching

Date: 2026-11-18 (IST)
Producer: Sub-Architect for Visual and Teaching thread, model `deepai/qwen-3.8-flash`, DeepAI free route.

Independence is now per artifact, not per lane. Earlier versions of this file said the whole lane was
self-reviewed. That was true until delegation succeeded; see `../DISPATCH-LOG.md` sections 2 and 2b.

| Artifact | Independently reviewed | Reviewer task | Verdict observed |
|---|---|---|---|
| Deliverable A, seven-row coverage | YES | `factory-subarch-visual-svg-lead-coverage-A-20261118-d2` | `AGREE` on all seven rows, `COVERAGE_PARTIAL`, plus one new measured defect |
| Deliverable B, worked example revision 1 | YES | `factory-subarch-visual-beta-critic-P06-20261118-d2` | `CHANGES_REQUESTED`, 19 findings |
| Deliverable B, worked example revision 2 | YES | `factory-subarch-visual-beta-critic-P06-round2-20261118-d1` | `CHANGES_REQUESTED`, 13 findings (7 must-fix) |
| Deliverable B, worked example revision 3 | DISPATCHED, real round 3 | `factory-subarch-visual-beta-critic-P06-round3-20261118-d1` | `running`; the first record of this dispatch was false and is corrected in `../DISPATCH-LOG.md` correction 1 |
| LP-01 probe instrument repair round | DISPATCHED | `factory-subarch-visual-probe-lead-LP01-repair-20261118-d1` | `running` |
| LP-01 probe instrument | YES | `factory-subarch-visual-answerability-P07-20261118-d1` | `CHANGES_REQUESTED`, 12 must-fix, including a learner-visible leak of forbidden tokens |
| Deliverable B template | NO | none | self-check only |
| Deliverable C human protocol | NO | none | self-check only |
| Deliverable D image policy | NO | none | self-check only |
| Governance files 00 to 06 | NO | none | self-check only |

Gate authority of this lane: none. No gate moved. `G1-1858-A2` stays `NOT_RUN`, `G1-1858-A3` stays
`BLOCKED`, `G1-1858-A4` stays `PARTIAL`.

## Files written by this lane

| Path | Content | Status |
|---|---|---|
| `../00-CHARTER.md` | Scope, exclusions, visual gate definition, teaching gate definition, owner dependencies | `PROPOSED` |
| `../01-TEAM.md` | Three leads, twelve roles, concurrency reality, independence rules, handoffs | `PROPOSED` |
| `../02-VISUAL-PLAYBOOK.md` | When to use a visual, SVG contract, twin contract, seven-row matrix rules, marker grammar, print and greyscale rules, never-draw list. Rules 12.1 and 12.2 added from the independent coverage finding | `PROPOSED` |
| `../03-TEACHING-CONTRACT.md` | Teacher voice, story spine, fact discipline, misconception design, retrieval and transfer | `PROPOSED` |
| `../04-TEST-MATRIX.md` | 56 test rows across visual, accessibility, print, learner probe, coverage, teaching, image policy | all `NOT_RUN` except recorded policy findings |
| `../05-TASK-PACKETS.md` | P-01 to P-06 packets with preconditions, inputs, outputs, acceptance, model | `PROPOSED` |
| `../06-UNSENT-DISPATCH-PACKETS.md` | Verbatim refused prompts with stable client request IDs, plus the unsent peer reply | record only |
| `../DISPATCH-LOG.md` | Four real refusals with exact error text, then four accepted dispatches with task IDs, plus provider states | record only |
| `../deliverables/A-SEVEN-ROW-COVERAGE-VERDICT.md` | Coverage audit section 12 now records the independent confirmation and the hatch-under-text correction | `COVERAGE_PARTIAL`, `AGREE` |
| `../deliverables/A-coverage-matrix.yaml` | Wave 3 schema matrix, independent line added to `structure_measured` | `COVERAGE_PARTIAL` |
| `../deliverables/B-TEACHER-STORY-TEMPLATE.md` | Reusable eight-beat template, pre-write block, self-check | `PROPOSED` |
| `../deliverables/B-WORKED-EXAMPLE-1858.md` | Revision 3, measured `af6904772e3fd6b708c0b9a597b9860f24fd1baebd94cd9d9bbd28c56eda707a` at 29,214 bytes after the write | `CHANGES_REQUESTED` at revision 2; revision 3 review pending |
| `../deliverables/C-HUMAN-TEST-PROTOCOL.md` | Six human and machine test protocols | `PROPOSED`, every measurement `NOT_RUN` |
| `../deliverables/D-IMAGE-PROMPT-POLICY.md` | Image policy for an unapproved, untested, expiring route | `PROPOSED`, `PLAN_APPROVED: NOT_RUN` |
| `../deliverables/LP-01-PROBE-INSTRUMENT-R4-REKEYED.md` and `.yaml` | Re-keyed T1 to T8 instrument, 8 items all now `LEARNER_PROBE`, answerability `NOT_RUN` | `PROPOSED, NOT FROZEN, NOT ADMINISTERED` |
| `P-03-COVERAGE-R4-INDEPENDENT.md` and `.yaml` | Independent re-measurement of deliverable A | `AGREE`, `COVERAGE_PARTIAL` |
| `P-06-CRITIC-1858-WORKED-EXAMPLE.md` | Round 1 critic of revision 1 | `CHANGES_REQUESTED`, 19 findings |
| `P-06-CRITIC-1858-WORKED-EXAMPLE-R2.md` | Round 2 critic of revision 2 | `CHANGES_REQUESTED`, 13 findings (7 must-fix) |
| `P-07-PROBE-ANSWERABILITY-R2.md` | Independent answerability audit of LP-01 | `CHANGES_REQUESTED`, 12 must-fix |
| `SELF-CHECK-1858-WORKED-EXAMPLE.md` | Author self-check of revision 1 | `SELF_CHECK_NOT_INDEPENDENT`, superseded by rounds 1 and 2 |

## Invariant re-check performed in this lane

| Invariant | Result |
|---|---|
| `draft-r4.html` still 53,257 bytes and `dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b` | UNCHANGED, verified by measurement before and after every child run |
| `draft-r4-claims.yaml` still 25,399 bytes and `fa0f656996220e471a0b81c4c082f37e0f98100ef55d6c47b26925f01cb31d7b` | UNCHANGED, same |
| Zero U+2014 and U+2013 in every lane file | VERIFIED for each file written here, including the two review records that returned them |
| No `PASS`, `APPROVED`, `RELEASE_READY`, `USER_VISIBLE` in lane files | VERIFIED |
| Zero `<script>`, zero external URLs, zero Three.js or WebGL or GLB in r4 | VERIFIED, `NOT_RUN` for r5 since nothing of r5 exists |
| No SVG authored | VERIFIED |
| No image authored | VERIFIED |
| No git state changed | VERIFIED, no git command run in this lane |

## Concurrency and model reality learned in this lane

1. The provider holds **two** active DeepAI children at a time. A third is refused with the exact text
   in `../DISPATCH-LOG.md` section 2. The pod plan's allowance of up to 3 leads cannot be met.
2. Nested delegation was not exercised. No lead created a specialist. `NOT_RUN`.
3. Both admitted free routes carry work. `deepai/qwen-3.8-flash` and `deepai/deepseek-v4.1-flash` were
   both used successfully. No paid route was used. No Cline route was used; it remains
   `CATALOG OBSERVED, NOT TESTED`, and an experiment to confirm zero-cost was recommended to the owner.
4. Review independence is family-level only. The critic and the authored artifact share a model family,
   so every critic record here must be read as `SAME_FAMILY_REVIEW; HUMAN_INDEPENDENCE_NOT_RUN`.

## Review loop observed, stated plainly

The worked example went through three author revisions and two completed independent critic rounds, and
each round found real defects in the previous repair, including defects created by the repair itself:

| Round | Bound hash | Result |
|---|---|---|
| Revision 1 | `6307c8535b83de9d813f1c5372e0fc9c1d072eea759b3951c09e61f4459e700f` | 19 findings, 17 must-fix |
| Revision 2 | `e8566cc2fbd4e511b4733bb51277ef5647e70c870a1b33b76d1dd296319d177c` | 13 findings, 7 must-fix; 11 of 19 round-1 findings closed |
| Revision 3 | `af6904772e3fd6b708c0b9a597b9860f24fd1baebd94cd9d9bbd28c56eda707a` | not yet independently reviewed; the first revision 3 hash ever recorded here, `3d37e7c9...ac98`, described bytes that were never written, see `../DISPATCH-LOG.md` correction 2 |

This is the loop the factory asked for. It is also evidence for a lane-level rule now written into
`../03-TEACHING-CONTRACT.md`: a repair must be re-checked against the claim text it cites, because
fixing one sentence can overstate the claim it now leans on.

## What the lane still does not have

1. A non-author human administrator for any learner test. Every learner-facing row stays `NOT_RUN`.
2. A resolved `OD-V1`. Without new verified evidence for territories, European troops, and council
   composition, or an owner-approved charter amendment, gate A3 cannot pass.
3. An approved visual plan. `PLAN_APPROVED` is `NOT_RUN`, so no r5 drawing may be authored.
4. Any acceptance of deliverables B, C, or D. Each is `PROPOSED`.
