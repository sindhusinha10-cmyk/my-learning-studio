# Task Directive: History Squad (Implementor 3 / Auditor 3)

**Squad Branch:** `arena/74dbb66f-mp`  
**Governing Document:** `book/audit/SWARM-OPERATING-CHARTER-AND-ROLE-ALLOCATION-01.md`  
**Status:** ACTIVE PRODUCTION DIRECTIVE  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## 1. Squad Mission Overview

Implementor 3 and Auditor 3 operate as a unified implementation and audit lead for **Volume 2 (History of India & Madhya Pradesh)**. Modern History design brief questions have been definitively answered in [`history/prompts/CHIEF-ARCHITECT-HISTORY-RECONCILIATION-AND-MODERN-PLAN-01.md`](file:///f:/Code/by/Akshat/mppsc/history/prompts/CHIEF-ARCHITECT-HISTORY-RECONCILIATION-AND-MODERN-PLAN-01.md).

## 2. Immediate Authoring Tasks

### Task 1: Author Module H16 (Advent of Europeans & British Expansion)
- Open the master spec: [`history/speckit/SPEC-HIS-H16-advent-europeans.md`](file:///f:/Code/by/Akshat/mppsc/history/speckit/SPEC-HIS-H16-advent-europeans.md).
- Implement all 6 stations in `history/book/src/16-advent-europeans-expansion.html`.
- Embed `history/assets/img/h13-maratha-military-logistics.jpg` at Station 4.
- Embed `svg-h16-carnatic-timeline` and `svg-h16-dual-system-matrix` with adjacent `<figcaption>` and `<div class="sr-only visual-twin">`.
- Verify locally: `python tools/verify_topic_acceptance.py --file history/book/src/16-advent-europeans-expansion.html`.

### Task 2: Author Module H17 (Colonial Expansion & Machinery)
- Open the master spec: [`history/speckit/SPEC-HIS-H17-colonial-expansion-machinery.md`](file:///f:/Code/by/Akshat/mppsc/history/speckit/SPEC-HIS-H17-colonial-expansion-machinery.md).
- Implement all 6 stations in `history/book/src/17-great-revolt-1857.html`.
- Embed `history/assets/img/h17-revolt-1857-blowing-from-guns.jpg`.
- Verify locally with `python tools/verify_topic_acceptance.py`.

### Task 3: Compile & Certify
- Compile: `python tools/build_book.py --volume history`.
- Run acceptance tests: `python history/work/tests/test_history_acceptance.py` and `python tools/nodash.py`.
