# Handwritten Mains, resource, current affairs and whole book completion audit 01

## 1. Identity of this audit

| Item | Record |
|---|---|
| Audit date | 31 October 2026, Asia/Calcutta |
| Auditor branch | `arena/861081c9-mp` |
| Auditor branch link | https://github.com/sindhusinha10-cmyk/mp/tree/arena%2F861081c9-mp |
| Planner branch | `arena/edcf8c4f-mp` |
| Planner branch link | https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Fedcf8c4f-mp |
| Implementor branch | `arena/fee670f7-mp` |
| Implementor branch link | https://github.com/sindhusinha10-cmyk/mp/tree/arena%2Ffee670f7-mp |
| Auditor head before this packet | `e544e657f99f6b4ada33c3e8205f19c62139af95` |
| Planner head audited | `f9f6cd828ed09d9666141e3a45faffa302773380` |
| Implementor head audited | `b6328a9ac59c9fbe4a8e01969f550e4a81446180` |
| Chapters in scope | Display Chapters 01 to 28 |
| Production scope | Chapters 01 to 26 are served. Chapters 27 and 28 remain planned. |

This packet audits the complete Indian Polity book.
It gives special attention to handwritten Mains answers.
It also audits every shelf resource and the OCR position.
It tests current affairs placement from 2020 to the audit date.
It tests older context, ruling chains and cross subject links.
It does not edit production HTML.
Production work remains with the implementor branch.

## 2. Executive verdict

The book is not ready to be declared complete.
The planner design for handwritten Mains answers is strong.
The implementor has not yet built that design.
The shelf has enough finder material for topic discovery.
The shelf does not yet prove canonical authority for every claim.
Current affairs coverage is useful but incomplete.
One served current affairs statement is contradicted by the research file.
Cross subject linking is mostly prose mention, not a navigable system.
Chapters 27 and 28 are still absent from the served book.

| Area | Verdict | Short reason |
|---|---|---|
| Handwritten design | Pass | Planner rule, font decision and R4 to R6 rounds are coherent. |
| Handwritten production | Fail | No Kalam wiring, template, facsimile page or facsimile checker exists on fee. |
| Hand made diagrams | Partial | Fee has a seeded wobble engine, but its labels use a serif face. |
| Resource topic coverage | Conditional pass | Thirty unique PDF volumes cover almost every static topic as finders. |
| Canonical authority | Fail | The file named for J. N. Pandey is not Pandey. Several primary authorities are absent. |
| OCR | Partial pass | Basu 248 is complete on planner. Vision 98 is now OCR complete in audit workspace. Basu 513 is sampled, not complete. |
| Current affairs 2024 to date | Fail | Several major developments are absent or placed only at a court home. |
| Current affairs 2020 to 2023 | Partial | The largest constitutional events are present, but important governance items are missing. |
| Older context and rulings | Partial | Many chapters narrate history well. No uniform ruling chain contract exists. |
| Cross subject links | Fail as a system | Source pages have almost no page to page links. Research has no link block type. |
| Whole book completion | Not ready | R3 is awaiting acceptance. R4 to R8 remain. Chapter 01 remains outsized. |

## 3. The seven decisions that must be taken first

### D1. Freeze the meaning of a handwritten answer

A BY HAND card is a drill.
A facsimile page is a full candidate answer.
The two objects must never share one completion claim.
Chapter 28 alone may call a page a handwritten model answer.
The page must use Kalam as selectable text.
Its diagrams must sit inside the answer body.
A 15 mark model follows the planner rule unless the planner amends it.

### D2. Correct the shelf identity record

The 550 page file named for J. N. Pandey is the Hindi Constitution of 2015.
It is not a Pandey commentary.
Planner `polity/resource/SHELF.md` must stop calling it Pandey.
No block may cite that file as Pandey.
A lawful current Pandey copy remains an acquisition gap.

### D3. Repair the current affairs windows

Use Window A for 1 January 2020 to 31 December 2023.
Use Window B for 1 January 2024 to the stated as of date.
The present labels overlap at 2024.
Every current item needs one subject home.
The chapter current affairs station becomes a dated digest and index.
It must not become the only home for a major doctrine or statute.

### D4. Correct Chapter 17 before any whole book claim

Display Chapter 17 is Emergency Provisions.
Its source is `18-emergency.html`.
Station `s17-12` says no proclamation occurred in Window B.
Research Part 16 records President's Rule in Manipur on 13 February 2025.
The served page therefore contradicts the research record.
The item belongs at `s17-6` and `s17-7`, not only in the digest.

### D5. Build R4 before scaling models

R4 is one English proof and one Hindi proof.
It also builds `check_fonts.py` and `check_facsimile.py`.
No batch of models should start before both proofs pass.
The existing 1935 model needs a word count repair before reuse.
It is labelled 250 words.
Its body measures 448 words by direct text count.

### D6. Add two research contracts

Add a LINK block for older context and cross subject relations.
Add status, commencement and review fields to every post 2020 block.
A FACT or JUDGMENT block can also become stale.
Expiry must not apply only to blocks typed CURRENT.

### D7. Keep production authority in order

R3 on fee `b6328a9` still needs formal auditor acceptance.
R4 should be the next handwritten production wave.
Chapter 02 plate 1 can continue under its separate gate.
No R5 to R8 work should be described as already authorised by this audit.

## 4. Packet map

| File | Contents |
|---|---|
| `00-README-AND-VERDICT.md` | This verdict, scope and decision list. |
| `01-HANDWRITTEN-MAINS-AUDIT.md` | Branch by branch handwritten evidence and required repairs. |
| `02-RESOURCE-AND-OCR-GAP-ANALYSIS.md` | Shelf identity, authority, duplication, OCR and acquisition gaps. |
| `03-RESOURCE-AND-AUTHORITY-MATRIX.csv` | One row for each shelf volume, derived resource or missing authority. |
| `04-CURRENT-AFFAIRS-2020-TO-2026-AUDIT.md` | Current affairs findings and chapter placement rules. |
| `05-CURRENT-AFFAIRS-PLACEMENT-LEDGER.csv` | Curated placement ledger for major developments. |
| `06-OLDER-CONTEXT-RULING-CHAINS-AND-CROSS-SUBJECT-LINKS.md` | Ruling chain and interlink specification. |
| `07-CHAPTER-GAP-MATRIX.csv` | Measured chapter position for Display Chapters 01 to 28. |
| `08-CHAPTER-BY-CHAPTER-COMPLETION-PLAN.md` | Required work for each display chapter. |
| `09-BUILD-WAVES-AND-ACCEPTANCE-GATES.md` | Safe production sequence and objective gates. |
| `10-PROMPTS-FOR-PLANNER-IMPLEMENTOR-RESEARCHER.md` | Copy ready prompts with branch, repository and file references. |
| `11-OCR-AND-MEASUREMENT-REGISTER.md` | OCR outputs, quality limits and reproducible commands. |
| `12-measure-shelf.py` | Auditor measurement script for PDF text layers and duplicate hashes. |
| `13-NEXT-PLAN-VISUAL-FIRST-HANDOVER.md` | Visual first conversion contract, pilot order and exact handover timing. |
| `14-ONE-PROMPT-MASTER-HANDOVER-SYSTEM.md` | One master assignment, checkpoint engine and copy ready implementor prompt. |

## 5. Measurement basis

The audit used fixed branch heads.
It did not treat a branch name as evidence.
It counted production files on fee `b6328a9`.
It read planner specifications at `f9f6cd8`.
It compared resource blobs across all three branches.
It extracted text from all 40 PDF paths.
It resolved those paths to 30 unique byte level volumes.
It extracted both DOCX files.
It OCR read the image only 98 page Vision volume in full.
It OCR read pages 1 to 20 of the 513 page Basu volume.
It used planner OCR for the complete 248 page Basu volume.
It inspected page images where extraction identity was doubtful.
It ran fee tools for BY HAND, station words and rendered figures.

The main production measurements are reproducible with these commands on fee:

```bash
python3 tools/byhand_check.py
python3 tools/station_words.py --all
python3 tools/check_render.py
python3 tools/book_status.py
```

The shelf measurement is reproducible with the script in this packet.
The OCR method and output limits are recorded in File 11.

## 6. Severity key

| Code | Meaning |
|---|---|
| P0 | The book makes a false completion claim or prints a contradicted position. |
| P1 | A required chapter, system or authority is missing. |
| P2 | The material exists but needs placement, linkage or quality repair. |
| P3 | An enhancement improves learning after the blocking work is complete. |

## 7. Finding families

| Prefix | Family |
|---|---|
| HW | Handwritten Mains answers and hand made diagrams |
| RS | Resources, authority and OCR |
| CA | Current affairs and placement |
| LC | Older context, ruling chains and cross subject links |
| WB | Whole book structure and completion |

The detailed files use these identifiers.
Every P0 and P1 item appears in File 09 as a gate.
No later report should close a finding by assertion alone.
Closure needs a file, a command output or an opened source.
