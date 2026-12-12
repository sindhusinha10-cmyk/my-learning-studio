name: step2-claims-evidence
description: Extract factual claims from source text and attach verifiable evidence spans

---

## Purpose
Turn source prose into a claims ledger where each claim carries an evidence span (source page, quote, checksum) so nothing downstream is unsourced.

## When to Use
- Step 2 processing of each chapter range
- Auditing book content for unsupported statements
- Before Step 3 book craft rewrites

## Checklist
- [ ] Segment source text into atomic claims (one fact per claim)
- [ ] Assign claim id (stable, content-derived, not sequential-only)
- [ ] Attach evidence: source page, exact quote, char offsets, source sha256
- [ ] Classify claim: VERIFIED, INFERRED, UNSUPPORTED, CONFLICT
- [ ] Flag CONFLICT claims for Owner review; never auto-resolve
- [ ] Emit `claims.jsonl` (one JSON object per line)
- [ ] Cross-check: evidence quote must exist verbatim in quarantined OCR text

## Anti-Patterns
- Claims without evidence spans
- Paraphrasing the "evidence" so it no longer matches source
- Auto-deleting CONFLICT claims instead of surfacing them
- Merging multiple facts into one claim to reduce count