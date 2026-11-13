# Task Directive: CLINE (VS Code Terminal 2)

**Role:** Precision Section & SVG Visual Builder  
**Assigned Mode:** `/goal` and `/executor`  
**Working Workspace:** `subjects/polity/02-production/_temp/`  
**Target File:** `subjects/polity/02-production/_temp/01c-station-1-2.html`  
**Status Invariant:** Do not stop until all acceptance criteria are fulfilled.  
**Punctuation Standard:** Zero em-dashes and zero en-dashes (`python tools/nodash.py`)

---

## 1. Primary Objectives under /goal

1. **Build Chapter 01C Stations 1 & 2 in HTML:**
   - **Station 1 (GOI Act 1858):** Crown assumption, liquidation of East India Company, abolition of Court of Directors and Board of Control, Secretary of State for India in London with 15-member advisory Council of India, Viceroy Lord Canning, and corporate suing capacity.
   - **Station 2 (Indian Councils Act 1861):** Non-official nominated Indians (Raja of Benaras, Maharaja of Patiala, Sir Dinkar Rao), legislative devolution restoring law-making powers to Bombay and Madras, portfolio system statutory sanction, and Viceroy emergency ordinance-making power (6-month duration).
2. **Inline Static SVG Visual:**
   - Author inline SVG with `viewBox="0 0 1200 650"` titled "The Imperial Crown Command Architecture & Legislative Devolution".
   - Color palette: Navy (`#1E3A8A`), Slate (`#475569`), Gold/Amber (`#B45309`), Cream (`#FAFAF9`).
   - Every connecting arrow must have an explicit verb label (`supervises`, `nominates`, `restores`, `promulgates`).
   - Every institutional box must have a date and factual badge.
3. **Scaffolding Requirements:**
   - 95-word accessible text twin.
   - 45-second ballpoint exam sketch instructions for 5-marker and 11-marker answers.
   - Modern constitutional bridge cards connecting 1858 to modern civil service accountability and 1861 to **Article 123** (President's Ordinance Power).
4. **Verification & Delivery:**
   - Run `python tools/nodash.py subjects/polity/02-production/_temp/01c-station-1-2.html`.
   - Output must be valid, well-formed HTML ready for concatenation.

