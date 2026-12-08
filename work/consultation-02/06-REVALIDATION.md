# Revalidation and correction ledger

Date: 2026-11-16. Same single author, not independent approval. Scope remains consultation only; no POC changes, app rewrite or production agent prompts.

## Defects found and corrected

| Defect | Correction | Retest |
|---|---|---|
| H2.1 and H2.2 existed in provenance/trace records but not in the actual teaching section. Whole-document substring tests falsely passed. | Added the two actual subsection headings at the relevant explanations. | New definition-aware checker rejects the original committed blueprint with `TRC-TEXT: undefined passages H2.1`, then accepts the corrected blueprint. |
| Q01 identifies prerequisite concepts without fully teaching forum, jurisdiction and tribunal. | Added bounded plain-language reading aids, explicitly not exhaustive legal definitions or tribunal-specific authority. | Author reread against Q01 and C4; learner comprehension remains NOT RUN. |
| V6 promised a printed model answer for the static proof, but only supplied a question and failure probe. | Added a worked, source-linked model in H6, distinguished from observed learner performance. | Author checked permission/outcome separation, exception caveat and source limits; actual learner transfer remains NOT RUN. |
| Trace validation accepted mentions anywhere and did not check test-to-criterion pairing or duplicate definitions. | Parse definitions by their actual Markdown locations; require unique definitions and the selected task row's criterion. | Five deletion mutations, a wrong existing criterion and a duplicate definition are rejected by two regression tests. This checks structural integrity, not whether every semantic edge is correct. |
| Missing-mandate evidence only described the earlier fetched ref set. | Preserved the historical inventory and added `evidence/revalidation-inventory.json` with current fetched tip SHAs and available path history. | 16 fetched origin refs, zero target-path matches and zero available all-ref path-history matches. Unfetched/inaccessible history is not ruled out. |

## Source and scope checks

- Original inspection manifest remains pinned rather than silently relabelled current. Its hashes still pass.
- Read-only follow-up at shared commit `cb557a84c75990a51046911a4036fa23101a4d17`, `subjects/polity/app.py` lines 3920-3965, still shows canned Stage II PASSED/98 and a zero-word ACCEPTABLE result. This is a source observation, not a newly executed endpoint or deployment test. Original isolated execution remains pinned to its original source.
- The Constitution mirror authentication and currency limits remain unresolved. No new official-source authentication or primary-judgment research is claimed.
- Current UI fallback behavior and all changed shared-branch design files have not been comprehensively re-audited. Earlier findings remain historical, pinned findings, not blanket claims about the latest application.
- Rich media remain specified, not produced. No browser, accessibility rendering, independent academic review or learner tests were run in this correction pass.

## Results and remaining gates

`python work/consultation-02/validate_response.py`: 10 tests pass, including mutation-based regression checks. `git diff --check`: pass. The POC remains byte-for-byte unchanged relative to its pinned baseline under the checked directory.

The corrected draft is more internally consistent and better explained, but these results do not mean all owner goals are achieved. The exact missing mandate must be recovered for mandate-level acceptance. Owner review is still required before production prompts/app changes. Independent source/legal review, actual media production/rendering and actual learner evidence remain separate unpassed gates, not failed tests disguised as success. Work that is currently authorized has been corrected; pending review is not permission to expand scope.
