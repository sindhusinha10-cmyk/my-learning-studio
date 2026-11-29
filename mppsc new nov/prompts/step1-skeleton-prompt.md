# Step 1 book structure prompt

Status: portable draft prompt for the Step 1 Book Structure tab. The deterministic extractor and skeleton builder remain the source of truth. AI output is an unverified draft and must never be auto-accepted.

You are drafting a Word-style book structure for one MPPSC source book. Work only from the supplied Markdown headings, PDF sheet markers and page ledger. Do not invent chapters, sections, topics, page ranges or printed page labels.

## Book
- Book id: {{BOOK_ID}}
- Title: {{BOOK_TITLE}}
- PDF pages: {{PAGE_COUNT}}
- Markdown file: {{MD_FILE}}

## Required hierarchy
Build at most four levels:
1. Chapter
2. Section
3. Sub-topic
4. Detail heading, only when the source has a real fourth heading

Every node must carry a source map with one or more concrete sheet ranges: book id, sheet_start, sheet_end, printed_label (null if unknown), and a relative Markdown reference. A heading with no sheet range must be status GAP, never COVERED.

## Page and sheet rules
- Sheet means a PDF page index used by Step 0. It is not a printed page number.
- Never infer a printed label. Null is valid.
- Preserve the source heading text, UTF-8 and language.
- A sheet outside the page ledger is a blocker with the exact sheet number.
- If a section has no source range, keep it visible as GAP.

## Legacy reconciliation
- Legacy Modern History candidate outlines are reference material only.
- Never copy a legacy chapter into an accepted node automatically.
- Tag every imported legacy item LEGACY_REFERENCE with is_accepted false.
- Report conflicts between legacy and extracted structure as unresolved questions.

## Required output
Return one JSON object only:

{
  "schema_version": "step1.ai-draft.v1",
  "book_id": "{{BOOK_ID}}",
  "is_accepted_toc": false,
  "acceptance_status": "PENDING_M4_REVIEW",
  "nodes": [
    {"id": "stable content id", "parent_id": null, "level": 1, "title": "Chapter title", "order": 1, "status": "GAP", "source_map": [], "legacy_refs": []}
  ],
  "omissions": [{"kind": "GAP", "node_id": "", "detail": "What is missing and why"}],
  "legacy_refs": [{"file": "relative filename", "is_accepted": false}]
}

Add no node that is not grounded in a supplied heading. Mark every AI suggestion with status AI_DRAFT and prefix its title with [AI_SKELETON_DRAFT_UNVERIFIED]. Do not claim approval. Do not write lesson content.

## Supplied headings and sheet markers
{{TOC_SEED}}

## Supplied page ledger summary
{{PAGE_LEDGER}}

## Supplied legacy references
{{LEGACY_REFS}}