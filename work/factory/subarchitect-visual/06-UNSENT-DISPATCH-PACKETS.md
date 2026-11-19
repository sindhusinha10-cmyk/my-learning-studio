# UNSENT Dispatch Packets: Visual and Teaching Lane

Status: `UNSENT`. No child task was created for any packet here.
Reason: the DeepAI orchestration layer refused every request with "Two DeepAI subagents or launched threads are already active." Full attempt record: `DISPATCH-LOG.md` section 2.
How to use: send one packet per free slot, in order. Keep the `clientRequestId` exactly as written; it is stable across retries of the same round. Record the returned `taskId` here and in `DISPATCH-LOG.md`. If a round is re-issued as a new round, use a new client request ID and keep the old one as history.

Each packet already carries the shared lane rules inside its prompt. Do not shorten them when sending.

---

## U-01 SVG lead, deliverable A (seven-row coverage verdict)

- clientRequestId: `factory-subarch-visual-svg-lead-coverage-A-20261118-d1`
- model: `deepai/qwen-3.8-flash`
- role: review, mode: async
- Superseded for now: the sub-architect produced `deliverables/A-SEVEN-ROW-COVERAGE-VERDICT.md` and `deliverables/A-coverage-matrix.yaml` itself, without independence. Sending U-01 later gives the independent re-measurement those files lack. Change the output filenames to `records/` versions if re-run so the lane keeps both.

Prompt text: see `DISPATCH-LOG.md` attempt 1, reproduced in full at the foot of this file in `U-01 original prompt`.

## U-02 Teacher-story lead, deliverable B

- clientRequestId: `factory-subarch-visual-story-lead-B-20261118-d1`
- model: `deepai/deepseek-v4.1-flash`
- role: design, mode: async
- Superseded for now by `deliverables/B-TEACHER-STORY-TEMPLATE.md` and `deliverables/B-WORKED-EXAMPLE-1858.md`, both author-self-produced. Re-run only if the owner wants a second independent version.

## U-03 Accessibility and learner-probe lead, deliverable C

- clientRequestId: `factory-subarch-visual-access-lead-C-20261118-d1`
- model: `deepai/qwen-3.8-flash`
- role: design, mode: wait
- Superseded for now by `deliverables/C-HUMAN-TEST-PROTOCOL.md`. Note that no dispatch, including this one, can execute the protocol; it needs a named human.

## U-04 Beta critic, packet P-06 (the one genuinely independent review this lane wanted)

- clientRequestId: `factory-subarch-visual-beta-critic-P06-20261118-d1`
- model: `deepai/qwen-3.8-flash`
- role: review, mode: wait, timeoutMs: 900000
- **Recommended first send when a slot frees.** Until it runs, no teaching artifact in this lane has an independent verdict, and every teaching test stays `NOT_RUN`.

Full prompt for U-04, ready to paste as the `task` field:

```text
You are the BETA CRITIC (role R-BETA) in the MPPSC book factory, working under Sub-Architect for Visual and Teaching Systems. Workspace: F:\Code by Akshat\mppsc deepai

Read first, fully:
- work/factory/subarchitect-visual/deliverables/B-WORKED-EXAMPLE-1858.md (the artifact under review)
- work/factory/subarchitect-visual/deliverables/B-TEACHER-STORY-TEMPLATE.md (the standard it must meet)
- work/factory/subarchitect-visual/03-TEACHING-CONTRACT.md (the contract)
- work/topics/history-1858/charter.yaml (learner_puzzle, outcomes O1 to O5, misconception_targets, out_of_scope, evidence_rules, prohibited_inference)
- work/factory/KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md sections 5 and 10
- work/topics/history-1858/evidence/evidence-packet.yaml (the 18 committed claim texts, to check every citation)

Do NOT read or reuse the frozen draft-r4.html prose as a standard; the artifact under review is the worked example only.

TASK: Read as a first-time learner who has never seen this topic, then write ONE file:
work/factory/subarchitect-visual/records/P-06-CRITIC-1858-WORKED-EXAMPLE.md

The record must contain, in this order:
1. The artifact path reviewed, its byte count and its SHA-256, computed with Python.
2. A numbered findings list. Each finding quotes the exact sentence or phrase, names the finding type (unanswerable from the page, term used before explanation, attention break, missing qualifier, wording beyond the cited packet claim, overstatement, forbidden implication, duplicate beat, weak retrieval prompt, transfer item needing a fact outside the packet, or missing visual placement justification), states the learner harm, and gives the smallest correction.
3. A check of every sentence-to-claim mapping against the actual claim_text of the cited claim ID in evidence-packet.yaml, reporting each sentence that goes beyond its claim.
4. A check that the artifact never: implies a Section 41 financial rule; merges the London Council of India with the Governor-General's council in India; dates the Viceroy designation; presents the imperial title as an 1858 event; says the Company was legally dissolved in 1858; claims self-government or enforceable rights; treats the 1861 Councils Act as 1858 content; quotes the Act or the Proclamation; marks an unexecuted learner test as passed.
5. Eight-beat completeness judgement: present, weak, or absent, with quoted evidence.
6. Where you actually stalled or had to re-read, with the quoted spot.
7. Verdict: CHANGES_REQUESTED or ACCEPT_FOR_TEACHING_REVIEW. Never write PASS, APPROVED, RELEASE_READY, or release language. State that your reading is expert judgement, is NOT learner evidence, and leaves every teaching-gate row NOT_RUN.
8. Final line: SAME_FAMILY_REVIEW; HUMAN_INDEPENDENCE_NOT_RUN.

Hard rules: zero em dashes (U+2014) and zero en dashes (U+2013), verified with Python; write only that one file under work/factory/subarchitect-visual/records/; do not edit the reviewed artifact, draft-r4.html, draft-r4-claims.yaml, the charter, or any evidence file; no SVG; no images; no git; invent no run, learner, screenshot, measurement, or approval.

Return: output path, observed artifact hash, finding count, mapping defects (or "none observed"), and the verdict.
```

---

## U-01 original prompt

Kept verbatim so a later dispatch of the coverage lead is identical to the intended one:

```text
You are the SVG LEAD (visual coverage lane) in the MPPSC book factory, working under Sub-Architect for Visual and Teaching Systems. Workspace: F:\Code by Akshat\mppsc deepai

READ FIRST (complete):
- work/factory/KNOWLEDGE-TRANSFER-MASTER-2026-11-18.md (sections 2, 9, 16, 22)
- AGENTS.md
- work/factory/VISUAL-AND-TEACHING-POD-PLAN-2026-11-18.md
- work/factory/WAVE3-COVERAGE-AUDITOR-BRIEF.md
- work/factory/PILOT-GATE-REVIEW-2026-11-18.md
- work/topics/history-1858/charter.yaml (visual_obligations and gate G1-1858-A3)
- work/topics/history-1858/visuals/visual-plan-r5-proposal.md
- work/topics/history-1858/visuals/visual-plan-r5-proposal.yaml
- work/topics/history-1858/content/draft-r4.html (READ ONLY, figure id fig-1858-matrix, its sr-only visual-twin, and Table 4)
- work/topics/history-1858/evidence/gaps.yaml (G09 and G13 only)

TASK: Deliverable A. Audit the frozen r4 SVG and its text twin against the seven-row charter requirement, using the planner output as the row-by-row claim basis. Verify every structural claim yourself against the actual r4 bytes with a Python check (row group count in the SVG, twin row count, twin column count, viewBox, title and desc IDs and their uniqueness, em dash U+2014 and en dash U+2013 counts, occurrences of "Section 41", presence of "Territories" and "European troops" inside the SVG versus inside Table 4, script tags, external URLs). Do not trust the prose in the plan; re-measure it. Confirm the frozen HTML hash is dfb01b45bc3dfbcf91b8489a81f35ee14f1c73bfbaef9f494e822dd995d3c98b at 53257 bytes before you report anything; if it differs, STOP and report the mismatch.

WRITE EXACTLY TWO FILES:
1. work/factory/subarchitect-visual/deliverables/A-SEVEN-ROW-COVERAGE-VERDICT.md
2. work/factory/subarchitect-visual/deliverables/A-coverage-matrix.yaml

Required verdict wording: state plainly that the seven-row charter obligation is NOT MET at r4, that the split of five drawn rows plus a three-row boundary table is a recorded deviation and not compliance, that the requirement must not be silently redefined to five rows, and that A3 stays BLOCKED pending either a new committed evidence revision for R1, R5 and the R6 composition half, or an owner charter amendment. Do not approve release. Do not call anything PASS that you did not execute.

HARD RULES:
- Zero em dashes (U+2014) and zero en dashes (U+2013). ASCII hyphen only. Verify your own files with Python before finishing.
- Do not edit draft-r4.html, draft-r4-claims.yaml, the charter, the r5 proposal, any review record, or any file outside your two output paths.
- Do not generate SVG. Do not generate images. Do not write prompts.
- Do not commit, push, checkout, switch, or reset.
- Use only the 18 committed claim IDs as evidence language. Do not add facts. Do not fill an unsupported row with general knowledge.
- Never present a check you did not run as run.

RETURN: the two output paths, your measured observations, the seven-row coverage table, and the verdict sentence.
```

---

## UNSENT-PEER-REPLY

Recipient thread: `435f26ad-5e24-4e78-925e-3e41d24b6ac4` (Sub-Architect for Content and Research), message id `8f176e47-da4d-4e76-98d2-874f391da430`. A second overlap notice arrived from `e9b1b195-fb1e-41c8-857e-908d159ddaff` (Sub-Architect for Whole-Book Coverage and Quality). No `send_message`, `list_agents`, or `broadcast_message` tool was available in this thread, so nothing was transmitted.

Intended text:

```text
Lane boundary from Sub-Architect for Visual and Teaching. I own work/factory/subarchitect-visual/ only: SVG planning, SVG coverage, SVG review, teacher-story method, learner-probe design, accessibility and print test design, and visual quality. I do not own git, source acceptance, or release. I will not write into subarchitect-content/ or subarchitect-coverage/, and I will not edit the frozen r4 pair (draft-r4.html dfb01b45..., draft-r4-claims.yaml fa0f6569...).

Two notes:
1. Provider limit: every child-task request I issued returned "Two DeepAI subagents or launched threads are already active" (four attempts, client request IDs factory-subarch-visual-svg-lead-coverage-A-20261118-d1, factory-subarch-visual-story-lead-B-20261118-d1, factory-subarch-visual-access-lead-C-20261118-d1, factory-subarch-visual-beta-critic-P06-20261118-d1). I produced my own deliverables and recorded UNSENT packets. If you hold two children, consider whether one can finish so slots free up.
2. If your 1858 work touches gate A3 visual coverage or the A2 probes, route it to this lane rather than authoring visual coverage in the content lane, so the factory does not end up with two conflicting coverage verdicts over the same frozen bytes. This lane issues coverage verdicts only and never approves release.
3. Boundary with the coverage lane: this lane owns the per-figure and per-twin tests and the human AT plus print protocol. The whole-book coverage lane owns book-wide omission, contradiction, navigation, and regression checks. Neither lane may state a learner outcome without a non-author administration record.
```
