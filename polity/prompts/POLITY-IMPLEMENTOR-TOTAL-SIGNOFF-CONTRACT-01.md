# POLITY IMPLEMENTOR 1 MASTER EXECUTION, VALIDATION & TOTAL SIGNOFF CONTRACT

**Document ID:** `POLITY-IMPLEMENTOR-TOTAL-SIGNOFF-CONTRACT-01.md`  
**Target Actor:** Implementor 1  
**Working Branch:** `arena/fee670f7-mp`  
**Supervising Auditor:** Auditor 1 (`arena/edcf8c4f-mp`)  
**Chief Authority:** Antigravity, Chief Architect (`arena/fee-master`)  
**Project Lead Reviewers:** Project Lead & Auditor 1  
**Objective:** Autonomous, rigorous, self-testing, and complete remediation of all remaining Polity chapters, stations, SVG visuals, arithmetic duties, and quality gates until 100% station-by-station sign-off is achieved.

---

## 1. THE 7-LAYER VALIDATION ENGINE (EVERY STATION MUST PASS)

Implementor 1 must not mark any station or chapter `DEV_DONE` without executing and passing all 7 forensic testing layers:

```
[1. Fact & Source Validation] ──> [2. Cross-Book Authority Coverage] ──> [3. Pedagogical Explanation]
               │                                      │                                 │
               ▼                                      ▼                                 ▼
   Canonical CAD/Basu/Laxmikanth            No Gaps vs. Standard Treatises       Trigger-Mechanism-Trap
                                                      │
[4. Creativity & Static Visuals] ◄── [5. Arithmetic & Math Duty] ◄──────────────────────┘
               │                                      │
               ▼                                      ▼
      Pure Vector SVG Only                    Exact Arithmetic Working
               │
               ▼
[6. Regression & Mechanical Gates] ──> [7. Implementor Sign-off & Doubt Dossier]
```

### Layer 1: Forensic Fact & Source Validation
- **Zero Coaching Claims:** Never cite YouTube channels, informal coaching handles, or unverified blog posts.
- **Canonical Authority Lock:** Every legal article, historical date, seat count, and constitutional doctrine must derive strictly from:
  1. The Constitution of India (Official Law Ministry text as amended up to 106th CAA).
  2. Constituent Assembly Debates (CAD) official records.
  3. Authoritative Treatises: Granville Austin, D.D. Basu, Dr. J.N. Pandey, M. Laxmikanth (7th/8th Ed.).
- **Settled Rulings Enforcement:**
  - Lok Sabha Composition: $543 = 524 \text{ (States)} + 19 \text{ (UTs)}$ under J&K Reorganisation Act 2019 and RPA 1950.
  - Rajya Sabha UT Representation: $3 \text{ (Delhi)} + 1 \text{ (Puducherry)} + 4 \text{ (J&K)} = 8$ under the Fourth Schedule. Total = $225 + 8 + 12 = 245$.
  - Madhya Pradesh in Parliament: 29 Lok Sabha ($19 \text{ Gen} + 4 \text{ SC} + 6 \text{ ST}$), 11 Rajya Sabha, 230 Assembly electors. Total representation across both houses = 40.

### Layer 2: Cross-Book Synthesis & Exhaustive Coverage
- Reconcile and incorporate nuances across standard sources:
  - Contrast classical provisions with Supreme Court case law doctrines (e.g., Kesavananda Bharati, Minerva Mills, Bommai, I.R. Coelho, NJAC).
  - Explicitly identify where state practices or MPPSC past questions target micro-details (e.g., MP High Court jurisdiction, State Election Commission under 243K, Advocate General under Art 165).

### Layer 3: Pedagogical Explanation & Deconstruction
- **Monolithic Text Walls Strictly Forbidden:**
  Every complex topic must be subdivided into:
  - **Trigger:** The catalyst, crisis, or historical origin.
  - **Mechanism:** The statutory rule, institutional formula, or procedural flow.
  - **Outcome:** The constitutional output or operational consequence.
  - **Exam Trap:** Common misconceptions, trick options, and subtle pitfalls tested in Prelims/Mains.
- **Micro-Stylistic Standards:**
  - Word budget: maximum 650 words per station.
  - Sentence length ceiling: maximum 45 words per sentence.
  - Register check: neutral, rigorous administrative language.

### Layer 4: Creativity & Static Visual Scaffolding (Zero-Raster Typography)
- **Station Visual (`SV01`):** Every single station must carry a dedicated visual anchor:
  - Static pure vector SVG (viewBox declared, readable inline text $\ge 11\text{px}$).
  - Accessible linear text twin/transcript directly adjacent to the graphic.
  - Print-safe CSS layout (fully legible in `@media print`, 390px mobile, and grayscale).
- **Zero Inscriptions / Zero Typography:** Raster images (`.webp`, `.jpg`) must contain zero letters, numbers, or pseudo-writing. All labels belong in SVG or semantic HTML.
- **Book Only Mandate:** Zero JavaScript runtime, zero WebGL/Three.js, zero dynamic animations.

### Layer 5: Arithmetic & Quantitative Working (`W8` Stories)
- Every quantitative claim must be mathematically verified in the prose:
  - Majorities: Simple (50% of present & voting), Absolute (>50% of total), Effective (>50% of effective strength), Special (2/3 present & voting + absolute).
  - Seat quotas, percentages, and fractions must explicitly show arithmetic steps (e.g., $29 / 543 \approx 5.34\%$).

### Layer 6: Regression & Mechanical Gate Testing
Before signing off any unit, the full mechanical gate suite must be executed:
```bash
# 1. Full 12-Gate Mechanical Suite
bash tools/run_all_gates.sh --no-write

# 2. Print Probe Check (Must report 0 withheld / 0 lost)
python3 tools/print_probe.py --book polity/book

# 3. Punctuation Invariant Check (Must exit 0 with ZERO dashes)
python3 tools/nodash.py
```
- **Zero-Dash Invariant:** Never use em-dashes (` - `) or en-dashes (`-`). Always use hyphens (`-`), colons, or "to".

### Layer 7: Implementor Sign-off & Audit Log Dossier
For every chapter completed or patched, Implementor 1 must produce a structured sign-off section specifying:
1. Exact stations resolved and SVG slugs integrated.
2. Exact test command outputs and exit codes.
3. Open doubts, ambiguities, or source questions requiring Chief Architect / Auditor 1 input.

---

## 2. THE REMAINING WORK QUEUE & CHAPTER-BY-CHAPTER MATRIX

Implementor 1 must systematically execute and clear the remaining 74 visual stations and open arithmetic rows across all batches:

| Chapter / File | Focus & Scope | Visual Stations to Complete (`SV01`) | Math Duties (`W8`) | Special Invariants |
|---|---|---|---|---|
| **01b-crown-rule.html** | 1858-1947 Evolution | `s1-10b` | Devolution of powers, provincial seats | No anachronistic flags |
| **02-making-of-constitution.html** | Constituent Assembly | `s2-1`, `s2-3`, `s2-4`, `s2-10`, `s2-12`, `s2-13`, `s2-14`, `s2-16` | 389 $\to$ 299 seats breakdown, committee quotas | True assembly seating layout |
| **03b-the-charges.html** | Assembly Critiques | `s3b-1`, `s3b-3`, `s3b-4` | Party breakdown percentages, lawyer proportion | Factual debate counters |
| **05-preamble.html** | Sovereign socialist... | Complete preamble stations | Amendment additions (42nd CAA) | Semantic word order tree |
| **06-citizenship.html** | Articles 5-11, CAA | Citizenship acquisition/loss | Domicile vs. registration criteria | 5-way acquisition flowchart |
| **07-union-and-territories.html** | Articles 1-4, Reorganisation | State reorganization evolution | Simple majority requirements | State creation procedure stepper |
| **08a-architecture-of-rights.html** | Articles 12-13 | State definition, judicial review | Doctrine of Severability / Eclipse | Doctrine comparison matrix |
| **08b-equality-and-freedom.html** | Articles 14-22 | Reasonable classification, 6 freedoms | Reservation quotas (Art 15/16) | 19(1) vs 19(2) balance scale |
| **08c-exploitation-religion.html** | Articles 23-30, 32 | Writs, religious freedom | 5 Writs jurisdictional scope | 5-Writ distinction table |
| **09-dpsp.html** | Directive Principles | Socialist, Gandhian, Liberal | 42nd/44th/86th/97th CAA additions | DPSP vs Fundamental Rights matrix |
| **10-amendment-basic-structure.html** | Article 368 & Basic Structure | *Completed at commit 9b269e3* | *Verify ladder & fork* | Maintain zero-regression |
| **11-system-of-government.html** | Parliamentary vs Presidential | Federal vs Unitary traits | 2/3 majorities in ratification | Federal feature checklist |
| **12-union-executive.html** | President, PM, CoM | Electoral college formula | Value of MLA/MP votes calculation | Single Transferable Vote math |
| **13-union-legislature.html** | Parliament | *Completed at commit 8b9db12* | $524 + 19 = 543$, $3 + 1 + 4 = 8$ | D-77 permanently aligned |
| **14-state-executive.html** | Governor, CM, CoM | Ordinance making, discretion | Discretionary powers list | Governor vs President powers |
| **15-state-legislature.html** | Vidhan Sabha & Parishad | Composition, Council creation | 1/3 legislative council formula | Unicameral vs Bicameral split |
| **16-supreme-court.html** | Higher Judiciary | Collegium, Jurisdictions | CJI + 33 Judges composition | Original vs Appellate flow |
| **17-high-courts.html** | State Judiciary | Writ jurisdiction (Art 226) | 226 vs 32 comparison | Subordinate courts hierarchy |
| **18-emergency.html** | National/State/Financial | Art 352, 356, 360 mechanics | Approval timelines (30/60 days), majorities | Fundamental Rights suspension grid |
| **19-centre-state-relations.html** | Legislative, Admin, Financial | List I, II, III distribution | Tax devolution sharing | Finance Commission Art 280 formula |
| **20-inter-state-relations.html** | Water Disputes, Councils | Inter-State Council Art 263 | Zonal councils composition | Inter-State river tribunals |
| **21-local-government.html** | 73rd & 74th CAA | Panchayats & Municipalities | 29 & 18 functional subjects, 1/3 women | 3-tier structure tree |
| **22-uts-tribal-areas.html** | 5th & 6th Schedules | Tribal Advisory Councils | Schedule 5 vs 6 autonomous powers | Governor vs President authority |
| **23-constitutional-bodies.html** | ECI, UPSC, CAG, Finance Comm | Tenure, removal procedure | Commission members & terms | Removal grounds comparison |
| **24-non-constitutional-bodies.html** | NITI, NHRC, CIC, CVC | Statutory composition | Term length & age limits | Executive vs Statutory origin |
| **25-regulatory-bodies.html** | CCI, TRAI, NGT | Quasi-judicial appeals | Bench strengths and appeals | Tribunal appellate channels |

---

## 3. IMPLEMENTOR 1 RETURN FORMAT & SIGNOFF DOSSIER

For each completed work package or chapter, Implementor 1 must append a dedicated markdown return file:
`polity/work/RETURN-CHAPTER-[XX]-[SLUG].md`

The return file must strictly adhere to the following template:

```markdown
# Implementor 1 Return & Forensic Sign-off: Chapter [XX] - [Title]

**Target Branch:** `arena/fee670f7-mp`  
**Commit Hash:** [Exact 7-character hash]  
**Worktree Status:** Clean (0 untracked, 0 uncommitted changes)  

### 1. The 7-Layer Quality & Verification Checklist
- [ ] Layer 1 (Fact & Source Lock): All facts verified against CAD, Constitution, Basu, Laxmikanth.
- [ ] Layer 2 (Cross-Book Coverage): Reconciled across standard treatises; state nuances added.
- [ ] Layer 3 (Pedagogy): Structured into Trigger, Mechanism, Outcome, Exam Trap. Sentences <= 45 words, stations <= 650 words.
- [ ] Layer 4 (Visuals & SVGs): Static SVGs created, viewBox declared, font >= 11px, linear text twin present, zero raster typography.
- [ ] Layer 5 (Arithmetic): Worked sums explicitly calculated and verified in prose.
- [ ] Layer 6 (Regression Gates): `run_all_gates.sh` (12/12 PASS), `print_probe.py` (0 lost), `nodash.py` (0 dashes).
- [ ] Layer 7 (Implementor Sign-off): Formally signed off below by Implementor 1.

### 2. Station-by-Station Delivery Ledger
| Station ID | Title | Visual Asset / SVG Slug | Arithmetic Sum Added | Words | Gate Status |
|---|---|---|---|---:|---|
| `sXX-1` | ... | `chXX-plate-slug.svg` | $A + B = C$ | 520 | PASS |

### 3. Open Doubts, Factual Inquiries & Architectural Feedback
- **Doubt / Question 1:** [Detail exact ambiguity, file, and line]
  - *Proposed Implementor Approach:* [How Implementor intends to solve it]
  - *Requested Chief / Auditor 1 Ruling:* [Exact decision needed]

### 4. Implementor Sign-off Declaration
"I, Implementor 1, certify that the delivered stations have been verified through all 7 testing layers, pass all regression suites with exit code 0, contain zero em/en dashes, and are ready for Auditor 1 forensic inspection."
```

---

## 4. IMMEDIATE WORK ORDER

1. **Step 1:** Implementor 1 inspects the remaining visual queue starting with **Batch 1 (Chapters 01b to 03c)** and **Batch 2 (Chapters 05 to 08c)**.
2. **Step 2:** Generate static SVGs matching the visual blueprints in `STATIC-VISUAL-BLUEPRINTS-121-01.md`.
3. **Step 3:** Run all local gates (`run_all_gates.sh --no-write`, `print_probe.py`, `nodash.py`).
4. **Step 4:** Deliver one atomic commit per chapter package, commit the return dossier, and push strictly to `origin/arena/fee670f7-mp`.
5. **Step 5:** Notify Project Lead and Auditor 1 for review.

