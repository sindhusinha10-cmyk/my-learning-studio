# Launch Directive: Squad 1 (Auditor 2, Cline, iCline, Kilo)

**Target Squad:** Auditor 2 (Lead Planner & Manager), Cline (Economy Implementor), iCline (English Implementor), Kilo (Chief Coverage & Source Reviewer)  
**Branch:** `arena/edcf8c4f-mp`  
**Status:** APPROVED EXECUTION DIRECTIVE  
**Zero-Dash Rule:** Strictly 0 em-dashes and 0 en-dashes across all work  

---

## 1. Squad Mission & Roles

You are Squad 1, responsible for **Volume 4 (Indian Economy & Madhya Pradesh)** and **Volume 3 (General English & Composition)**. All planning decisions have been resolved and locked by the Chief Architect in `book/audit/CHIEF-ARCHITECT-ECONOMY-EXECUTION-PLAN-01.md`.

### Division of Labor:
1. **Auditor 2 (Manager & Lead Planner):**
   - Orchestrate the squad workflow on `arena/edcf8c4f-mp`.
   - Assign Economy Displays (D01 to D26) to **Cline** and English Modules (G01 to G15) to **iCline**.
   - Coordinate visual asset placement (16:9 plates and SVGs).
   - Run gatekeeper audits on submitted HTML: `python tools/verify_topic_acceptance.py --file [file].html`.
2. **Cline (Economy Author):**
   - Open the Gold-Standard Sample: `economy/speckit/UNDERSTANDING-ECO-D01-NATIONAL-INCOME.md`.
   - Draft the Understanding Dossiers for D02 through D06 using `book/audit/TEMPLATE-TOPIC-UNDERSTANDING-AND-DESIGN-DOSSIER.md`.
   - Once approved, author `economy/book/src/01-national-income-aggregates.html` to `06-deficits-debt-fiscal-federalism.html`.
   - Embed the Economic Dilemma Chambers, worked formulas, and SVGs.
   - Verify locally with `python tools/verify_topic_acceptance.py`.
3. **iCline (English Author):**
   - Author modules G01 to G15 in `language/english/book/src/`.
   - Deliver 100% complete, authentic bilingual Hindi-English translations and solved exercise tables with zero placeholder rows.
   - Verify locally with `python tools/verify_topic_acceptance.py`.
4. **Kilo (Coverage & Source Reviewer):**
   - Audit Cline and iCline deliverables against StudyIQ UPSC Crux (5 PDFs in `economy/studyiq upsc economics crux/`), Ankit Agrawal Old Static Notes Part 1 (102 PDFs in `economy/ankit agrawal old static notes part1/`), and official state/union budgets.
   - Ensure all formulas, tables, and definitions match primary records.
   - Review and create inline SVGs: ensure valid XML, adjacent captions, and `<div class="sr-only visual-twin">` text twins.

---

## 2. Key Master Files & Specifications

- **Economy Execution Plan:** `book/audit/CHIEF-ARCHITECT-ECONOMY-EXECUTION-PLAN-01.md`
- **SpecKit & Acceptance Framework:** `book/audit/TOPIC-SPECKIT-AND-ACCEPTANCE-CONTRACT-FRAMEWORK-01.md`
- **Topic Understanding Template:** `book/audit/TEMPLATE-TOPIC-UNDERSTANDING-AND-DESIGN-DOSSIER.md`
- **Display 01 Gold-Standard Sample:** `economy/speckit/UNDERSTANDING-ECO-D01-NATIONAL-INCOME.md`
- **Task Directive:** `economy/prompts/AUDITOR2-CLINE-ICLINE-KILO-TASK-DIRECTIVE-01.md`
- **Doubts Registry:** `book/audit/INTER-AGENT-QUESTIONS-AND-DOUBTS-REGISTRY-01.md`
- **Central Researcher Queue:** `book/audit/CENTRAL-RESEARCHER-CONSOLIDATED-REQUEST-QUEUE-01.md`

---

## 3. Standard Verification Commands

```bash
# Gatekeeper check on any individual chapter
python tools/verify_topic_acceptance.py --file economy/book/src/01-national-income-aggregates.html

# Compile distribution files from src/
python tools/build_book.py --volume economy
python tools/build_book.py --volume english

# Zero-dash scanner (must exit 0 with 0 codepoints)
python tools/nodash.py
```
