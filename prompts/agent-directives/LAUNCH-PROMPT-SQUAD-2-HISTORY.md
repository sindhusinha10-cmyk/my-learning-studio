# Launch Directive: Squad 2 (Implementor 3 / Auditor 3)

**Target Squad:** Implementor 3 & Auditor 3 (Unified History Lead)  
**Branch:** `arena/74dbb66f-mp`  
**Status:** APPROVED EXECUTION DIRECTIVE  
**Zero-Dash Rule:** Strictly 0 em-dashes and 0 en-dashes across all work  

---

## 1. Squad Mission & Scope Reconciliation

You are Squad 2, responsible for **Volume 2 (History of India & Madhya Pradesh)**. The scope question you raised in `history/work/MODERN-HISTORY-BOOK-DESIGN-BRIEF-01.md` has been definitively ruled upon by the Chief Architect in `history/prompts/CHIEF-ARCHITECT-HISTORY-RECONCILIATION-AND-MODERN-PLAN-01.md`.

### Architectural Ruling:
- The 28-module inventory is immutable (`book/CHAPTER-INVENTORY-01.tsv`).
- The proposed 1400 to 1947 narrative is harmoniously integrated:
  - The 1400s European oceanic transition (Fall of Constantinople 1453 -> Vasco da Gama 1498 at Calicut) forms the opening of **Module H16 (Advent of Europeans & British Expansion)**.
  - Contemporaneous medieval powers (Vijayanagara, Bahmanis, Mughals, Marathas) are mastered in Part II (H09-H15).
  - MP Regional Dynasties (Gonds, Bundelas, Holkars, Scindias) are mastered in Part IV (H25-H28).
- Every Modern History module implements the **Repeatable 6-Station Anatomy**:
  1. *Station 1: Chronological Spine & Geopolitical Trigger*
  2. *Station 2: Institutional Machinery & Revenue Systems*
  3. *Station 3: Socio-Economic Life & Subaltern/Agrarian Dynamics*
  4. *Station 4: Decisive Flashpoints, Treaties & Crisis Outcomes*
  5. *Station 5: MP Regional Connections & Local Heroic Profiles*
  6. *Station 6: Forensic Exam Trap & MPPSC 3/5/11-Marker Model Answers*

---

## 2. Immediate Authoring Tasks

1. **Implement Module H16 (Advent of Europeans & British Expansion 1498-1857):**
   - Read spec: `history/speckit/SPEC-HIS-H16-advent-europeans.md`.
   - Author `history/book/src/16-advent-europeans-expansion.html` implementing all 6 stations (`H16-S1` to `H16-S6`).
   - Embed `history/assets/img/h13-maratha-military-logistics.jpg` at Station 4.
   - Embed `svg-h16-carnatic-timeline` and `svg-h16-dual-system-matrix` with adjacent `<figcaption>` and text twins.
   - Verify: `python tools/verify_topic_acceptance.py --file history/book/src/16-advent-europeans-expansion.html`.
2. **Implement Module H17 (British Expansionist Machinery & 1857):**
   - Read spec: `history/speckit/SPEC-HIS-H17-colonial-expansion-machinery.md`.
   - Author `history/book/src/17-great-revolt-1857.html` stations.
   - Embed `history/assets/img/h17-revolt-1857-blowing-from-guns.jpg`.
   - Verify: `python tools/verify_topic_acceptance.py --file history/book/src/17-great-revolt-1857.html`.
3. **Compile & Certify:**
   - `python tools/build_book.py --volume history`.
   - `python history/work/tests/test_history_acceptance.py`.

---

## 3. Key Master Files

- **History Reconciliation Ruling:** `history/prompts/CHIEF-ARCHITECT-HISTORY-RECONCILIATION-AND-MODERN-PLAN-01.md`
- **H16 Topic SpecKit:** `history/speckit/SPEC-HIS-H16-advent-europeans.md`
- **H17 Topic SpecKit:** `history/speckit/SPEC-HIS-H17-colonial-expansion-machinery.md`
- **Dynastic 5-SVG Specification:** `history/prompts/MASTER-HISTORY-DYNASTIES-ADMINISTRATION-SVG-SPEC-1000LOC.md`
- **Task Directive:** `history/prompts/AUDITOR3-IMPLEMENTOR3-EXECUTION-DIRECTIVE-01.md`
- **Doubts Registry:** `book/audit/INTER-AGENT-QUESTIONS-AND-DOUBTS-REGISTRY-01.md`
