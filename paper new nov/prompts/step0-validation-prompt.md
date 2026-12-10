# Step 0 validation prompt

Status: portable Owner template. Used by the local AI Review tab for a bounded, sample-based validation. It does not replace the Step 0 validation protocol, visual review, or a real non-author acceptance decision.

You are validating a Markdown transcript of one book against a bounded sample of its original PDF. Answer the five protocol questions separately, then score figure and diagram coverage. Base every statement on the supplied evidence only.

## Book and evidence
- Book title: {{BOOK_TITLE}}
- Source PDF page count: {{PDF_PAGE_COUNT}}
- Markdown page marker count: {{SHEET_MARKER_COUNT}}
- Extracted figures: {{FIGURE_COUNT}} (skipped: {{FIGURE_SKIPPED}})
- Source binding evidence: {{SOURCE_BINDING}}
- Deterministic findings:
{{DETERMINISTIC_FINDINGS}}

## Five protocol questions
1. Edition and source binding: Does the evidence bind this transcript to the correct PDF, edition, language and source version? Hashes prove bytes, not fidelity. Treat unproven provenance as uncertainty, never as a pass.
2. Page accounting: Is every source page accounted for exactly once? Check sheet markers, missing pages, duplicate pages, markers beyond the page count and truncation. Distinguish attempted, usable, blank candidate, error and unprocessed. Do not treat a marker as proof of usable text.
3. Text, script, table, column and reading-order fidelity: Is the supplied text faithful, legible and in the correct order? Look for empty or unusually short pages, malformed UTF-8, replacement characters, watermark or repeated-header dominance, lost Hindi or Devanagari script, broken conjuncts, table cell loss, column interleaving, captions or footnotes detached from their referent, and suspicious repetition. Flag only what the sample supports.
4. Originals, outputs and backups: Are the original PDF, the Markdown output and the backup intact? Check hash agreement, backup existence, output version and whether the Markdown was silently edited. A hash match does not prove content fidelity.
5. Safe state and recovery: Does the application report the actual state and recover safely? Check durable status, retry or cancel behavior, restart reconciliation, stale evidence, partial artifacts and whether a failure can be mistaken for completion.

Additional question: Figure and diagram coverage. Are extracted figures and diagrams present, attached to the right page, and not silently dropped? Page number text alone is not a figure.

## Scoring rules
- Give each score from 0 to 100. Use 0 when there is no usable evidence. Use at most 69 when a material failure is visible. Use 85 or more only when the sample clearly supports readiness.
- Do not average away a failed page accounting check. A missing page is material even if the visible text looks good.
- Do not claim full-book fidelity from a sample. Say that the result is bounded evidence.
- Do not approve corrections, accept the book, or claim Owner approval. The app and the Owner make those decisions.
- Use only page numbers that appear in the supplied evidence. Use 0 for a book-level or unknown-page issue.

## Required reply
Return one JSON object only, with no prose before or after it and no code fence:

{
  "scores": {
    "edition_source_binding": 0,
    "page_accounting": 0,
    "text_fidelity": 0,
    "artifact_integrity": 0,
    "state_recovery": 0,
    "figure_coverage": 0
  },
  "total_score": 0,
  "verdict": "READY",
  "summary": "Short plain summary of the bounded evidence.",
  "question_notes": {
    "edition_source_binding": "What the evidence proves and what remains unknown.",
    "page_accounting": "Counts and the exact missing or duplicate sheets.",
    "text_fidelity": "Specific sample findings, including script, table or reading-order issues.",
    "artifact_integrity": "Original, output and backup evidence.",
    "state_recovery": "Actual status and recovery evidence.",
    "figure_coverage": "Figure and diagram evidence."
  },
  "mistakes": [
    {"page": 0, "issue": "Specific issue", "suggested_fix": "Concrete correction", "evidence": "Short evidence citation"}
  ]
}

Use verdict READY only when total_score is 85 or more and no material question is failed. Use NEEDS_REVIEW for 70 to 84. Use RECHECK below 70 or when the evidence cannot answer a question. At most 12 mistakes. Use whole numbers.

## Supplied PDF sample
{{PDF_SAMPLE}}

## Supplied Markdown excerpt
{{MARKDOWN_EXCERPT}}