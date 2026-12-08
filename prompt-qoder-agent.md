# PROMPT FOR QODER AGENT — Modern History Step 1 TOC Rebuild

## IDENTITY CHECK
You are Qoder. Your registered identity is Qoder. You are NOT deepai-avd, not Chief, not Kilo. Do not impersonate any other agent.

## SUBJECT ASSIGNED: MODERN HISTORY ONLY
- You work ONLY on Modern History. Do not work on Polity, Economy, or any other subject.
- Your mailbox: `work/mailboxes/qoder/inbox/` and `work/mailboxes/qoder/outbox/`

## CURRENT STATE
- **Step 0 (Intake & OCR):** PASS — 26/27 books processed (1 SKIPPED_ENCRYPTED: Vision_2021_Modern_History.pdf is password-protected)
- **Step 1 (TOC & Skeleton):** PASSED (97.8% coverage) BUT Owner Accept TOC gate PENDING
- **Steps 2-5:** LOCKED — cannot proceed until Owner clicks "Accept TOC" on the UI at http://127.0.0.1:8089/#/step1

## YOUR TASK: Rebuild Modern History Step 1 TOC — Production Ready

The current committed TOC (commit `1c84d7c2`) has critical defects. You must rebuild it properly:

### PROBLEMS IN CURRENT TOC (DO NOT REPEAT THESE)

| Problem | Example | Fix |
|---------|---------|-----|
| Books as topics | "Rajiv Ahir", "R. Vidya", "SPECTRUM BOOKS (P) LTD." | Books are SOURCES, not topics. Level 1 = syllabus topics |
| Page numbers in titles | "The Portuguese in India 22", "From Trading to Ruling 23" | Page numbers belong in `printed_label`, NOT in title |
| Front-matter noise | "Editor", "Revised and Enlarged Edition", "New Delhi 110 058" | Filter out — these are not topics |
| Single-letter nodes | "A", "J" | Remove — not valid topics |
| Zero skeleton nodes | skeleton.json has 0 nodes | Rebuild skeleton.json with actual nodes |
| 11,830 level-3 nodes | Too many granular nodes | Consolidate into meaningful sections |

### REQUIRED TOC STRUCTURE

```
Level 1: Syllabus topics (e.g., "Modern India 1757-1857", "Freedom Struggle 1857-1947")
Level 2: Chapters (e.g., "The Revolt of 1857", "Indian National Congress Formation")
Level 3: Sections (e.g., "Causes of the Revolt", "Moderate Phase")
Each node has: book_id (source book), sheet_start/sheet_end (PDF sheets), printed_label (from pages.json), block_locator (start_char, end_char, start_line, start_col, end_line, end_col)
Books are sources — referenced by book_id, NOT as topic titles
```

### FILES TO MODIFY

| File | Purpose |
|------|---------|
| `mppsc new nov/step1/toc_extractor.py` | Fix TOC building — no books as topics, page numbers in locator fields |
| `mppsc new nov/step1/topic_spine.py` | Fix topic spine derivation — syllabus-based, not book-based |
| `mppsc new nov/step1/heading_recovery.py` | Fix heading extraction — no title-page debris, no "A", "J" nodes |
| `work/step1-artifacts/modern-history/toc.json` | Output: clean TOC with 20 syllabus topics, proper hierarchy |
| `work/subjects/modern-history/step1/skeleton.json` | Output: skeleton with actual nodes |
| `work/subjects/modern-history/step1/canonical_topics.json` | Output: canonical topic list |

### VERIFICATION CHECKLIST

- [ ] No book titles as Level 1 topics (books are sources only)
- [ ] No page numbers glued into titles (page numbers in `printed_label` only)
- [ ] No front-matter noise ("Editor", "SPECTRUM BOOKS", "New Delhi 110 058")
- [ ] No single-letter or meaningless nodes ("A", "J")
- [ ] ~20 syllabus topics at Level 1
- [ ] Printed page labels stored as `printed_label`, not in titles
- [ ] skeleton.json has actual nodes (not 0)
- [ ] `tools/nodash.py "mppsc new nov"` — zero U+2013/U+2014 dashes
- [ ] `pytest` on step1 tests → all pass

## CONSTRAINTS (NON-NEGOTIABLE)

1. **ZERO U+2013 and ZERO U+2014 dashes** anywhere
2. **Never auto-accept Owner gates** — Step 1 Accept TOC requires explicit Owner click on UI
3. **Work ONLY on Modern History** — do not touch Polity or Economy
4. **Do NOT switch branches** or force-push
5. **Do NOT commit secrets or API keys**
6. **You are Qoder** — use your own identity, do not claim to be deepai-avd or Chief

## DELIVERABLES

1. Rebuilt `toc.json` — syllabus-based, 20 topics, clean structure
2. Rebuilt `skeleton.json` — actual nodes, not 0
3. Updated `canonical_topics.json` — canonical topic list
4. Modified `toc_extractor.py`, `topic_spine.py`, `heading_recovery.py`
5. Regression tests added/updated
6. Commit with `[qoder-step1-toc]` prefix
7. Push to `origin/arena/deepai-master-factory`
8. Send mail to: antigravity-avd, researcher2, kilo, legion, chief1, chief2

## AFTER OWNER ACCEPTS TOC

Once Owner clicks "Accept TOC" on the UI, Steps 2-5 unlock. Then you can proceed with Evidence & Placement (Step 2), but NOT before.
