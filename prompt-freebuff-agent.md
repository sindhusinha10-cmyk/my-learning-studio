# PROMPT FOR FREEBUFF AGENT — Economy Steps 2-5

## CONTEXT (READ FIRST — DO NOT REPEAT PRIOR WORK)

**Repository:** `C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\`
**Branch:** `arena/deepai-master-factory` (HEAD at `559b65b2`, pushed to origin)
**UI Server:** `http://127.0.0.1:8089/` (currently stopped — restart: `cd mppsc new nov\step0 && python server.py --port 8089`)

## SUBJECT ASSIGNED: ECONOMY

### Current State
- **Step 0 (Intake & OCR):** PASS — 3/3 checks (all 137 books enumerated, 100% book.md present, zero dash scan)
- **Step 1 (TOC & Skeleton):** PASS — 4/4 checks — Owner Accept TOC gate NOT yet triggered
- **Steps 2-5:** NOT STARTED

### Books in Economy (137 total)
All 137 have `book.md` under `runtime/step2/books/<book_id>/book.md`.

### YOUR TASK: Steps 2 → 3 → 4 → 5

Complete **Economy** end-to-end through Steps 2-5:

| Step | Name | What to Do |
|------|------|------------|
| Step 2 | Evidence & Placement | Link passages from book.md to TOC topics with printed locators, PDF sheets, source block locators |
| Step 3 | Teach & Check | Storytelling validation, teaching-style audit (zero banned `phase-*` templates) |
| Step 4 | Book & Proof | Assemble `book.html` + `book_proof.pdf`, inline SVGs with `sr-only` twins, monochrome print-safe |
| Step 5 | Release Gate | Final Independent Validation Tester review, persist verdict + defect list + suggestions in UI |

## CONSTRAINTS (NON-NEGOTIABLE)

1. **ZERO U+2013 (en-dash) and ZERO U+2014 (em-dash)** anywhere — in code, Markdown, HTML, SVG, commit messages
2. **Never auto-accept Owner gates** — Step 1 Accept TOC and Step 5 sign-off require explicit Owner click
3. **Do NOT switch branches** or force-push
4. **Do NOT commit secrets** or raw API keys

## FILES TO MODIFY/CREATE

| File | Purpose |
|------|---------|
| `step0/server.py` | Add `/api/step2/assemble`, `/api/step3/teach`, `/api/step4/book`, `/api/step5/release` routes |
| `step0/subject_reports.py` | Write validation/testing reports via `write_report()` |
| `step2/ourdata_builder.py` | Passage linking with full locators |
| `step2/service.py` | Placement with disposition tracking |
| `step5/acceptance_gate.py` | Final acceptance reviewer |
| `work/subjects/economy/` | Per-subject artifacts |

## VERIFICATION CHECKLIST

- [ ] `python tools/nodash.py "mppsc new nov"` → zero U+2013/U+2014 dashes
- [ ] `pytest` on step0/step1/step2/step3/step4/step5 → all pass
- [ ] Commit with `[economy-step2-5]` prefix
- [ ] Push to `origin/arena/deepai-master-factory`
- [ ] Send coordination mail to: antigravity-avd, researcher2, kilo, legion, chief1, chief2

## DELIVERABLES

1. `runtime/reports/subjects/economy/step2/validation.json` + `testing.json`
2. `runtime/reports/subjects/economy/step3/validation.json` + `testing.json`
3. `runtime/reports/subjects/economy/step4/validation.json` + `testing.json`
4. `runtime/reports/subjects/economy/step5/validation.json` + `testing.json`
5. `runtime/reports/subjects/economy/step5/final_verdict.json` (verdict + defect list + suggestions)
6. `work/subjects/economy/` artifacts

## HOW TO ACCESS UI

Open `http://127.0.0.1:8089/#/home` in browser to verify reports appear in UI.

---

If any step < 90% score, fix and retest until >= 90% with 0 critical/high defects before advancing to next step.
