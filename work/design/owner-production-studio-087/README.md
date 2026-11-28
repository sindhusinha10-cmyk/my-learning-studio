# 087: Owner-controlled book production studio handoff

Latest additive Owner update: use `mppsc new nov` inside the current project. Read `../../../mppsc new nov/HANDOVER-AND-OWNER-DECISIONS.md` and `CHIEF-MAIL-088-NEW-ROOT.md` before acting. Existing 087 contracts remain referenced, but project-root, one-message/two-worker response and low-question requirements are now explicit.

Status: PROPOSED requirements and prepared execution prompts. This package is not a running listener, invoked worker, accepted TOC or finished book.

## Start here

The Owner wants actual artifacts built inside each step, AI collaboration/consolidation, visible revisions and explicit Owner approval before further work. Earlier 086 was rejected as not understandable; it remains preserved and is not the target architecture.

1. `DESIGN-REQUIREMENTS-AND-APPROACHES.md`: 2,177-line detailed specification, 113 requirements and 113 corresponding acceptance scenarios. Includes four implementation approaches, tradeoffs, data contracts, state semantics, UI proposal, corpus prerequisites and open decisions.
2. `KILO-START-PROMPT.md`: copyable self-contained implementation handoff. Explains how to use the three supplied HTML files without inheriting defaults or simulated functionality.
3. `MODERN-HISTORY-STEP1-PROMPT.md`: actual complete empty whole-book structure mission, source-readiness checks, source/syllabus coverage, worker contributions, consolidation, non-author review, improvements/repairs/retest and exact Owner gate.
4. `CHIEF-MAIL.md`: consolidated response to stage-definition/routing questions plus an evidence request for all-book conversion, Modern History readiness and actual listener capabilities.
5. `MAIL-REVIEW.md` and `.json`: scope and inventory of 126 standard incoming messages, 11 legacy mailbox files and supplemental conversion-branch mail. This is coordination triage, not independent acceptance of every historical attachment.
6. `requirements.json`: requirement records for implementation traceability.
7. `validate_package.py`: checks package consistency, requirement/test coverage, length, reference hashes and authored punctuation. These are document/traceability checks, not content or architectural acceptance.
8. `MANIFEST.json`: generated hashes and validation summary for the package. Transport IDs/status are recorded separately in `TRANSPORT.json` after publication.

## Source readiness conclusion from inspected evidence

Do not tell Kilo that all books are ready.

- The inspected factory candidate remains explicitly unaccepted with Step 1 open.
- The corpus-conversion branch contains one 19-page Money-book pilot submitted for review, not a demonstrated all-book conversion completion.
- The slide-OCR map describes samples across eleven PDFs; labels saying ok do not establish complete transcripts.
- The inspected factory NCERT map records TOC-only inspection and unreadable body extraction; newer complete output must be supplied if it exists.
- The Grover map reports full-sheet OCR with unrecovered Hindi; independent whole-transcript fidelity remains unproven here.
- Actual host-only PDFs and private output stores are not available in this sandbox. Chief must return per-book manifest evidence and local fidelity checks.

One faithful MD/text transcript per book/edition is needed for source-complete placement, but conversion alone does not mean quality-reviewed or actually used. Provisional Step 1 outlining may start from inspected syllabi/TOCs with gaps shown. Existing required Modern History source/review gates are not waived.

## Implementation approaches in the design

A: file task packages/manual result import, useful baseline and recovery but not final automatic listening.
B: supported local shared-folder/CLI coordinator/listeners, suitable if actual tool interfaces permit invocation.
C: supported authorized API/job integrations with authenticated result transport, contingent on real capabilities, cost and source rights.
D: explicitly authorized supported GUI bridge only as a fragile fallback; no session-token harvesting or security bypass.

Recommendation is provisional: agree on UI/contracts, prove the real Step 1 loop in an isolated project, test actual tool adapters with harmless payloads, then select B or C where feasible. No fake live-worker dashboard while adapters are disconnected.

## Boundaries

No source PDFs/transcripts or uploaded HTML originals are republished by this package. Original reference hashes are metadata only. Kilo should inspect its existing authorized Downloads copies.
No existing UI, state store or Owner answer was modified for this request.
No new model call, paid route, listener installation or OS persistence was attempted.
No stopped Chief2/AVD session was reactivated.
No foreign branch was switched, modified or pushed. Other branches were inspected read-only through Git objects.
No independent acceptance of R2's own requirements is claimed; Chief/Owner and a real eligible reviewer must inspect the proposal.

The full Kilo prompt is a file so it can be handed over without losing requirements in another short summary. Chief must confirm actual dispatch/receipt rather than infer it from a Git commit.
