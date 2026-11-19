# Self-Check and Review Ledger: 1858 Teacher-Story Worked Example

Produced in: the Sub-Architect for Visual and Teaching thread, model `deepai/qwen-3.8-flash`, free route.
Date: 2026-11-18 (IST).
This file is the lane's own accounting of one artifact through four review rounds. It is a ledger, not a
verdict. The verdicts are in `P-06-CRITIC-1858-WORKED-EXAMPLE.md`, `...-R2.md`, `...-R3.md` and the pending
`...-R3B.md`.

## 1. What a self-check is and is not

The author of a revision cannot accept that revision. A self-check finds only what the author already knows
how to look for. It is recorded here because `AGENTS.md` requires self-check to be named as self-check, never
as review.

## 2. Revision ledger, measured after each write

| Revision | Bytes | SHA-256 | Written by | Reviewed by | Result |
|---|---|---|---|---|---|
| 1 | 13,628 | `6307c8535b83de9d813f1c5372e0fc9c1d072eea759b3951c09e61f4459e700f` | lane lead | critic round 1 | `CHANGES_REQUESTED`, 19 findings, 17 must-fix |
| 2 | 21,719 | `e8566cc2fbd4e511b4733bb51277ef5647e70c870a1b33b76d1dd296319d177c` | lane lead | critic round 2 | `CHANGES_REQUESTED`, 13 findings, 7 must-fix |
| 2, as re-measured at round 3 attempt 1 | 21,719 | `e8566cc2fbd4e511b4733bb51277ef5647e70c870a1b33b76d1dd296319d177c` | - | critic round 3 attempt 1 | STOP condition fired: the declared revision 3 did not exist |
| 3 | 29,214 | `af6904772e3fd6b708c0b9a597b9860f24fd1baebd94cd9d9bbd28c56eda707a` | lane lead | critic round 3 attempt 2 (`round3b`) | `NOT_RUN` at the time this line was written |

Revision 3 was measured by Python after the file was closed, and the measured value is what appears above and
in `../DISPATCH-LOG.md`. The artifact file itself no longer states its own hash, because a file that names its
own SHA-256 changes the value by naming it.

## 3. The delivery failure, recorded without softening

The lane recorded a revision 3 with a byte count of 23,248 and SHA-256 `3d37e7c9...ac98` before those bytes
existed anywhere. The real file was still revision 2. The lane then dispatched a critic against a hash with no
referent and wrote that dispatch up as accepted before reading the return value. Both failures are in
`../DISPATCH-LOG.md` corrections 1 and 2.

Why it matters beyond this artifact: the factory's whole trust model is that a review binds to bytes. A
predicted hash destroys that. If the lane can mis-state its own bytes, every `PASS` shaped record in the
factory becomes suspect. Two rules now enforced:

1. Hash values are written only from a post-write measurement, never from expectation.
2. A dispatch is recorded as accepted only after its `taskId` reads back from the provider; a refusal is
   recorded as a refusal in the same edit.

The critic caught this without being told to look for it, because the brief made measurement the first step and
made mismatch a STOP. That is the design working, and it is worth stating plainly: the control that caught the
error was an external reviewer with a hash instruction, not the lane's own care.

## 4. Round 1 self-check, revision 1 (historical)

Two defects found and fixed in place before the round 1 review: a transfer sentence that cited E08 and E17 for
a bare label, and a boundary mapping row that named no claim for the two-councils limit. The self-check missed
seventeen other defects that the independent critic found, including the CFR-03 omission, which is the most
serious one in the file. That gap between two and seventeen is the reason independent review exists.

## 5. Round 2 check, revision 2 against 19 findings

All 19 accepted. Repairs are listed in the artifact's round 1 response table. Round 2 then found that 4 of
those repairs introduced new defects (F2-1 through F2-4) and that 2 round 1 findings were only partly closed.
Lesson recorded in `../03-TEACHING-CONTRACT.md`: repairing a sentence changes which claim it leans on, so every
repaired sentence must be re-checked against that claim's own `claim_text`, not against the intent behind it.

## 6. Round 3 check, revision 3 against the 13 round 2 findings

Every one of the 13 is addressed in the artifact's round 2 response table, plus the two round 1 carry-forwards.
The substantive changes:

1. The two-councils paragraph no longer attributes any governing relationship for the Governor-General's
   council to E04. E04 now carries only the distinction it actually draws; the senior office in India is
   carried by E07 in its own sentence.
2. Retrieval asks only what the page states: which two instruments are kept apart, and what the settlement is
   said to have changed.
3. The transfer item now rests on E07 alone. E18 is out of it, and the misuse is named in the rejected table.
4. Every non-establishment statement is packet-scoped. The old source-silence forms are gone.
5. The pre-write block transcribes all twelve charter out_of_scope items in the charter's words, and the claim
   was narrowed from "applied verbatim" to "transcribed completely", which a reviewer can count.
6. CFR-03 now carries its required action and states that the action has not been performed.

## 7. Machine checks on revision 3, run after the write

| Check | Result |
|---|---|
| U+2014 and U+2013 | 0 and 0 |
| `PASS` as a word | 0 |
| 1873, 1874, 1876, 1877 | 0 each |
| Forbidden financial-rule label | 1 occurrence, inside the pre-write charter transcription only |
| Later-title statute name | 1 occurrence, inside the same transcription |
| Source-silence forms in learner prose | 0 |
| Charter out_of_scope items transcribed | 12 of 12, counted against `charter.yaml` |
| Claim IDs used | all of E01 to E18 appear; each carries its own qualifier in prose or map |
| Numbers with no established referent | 15, 8, 7, 12, 51, 117 remain; each is inside a quoted textbook account or a quoted assurance count, and none drives an inference |

The surviving forbidden label inside the production block is a deliberate, recorded decision, argued in the
artifact where it appears, because round 2 simultaneously demanded a faithful transcription of the charter list
and condemned the label's proximity. If round 3b calls that a leak, the fix is to cite charter item numbers
instead of transcribing them, and that change gets re-reviewed.

## 8. What no round in this lane can settle

Rounds 1, 2 and 3 are all model-family review of prose written by a model in the same family. None of them is
learner evidence. Test `T-TC1-8` (non-author reviewer), `T-PROBE-*`, `T-VS1-*`, and gate `G1-1858-A2` stay
`NOT_RUN` until a human reads this to a learner and records what the learner said.
