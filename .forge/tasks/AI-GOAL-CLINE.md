# Task Directive: CLINE (SVG Visual Architect & Station Precision Builder)

**Role:** Visual Scaffolding Architect & Infotainment SVG Designer  
**Assigned Mode:** `/goal` and `/executor`  
**Current Milestone:** Polity Chapter 1: The Pre-1857 Era (1400 to 1857)  
**Assigned Branch:** `origin/arena/fee670f7-mp`  
**Punctuation Standard:** Strict Zero-Dash Rule (`python tools/nodash.py`)

---

## 1. Master Goal Directive: Infotainment SVG Design for Pre-1857 Era

Design, build, and validate high-fidelity, interactive, easily explainable inline SVGs across the seven core modules of Chapter 1 (1400 to 1857).

### Visual Standard Invariants:
- All SVGs must specify valid `viewBox="0 0 950 400"` with clean responsive vector scaling.
- Palette tokens: StudyForge Navy (`#1e3a8a`, `#0f172a`), Crimson (`#991b1b`, `#7f1d1d`), Emerald (`#065f46`), Amber (`#d97706`), Gold (`#fde047`), Slate (`#cbd5e1`).
- Every diagram must include an accessible 80 to 100 word text twin and a 45-second ballpoint exam sketch instruction.
- Zero typography inside image bitmaps; all text inside SVGs must use `<text>` tags with system sans-serif fonts.
- Zero em-dashes and zero en-dashes inside SVG labels, attributes, or comments.

---

## 2. Seven Mandatory Recommended SVG Builds

1. **Module 1 (1453 to 1765):** *The Mercantile-to-Territorial Transition Timeline Stepper SVG* (5 steps: 1600 London Charter -> 1661 Factory Judicature -> 1726 Mayor's Courts -> 1757 Plassey -> 1764 Buxar).
2. **Module 2 (1765 to 1772):** *Dual-Authority Friction Swimlane SVG* (EIC Upper Track in Navy Blue vs Nawab Lower Track in Crimson with central friction bolts and 1770 Famine red alert block).
3. **Module 3 (1773 to 1781):** *Courtroom Clash Storyboard SVG* (Left Executive Council Hastings vs Right Judicial Bench Impey, Nand Kumar flashpoint, Act of Settlement 1781 Official Immunity Shield).
4. **Module 4 (1784 to 1793):** *Dual-Channel Power Architecture Swimlane & Permanent Settlement Stepper SVG* (Board of Control top channel, Court of Directors bottom channel converging at Calcutta; inset for 10/11th vs 1/11th formula and Sunset Law).
5. **Module 5 (1798 to 1833):** *3-Pillar Breach & Non-Regulation Stepper SVG* (Free Trade Monopoly Breach + Rs 1 Lakh Education Duty + Tribal Non-Regulation Exemption tracts).
6. **Module 6 (1833 to 1853):** *The All-India Imperial Centralization Zenith Stepper SVG* (Governor-General of India at apex -> Stripped Bombay/Madras -> Law Member Macaulay & Law Commission -> Section 87 Non-Discrimination shield).
7. **Module 7 (1853 to 1857):** *The Parliamentary Embryo & Open Meritocracy Stepper SVG* (Separation of Powers -> 12-Member Legislative Council with 4 provincial reps -> Macaulay 1854 Open Exams -> Road to 1857 Revolt).

---

## 3. Verification Sequence
```powershell
python tools/nodash.py subjects/polity/
```
