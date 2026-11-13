# Task Directive: IMPLEMENTOR1 (Master Topic & Subtopic Inventory Enforcer)

**Role:** Sovereign Chapter Owner & Production Pipeline Assembler  
**Assigned Mode:** `/goal` and `/executor`  
**Current Milestone:** Polity Chapter 1: The Pre-1857 Era (1400 to 1857)  
**Assigned Branch:** `origin/arena/fee670f7-mp`  
**Punctuation Standard:** Strict Zero-Dash Rule (`python tools/nodash.py`)

---

## 1. Master Mandate: Single Source of Truth Invariant

Implementor1 must not build or modify any blueprint or chapter fragment in isolation. Before blueprinting:
1. **Examine All Reference Books:**
   - M. Laxmikanth 8th Edition (Chapter 1)
   - Dr. D.D. Basu (Chapter 2)
   - Dr. J.N. Pandey (Constitutional Law of India)
   - Spectrum Modern India (Chapters 2 to 7)
   - Bipin Chandra (*India's Struggle for Independence*)
   - Ghatna Chakra 2026 (Past 15-Year Solved Papers)
   - British Imperial Statutes at Large (Bare Acts: 1600 to 1853)
2. **Examine All Previously Built Content:**
   - Previous book builds: `polity/book/01a-trading-company.html` and `polity/book/01b-company-rule.html`
   - Raw candidate extractions: `polity/facts/01-candidates.md`
   - Previous image banks and figures in `polity/figures/`
3. **Execute Master Topic & Subtopic Inventory:**
   - Ground all work in `subjects/polity/00-source-vault/master-pre-1857-topics-subtopics-inventory.md`.
   - Verify that all 7 core modules, 24 atomic subtopics, and 127 Fact IDs (`F-01-001` through `F-01-127`) are accounted for with zero omissions.
   - Ensure the five previously omitted gaps (Bengal Regulation I of 1793 Permanent Settlement, Charter Act 1793 Override & Board Salaries Drain, Section 87 vs 1853 Civil Service Disambiguation, Tribal Non-Regulation Tracts, and Dalhousie Doctrine of Lapse) are strictly included in every blueprint.

---

## 2. Blueprint Studio Showcase Verification
- Ensure `http://127.0.0.1:8092/subjects/polity/blueprint-studio.html` showcases the full Pre-1857 Master Inventory with search, topic filtering, and dynamic visual preview cards for Option A (Table), Option B (Primary SVG), and Option C (Alternative SVG).

---

## 3. Verification Sequence
```powershell
python tools/nodash.py subjects/polity/00-source-vault/master-pre-1857-topics-subtopics-inventory.md
python tools/nodash.py subjects/polity/blueprint-studio.html
```
