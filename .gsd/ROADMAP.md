---
milestone: Polity Autonomous Production & Verification Pipeline (Batch Execution)
version: 2.0.0
updated: 2026-11-15T01:40:00+05:30
---

# ROADMAP.md: Polity Autonomous Production & Verification Pipeline

> **Current Milestone:** Polity Autonomous Production & Verification Pipeline (Batch Execution)  
> **Goal:** Execute continuous, end-to-end production of all remaining chapters in disciplined 5-chapter batches on branch `arena/fee670f7-mp`. Deliver unconstrained station blueprints, inline SVG vector generation (`tools/figures_all.py`), historical scene plates, and production HTML textbook stations in `polity/book/src/`, verified by empirical test suites (`tools/check_chapter.py`, `tools/audit.py`, `tools/check_all.py`).

---

## Must-Haves (Non-Negotiable Deliverables)
- [ ] **100% Topic Closure**: Eliminate all 32 absent syllabus topics across the book.
- [ ] **Figure Deficit Elimination**: Close all `!` figure deficit flags in `tools/check_chapter.py` (Ch 19, 21, 24, 25, 26, 27, 28).
- [ ] **Madhya Pradesh Stations**: Author dedicated `<h2 id="mp">` stations across all chapters lacking them.
- [ ] **Programmatic SVG & Scene Architecture**: Generate clean vector SVGs in `tools/figures_all.py` across the 10 canonical carrier types (Matrix, Fork, Ladder, Tile, Sheet, Scene, Chart, Map, Flow, Ledger).
- [ ] **Strict Zero-Dash Invariant**: `python tools/nodash.py` must pass on every blueprint and production file (0 em/en dashes).
- [ ] **Canonical Source Grounding**: Derivation strictly from CAD, Bare Act, Laxmikanth, D.D. Basu, J.N. Pandey, and MPPSC Archives. Zero informal YouTube coaching references.
- [ ] **Repository Gatekeepers**: All 23 gates in `python tools/check_all.py` must remain GREEN.

---

## Production Waves (5-Chapter Batches)

### Phase 1: Constitutional Core & Foundations (Batch 1: Chapters 03, 04, 05, 06, 07)
**Status:** In Progress  
**Chapters:**
- Chapter 03: The Assembly, the Six Charges and the Legacy (`03a-the-assembly.html`, `03b-the-charges.html`, `03c-the-legacy.html`)
- Chapter 04: The Preamble (`05-preamble.html`)
- Chapter 05: The Union and its Territory (`07-union-and-territories.html`)
- Chapter 06: Citizenship (`06-citizenship.html`)
- Chapter 07: Fundamental Rights (`08a-architecture-of-rights.html`, `08b-equality-and-freedom.html`, `08c-exploitation-religion-minorities.html`)

**Deliverables:**
- Close absent topics (Art 51A fraternity machinery in Ch 04, Art 3 boundary formula in Ch 05, 2024 SC Section 6A Assam ruling in Ch 06, 2024 SC Sub-classification & Property rulings in Ch 07).
- Author/verify inline SVGs in `tools/figures_all.py` (`ch04-promises`, `ch04-doctrine`, `ch05-boundary`, `ch06-ladder`, `ch07-sc-subclassification`).
- Compile and test with `python tools/build_book.py` and `python tools/check_chapter.py`.

---

### Phase 2: Directives, Duties & Governance Machinery (Batch 2: Chapters 08, 09, 10, 11, 12)
**Status:** Queued  
**Chapters:**
- Chapter 08: Directive Principles of State Policy (`09-dpsp.html`)
- Chapter 09: Fundamental Duties (`09-dpsp.html` / `51A`)
- Chapter 10: Amendment of the Constitution & Basic Structure (`10-amendment-basic-structure.html`)
- Chapter 11: System of Government: Parliamentary vs Presidential & Federalism (`11-system-of-government.html`)
- Chapter 12: Union Executive: President, VP, PM & Cabinet (`12-union-executive.html`)

---

### Phase 3: Legislative & Judicial Organs (Batch 3: Chapters 13, 14, 15, 16, 17)
**Status:** Queued  
**Chapters:**
- Chapter 13: Union Legislature: Lok Sabha & Rajya Sabha (`13-union-legislature.html`)
- Chapter 14: State Executive: Governor & Chief Minister (`14-state-executive.html`)
- Chapter 15: State Legislature: MP Vidhan Sabha (`15-state-legislature.html`)
- Chapter 16: Supreme Court of India (`16-supreme-court.html`)
- Chapter 17: High Courts & Subordinate Courts (`17-high-courts.html`)

---

### Phase 4: Federal Relations, Emergency & Decentralization (Batch 4: Chapters 18, 19, 20, 21, 22)
**Status:** Queued  
**Chapters:**
- Chapter 18: Emergency Provisions: National, President's Rule, Financial (`18-emergency.html`)
- Chapter 19: Centre-State Relations (`19-centre-state-relations.html`)
- Chapter 20: Inter-State Relations (`20-inter-state-relations.html`)
- Chapter 21: Local Government: Panchayati Raj & Municipalities (`21-local-government.html`)
- Chapter 22: Union Territories & Tribal Areas: Fifth/Sixth Schedules (`22-uts-scheduled-tribal-areas.html`)

---

### Phase 5: Watchdogs, Regulators & Examination Laboratories (Batch 5: Chapters 23, 24, 25, 26, 27, 28)
**Status:** Queued  
**Chapters:**
- Chapter 23: Constitutional Bodies (`23-constitutional-bodies.html`)
- Chapter 24: Non-Constitutional & Statutory Bodies (`24-non-constitutional-bodies.html`)
- Chapter 25: Regulatory & Quasi-Judicial Bodies (`25-regulatory-quasi-judicial.html`)
- Chapter 26: Elections & RPA (`26-elections-rpa.html`)
- Chapter 27: Administration & Governance (`27-administration-governance.html`)
- Chapter 28: Prelims & Mains Answer Laboratories (`28a` to `29e`)
