# SpecKit-style system specification R2-034

Status: PROPOSED_FOR_INDEPENDENT_REVIEW. Normative requirements below define acceptance, not implementation evidence.

## Personas and user outcomes

Owner sees an accurate chapter/topic/subtopic and phase view, submits targeted suggestions and approves preferences without managing transport. Source worker can resume exact pages/claims. Author sees approved scope and defects. Critic sees frozen evidence without authorship conflicts. Chiefs see real assignments and must discuss changes, not only Git/build/token activity. Technical specialists can distinguish browser/AT/print evidence from static checks.

## Functional requirements

- REQ01 Scope/authority: all28Historychapter candidates have feature containers and source/version pointers; prioritize Modern History without labeling all28Modern History. Reconcile H16 legacy/v2 and H17 staging/served identity. Preserve existing manuscript and source decisions.
- REQ02 Coverage: actual bibliographic/hash/page/OCR/duplicate inventory, bounded inspected-page ledger and bidirectional source/topic/claim mapping. Extracted-only is not read. Source findings create gaps or justified exclusions, not automatic raw learner text.
- REQ03 Research: verified relevant sources, stable gap IDs and qualifiers. Actual authorized free providers/children with quota/backoff/circuit breakers; capacity failure visible. Model agreement is not factual corroboration. No secret discovery or paid spillover.
- REQ04 Blueprint: existing questions, prerequisites, causal teaching, scope boundaries, visual purpose and assessment mapped to evidence. Genuine peer challenge and two distinct eligible same-package approvals before new blueprint-derived execution. No quotas/forced boxes.
- REQ05 Content: stable structured block IDs with claim/evidence/revision links, modern Studio rendering and portable book-only HTML. Factual narrative without invented events/dialogue/emotions; accessible equivalents preserve qualifiers. No bulk copyrighted text export.
- REQ06 Visuals: source/rights-bounded SVG/image plan, actual capability-verified generation, retained prompt/provenance and Owner feedback. Pending image card remains visibly incomplete. Renderer sanitizes untrusted HTML/SVG and prohibits executable book content.
- REQ07 Feedback: persistent note on text/SVG/image, explicit approval scope, original/enhanced note diff and human confirmation. Immutable revision history; stale hash rejected/rebased. Manual feedback works without AI enhancement.
- REQ08 Outbox: one durable feedback event -> existing Chief mail/pool with idempotent correlation. Saved, queued, published, receiver ACK, assigned, work started, result, independently reviewed and applied are distinct states. Transaction/reconciliation contract must prevent dual writable authorities.
- REQ09 Dispatch: real authorized adapter and registered conversation/worker identity, single-writer leases/fencing, bounded retries, crash-after-send reconciliation and kill switch. No blind title/coordinate auto-send, arbitrary shell from comments, automatic approval clicks or public desktop-control endpoints.
- REQ10 Cadence: two real distinct Chief identities alternate hourly with30minuteoffset, or explicitly selected single-Chief30minutemode. One shared schedule, durable slot IDs, no duplicate schedulers. Optional one-time +15minutebootstrap advisory is separate, not a second periodic cadence. Missing invocation -> overdue, never manufactured review.
- REQ11 Discussion/peer review: checkpoint author sends findings to counterpart and requests reasoned response. Actual discussion/message links and disagreements retained. Unknown peer state is pending. Material drift/architecture/source claims require independent challenge and affected-scope approval; review completion alone does not waive chapter gates.
- REQ12 Visibility: actual chapter/topic/subtopic scope,21phase receipts, source read coverage, review due/overdue, worker state and artifact/reviewer evidence. Unknown receipts are UNVERIFIED, not zero work/failed work. Logs remain accessible and secrets/redacted private content are excluded.
- REQ13 Release: current exact-byte factual/source, teaching/transfer, visual/rights, technical, browser/AT/actualprint and required human release evidence. Child's non-authorship alone is not evidence of eligible final acceptance. Independent expertise and authority recorded.
- REQ14 Recovery/adoption: durable checkpoints, schema migrations/backups, provider/worker outage recovery, missed review slot visibility and branch-owner adoption receipts. R2writesonlyassignedbranch. Receiver-gated migration preserves old mail/history until adoption.

## Proposed logical interfaces, not verified endpoints

Read: chapters, topic tree, source-read intervals, claims/gaps, block/evidence,21phase receipts, worker capability, review slots/discussion and delivery receipts.
Mutate: scoped feedback create; optional enhancement proposal; explicit note approval; outbox publish; actual worker claim/result; review receipt; peer response; reviewed diff application.

Prefer extending existing Next routes and Python adapter. FastAPI may provide a Python service only if justified and integrated same-origin. Authenticated authorized mutations, CSRF/origin checks, body/attachment limits, idempotency keys, rate limits and audit history required. No endpoint accepts arbitrary repository paths, commands or recipient bypasses from user/model text. AI APIs/keys remain server-side authorized aliases. Preview hosting must not imply a publicly writable desktop service.

## Logical records

ContentBlock: stableID, chapter/topic/subtopic IDs, claim IDs, modality, sanitized content/asset refs, current hash, source provenance, author and draft/review/release state.
SourceRead: sourcehash, actual edition/pages, inspected intervals, extraction/OCR method/confidence, unresolved tables/maps, actual reader and next checkpoint.
Feedback: ID, actual human, blockID/hash, original note, optional accepted enhanced note, explicit scope, immutable versions, outbox link and status.
Outbox: eventID, revision, target identity, actual payload reference, attempt/lease/fence, deliveryID and receipts, failure/deadletter/reconciliation state.
ReviewSlot: stable slotID, anchorUTC, expected Chief, lease/fence, actual reviewer, plan/artifact hashes, execution evidence, observations, decision, discussion mail and actual peer response, next due.
Approval: exact package hash, actual eligible identity, author conflict/recusal, approval scope, evidence and supersession. Shared aliases do not count twice.

Define one authoritative writer/transaction boundary per record before implementation. If SQLite stores outbox/runtime jobs, Git story/mail remains canonical until an explicit adopted authority migration. Schema complete is not authentic receipt or actual reasoning.

## Acceptance scenarios

A01 Given source extraction without inspection, dashboard must not increment read pages or factual verified counts.
A02 Given changed PDF/manuscript hash, affected evidence is stale until reviewed; unrelated valid receipts preserved.
A03 Given Owner note on SVG then page reload/restart, note/target revision persists and submits once.
A04 Given malicious HTML/SVG or comment requesting shell execution, sanitize/reject; do not execute content as instructions.
A05 Given no AI quota, manual feedback persists; enhancement shows unavailable and no paid fallback.
A06 Given crash immediately after UI send, delivery remains uncertain until matching echo/receiver receipt; no blind resend.
A07 Given two Chiefs/processes claim same slot, only fenced current lease holder can publish authoritative result; expired writer cannot overwrite.
A08 Given scheduled A atT0,B at+30,A at+60,B at+90, actual reviews/discussion must exist or slots remain missing/overdue. Timer-only fixture is not live acceptance.
A09 Given counterpart unavailable, keep pending peer state, escalate and use actual eligible third reviewer for required gates; no self-peer approval.
A10 Given helpful but materially different direction, record options/impact and actual independent decision; retain original evidence and approvals rather than silently rewrite.
A11 Given image-generation failure, pending brief visible with prompt; required release remains blocked unless approved alternative/omission.
A12 Given static9PASS and negative fixtures, do not mark sources/teaching/AT/print/human release PASS.
A13 Given worker native cap2, queue remaining planned roles; never claim4activechildren.
A14 Given all28feature containers and their existing/proposed baseline stories, later topic-specific production gaps remain explicit pending evidence, not automatically complete/ready.

## Non-functional requirements and exclusions

Reproducible hashes, timezone-aware timestamps with clock discrepancy flags, bounded resource use, secret-free logs, accessibility, deterministic schedule planning and recoverable state. Use free tools only with actual permission/capability/quotas. Python-only automation; PowerShell may only be an explicitly approved thin preparation/invocation helper, no VBScript/security bypass. No guaranteed unattended operation after desktop lock, provider limit or sandbox expiry. No author self-acceptance, fake subagents, synthetic dialogue/ACKs, private-chat access or invented deadlines/results.
