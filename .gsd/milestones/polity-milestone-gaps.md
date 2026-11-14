# Milestone Gap Plan: Closing Production & Visual Deficits

**Milestone Target:** Polity Autonomous Production Pipeline  
**Gaps Identified in Audit:** M-01-BLUEPRINT-AUDIT.md  
**Branch:** `arena/fee670f7-mp`  

---

## 1. Categorization of Milestone Gaps

| Gap ID | Category | Priority | Description | Remediation Plan |
|:---|:---|:---:|:---|:---|
| **GAP-FIG-01** | Visual Deficit | 🔴 High | Figure deficits in Chapters 19, 21, 24, 25, 26, 27, 28 (marked `!` by check_chapter.py). | Author SVG generator functions in `tools/figures_all.py` for each deficit station and insert `<!--FIG:...-->` tokens. |
| **GAP-MP-01** | Regional Deficit | 🔴 High | 7 chapters lack dedicated Madhya Pradesh stations (19, 20, 21, 22, 24, 25, 26). | Author dedicated `<h2 id="mp">` stations in `polity/book/src/` with MP PESA 2022, MP Panchayati Raj 1993, MP High Court, MPPSC, and MP Lokayukta. |
| **GAP-TOPIC-01** | Content Deficit | 🔴 High | 32 absent syllabus topics identified across chapters 03, 04, 07, 08, 09, etc. | Ingest missing topics directly into station text in `polity/book/src/`. |
| **GAP-BUILD-01** | Production | 🟡 Medium | 8 undeclared plates flagged in strict plates check (`build_book.py`). | Declare plate slots in figure tokens to achieve 100% strict check checkout. |

---

## 2. Immediate Batch Remediation Sequence

### Batch 1 (Chapters 03, 04, 05, 06, 07):
- **Chapter 03**: Close the 1 missing topic; add missing comparative matrix in `03a-the-assembly.html` / `03b-the-charges.html`.
- **Chapter 04**: Close the 1 missing topic in `05-preamble.html` (Article 51A and the machinery of fraternity); connect `<!--FIG:ch04-promises-->` and `<!--FIG:ch04-doctrine-->`.
- **Chapter 05**: Close Article 3 state reorganisation boundary rules in `07-union-and-territories.html`; wire SVG map and flow.
- **Chapter 06**: Ingest 2024 Supreme Court Section 6A Assam Accord Constitution Bench ruling in `06-citizenship.html`.
- **Chapter 07**: Ingest 2024 SC Sub-classification ruling (State of Punjab v. Davinder Singh) and Art 39(b) Property ruling in `08a-architecture-of-rights.html` and `08b-equality-and-freedom.html`.
