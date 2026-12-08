# Multi-Agent Coordination Protocol (MCP)
# MPPSC Factory Studio - Single-Subject, Single-Step Execution

## 1. Core Principle: One Subject, One Active Step

**Only one subject may be in an active execution step at any time.**

A subject starts Step N+1 ONLY after:
- Step N has PASS reports for that subject
- AND, where a gate exists (Step 1 Accept TOC, Step 5 sign-off), explicit Owner acceptance

Continuous or batched runs across Steps 0-5 require an explicit Owner instruction recorded in the run record.

**Nothing authorizes two sessions to run Steps 0-5 on different subjects simultaneously.**

## 2. Agent Identity Rules

Each agent has ONE registered identity and ONE assigned subject:

| Agent | Subject | Status | Mailbox |
|-------|---------|--------|---------|
| Qoder | Modern History | Step 1 PASSED, Owner Accept TOC PENDING | work/mailboxes/qoder/ |
| Freebuff | Economy | Step 1 PASSED, Owner Accept TOC PENDING | work/mailboxes/freebuff/ |
| Zai | Polity | Step 1 PASSED, Owner Accept TOC PENDING | work/mailboxes/zai/ |

**Agents must NOT:**
- Claim to be another agent (e.g., Qoder must not claim to be deepai-avd or Chief)
- Work on a subject not assigned to them
- Auto-accept Owner gates (Step 1 Accept TOC, Step 5 sign-off)
- Run Steps 2-5 before Owner Accept TOC for their subject
- Run multiple subjects simultaneously

## 3. Step Progression Rules

### Step 0 (Intake & OCR)
- Source PDFs → book.md + pages.json
- Must reach 90%+ books with book.md before Step 1

### Step 1 (TOC & Skeleton) - OWNER GATE
- Syllabus topics as Level 1 nodes (NOT book titles as topics)
- Chapters as Level 2, sections as Level 3
- Books are SOURCES, not topics
- Page numbers stored in `printed_label` / locator fields, NOT glued into titles
- Front-matter noise (Editor, publisher, copyright) filtered out
- **Owner Accept TOC gate required before Step 2**

### Step 2 (Evidence & Place)
- Link passages from book.md to TOC topics
- Printed locators, PDF sheets, source block locators
- Source_book_hash, sheet_start/end, block_locator (char/line positions)

### Step 3 (Teach & Check)
- Storytelling & teaching-style audit
- Zero banned `phase-*` templates
- Separate `.exam_companion.html`
- Must pass 90%+ pillar score

### Step 4 (Book & Proof)
- Assemble HTML + PDF proof
- Inline SVGs with `sr-only` twins
- Monochrome print-safe, text >= 12px
- Zero overlap

### Step 5 (Release Gate)
- Final Independent Validation Tester review
- Persist verdict + defect list + suggestions in UI
- Owner sign-off required

## 4. Zero-Dash Rule

**ZERO U+2013 (en-dash) and ZERO U+2014 (em-dash)** anywhere in code, Markdown, HTML, SVG, or commit messages.

Use ordinary hyphens, colons, or parentheses instead.

## 5. Mailbox Protocol

- Each agent has their own inbox: `work/mailboxes/<agent-name>/inbox/`
- Outbox: `work/mailboxes/<agent-name>/outbox/`
- Messages are plain text files with: From, To, Subject, Time, Body
- Never auto-accept Owner gates in messages
- Never commit secrets or API keys

## 6. Pipeline Runner Configuration

`pipeline_runner.py`:
- `continuous_mode = False` (default)
- `--continuous` flag required for batched 0-5 chaining
- Only with explicit Owner instruction recorded in run record
- One subject per run

## 7. Enforcement

- Any agent found violating these rules must stop and await Chief resolution
- CI fails closed on missing/stale evidence
- No canonical promotion without exact artifact/source/design hashes
- Trusted reviewer identities and protected integration required
