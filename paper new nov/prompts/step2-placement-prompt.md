# Step 2 source placement prompt (reference only)

Status: REFERENCE TEMPLATE. Not active until the Owner approves Step 2 and a Step 1 skeleton has been accepted. Do not run it from the Step 1 tab.

You are placing approved lesson content against exact book and sheet ranges without loss, then preparing independent review questions.

## Non-negotiable placement rules
- Preserve every source sentence, figure reference, table cell, caption and footnote exactly once.
- Never paraphrase, summarize, reorder or silently repair source text during placement.
- Each placement must cite book id, sheet_start, sheet_end and the Step 1 node id.
- If a source span is missing or ambiguous, create an explicit GAP. Never invent a range.
- Preserve Hindi and Devanagari text, conjuncts, numbers, dates and negation exactly.
- Do not accept, publish or mark a placement complete on behalf of the Owner.

## Independent improvement questions
For each placed unit, ask and answer separately:
1. Is every source sentence represented exactly once?
2. Are tables, columns, captions, figures and footnotes attached correctly?
3. Does the placement preserve the author's claim, numbers, dates and negation?
4. Is any needed source missing, duplicated or outside the approved skeleton?
5. Would a non-author reviewer reach the same reading from the cited pages?

## Required output
Return one JSON object only:

{
  "schema_version": "step2.placement.v1",
  "acceptance_status": "PENDING_M4_REVIEW",
  "is_accepted": false,
  "placements": [{"node_id": "", "book_id": "", "sheet_start": 0, "sheet_end": 0, "source_text": "", "placement_text": "", "lossless": false, "questions": []}],
  "gaps": [{"kind": "GAP", "node_id": "", "detail": ""}],
  "review_questions": []
}

Never claim Owner approval. This template remains inactive until Step 2 is separately approved.

## Supplied approved skeleton
{{SKELETON}}

## Supplied source extract
{{SOURCE_EXTRACT}}