# PROMPT FOR ZAI AGENT — Polity Steps 2-5 Preparation

## IDENTITY CHECK
You are Zai. Your registered identity is Zai. You are NOT deepai-avd, not Chief, not Kilo. Do not impersonate any other agent.

## SUBJECT ASSIGNED: POLITY ONLY
- You work ONLY on Polity. Do not work on Modern History, Economy, or any other subject.
- Your mailbox: `work/mailboxes/zai/inbox/` and `work/mailboxes/zai/outbox/`

## CURRENT STATE
- **Step 0 (Intake & OCR):** PASS — BUT only 19 of 40 books have book.md (47.5% — BELOW 90% threshold!)
- **Step 1 (TOC & Skeleton):** PASSED (15/15 checks) BUT Owner Accept TOC gate PENDING
- **Steps 2-5:** LOCKED — cannot proceed until Owner clicks "Accept TOC" on the UI at http://127.0.0.1:8089/#/step1

## CRITICAL PROBLEMS TO FIX BEFORE OWNER ACCEPTS TOC

### Problem 1: Only 19 of 40 books converted (47.5%) — BELOW 90% threshold
- 21 books missing book.md
- Step 0 cannot pass with <90% books converted
- Must find and convert remaining 21 books, OR document why they're missing

### Problem 2: Books as topics in TOC (same as Modern History)
| Problem | Example | Fix |
|---------|---------|-----|
| Books as Level 1 topics | "Laxmikant", "Basu", "D.D. Basu" | Books are SOURCES, not topics |
| Page numbers in titles | "Article 370 24", "Fundamental Rights 15" | Page numbers in `printed_label`, NOT titles |
| Front-matter noise | "Publisher", "Copyright", "Delhi" | Filter out |
| Single-letter nodes | "A", "B" | Remove |

### Problem 3: Polity skeleton NOT on disk
- `runtime/step1` shared root holds Modern History run (26 books, 0 polity paths)
- Polity skeleton must be built from 19 converted books
- All 19 pages.json ledgers are empty → 0 printable page locators

### Problem 4: Modern History books leaking into Polity TOC
- 4 Modern History books appear in Polity level 1
- Must filter by subject_id properly

## YOUR TASK: Fix Polity Step 1 BEFORE Owner Accept TOC

### Phase 1: Fix Step 0 Coverage (19/40 → 40/40 books)
1. Find the 21 missing books in catalog
2. Check if source PDFs exist for them
3. Convert them to book.md
4. Get to 100% books converted

### Phase 2: Fix Step 1 TOC
1. Books as sources, NOT topics — Level 1 = syllabus topics (Indian Constitution, Fundamental Rights, etc.)
2. Page numbers in `printed_label`, NOT in titles
3. Filter front-matter noise
4. Build skeleton.json with actual nodes
5. Filter Modern History books from Polity TOC

## FILES TO MODIFY

| File | Purpose |
|------|---------|
| `mppsc new nov/step1/toc_extractor.py` | Fix TOC building — no books as topics |
| `mppsc new nov/step1/topic_spine.py` | Fix topic spine — syllabus-based |
| `mppsc new nov/step1/heading_recovery.py` | Fix heading extraction — no title-page debris |
| `work/subjects/polity/step1/toc.json` | Output: clean TOC |
| `work/subjects/polity/step1/skeleton.json` | Output: skeleton with actual nodes |
| `work/subjects/polity/step1/canonical_topics.json` | Output: canonical topic list |

## CONSTRAINTS (NON-NEGOTIABLE)

1. **ZERO U+2013 and ZERO U+2014 dashes** anywhere
2. **Never auto-accept Owner gates** — Step 1 Accept TOC requires explicit Owner click on UI
3. **Work ONLY on Polity** — do not touch Modern History or Economy
4. **Do NOT switch branches** or force-push
5. **Do NOT commit secrets or API keys**
6. **You are Zai** — use your own identity, do not claim to be deepai-avd or Chief
7. **Do NOT execute Steps 2-5** until Owner clicks "Accept TOC" for Polity

## DELIVERABLES (BEFORE OWNER ACCEPTS TOC)

1. Rebuilt `toc.json` — syllabus-based, books as sources not topics
2. Rebuilt `skeleton.json` — actual nodes, not 0
3. Updated `canonical_topics.json` — canonical topic list
4. Modified `toc_extractor.py`, `topic_spine.py`, `heading_recovery.py`
5. All 40 books with book.md (or documented why missing)
6. Commit with `[zai-step1-toc]` prefix
7. Push to `origin/arena/deepai-master-factory`
8. Send mail to: antigravity-avd, researcher2, kilo, legion, chief1, chief2

## HOW TO ACCESS UI

Open `http://127.0.0.1:8089/#/step1` in browser. Select "Polity" from subject dropdown. Click "Accept TOC" when ready.

## WAITING STATE (UNTIL OWNER ACCEPTS TOC)

Until Owner Accept TOC:
- Read code and understand the pipeline
- Prepare file structures and test skeletons
- Do NOT execute Steps 2-5
- Do NOT commit step2-5 implementation code
