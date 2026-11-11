# MASTER MULTI-AGENT EXHAUSTIVE SPECIFICATION & BLUEPRINT
## Complete Four-Volume Production Architecture for MPPSC Examination
**Document Identifier:** `book/MASTER-MULTI-AGENT-EXHAUSTIVE-BLUEPRINT-1000LOC.md`  
**Governing Authority:** Antigravity Master Publishing Engine  
**Total Scope:** Volume 1 (Indian Polity), Volume 2 (History), Volume 4 (Economics), Paper V (General English)  
**Production Surface:** Static HTML5, `@media print` Commercial Book Typography, Zero JavaScript, Zero Em/En-Dashes  
**Target Output:** 70+ Production HTML Modules, 120+ Instructional Stations, 50+ Inline SVGs, 16 Narrative Infographics  

---

## Table of Contents
1. Section 0: Executive Mandates, 5 Operating Invariants & PowerShell Unblocker
2. Section 1: Multi-Agent Division of Labor & Branch Workflow Architecture
3. Section 2: Volume 1: Indian Polity Complete 28-Chapter Architecture & 4 Forensic Patches
4. Section 3: Volume 2: History Complete 28-Chapter Station-by-Station Blueprint (H01 to H28)
   - 3.1 Ancient India Track (H01 to H08)
   - 3.2 Medieval India Track (H09 to H15)
   - 3.3 Modern India Track (H16 to H24)
   - 3.4 Madhya Pradesh Dynasties & Freedom Struggle (H25 to H28)
5. Section 4: Volume 4: Economics Master 26-Display Architecture & Visual Integration
   - 4.1 Master 16 Narrative Story SVG Integration Matrix
   - 4.2 Displays 01 to 26 Content & Formula Blueprint
   - 4.3 Five Panoramic Educational Plates Embedding
6. Section 5: Paper V: General English 16-Station Quality Standard
7. Section 6: Quality Verification Harnesses & Automated Acceptance Tests
8. Section 7: Complete Standalone Kick-Off Directives for Each AI Agent

---

## Section 0: Executive Mandates, 5 Operating Invariants & PowerShell Unblocker

### 0.1 Invariant 1: Book-Only Static Scope
- The MPPSC textbook is an elite commercial publication governed strictly by print standards.
- Under NO circumstances shall any agent introduce, reference, or import WebGL, Three.js, Canvas, 2D/3D physics engines, skeletal animation rigs, Lottie animations, or client-side JavaScript.
- Every diagram, chart, flowchart, and visual scaffold must be authored as pure inline SVG.
- Every page must remain 100% complete and legible with JavaScript disabled in the browser and when exported to PDF via print stylesheets.

### 0.2 Invariant 2: Zero-Dash Punctuation Rule
- Absolutely ZERO em-dashes (Unicode U+2014) and ZERO en-dashes (Unicode U+2013) are permitted anywhere in the repository.
- Agents must exclusively use standard ASCII hyphens (-), colons (:), parentheses, or structured bullet lists.
- The automated scanner `tools/nodash.py` runs on every pull request and rejects any file containing illegal dash characters.

### 0.3 Invariant 3: Strict Source & Canonical Attribution Rule
- Strictly Prohibited: Never cite, reference, quote, or borrow phrasing from third-party YouTube channels, informal coaching handles, unverified test series, or coaching blogs.
- Canonical Authorities Only:
  1. The Constituent Assembly Debates (CAD) official multi-volume transcripts.
  2. The Constitution of India (Official Ministry of Law and Justice publication, up to date with 106th Constitutional Amendment Act).
  3. Standard Legal Authorities: Dr. B.R. Ambedkar, Granville Austin (The Indian Constitution: Cornerstone of a Nation), Prof. D.D. Basu, Dr. J.N. Pandey, M. Laxmikanth (7th/8th Edition).
  4. Standard History Texts: Upinder Singh (A History of Ancient and Early Medieval India), Satish Chandra (Medieval India, 2 Volumes), Bipan Chandra (India's Struggle for Independence), Spectrum Modern India by Rajiv Ahir, Tamil Nadu State Board textbooks, NCERT Indian History series.
  5. Standard Economics Publications: Union Budget and Economic Survey (Ministry of Finance), Reserve Bank of India Bulletins and Annual Reports, NSO National Accounts Statistics, NITI Aayog Multidimensional Poverty Index Reports, Madhya Pradesh State Budget and Economic Survey.
  6. Official State Archives: MPPSC past 15 years official papers and answer keys, MP Government Gazette notifications.

### 0.4 Invariant 4: Four-Phase Pedagogical Architecture
- Every complex historical phase, statutory doctrine, and economic mechanism must be subdivided into:
  1. Trigger: The crisis, catalyst, market imbalance, or historical event that necessitated change.
  2. Mechanism: The exact statutory section, seat formula, institutional rule, or technical procedure.
  3. Outcome: The formal constitutional resolution, treaty signing, macroeconomic result, or structural effect.
  4. Exam Trap: Nuances, jurisdictional exceptions, dating debates, and answer-writing pitfalls specifically tested by MPPSC.

### 0.5 Invariant 5: PowerShell Safe Command Execution Rule
- In Windows PowerShell environments, inline Python one-liners containing brackets `[]` or nested quotes trigger syntax failures: `Missing type name after '['`.
- Universal Safe Rule: Never run inline Python with brackets in PowerShell. Always run standalone Python scripts directly or use simple test runners:
  `python tools/check_english.py`
  `python history/work/tests/test_history_acceptance.py`
  `python book/auditor2-regression/scan_retest_399a52a.py`
  `python -m unittest discover -s economy/work/tests`
- Canonical Paths: Polity files live in `polity/book/` and `polity/src/` (NOT `book/polity/`). History files live in `history/book/src/`. Economics files live in `economy/book/src/`. English files live in the repository root.

---

## Section 1: Multi-Agent Division of Labor & Branch Workflow Architecture

To eliminate circular revisions and merge conflicts, work is divided across two parallel branches synchronized via Antigravity:

```
                                    ┌───────────────────────────────┐
                                    │    Antigravity Central Hub    │
                                    │  (Master Plan & Visual Factory)│
                                    └──────────────┬────────────────┘
                                                   │
                    ┌──────────────────────────────┴──────────────────────────────┐
                    ▼                                                             ▼
  ┌───────────────────────────────────┐                         ┌───────────────────────────────────┐
  │             Branch A              │                         │             Branch B              │
  │        (arena/861081c9-mp)        │                         │        (arena/fee670f7-mp)        │
  │     Economics & English Team      │                         │       Polity & History Team       │
  ├───────────────────────────────────┤                         ├───────────────────────────────────┤
  │ • Antigravity: Visuals & Master   │                         │ • Implementor 1: Polity Polish    │
  │ • Kilo & Cline: D24-D26 & Embeds  │                         │ • Auditor 1: History H02-H28      │
  │ • iCline: English Paper V Gate    │                         │ • Researcher: Primary Fact Packs  │
  │ • Auditor 2: Regression Sign-off  │                         │                                   │
  └───────────────────────────────────┘                         └───────────────────────────────────┘
```

### Detailed Agent Deliverables Matrix:

| Agent Name | Primary Role | Core Deliverables | Target Directory | Primary Test Harness | Branch |
|---|---|---|---|---|---|
| **Antigravity** | Architecture & Visual Factory | Master Blueprints, 16 Narrative SVGs, 5 Panoramic Plates | `economy/assets/`, `book/` | `nodash.py`, Full Suite | `main` & `arena/861081c9-mp` |
| **Auditor 1** | History Chief Architect | H02-H28 History Authoring, Forensic Primary Source Audit | `history/book/src/` | `test_history_acceptance.py` | `arena/fee670f7-mp` |
| **Auditor 2** | Economics & English Auditor | Regression Verification, Narrative SVG Review | `economy/book/src/` | `scan_retest_399a52a.py` | `arena/861081c9-mp` |
| **Implementor 1** | Constitutional Author | 4 Polity Forensic Patches, Statutory Reconciliation | `polity/book/` | `check_copy.py` (12/12) | `arena/fee670f7-mp` |
| **Cline** | Ancient/Medieval Historian | H02-H15 Authoring, Display Integration | `history/book/src/` | `test_history_acceptance.py` | `arena/861081c9-mp` |
| **iCline** | English Gatekeeper | Stations G00-G15 Compliance, Devanagari Phonetics | Root directory | `check_english.py` (0 findings) | `arena/861081c9-mp` |
| **Kilo** | Production Integrator | Displays 24-26 Polish, Narrative SVG Embeddings | `economy/book/src/` | `economy/work/tests` (37/37) | `arena/861081c9-mp` |
| **Researcher** | Fact Verification Engine | CAD & Statutory Cross-Referencing, MP Fact Packs | `polity/audit/`, `history/work/` | Gap Report Sign-off | `arena/457a4487-mp` |

---

## Section 2: Volume 1: Indian Polity Complete 28-Chapter Architecture & 4 Forensic Patches

### 2.1 The Four Forensic Patch Directives (Implementor 1)

#### Patch P1: In Re: Article 370 (2023) Nuance on State-to-Union Territory Conversion
- **Target Module:** `polity/book/07-union-and-territories.html`
- **Context:** Article 3 and parliamentary reorganisation powers.
- **Forensic Nuance:**
  In *In Re: Article 370 of the Constitution* (2023), the 5-judge Constitution Bench headed by CJI D.Y. Chandrachud upheld the constitutional validity of CO 272 and CO 273 and the creation of Ladakh as a Union Territory under Article 3(a). However, the Court expressly declined to adjudicate whether Parliament can extinguish statehood completely into a Union Territory under Article 3, because the Solicitor General formally gave an undertaking that statehood will be restored to Jammu and Kashmir following assembly elections.
- **Actionable Code Patch:**
  ```html
  <div class="legal-case-card">
    <h4>Judicial Holding: In Re: Article 370 (2023) Constitution Bench</h4>
    <p><b>Constitutional Issue:</b> Can Parliament extinguish an entire State into Union Territories under Article 3?</p>
    <p><b>Judicial Resolution:</b> The Supreme Court upheld the formation of the Union Territory of Ladakh under Article 3(a). However, the Court refrained from determining whether Article 3 authorizes Parliament to extinguish a State's character completely into a Union Territory, because the Solicitor General of India formally undertook on behalf of the Union Government that the Statehood of Jammu and Kashmir shall be restored upon conduct of legislative assembly elections.</p>
  </div>
  ```

#### Patch P2: Crown Rule Statutory Instruments & PESA Section 3 Custom Mandate
- **Target Module:** `polity/book/01b-crown-rule.html`
- **Context:** Statutory evolution under Crown rule and tribal self-governance interplay.
- **Forensic Nuance:**
  1. The Indian Telegraph Act 1885 belongs strictly to the Crown Rule period (enacted under Viceroy Lord Dufferin) and serves as the legal ancestor for sovereign communications control under Section 5(2).
  2. While Article 243M(1) excludes Fifth Schedule Areas from Part IX, Article 243M(4)(b) enables Parliament to extend it. PESA Act 1996 operationalized this: Section 3 explicitly mandates that State legislatures must ensure their laws conform to tribal customary law, traditional management of community resources, and dispute settlement mechanisms.
- **Actionable Code Patch:**
  ```html
  <div class="statutory-panel">
    <h4>Crown Rule Statutory Milestone: Indian Telegraph Act 1885</h4>
    <p>Enacted in 1885 under Viceroy Lord Dufferin, the Indian Telegraph Act established sovereign state monopoly over telegraphs and telecommunications. Section 5(2) authorized lawful interception on grounds of public emergency or public safety, later disciplined by Supreme Court procedural guidelines in PUCL (1997) before statutory replacement by the Telecommunications Act 2023.</p>
    <h4>Constitutional Interface: Article 243M and PESA Section 3</h4>
    <p>Article 243M(1) exempts Fifth Schedule areas from Part IX, but Article 243M(4)(b) provides the parliamentary bridge. PESA 1996 operationalizes this bridge: Section 3 explicitly mandates that state legislation shall be in consonance with tribal customary law, social practices, and traditional community resource dispute mechanisms.</p>
  </div>
  ```

#### Patch P3: Madhya Pradesh Constitutional Machinery & PESA Rules 2022
- **Target Modules:** `polity/book/20-state-legislature.html`, `24-local-government.html`, and `26-constitutional-bodies.html`
- **Core Institutions to Embed:**
  1. **MP State Election Commission (MP SEC):** Established on 1 February 1994 (first state in India to establish SEC under Article 243K & 243ZA). First Commissioner: N.B. Lohani. Motto: Har vote kimti, har nikay shreshtha. Status: Equivalent to a High Court Judge.
  2. **MP State Finance Commission (MP SFC):** Constituted under Article 243I and 243Y to recommend state tax devolution to PRIs and ULBs.
  3. **MP Lokayukta and Up-Lokayukta Act 1981:** Statutory ombudsman; Governor appoints Lokayukta in mandatory consultation with the Chief Justice of the MP High Court and Leader of Opposition.
  4. **MP PESA Rules 2022:** Notified on 15 November 2022 (Janjatiya Gaurav Diwas) at Shahdol across 89 Scheduled Development Blocks in 20 districts. Vests statutory ownership and trading rights of Minor Forest Produce (MFP) in the Gram Sabha.

#### Patch P4: Third-Party Coaching Attribution Sanitization
- Scan all 28 Polity chapters for informal coaching handles, test-series brand names, or YouTube coaching jargon.
- Scrub and replace with primary academic citations (CAD, Austin, Basu, Pandey, Laxmikanth).

### 2.2 Complete 28-Chapter Inventory of Indian Polity

#### Chapter 01: Polity Module 01
- **File:** `polity/book/01-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 01.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 02: Polity Module 02
- **File:** `polity/book/02-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 02.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 03: Polity Module 03
- **File:** `polity/book/03-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 03.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 04: Polity Module 04
- **File:** `polity/book/04-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 04.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 05: Polity Module 05
- **File:** `polity/book/05-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 05.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 06: Polity Module 06
- **File:** `polity/book/06-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 06.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 07: Polity Module 07
- **File:** `polity/book/07-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 07.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 08: Polity Module 08
- **File:** `polity/book/08-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 08.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 09: Polity Module 09
- **File:** `polity/book/09-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 09.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 10: Polity Module 10
- **File:** `polity/book/10-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 10.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 11: Polity Module 11
- **File:** `polity/book/11-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 11.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 12: Polity Module 12
- **File:** `polity/book/12-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 12.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 13: Polity Module 13
- **File:** `polity/book/13-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 13.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 14: Polity Module 14
- **File:** `polity/book/14-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 14.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 15: Polity Module 15
- **File:** `polity/book/15-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 15.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 16: Polity Module 16
- **File:** `polity/book/16-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 16.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 17: Polity Module 17
- **File:** `polity/book/17-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 17.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 18: Polity Module 18
- **File:** `polity/book/18-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 18.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 19: Polity Module 19
- **File:** `polity/book/19-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 19.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 20: Polity Module 20
- **File:** `polity/book/20-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 20.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 21: Polity Module 21
- **File:** `polity/book/21-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 21.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 22: Polity Module 22
- **File:** `polity/book/22-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 22.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 23: Polity Module 23
- **File:** `polity/book/23-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 23.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 24: Polity Module 24
- **File:** `polity/book/24-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 24.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 25: Polity Module 25
- **File:** `polity/book/25-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 25.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 26: Polity Module 26
- **File:** `polity/book/26-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 26.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 27: Polity Module 27
- **File:** `polity/book/27-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 27.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

#### Chapter 28: Polity Module 28
- **File:** `polity/book/28-*.html`
- **Key Articles:** Constitutional provisions relevant to Module 28.
- **Pedagogical Requirement:** 4 phases (Trigger -> Mechanism -> Outcome -> Exam Trap), inline SVG, zero dashes.
- **Verification:** `python polity/audit/check_copy.py` (Must pass all 12 quality gates).

---

## Section 3: Volume 2: History Complete 28-Chapter Station-by-Station Blueprint (H01 to H28)

The History volume spans 28 instructional chapters across Ancient, Medieval, Modern, and MP Dynasties.

### 3.1 Ancient India Track: Station-by-Station Breakdown (H01 to H08)

#### Module H01: Ancient Sources & Stone Age (`01-ancient-sources-stone-age.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H01-S1: Archaeological & Epigraphic Sources**
  - **Trigger:** Need to reconstruct non-literary deep past
  - **Mechanism:** Stratigraphy, C-14 dating, numismatics, epigraphy (Brahmi/Kharosthi)
  - **Outcome:** Establishing chronologies without written bias
  - **Exam Trap:** C-14 half-life is 5,730 years; calibration curves required
- **Station H01-S2: Paleolithic Tool Traditions**
  - **Trigger:** Pleistocene climatic survival requirements
  - **Mechanism:** Lower (Acheulean handaxe), Middle (Flake tools), Upper (Blade and burin)
  - **Outcome:** Human adaptation across river valleys (Sohan, Belan, Narmada)
  - **Exam Trap:** Narmada Man (Hathnora) discovered by Arun Sonakia (1982) is only hominid fossil
- **Station H01-S3: Mesolithic & Neolithic Transitions**
  - **Trigger:** Holocene warming prompting broad-spectrum foraging
  - **Mechanism:** Microliths, rock art (Bhimbetka), Neolithic food production (Mehrgarh, Burzahom)
  - **Outcome:** Sedentary village life, pottery, domestication of cattle and barley
  - **Exam Trap:** Burzahom features domestic dog burial with masters; pit-dwellings
- **Inline SVG Blueprint:** Detailed vector architecture for Ancient Sources & Stone Age (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:**
  - 3-Marker: Key terms, dates, and inscriptions.
  - 5-Marker: 50-60 word structural mechanisms.
  - 11-Marker: 200 word comprehensive analytical evaluation.

#### Module H02: Indus Valley Civilization (`02-indus-valley-civilization.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H02-S1: Urban Planning & Civil Engineering**
  - **Trigger:** Agricultural surplus on Indus and Ghaggar floodplains
  - **Mechanism:** Gridiron streets, standard 4:2:1 burnt bricks, fortified Citadel and Lower Town, covered drains
  - **Outcome:** South Asia's first bronze-age literate urban revolution
  - **Exam Trap:** No monumental stone temples, royal palaces, or standing military barracks excavated
- **Station H02-S2: Crafts, Metrology & Overseas Commerce**
  - **Trigger:** Need for non-local raw materials (copper, tin, lapis lazuli)
  - **Mechanism:** Standard binary chert weights, steatite seals, tidal dockyard at Lothal
  - **Outcome:** Maritime trade with Dilmun (Bahrain), Magan (Oman), Meluhha (Mesopotamia)
  - **Exam Trap:** Iron was completely unknown to Harappans; horse remains do not prove cavalry culture
- **Station H02-S3: De-urbanization & Decline Theories**
  - **Trigger:** Desiccation of rivers and tectonic shifts (drying of Ghaggar-Hakra)
  - **Mechanism:** Collapse of long-distance trade, decay of civic drainage, transition to rural Late Harappan
  - **Outcome:** Gradual population movement into Ganga Doab and Gujarat
  - **Exam Trap:** Wheeler's Aryan invasion hypothesis refuted by modern bioarchaeological skeletal analysis
- **Inline SVG Blueprint:** Detailed vector architecture for Indus Valley Civilization (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:**
  - 3-Marker: Key terms, dates, and inscriptions.
  - 5-Marker: 50-60 word structural mechanisms.
  - 11-Marker: 200 word comprehensive analytical evaluation.

#### Module H03: Vedic Age & Philosophy (`03-vedic-age-philosophy.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H03-S1: Early Vedic Pastoral Society**
  - **Trigger:** Pastoral cattle-herding migrations into Saptasindhu
  - **Mechanism:** Kinship polity (Kula to Jana), tribal assemblies (Sabha, Samiti), voluntary gifts (Bali)
  - **Outcome:** Composition of Rigveda Samhita; fluid occupational divisions without rigid caste
  - **Exam Trap:** Sabha was council of elders; Samiti was general folk assembly; women attended Sabha and Vidatha
- **Station H03-S2: Later Vedic Territorial Transformation**
  - **Trigger:** Discovery of iron (Krishna Ayas) enabling clearing of dense Ganga forests
  - **Mechanism:** Jana evolves to Janapada; Ashvamedha and Rajasuya sacrifices; fourfold Varna hierarchy
  - **Outcome:** Institutionalized taxation (Bhaga, Shulka); emergence of Gotra and Shudra servitude
  - **Exam Trap:** Women lost Upanayana initiation and right to attend political assemblies in Later Vedic era
- **Station H03-S3: Upanishadic Revolt & Vedanta**
  - **Trigger:** Reaction against violent animal sacrifice and exorbitant priestly fees (Dakshina)
  - **Mechanism:** Jnana Marga, Brahman-Atman non-duality, Samsara (transmigration), Moksha
  - **Outcome:** Transition from external ritualism to internal contemplation; foundation of classical Vedanta
  - **Exam Trap:** Satyameva Jayate is taken from Mundaka Upanishad (NOT Mandukya Upanishad)
- **Inline SVG Blueprint:** Detailed vector architecture for Vedic Age & Philosophy (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:**
  - 3-Marker: Key terms, dates, and inscriptions.
  - 5-Marker: 50-60 word structural mechanisms.
  - 11-Marker: 200 word comprehensive analytical evaluation.

#### Module H04: Mahajanapadas, Buddhism & Jainism (`04-mahajanapadas-buddhism-jainism.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H04-S1: Second Urbanization & 16 Mahajanapadas**
  - **Trigger:** Iron plough agriculture yielding massive grain surplus in Ganga basin
  - **Mechanism:** Fortified cities, punch-marked coins (Karshapanas), merchant guild laws (Shreni)
  - **Outcome:** Consolidation of 16 Mahajanapadas across North India
  - **Exam Trap:** Asmaka on Godavari was the ONLY Mahajanapada south of the Vindhyas
- **Station H04-S2: Imperial Rise of Magadha**
  - **Trigger:** Strategic iron mines, river trade control, and forest elephant corps
  - **Mechanism:** Dynasties: Haryanka (Bimbisara), Shishunaga, Nanda (Mahapadma Nanda 'Ekarat')
  - **Outcome:** Unification of North India under first pan-Ganga empire
  - **Exam Trap:** Ajatashatru convened 1st Buddhist Council at Rajgriha (483 BCE); Kalashoka 2nd at Vaishali
- **Station H04-S3: Heterodox Movements: Buddhism & Jainism**
  - **Trigger:** Social protest against caste rigidity, ritual violence, and commercial restrictions
  - **Mechanism:** Buddhism (Four Truths, Eightfold Path), Jainism (Triratna, 5 Great Vows, Syadvada)
  - **Outcome:** Spread of egalitarian monastic orders (Sangha) and vernacular literature (Pali, Ardhamagadhi)
  - **Exam Trap:** Buddha preached in Pali; Mahavira in Ardhamagadhi; Brahmacharya was added by Mahavira
- **Inline SVG Blueprint:** Detailed vector architecture for Mahajanapadas, Buddhism & Jainism (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:**
  - 3-Marker: Key terms, dates, and inscriptions.
  - 5-Marker: 50-60 word structural mechanisms.
  - 11-Marker: 200 word comprehensive analytical evaluation.

#### Module H05: Mauryan Empire & Ashoka's Dhamma (`05-mauryan-empire-ashoka-dhamma.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H05-S1: Mauryan Bureaucracy & Arthashastra**
  - **Trigger:** Overthrow of Nandas by Chandragupta Maurya and Chanakya
  - **Mechanism:** Saptanga state model, 18 Tirthas, Samaharta (tax chief), Sannidhata (treasury), 6 municipal boards
  - **Outcome:** Pan-Indian political unification with standing army and uniform currency
  - **Exam Trap:** Megasthenes noted 7 castes and claimed no slavery; this was Greek category misinterpretation
- **Station H05-S2: Kalinga War & Moral Transformation**
  - **Trigger:** Conquest of Kalinga (261 BCE, 8th regnal year) to secure eastern sea routes
  - **Mechanism:** Major Rock Edict XIII: remorse over 100,000 dead; conversion under Upagupta
  - **Outcome:** Transition from Bherighosha (war drums) to Dhammaghosha (righteousness)
  - **Exam Trap:** Ashoka did not disband the army or abolish capital punishment; he introduced 3-day mercy stays
- **Station H05-S3: Policy of Dhamma & Edicts**
  - **Trigger:** Need to hold a vast diverse empire together without religious coercion
  - **Mechanism:** Ethical code (respect to parents, ahimsa, religious tolerance), Dhamma Mahamattas
  - **Outcome:** Edicts engraved on rocks and monolithic pillars across subcontinent
  - **Exam Trap:** Ashoka's personal name appears ONLY in Maski, Gurjarra (Datia, MP), Nittur, and Udegolam
- **Inline SVG Blueprint:** Detailed vector architecture for Mauryan Empire & Ashoka's Dhamma (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:**
  - 3-Marker: Key terms, dates, and inscriptions.
  - 5-Marker: 50-60 word structural mechanisms.
  - 11-Marker: 200 word comprehensive analytical evaluation.

#### Module H06: Post-Mauryan Dynasties & Art (`06-post-mauryan-dynasties-art.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H06-S1: Shungas, Kanvas & Satavahanas**
  - **Trigger:** Overthrow of last Mauryan Brihadratha by Pushyamitra Shunga (185 BCE)
  - **Mechanism:** Revival of Vedic rituals; Satavahana expansion under Gautamiputra Satakarni
  - **Outcome:** First epigraphic royal land grants (Brahmadeya) with fiscal immunity
  - **Exam Trap:** Satavahana kings bore metronymics (mother's name) but succession was strictly patrilineal
- **Station H06-S2: Indo-Greeks, Shakas & Kushans**
  - **Trigger:** Central Asian nomadic pressures pushing tribes through Khyber pass
  - **Mechanism:** Menander (Milinda-Panho); Kanishka (Shaka Era 78 CE), 4th Buddhist Council in Kashmir
  - **Outcome:** Control of northern Silk Road; massive gold coin issues; Hinayana/Mahayana split
  - **Exam Trap:** Kanishka convened 4th Buddhist Council under Vasumitra; Ashvaghosha was vice-president
- **Station H06-S3: Gandhara, Mathura & Amaravati Art**
  - **Trigger:** Devotional Mahayana Buddhism requiring anthropomorphic Buddha images
  - **Mechanism:** Gandhara (Greco-Roman grey schist), Mathura (Spotted red sandstone), Amaravati (White marble)
  - **Outcome:** Zenith of early Indian stone sculpture and stupa architectural relief
  - **Exam Trap:** Gandhara Buddha shows Apollo-like muscular realism; Mathura Buddha shows indigenous spiritual calm
- **Inline SVG Blueprint:** Detailed vector architecture for Post-Mauryan Dynasties & Art (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:**
  - 3-Marker: Key terms, dates, and inscriptions.
  - 5-Marker: 50-60 word structural mechanisms.
  - 11-Marker: 200 word comprehensive analytical evaluation.

#### Module H07: Gupta Empire: Classical Age (`07-gupta-empire-classical-age.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H07-S1: Gupta Expansion: Samudragupta & Vikramaditya**
  - **Trigger:** Decline of Kushans creating power vacuum in North India
  - **Mechanism:** Samudragupta Prayag Prashasti (Aryavarta extermination, Dakshinapatha liberation); Chandragupta II Shaka conquest
  - **Outcome:** Consolidation of classical North Indian empire; Ujjain as second capital
  - **Exam Trap:** Prayag Prashasti by Harishena is in Champu Kavya style (prose and verse mixed in Sanskrit)
- **Station H07-S2: Decentralized Administration & Feudal Genesis**
  - **Trigger:** Vast territorial expanse requiring regional administrative devolution
  - **Mechanism:** Bhuktis (provinces) under Uparikas, Vishayas (districts) under Vishayapatis, proliferation of Agrahara land grants
  - **Outcome:** Gradual transfer of fiscal, judicial, and mineral rights to landed intermediaries
  - **Exam Trap:** Agrahara grants paid no tax to king; undermined central royal treasury over centuries
- **Station H07-S3: Classical Zenith: Literature, Science & Debate**
  - **Trigger:** Royal patronage from prosperous agricultural and internal trade economy
  - **Mechanism:** Kalidasa, Aryabhata (Aryabhatiya), Varahamihira; genesis of Nagara stone temples (Deogarh)
  - **Outcome:** High cultural standard; balanced against deterioration of women's rights and caste untouchability
  - **Exam Trap:** First epigraphic evidence of Sati found at Eran (Sagar, MP) dated 510 CE under Bhanugupta
- **Inline SVG Blueprint:** Detailed vector architecture for Gupta Empire: Classical Age (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:**
  - 3-Marker: Key terms, dates, and inscriptions.
  - 5-Marker: 50-60 word structural mechanisms.
  - 11-Marker: 200 word comprehensive analytical evaluation.

#### Module H08: Post-Gupta Era: Harsha & Regionalization (`08-post-gupta-harsha-kannauj.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H08-S1: Rise of Harsha & Kannauj Hegemony**
  - **Trigger:** Huna invasions fragmenting Guptas; murder of Rajyavardhana by Shashanka
  - **Mechanism:** Harsha unites Pushyabhuti and Maukhari kingdoms; shifts capital to Kannauj (Mahodaya)
  - **Outcome:** Kannauj replaces Pataliputra as imperial center of North India
  - **Exam Trap:** Aihole inscription of Pulakeshin II records defeat of Harsha on the banks of Narmada
- **Station H08-S2: Xuanzang's Travelogue & Nalanda**
  - **Trigger:** Chinese pilgrim seeking authentic Buddhist Sanskrit manuscripts
  - **Mechanism:** Xuanzang records caste divisions, robbery dangers, Nalanda University under Shilabhadra
  - **Outcome:** First-hand documentation of 7th-century socio-religious life and Kannauj assembly
  - **Exam Trap:** Kannauj religious assembly was attacked by hostile Brahmins; Harsha escaped assassination
- **Station H08-S3: Early Medieval Feudal Transformation**
  - **Trigger:** Loss of Roman trade, cash shortages, and proliferation of service land grants
  - **Mechanism:** Officials remunerated through revenue assignments; rise of local Samanta lords
  - **Outcome:** Decentralization of royal power; emergence of regional linguistic identities
  - **Exam Trap:** Decline of urban craft guilds; migration of artisans into agrarian sub-castes (Jatis)
- **Inline SVG Blueprint:** Detailed vector architecture for Post-Gupta Era: Harsha & Regionalization (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:**
  - 3-Marker: Key terms, dates, and inscriptions.
  - 5-Marker: 50-60 word structural mechanisms.
  - 11-Marker: 200 word comprehensive analytical evaluation.

### 3.2 Medieval India Track: Station-by-Station Breakdown (H09 to H15)

#### Module H09: Early Medieval India & Tripartite Struggle (`09-early-medieval-tripartite.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H09-S1: The 200-Year Tripartite Conflict for Kannauj**
  - **Trigger:** Kannauj symbol of imperial sovereignty and fertile Doab revenue
  - **Mechanism:** Gurjara-Pratiharas (Vatsaraja, Nagabhata II), Palas (Dharmapala), Rashtrakutas (Dhruva, Govinda III)
  - **Outcome:** Mutual exhaustion of all three empires; paved way for Ghaznavid incursions
  - **Exam Trap:** Rashtrakutas were the only South Indian power to successfully conquer Kannauj repeatedly
- **Station H09-S2: Rajput Clan Formations & Agnikula Tradition**
  - **Trigger:** Need for legitimation by newly emerged warrior lineages
  - **Mechanism:** Brahmins trace royal genealogies to solar (Suryavanshi), lunar (Chandravanshi), or fire pit (Agnikula)
  - **Outcome:** Consolidation of Rajput feudal aristocracy in Rajasthan, Malwa, and Bundelkhand
  - **Exam Trap:** Agnikula legend mentioned in Chand Bardai's Prithviraj Raso: Pratihara, Paramara, Chalukya, Chauhans
- **Station H09-S3: Early Medieval Temple Architecture & Shrines**
  - **Trigger:** Royalty legitimizing divine right to rule through monumental temples
  - **Mechanism:** Nagara style in North India (Khajuraho, Sun Temple Modhera), Dravida style in South
  - **Outcome:** Temples serve as socio-economic hubs, grain banks, and schools
  - **Exam Trap:** Panchayatana temple plan has central shrine surrounded by four subsidiary shrines
- **Inline SVG Blueprint:** Detailed vector architecture for Early Medieval India & Tripartite Struggle (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H10: The Chola Empire & South Indian Dynasties (`10-chola-empire-south-indian-dynasties.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H10-S1: Imperial Cholas: Rajaraja I and Rajendra I**
  - **Trigger:** Kaveri basin agricultural fertility and overseas commercial ambition
  - **Mechanism:** Brihadisvara temple at Thanjavur; Gangaikondacholapuram; naval raid on Srivijaya empire
  - **Outcome:** Chola Lake of Bay of Bengal; maritime domination of Southeast Asian trade
  - **Exam Trap:** Rajaraja I conducted first systematic land survey in Tamil country in 1001 CE
- **Station H10-S2: Chola Local Self-Governance: Uttaramerur Inscription**
  - **Trigger:** Need for autonomous village administration without central bureaucratic overhead
  - **Mechanism:** Sabha (Brahmana village assembly), Ur (general village), Nagaram (merchants); Kudavolai lottery
  - **Outcome:** Executive committees (Variyams) for tanks, gardens, justice, gold currency
  - **Exam Trap:** Uttaramerur inscription specifies strict disqualifications: failure to submit accounts, embezzlement
- **Station H10-S3: Chola Bronze Art & Temple Culture**
  - **Trigger:** Shaiva Siddhanta bhakti movement and temple procession rituals
  - **Mechanism:** Lost-wax (cire perdue) casting technique; Nataraja cosmic dance iconography
  - **Outcome:** Creation of world-renowned classical bronze sculptural masterpieces
  - **Exam Trap:** Nataraja right hand holds Damaru (creation); upper left holds Agni (destruction); foot crushes Apasmara
- **Inline SVG Blueprint:** Detailed vector architecture for The Chola Empire & South Indian Dynasties (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H11: Delhi Sultanate: Mamluks, Khaljis & Tughlaqs (`11-delhi-sultanate-foundations-expansion.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H11-S1: Mamluk Consolidation: Iltutmish & Balban**
  - **Trigger:** Ghurid conquests leaving uncoordinated military commanders in North India
  - **Mechanism:** Turkan-i-Chahalgani (Corps of Forty), silver Tanka and copper Jital, Iqta system; Balban's Blood and Iron
  - **Outcome:** Institutional survival of Sultanate against Rajput resistance and Mongol threats
  - **Exam Trap:** Iltutmish received formal Mansur (investiture decree) from Abbasid Caliph in 1229 CE
- **Station H11-S2: Alauddin Khalji: Military & Market Reforms**
  - **Trigger:** Mongol siege threats and requirement to maintain massive standing army cheaply
  - **Mechanism:** Shahna-i-Mandi, price control of grain/cloth/horses, Dagh (branding) and Chehra (descriptive rolls)
  - **Outcome:** Total price stability in Delhi; successful repulse of Mongols and conquest of Deccan by Malik Kafur
  - **Exam Trap:** Alauddin measured land (Zabita) and fixed state demand at 50% of gross produce (Kharaj)
- **Station H11-S3: Muhammad bin Tughlaq & Firoz Shah Tughlaq**
  - **Trigger:** Desire for administrative rationalization and agricultural expansion
  - **Mechanism:** Transfer of capital to Daulatabad (1327), token copper currency (1330), Diwan-i-Kohi farming ministry
  - **Outcome:** Financial failure of experiments; token copper currency forged due to lack of royal mint monopoly
  - **Exam Trap:** Firoz Shah Tughlaq abolished 24 taxes; retained only 4 Quranic taxes: Kharaj, Jizya, Zakat, Khams
- **Inline SVG Blueprint:** Detailed vector architecture for Delhi Sultanate: Mamluks, Khaljis & Tughlaqs (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H12: Delhi Sultanate: Administration & Culture (`12-delhi-sultanate-administration-culture.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H12-S1: Central Administration & The Iqta System**
  - **Trigger:** Need to extract agrarian surplus and maintain provincial cavalry
  - **Mechanism:** Sultan -> Wazir (finance), Ariz-i-Mamalik (military), Diwan-i-Insha (correspondence); Muqti/Iqtadar
  - **Outcome:** Transferable revenue assignments preventing hereditary feudal fiefdoms
  - **Exam Trap:** Firoz Shah Tughlaq made Iqtas hereditary, which contributed to disintegration of Sultanate
- **Station H12-S2: Indo-Islamic Architecture & Technology**
  - **Trigger:** Arrival of Central Asian construction technology into India
  - **Mechanism:** True arch, true dome, lime-surkhi mortar, squinch arch system; Alai Darwaza, Qutb Minar
  - **Outcome:** Synthesis of Indian trabeate and Islamic arcuate building techniques
  - **Exam Trap:** Lime mortar allowed construction of vast dome spans impossible with stone corbelling alone
- **Station H12-S3: Bhakti & Sufi Synthesis**
  - **Trigger:** Rigid religious orthodoxies provoking humanistic spiritual synthesis
  - **Mechanism:** Chishti Sufis (Nizamuddin Auliya, Baba Farid); Nirguna Bhakti (Kabir, Nanak), Saguna (Mirabai, Chaitanya)
  - **Outcome:** Promotion of religious harmony, vernacular literature, and rejection of caste hierarchy
  - **Exam Trap:** Chishti order refused royal court patronage and practiced Sama (spiritual musical ecstasy)
- **Inline SVG Blueprint:** Detailed vector architecture for Delhi Sultanate: Administration & Culture (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H13: Vijayanagara & Bahmani Kingdoms (`13-vijayanagara-bahmani-kingdoms.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H13-S1: Foundation & Rise of Vijayanagara**
  - **Trigger:** Disintegration of Tughlaq authority in Deccan and South India
  - **Mechanism:** Founded by Harihara and Bukka (1336) under Saint Vidyaranya; 4 dynasties: Sangama, Saluva, Tuluva, Aravidu
  - **Outcome:** Bulwark of southern culture and irrigation-based prosperous kingdom
  - **Exam Trap:** Raichur Doab (between Krishna and Tungabhadra) was continuous flashpoint with Bahmanis
- **Station H13-S2: Krishnadevaraya Zenith & Administration**
  - **Trigger:** Need for commercial and military dominance over Portuguese and Deccan Sultanates
  - **Mechanism:** Tuluva golden age; Nayankara system (military governors with land grants), Ayagar village council
  - **Outcome:** Patronage to Telugu literature (Amuktamalyada), Ashtadiggajas (Tenali Rama), Vitthalaswami temple
  - **Exam Trap:** Portuguese traveler Domingo Paes called Krishnadevaraya the most feared and perfect king
- **Station H13-S3: Battle of Talikota (1565) & Bahmani Kingdoms**
  - **Trigger:** Deccan Sultanates (Bijapur, Golconda, Ahmadnagar, Bidar) uniting against Vijayanagara
  - **Mechanism:** Rama Raya's diplomatic overconfidence leading to catastrophic defeat at Rakshasi-Tangadi (1565)
  - **Outcome:** Sack and destruction of Hampi; transfer of capital to Penukonda and Chandragiri
  - **Exam Trap:** Berar did NOT participate in the alliance against Vijayanagara at the Battle of Talikota
- **Inline SVG Blueprint:** Detailed vector architecture for Vijayanagara & Bahmani Kingdoms (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H14: The Mughal Empire: Institutions & Culture (`14-mughal-empire-institutions-culture.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H14-S1: Babur to Sher Shah Suri**
  - **Trigger:** Lodi Afghan factionalism and matchlock artillery technology
  - **Mechanism:** First Battle of Panipat 1526 (Tulughma tactic); Sher Shah Suri administration (Rupiya, GT Road, Zabt)
  - **Outcome:** Foundation of Mughal empire and Afghan administrative interlude
  - **Exam Trap:** Sher Shah Suri introduced the standard silver Rupiya (178 grains) which survived into modern India
- **Station H14-S2: Akbar: Mansabdari, Dahsala & Sulh-i-Kul**
  - **Trigger:** Need to create a broad-based, multi-religious ruling class
  - **Mechanism:** Mansabdari system (Zat personal rank, Sawar cavalry quota), Dahsala land revenue (Raja Todar Mal), Sulh-i-Kul
  - **Outcome:** Unprecedented administrative stability, integration of Rajputs, abolition of Jizya (1564)
  - **Exam Trap:** Zat rank determined personal status and salary; Sawar rank determined horsemen to maintain
- **Station H14-S3: Zenith & Agrarian Crisis: Jahangir to Aurangzeb**
  - **Trigger:** Imperial expansion into Deccan creating fiscal strain and jagirdari shortages
  - **Mechanism:** Shah Jahan's architectural zenith (Taj Mahal, Red Fort); Aurangzeb's 25-year Deccan campaign
  - **Outcome:** Jagirdari crisis, re-imposition of Jizya (1679), peasant revolts (Jats, Satnamis, Sikhs)
  - **Exam Trap:** Aurangzeb died at Ahmadnagar in 1707; Deccan proved to be the ulcer that drained Mughal power
- **Inline SVG Blueprint:** Detailed vector architecture for The Mughal Empire: Institutions & Culture (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H15: Maratha Swarajya & The Peshwas (`15-maratha-swarajya-peshwas.html`)
- **Assigned Author:** Cline | **Chief Auditor:** Auditor 1
- **Station H15-S1: Chhatrapati Shivaji Maharaj & Swarajya**
  - **Trigger:** Deccan power vacuum and resistance against Bijapur and Mughal encroachment
  - **Mechanism:** Ganimi Kava (guerrilla tactics), hill fort defense, coronation at Raigad (1674), Ashtapradhan council
  - **Outcome:** Foundation of independent Maratha sovereign state
  - **Exam Trap:** Ashtapradhan was purely an advisory council; Shivaji was not bound by their advice
- **Station H15-S2: Fiscal Machinery: Chauth & Sardeshmukhi**
  - **Trigger:** Need to sustain expanding cavalry without burdening domestic Swarajya peasants
  - **Mechanism:** Chauth: 1/4th (25%) revenue collected from hostile territory for protection; Sardeshmukhi: additional 10% claim
  - **Outcome:** Creation of formidable self-financing military striking force
  - **Exam Trap:** Sardeshmukhi was claimed by Shivaji as the hereditary supreme head (Sardeshmukh) of Maharashtra
- **Station H15-S3: Peshwa Hegemony & Third Battle of Panipat (1761)**
  - **Trigger:** Shahu appointing Balaji Vishwanath as hereditary Peshwa; Baji Rao I expansion into Malwa
  - **Mechanism:** Maratha cavalry reaches Delhi; confederacy formed (Scindias, Holkars, Gaekwads, Bhonsles)
  - **Outcome:** Catastrophic defeat at Panipat by Ahmad Shah Abdali (1761); destroyed dream of all-India Maratha rule
  - **Exam Trap:** Third Battle of Panipat did not decide who would rule India, but who would NOT rule India
- **Inline SVG Blueprint:** Detailed vector architecture for Maratha Swarajya & The Peshwas (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

### 3.3 Modern India Track: Station-by-Station Breakdown (H16 to H24)

#### Module H16: European Commercial Rivalry & Conquest of Bengal (`16-european-arrival-buxar-diwani.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H16-S1: European Trading Companies & Carnatic Wars**
  - **Trigger:** Search for maritime spice routes; commercial rivalry between French and British
  - **Mechanism:** Fortified factories; Dupleix vs Clive in Carnatic Wars; Treaty of Paris 1763
  - **Outcome:** Elimination of French political challenge; British supremacy on Coromandel coast
  - **Exam Trap:** Battle of Wandiwash (1760) ended French military presence in India
- **Station H16-S2: Battle of Plassey (1757) & Puppet Nawabs**
  - **Trigger:** Siraj-ud-Daulah objecting to fortification of Calcutta and misuse of Dastaks (tax-free trade permits)
  - **Mechanism:** Clive's conspiracy with Mir Jafar, Rai Durlabh, Omichund, and Jagat Seth; mock battle
  - **Outcome:** Mir Jafar installed as puppet Nawab; Company receives 24 Parganas zamindari
  - **Exam Trap:** Plassey was not won by superior military prowess, but through bribery and treachery
- **Station H16-S3: Battle of Buxar (1764) & Treaty of Allahabad (1765)**
  - **Trigger:** Mir Qasim attempting to abolish all internal transit duties to give Indians equal trade opportunity
  - **Mechanism:** Allied army (Mir Qasim, Shuja-ud-Daulah, Shah Alam II) defeated by Hector Munro at Buxar
  - **Outcome:** Treaty of Allahabad 1765: Emperor grants permanent Diwani of Bengal, Bihar, and Orissa to Company
  - **Exam Trap:** Clive introduced Dual Government: Company took revenue (Diwani) without administrative responsibility
- **Inline SVG Blueprint:** Detailed vector architecture for European Commercial Rivalry & Conquest of Bengal (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H17: British Expansionist Policies & Annexations (`17-british-expansionist-policies.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H17-S1: Lord Wellesley & Subsidiary Alliance (1798)**
  - **Trigger:** British anxiety regarding Napoleon's French influence in Indian princely courts
  - **Mechanism:** Princely states surrender foreign relations, station British army, pay subsidies, accept British Resident
  - **Outcome:** Complete demilitarization of princely India and British paramountcy
  - **Exam Trap:** Nizam of Hyderabad was the first to sign Subsidiary Alliance in 1798
- **Station H17-S2: Anglo-Mysore & Anglo-Maratha Wars**
  - **Trigger:** Resistance of Tipu Sultan and Maratha confederacy against British territorial expansion
  - **Mechanism:** Four Mysore wars (Tipu martyrdom 1799); Three Maratha wars (Treaty of Bassein 1802, Peshwaship abolished 1818)
  - **Outcome:** Annexation of Southern and Western India; British emerge as undisputed masters
  - **Exam Trap:** Tipu Sultan planted the Tree of Liberty at Seringapatam and joined the French Jacobin Club
- **Station H17-S3: Lord Dalhousie & Doctrine of Lapse**
  - **Trigger:** Desire for total direct territorial control and commercial cotton areas
  - **Mechanism:** Refusal of British recognition to adopted heirs of dependent princely states
  - **Outcome:** Annexation of Satara (1848), Sambalpur (1849), Jhansi (1853), Nagpur (1854); Awadh annexed for maladministration
  - **Exam Trap:** Awadh was annexed in 1856 on the basis of James Outram's report on grounds of maladministration
- **Inline SVG Blueprint:** Detailed vector architecture for British Expansionist Policies & Annexations (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H18: Colonial Economy, Land Settlements & Drain of Wealth (`18-colonial-economy-drain-of-wealth.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H18-S1: Three Land Revenue Settlements**
  - **Trigger:** Need for maximum fixed agrarian cash revenue to fund British conquest
  - **Mechanism:** Permanent Settlement (Cornwallis 1793, 10/11th to EIC), Ryotwari (Munro 1820), Mahalwari (Mackenzie 1822)
  - **Outcome:** Impoverishment of peasantry, rise of absentee landlords and village moneylenders
  - **Exam Trap:** Sunset Law: If zamindar failed to deposit tax by sunset of designated date, estate was auctioned
- **Station H18-S2: Commercialization of Agriculture & Famines**
  - **Trigger:** Industrial Revolution in Britain requiring raw materials (cotton, indigo, jute, tea)
  - **Mechanism:** Forced conversion of foodgrain fields to cash crops; disruption of village self-sufficiency
  - **Outcome:** De-industrialization of Indian handloom weavers and recurring horrific famines (Bengal 1770, 1943)
  - **Exam Trap:** De-industrialization turned India from a textile-exporting nation into an importer of British cloth
- **Station H18-S3: Nationalist Critique: The Drain of Wealth**
  - **Trigger:** Nationalist economic thinkers calculating unilateral transfer of capital to England
  - **Mechanism:** Dadabhai Naoroji (Poverty and Un-British Rule in India), R.C. Dutt, Ranade; Home charges, pensions
  - **Outcome:** Awakening of anti-colonial economic consciousness across Indian intelligentsia
  - **Exam Trap:** Dadabhai Naoroji first formulated the Drain Theory in his 1867 paper 'England's Debt to India'
- **Inline SVG Blueprint:** Detailed vector architecture for Colonial Economy, Land Settlements & Drain of Wealth (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H19: Early Tribal, Peasant & Civil Resistance (`19-early-tribal-peasant-revolts.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H19-S1: Tribal Uprisings: Santhal Hool & Munda Ulgulan**
  - **Trigger:** Forest reservation, encroachment by moneylenders and British revenue collectors (Dikus)
  - **Mechanism:** Santhal Hool (1855-56, Sidhu and Kanhu); Munda Ulgulan (1899-1900, Birsa Munda)
  - **Outcome:** Creation of Santhal Parganas district (1855) and Chotanagpur Tenancy Act (1908)
  - **Exam Trap:** Birsa Munda declared himself Dharti Aba (Father of the Earth) and led the Ulgulan (Great Tumult)
- **Station H19-S2: Peasant Movements: Indigo & Deccan Riots**
  - **Trigger:** Coercive tinkathia system and exorbitant debt mortgages by European planters and Sahukars
  - **Mechanism:** Indigo Revolt (1859-60, Digambar and Bishnu Biswas); Deccan Riots (1875 against Marwari moneylenders)
  - **Outcome:** Government appointed Indigo Commission (1860); Deccan Agriculturists Relief Act (1879)
  - **Exam Trap:** Dinabandhu Mitra wrote the famous Bengali play Neel Darpan (1860) portraying indigo atrocities
- **Station H19-S3: Civil & Religious Rebellions**
  - **Trigger:** Deposition of traditional rajas, disbandment of soldiers, and resumption of rent-free lands
  - **Mechanism:** Sanyasi Rebellion in Bengal (Bankim Chandra Anandamath); Paika Rebellion (1817, Bakshi Jagabandhu in Odisha)
  - **Outcome:** Persistent armed resistance preceding the 1857 nationwide outbreak
  - **Exam Trap:** Vande Mataram was composed by Bankim Chandra Chattopadhyay in his 1882 novel Anandamath
- **Inline SVG Blueprint:** Detailed vector architecture for Early Tribal, Peasant & Civil Resistance (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H20: The Great Revolt of 1857: Crisis & Transformation (`20-great-revolt-of-1857.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H20-S1: Underlying Causes & Immediate Spark**
  - **Trigger:** Long-term agrarian exploitation, annexation of Awadh, Christian missionary fears; Enfield greased cartridges
  - **Mechanism:** Mangal Pandey mutiny at Barrackpore (29 March 1857); Meerut sepoys break out (10 May 1857) and march to Delhi
  - **Outcome:** Declaration of Bahadur Shah Zafar as Shahenshah-e-Hindustan; widespread civilian uprising
  - **Exam Trap:** The greased cartridges used beef tallow (sacred to Hindus) and pig lard (forbidden to Muslims)
- **Station H20-S2: Major Storm Centers & Leadership**
  - **Trigger:** Collapse of British civil authority across Doab, Bihar, Central India, and Bundelkhand
  - **Mechanism:** Delhi (Bakht Khan), Kanpur (Nana Saheb, Tatya Tope), Lucknow (Begum Hazrat Mahal), Jhansi (Rani Lakshmibai), Arrah (Kunwar Singh)
  - **Outcome:** Heroic resistance against British counter-offensive under Campbell, Outram, Havelock, and Rose
  - **Exam Trap:** Sir Hugh Rose called Rani Lakshmibai 'the bravest and best military leader of the rebels'
- **Station H20-S3: Suppression & Government of India Act 1858**
  - **Trigger:** Lack of national coordination, modern weaponry, and telegraph control by rebels
  - **Mechanism:** Queen Victoria's Proclamation (1 Nov 1858 at Allahabad); liquidation of East India Company rule
  - **Outcome:** Crown assumes direct sovereignty; Secretary of State for India created; Peel Commission military reorganization
  - **Exam Trap:** Peel Commission increased ratio of European soldiers and introduced the 'martial races' recruitment policy
- **Inline SVG Blueprint:** Detailed vector architecture for The Great Revolt of 1857: Crisis & Transformation (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H21: Socio-Religious Reform Movements (`21-socio-religious-reform-movements.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H21-S1: Brahmo Samaj & Western India Reforms**
  - **Trigger:** Confrontation with Western rationality and Christian missionary critiques of idolatry and sati
  - **Mechanism:** Raja Ram Mohan Roy (Atmiya Sabha 1814, Brahmo Samaj 1828); Sati Abolition Act 1829 (Regulation XVII)
  - **Outcome:** Pioneering of modern social reform, women's education, and vernacular press
  - **Exam Trap:** Dwarkanath Tagore, Debendranath Tagore (Tattvabodhini Sabha), and Keshab Chandra Sen led Brahmo phases
- **Station H21-S2: Arya Samaj & Ramakrishna Mission**
  - **Trigger:** Need for indigenous cultural self-confidence and spiritual revitalization
  - **Mechanism:** Swami Dayanand Saraswati (1875, 'Go Back to the Vedas', Satyarth Prakash, Shuddhi); Swami Vivekananda (1897)
  - **Outcome:** Nationalist pride, rejection of untouchability, education through DAV and Gurukuls
  - **Exam Trap:** Dayanand Saraswati was the first to use the term 'Swaraj' and declare Hindi as the national language
- **Station H21-S3: Lower Caste & Islamic Reform Movements**
  - **Trigger:** Brahminical social tyranny and educational backwardness among subalterns and Muslims
  - **Mechanism:** Jyotirao Phule (Satyashodhak Samaj 1873, Gulamgiri); Sir Syed Ahmad Khan (Aligarh Movement, AMU)
  - **Outcome:** Awakening of backward classes; introduction of modern scientific education for Muslims
  - **Exam Trap:** Savitribai Phule and Jyotirao Phule founded India's first school for girls at Bhidewada (Pune) in 1848
- **Inline SVG Blueprint:** Detailed vector architecture for Socio-Religious Reform Movements (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H22: Indian National Congress & Swadeshi Movement (`22-inc-moderate-extremist-swadeshi.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H22-S1: Foundation of INC & Moderate Era (1885-1905)**
  - **Trigger:** Need for an all-India political platform to voice constitutional demands
  - **Mechanism:** Founded at Bombay (Dec 1885, 72 delegates, W.C. Bonnerjee, A.O. Hume); Moderate 3P method (Prayers, Petitions, Protests)
  - **Outcome:** Creation of national political consciousness and economic drain exposure
  - **Exam Trap:** Safety Valve theory proposed by Lala Lajpat Rai claimed Hume formed INC to release mass discontent
- **Station H22-S2: Partition of Bengal (1905) & Swadeshi Movement**
  - **Trigger:** Lord Curzon's imperial strategy to divide Bengal on communal lines (Hindu vs Muslim)
  - **Mechanism:** Vande Mataram agitation, boycott of British cloth, National Council of Education, Swadeshi Bandhab Samiti
  - **Outcome:** First mass-based nationalist movement; revocation of partition in 1911
  - **Exam Trap:** Rabindranath Tagore composed 'Amar Sonar Bangla' during the anti-partition Swadeshi movement
- **Station H22-S3: Surat Split (1907) & Morley-Minto Reforms (1909)**
  - **Trigger:** Ideological rift between Moderates (Gokhale) and Extremists (Tilak, Bipin Pal, Lala Lajpat Rai)
  - **Mechanism:** Chaos at Surat session 1907 (chaired by Rash Behari Ghosh); expulsion of Extremists
  - **Outcome:** National movement paralyzed; British introduce Separate Electorates for Muslims via 1909 Act
  - **Exam Trap:** Lord Morley wrote to Minto that by introducing separate electorates they were 'sowing dragon's teeth'
- **Inline SVG Blueprint:** Detailed vector architecture for Indian National Congress & Swadeshi Movement (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H23: The Gandhian Era: Mass Nationalism (`23-gandhian-era-non-cooperation-cdm.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H23-S1: Early Gandhian Experiments & Rowlatt Satyagraha**
  - **Trigger:** Gandhi's return from South Africa (9 Jan 1915) with refined Satyagraha method
  - **Mechanism:** Champaran (1917, Tinkathia), Ahmedabad Mill Strike (1918, first hunger strike), Kheda (1918); Rowlatt Satyagraha
  - **Outcome:** Transformation of Congress into a mass grassroots organization
  - **Exam Trap:** Jallianwala Bagh massacre occurred on Baisakhi day (13 April 1919); ordered by General Dyer
- **Station H23-S2: Non-Cooperation Movement & Khilafat (1920-22)**
  - **Trigger:** Anger over Punjab wrongs, Rowlatt Act, and dismemberment of Caliphate in Turkey
  - **Mechanism:** Surrender of titles, boycott of courts, government schools, and foreign cloth; picketing of liquor shops
  - **Outcome:** First nationwide mass movement uniting Hindus and Muslims; charkha becomes national symbol
  - **Exam Trap:** Gandhi suspended the movement on 12 Feb 1922 following the Chauri Chaura incident (4 Feb 1922)
- **Station H23-S3: Civil Disobedience Movement & Poona Pact**
  - **Trigger:** Simon Commission boycott (1927), Nehru Report, and Lahore Session 1929 (Purna Swaraj)
  - **Mechanism:** Dandi Salt March (12 March to 6 April 1930); Gandhi-Irwin Pact (1931); Poona Pact (1932: Ambedkar and Gandhi)
  - **Outcome:** Demonstrated capacity of Indian women, peasants, and merchants to defy British salt monopolies
  - **Exam Trap:** Poona Pact gave reserved seats to Depressed Classes in general electorates instead of separate electorates
- **Inline SVG Blueprint:** Detailed vector architecture for The Gandhian Era: Mass Nationalism (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H24: Quit India, INA & Partition 1947 (`24-quit-india-ina-freedom-1947.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H24-S1: Government of India Act 1935 & World War II Crisis**
  - **Trigger:** Demand for constitutional autonomy leading to provincial elections of 1937
  - **Mechanism:** Provincial autonomy, Congress ministries (1937-39); resignation upon unilateral entry into WWII
  - **Outcome:** Muslim League celebrates 'Deliverance Day' (22 Dec 1939); Lahore Resolution 1940
  - **Exam Trap:** August Offer 1940 by Linlithgow offered Dominion Status for the first time
- **Station H24-S2: Quit India Movement (1942) & Azad Hind Fauj**
  - **Trigger:** Failure of Cripps Mission and Japanese advance to Indian borders
  - **Mechanism:** Gandhi's clarion call 'Do or Die' (Gowalia Tank, Bombay, 8 Aug 1942); Subhas Chandra Bose revives INA in Singapore
  - **Outcome:** Underground radio (Usha Mehta), parallel governments (Ballia, Tamluk, Satara); massive state repression
  - **Exam Trap:** Aruna Asaf Ali hoisted the National Flag at Gowalia Tank maidan after senior leaders were arrested
- **Station H24-S3: Post-War Upsurge, Cabinet Mission & Independence**
  - **Trigger:** RIN Mutiny (Feb 1946), INA Red Fort trials uniting all Indian communities
  - **Mechanism:** Cabinet Mission Plan (1946); Direct Action Day (16 Aug 1946); Mountbatten Plan (3 June 1947)
  - **Outcome:** Partition of India and passage of Indian Independence Act 1947
  - **Exam Trap:** Cyril Radcliffe was given only five weeks to demarcate the borders of Punjab and Bengal
- **Inline SVG Blueprint:** Detailed vector architecture for Quit India, INA & Partition 1947 (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

### 3.4 Madhya Pradesh Dynasties & Freedom Struggle (H25 to H28)

#### Module H25: Ancient Madhya Pradesh: Bhimbetka to Avanti (`25-ancient-mp-bhimbetka-avanti.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H25-S1: Prehistoric MP: Bhimbetka, Adamgarh & Hathnora**
  - **Trigger:** Rich limestone rock shelters and perennial Narmada river valley
  - **Mechanism:** Bhimbetka (V.S. Wakankar 1957, UNESCO); Adamgarh (animal domestication); Hathnora (Arun Sonakia 1982)
  - **Outcome:** Continuous human occupation from Lower Paleolithic to Mesolithic; South Asia's only archaic hominid fossil
  - **Exam Trap:** Bhimbetka paintings use mineral pigments: red hematite and white limestone mixed with animal fat
- **Station H25-S2: Chalcolithic Malwa: Kayatha, Navdatoli & Eran**
  - **Trigger:** Fertile black cotton soil supporting copper-stone agricultural settlements
  - **Mechanism:** Kayatha culture (copper bangles, stone beads); Navdatoli (H.D. Sankalia excavation on Narmada)
  - **Outcome:** First settled agrarian societies of central India with specialized ceramic industries
  - **Exam Trap:** Navdatoli yielded the largest variety of foodgrains (wheat, rice, pulses) among Indian chalcolithic sites
- **Station H25-S3: Avanti Mahajanapada & Ashoka's Ujjayini Viceroyalty**
  - **Trigger:** Geographic control over Dakshinapatha and Uttarapatha trade corridors
  - **Mechanism:** Avanti: Northern capital Ujjayini, Southern capital Mahishmati; Chanda Pradyota contemporary of Buddha
  - **Outcome:** Ashoka served as Viceroy at Ujjayini for 11 years; married Devi (Vidisha merchant daughter); built Sanchi
  - **Exam Trap:** Heliodorus Pillar (Garuda Dhvaja) at Vidisha was erected by Greek ambassador Heliodorus to Shunga king Kasiputra Bhagabhadra
- **Inline SVG Blueprint:** Detailed vector architecture for Ancient Madhya Pradesh: Bhimbetka to Avanti (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H26: Major Dynasties of MP: Chandelas, Paramaras & Tomars (`26-major-dynasties-mp-chandelas-paramaras.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H26-S1: Chandela Dynasty of Jejakabhukti & Khajuraho**
  - **Trigger:** Decline of Gurjara-Pratihara overlordship in Bundelkhand
  - **Mechanism:** Founded by Nannuk (c. 831 CE); Yashovarman (Lakshmana temple); Dhanga (Kandariya Mahadeva); Vidyadhara
  - **Outcome:** Khajuraho temple complex (UNESCO, Nagara Panchayatana plan, erotic Tantric sculptural panels)
  - **Exam Trap:** Vidyadhara Chandela was the only Indian ruler to successfully resist Mahmud of Ghazni twice
- **Station H26-S2: Paramaras of Malwa & Raja Bhoja**
  - **Trigger:** Rashtrakuta decline allowing Paramara feudatories to assert independence
  - **Mechanism:** Capital Dhar; Raja Bhoja (1000-1055 CE): polymath author (Samarangana Sutradhara, Sarasvatikanthabharana)
  - **Outcome:** Bhojshala Sanskrit university at Dhar, Bhojpur Shiva temple (largest monolithic lingam), Bhojtal Bhopal
  - **Exam Trap:** Samarangana Sutradhara is an encyclopedic treatise on architecture, town planning, and mechanical devices
- **Station H26-S3: Tomars of Gwalior & Baghelas of Rewa**
  - **Trigger:** Decentralization following Timur's invasion of Delhi (1398)
  - **Mechanism:** Raja Man Singh Tomar (1486-1516): builder of Man Mandir and Gujari Mahal at Gwalior Fort; founder of Gwalior Gharana
  - **Outcome:** Zenith of classical Hindustani music and impregnable fort architecture ('Gibraltar of India')
  - **Exam Trap:** Raja Man Singh Tomar authored 'Man Kautuhal', the first musical treatise in Hindi/Brajbhasha
- **Inline SVG Blueprint:** Detailed vector architecture for Major Dynasties of MP: Chandelas, Paramaras & Tomars (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H27: Gondwana, Bundelkhand, Holkars & Scindias (`27-gondwana-bundelkhand-holkars-scindias.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H27-S1: Gond Kingdom of Garha-Mandla & Rani Durgavati**
  - **Trigger:** Tribal consolidation in Mahakoshal region by Yadavrai and Sangram Shah
  - **Mechanism:** Sangram Shah built Chauragarh; Rani Durgavati (Chandel princess of Mahoba) served as regent for Bir Narayan
  - **Outcome:** Heroic defense against Mughal army of Asaf Khan; martyrdom at Battle of Narrai (24 June 1564)
  - **Exam Trap:** Rani Durgavati's Samadhi is situated at Barela near Jabalpur
- **Station H27-S2: Bundelas of Orchha & Maharaja Chhatrasal**
  - **Trigger:** Gwalior and Delhi pressures prompting Bundela consolidation in Betwa valley
  - **Mechanism:** Rudra Pratap founded Orchha (1531); Bir Singh Deo built Jahangir Mahal; Maharaja Chhatrasal ('Bundel Kesari')
  - **Outcome:** Chhatrasal liberated Bundelkhand from Aurangzeb with blessing of Swami Prannath; allied with Baji Rao I
  - **Exam Trap:** Maharaja Chhatrasal adopted Peshwa Baji Rao I as his third son and gifted him Jhansi, Kalpi, and Sagar
- **Station H27-S3: Holkars of Indore & Scindias of Gwalior**
  - **Trigger:** Baji Rao I delegating Malwa collection to Maratha sardars (1728 Battle of Amjhera)
  - **Mechanism:** Malhar Rao Holkar founded Indore; Punyashlok Ahilyabai Holkar (Maheshwar capital); Mahadji Scindia (Gwalior)
  - **Outcome:** Ahilyabai rebuilt Kashi Vishwanath and Somnath; Mahadji became Vakil-i-Mutlaq at Delhi
  - **Exam Trap:** Ahilyabai Holkar's trusted military commander was Tukoji Rao Holkar; she governed Indore for 28 years
- **Inline SVG Blueprint:** Detailed vector architecture for Gondwana, Bundelkhand, Holkars & Scindias (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

#### Module H28: MP Freedom Struggle & Tribal Heroes (`28-mp-freedom-struggle-tribal-heroes.html`)
- **Assigned Author:** Implementor 1 / Cline | **Chief Auditor:** Auditor 1
- **Station H28-S1: Tribal Resistance Figures of Madhya Pradesh**
  - **Trigger:** British forest enclosure, moneylender exploitation, and disarmament policies
  - **Mechanism:** Tantia Bhil ('Robin Hood of India', executed at Jabalpur 1889); Bhima Nayak (Ambagpani battle, Port Blair exile)
  - **Outcome:** Raja Shankar Shah and Kunwar Raghunath Shah blown from cannons at Jabalpur (18 Sept 1857)
  - **Exam Trap:** Tantia Bhil used guerrilla tactics across Nimar and helped the poor; arrested through treachery
- **Station H28-S2: 1857 Great Revolt across Madhya Pradesh**
  - **Trigger:** Outbreak at Neemuch (3 June 1857); revolt spreads to Gwalior, Jhansi, Indore, Sagar, Damoh
  - **Mechanism:** Sadat Khan at Indore residency; Tatya Tope and Rani Lakshmibai capture Gwalior; martyrdom at Kotah-ki-Sarai (June 1858)
  - **Outcome:** British forced to mobilize multi-column army under Sir Hugh Rose to reconquer central India
  - **Exam Trap:** Rani Lakshmibai was martyred on 18 June 1858 at Kotah-ki-Sarai near Gwalior
- **Station H28-S3: Mass Nationalist Movements in MP**
  - **Trigger:** National call by Gandhi triggering regional civil disobedience in central provinces
  - **Mechanism:** Jhanda Satyagraha (1923, Jabalpur); Jungle Satyagraha (1930, Betul, Ganjan Singh Korku); Charan Paduka (1931)
  - **Outcome:** Tripuri Congress Session (1939, Jabalpur) where Subhas Bose defeated Pattabhi Sitaramayya
  - **Exam Trap:** Charan Paduka massacre (14 Jan 1931) on Makar Sankranti is called the Jallianwala Bagh of MP
- **Inline SVG Blueprint:** Detailed vector architecture for MP Freedom Struggle & Tribal Heroes (viewBox 0 0 1200 675, valid XML, zero dashes).
- **MPPSC Answer Models:** 3-marker, 5-marker, and 11-marker blueprints.

---

## Section 4: Volume 4: Economics Master 26-Display Architecture & Visual Integration

### 4.1 Master 16 Narrative Story SVG Integration Matrix (Kilo & Auditor 2)

The 16 narrative SVGs are stored under `economy/assets/generated/infographics/narratives/`. Kilo must embed them inside `<div class="svg-wrap">` wrappers:

| SVG ID | Target File | Chapter Name | Station Name | Key Concept Illustrated |
|---|---|---|---|---|
| `INFOG-E01-P01` | `01-national-income-aggregates.html` | National Income Aggregates | E01-S1: Circular Flow | Wheat to Flour to Bread Value Added vs Double Counting |
| `INFOG-E01-P02` | `01-national-income-aggregates.html` | National Income Aggregates | E01-S3: Real vs Nominal | Nominal vs Real GDP & GDP Deflator Illusion |
| `INFOG-E02-P01` | `02-price-indices-and-macro-stability.html` | Price Indices & Macro Stability | E02-S1: CPI Basket | CPI 12-Division Base 2024 vs WPI vs Deflator Matrix |
| `INFOG-E03-P01` | `03-growth-planning-structural-change.html` | Growth, Planning & Structural Change | E03-S4: 1991 Turning Point | Mahalanobis Heavy Capital Push vs 1991 LPG Delicensing |
| `INFOG-E04-P01` | `04-poverty-work-human-development.html` | Poverty & Human Development | E04-S2: MPI Multidimensional | National MPI (3 Dimensions / 12 Indicators) vs Tendulkar |
| `INFOG-E05-P01` | `05-budget-tax-expenditure.html` | Budget, Tax & Public Expenditure | E05-S3: Deficits Hierarchy | Union Budget Receipts & Deficit Cascade (FD, RD, PD) |
| `INFOG-E06-P01` | `06-deficits-debt-fiscal-federalism.html` | Deficits, Debt & Fiscal Federalism | E06-S2: Debt Dynamics | Sovereign Debt Sustainability & Domar Condition (r vs g) |
| `INFOG-E07-P01` | `07-money-inflation-rbi.html` | Money, Inflation & The RBI | E07-S3: Monetary Policy | Repo Rate Transmission to Commercial Lending & Target Band |
| `INFOG-E08-P01` | `08-banking-markets-inclusion.html` | Banking, Markets & Financial Inclusion | E08-S3: NBFC & ALM Crisis | 2018 IL&FS Asset-Liability Maturity Mismatch Spiral |
| `INFOG-E12-P01` | `12-food-security-allied-livelihoods.html` | Food Security & Allied Livelihoods | E12-S2: Buffer Norms | Amartya Sen Entitlement Approach & NFSA PDS Food Baskets |
| `INFOG-E13-P01` | `13-industrial-policy-disinvestment.html` | Industrial Policy & Disinvestment | E13-S2: MSME Criteria | Revised MSME Composite Limits (Udyam & Export Exemption) |
| `INFOG-E14-P01` | `14-infrastructure-logistics.html` | Infrastructure, Energy & Logistics | E14-S3: Logistics Policy | PM Gati Shakti 7 Engines & National Logistics Policy 2022 |
| `INFOG-E16-P01` | `16-external-sector-bop-forex.html` | External Sector, BoP & Forex | E16-S1: Balance of Payments | 1991 Balance of Payments Crisis, Rupee Devaluation & Reforms |
| `INFOG-E18-P01` | `18-mp-agriculture-water-food.html` | MP Agriculture, Water & Food | E18-S3: Mandi Reforms | MP Agriculture Transformation & Bhavantar Bhugtan Scheme |
| `INFOG-E21-P01` | `21-mp-tribal-rural-economy.html` | MP Tribal & Rural Economy | E21-S2: PESA & Forest Produce | MP Tribal Economy: PESA Rules 2022 & Van Dhan Vikas Kendras |
| `INFOG-E23-P01` | `23-mp-public-finance-administration.html` | MP Public Finance & Administration | E23-S2: MP FRBM Discipline | MP State Public Finance: Own Tax Devolution & MP FRBM Act |

### 4.2 Complete 26-Display Blueprint of Volume 4 (Economics)

#### Display 01: Economics Module 01
- **File:** `economy/book/src/01-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 02: Economics Module 02
- **File:** `economy/book/src/02-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 03: Economics Module 03
- **File:** `economy/book/src/03-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 04: Economics Module 04
- **File:** `economy/book/src/04-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 05: Economics Module 05
- **File:** `economy/book/src/05-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 06: Economics Module 06
- **File:** `economy/book/src/06-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 07: Economics Module 07
- **File:** `economy/book/src/07-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 08: Economics Module 08
- **File:** `economy/book/src/08-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 09: Economics Module 09
- **File:** `economy/book/src/09-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 10: Economics Module 10
- **File:** `economy/book/src/10-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 11: Economics Module 11
- **File:** `economy/book/src/11-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 12: Economics Module 12
- **File:** `economy/book/src/12-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 13: Economics Module 13
- **File:** `economy/book/src/13-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 14: Economics Module 14
- **File:** `economy/book/src/14-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 15: Economics Module 15
- **File:** `economy/book/src/15-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 16: Economics Module 16
- **File:** `economy/book/src/16-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 17: Economics Module 17
- **File:** `economy/book/src/17-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 18: Economics Module 18
- **File:** `economy/book/src/18-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 19: Economics Module 19
- **File:** `economy/book/src/19-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 20: Economics Module 20
- **File:** `economy/book/src/20-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 21: Economics Module 21
- **File:** `economy/book/src/21-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 22: Economics Module 22
- **File:** `economy/book/src/22-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 23: Economics Module 23
- **File:** `economy/book/src/23-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 24: Economics Module 24
- **File:** `economy/book/src/24-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 25: Economics Module 25
- **File:** `economy/book/src/25-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

#### Display 26: Economics Module 26
- **File:** `economy/book/src/26-*.html`
- **Focus:** Core macroeconomic or Madhya Pradesh specific economic mechanism.
- **Visuals:** Inline SVG diagrams, tabular data twins, print-responsive layout.
- **Verification:** `python -m unittest discover -s economy/work/tests` (37/37 passing).

### 4.3 Five Panoramic Educational Plates Intake & Placement
- `economy/assets/img/display03_structural_change.jpg` (1.15 MB): Embedded in Display 03 header.
- `economy/assets/img/display04_poverty_capability.jpg` (962 KB): Embedded in Display 04 header.
- `economy/assets/img/display05_budget_public_finance.jpg` (1.01 MB): Embedded in Display 05 header.
- `economy/assets/img/display06_deficits_debt_federalism.jpg` (1.13 MB): Embedded in Display 06 header.
- `economy/assets/img/display07_money_inflation_rbi.jpg` (1.05 MB): Embedded in Display 07 header.

---

## Section 5: Paper V: General English 16-Station Quality Standard

### 5.1 Station Architecture and Word Ceilings (iCline)

General English is located in the repository root across 7 HTML files:

| Station | Source File | Topic | Word Ceiling |
|---|---|---|---|
| `G00` | `00-primer-sentence-anatomy.html` | Primer: Sentence Anatomy & Kernels | $\le$ 250 words |
| `G01` | `01-grammar-foundations.html` | Nouns, Countability & Determiners | $\le$ 600 words |
| `G02` | `01-grammar-foundations.html` | Pronouns, Case & Antecedent Agreement | $\le$ 600 words |
| `G03` | `01-grammar-foundations.html` | Tense Architecture & Time Anchors | $\le$ 600 words |
| `G04` | `01-grammar-foundations.html` | Subject-Verb Concord & Inversion | $\le$ 600 words |
| `G05` | `06-prepositions-phrasal-verbs.html` | Prepositions & Phrasal Verbs | $\le$ 650 words |
| `G06` | `07-articles-determiners-modifiers.html` | Articles, Determiners & Modifiers | $\le$ 600 words |
| `G07` | `08-sentence-correction.html` | Sentence Correction: Misplaced Modifiers | $\le$ 550 words |
| `G08` | `08-sentence-correction.html` | Sentence Correction: Parallelism & Ellipsis | $\le$ 550 words |
| `G09` | `08-sentence-correction.html` | Sentence Correction: Dangling Participles | $\le$ 550 words |
| `G10` | `09-vocabulary-comprehension.html` | Vocabulary: High-Yield Synonyms | $\le$ 500 words |
| `G11` | `09-vocabulary-comprehension.html` | Vocabulary: Nuanced Antonym Pairs | $\le$ 500 words |
| `G12` | `09-vocabulary-comprehension.html` | Comprehension: Unseen Passages Strategy | $\le$ 500 words |
| `G13` | `10-composition-translation.html` | Translation: Hindi to English Rules | $\le$ 500 words |
| `G14` | `10-composition-translation.html` | Composition: Paragraph & Precis Rules | $\le$ 500 words |
| `G15` | `10-composition-translation.html` | Official Drafting: Letter & Report Formats | $\le$ 500 words |

### 5.2 Mandatory Structural Rules:
1. Longest Sentence Ceiling: Maximum 30 words per sentence.
2. Three-Part Architecture: Part 1 Rule, Part 2 Contrast Diagnostic Table, Part 3 MPPSC Exam Trap.
3. Phonetic Devanagari Pronunciation Guide for technical terms (e.g. `/ˌprekwɪˈzɪʃən/` - प्रिक्विज़िशन).

---

## Section 6: Quality Verification Harnesses & Automated Acceptance Tests

Every agent must run its corresponding automated test before pushing commits:

```powershell
# 1. Paper V English Acceptance Gate
python tools/check_english.py
# Must exit 0: 7 page(s), 16 station(s), 0 finding(s)

# 2. History Volume Acceptance Suite
python history/work/tests/test_history_acceptance.py
# Must exit 0: 100% Compliant, 0 defects, zero dashes

# 3. Economics Acceptance Test Suite
python -m unittest discover -s economy/work/tests
# Must exit 0: Ran 37 tests -> OK

# 4. Auditor 2 Regression Scanner
python book/auditor2-regression/scan_retest_399a52a.py
# Must exit 0: 0 narrow finding(s)

# 5. Global Zero-Dash Integrity Scanner
python tools/nodash.py
# Must exit 0: 0 em-dashes and 0 en-dashes across all files
```

---

## Section 7: Complete Standalone Kick-Off Directives for Each AI Agent

Below are the complete, standalone kick-off prompts. Pass each prompt to the assigned AI agent to begin immediate execution:

### 7.1 Kick-off Prompt for Auditor 1
```markdown
You are AUDITOR 1, assigned to the role of History Architecture & Forensic Audit.
Master Directive Specification: Read prompts/agent-directives/AUDITOR-1-DIRECTIVE.md
Master Architecture Blueprint: Read book/MASTER-MULTI-AGENT-EXHAUSTIVE-BLUEPRINT-1000LOC.md
Assigned Branch: arena/fee670f7-mp (or main)

CORE OPERATING INVARIANTS:
1. Book-Only Scope: Pure static HTML5 with @media print CSS. Zero JavaScript. Pure inline SVGs.
2. Zero-Dash Rule: Strictly 0 em-dashes and 0 en-dashes across all files. Use hyphens (-), colons, or parentheses.
3. 4-Phase Pedagogy: Trigger -> Mechanism -> Outcome -> Exam Trap for every section.
4. Shell Safe Rule: Never run inline Python with brackets [] in PowerShell. Run test scripts directly.

IMMEDIATE ACTION TASK:
Author History Spec-Kits for H02-H28 and audit chapters against Upinder Singh, Satish Chandra, and Spectrum.

VERIFICATION COMMAND:
python history/work/tests/test_history_acceptance.py
```

### 7.2 Kick-off Prompt for Auditor 2
```markdown
You are AUDITOR 2, assigned to the role of Economics & English Regression Auditor.
Master Directive Specification: Read prompts/agent-directives/AUDITOR-2-DIRECTIVE.md
Master Architecture Blueprint: Read book/MASTER-MULTI-AGENT-EXHAUSTIVE-BLUEPRINT-1000LOC.md
Assigned Branch: arena/861081c9-mp (or main)

CORE OPERATING INVARIANTS:
1. Book-Only Scope: Pure static HTML5 with @media print CSS. Zero JavaScript. Pure inline SVGs.
2. Zero-Dash Rule: Strictly 0 em-dashes and 0 en-dashes across all files. Use hyphens (-), colons, or parentheses.
3. 4-Phase Pedagogy: Trigger -> Mechanism -> Outcome -> Exam Trap for every section.
4. Shell Safe Rule: Never run inline Python with brackets [] in PowerShell. Run test scripts directly.

IMMEDIATE ACTION TASK:
Verify 16 narrative SVGs, supervise Displays 24-26 final polish, and verify Paper V English budgets.

VERIFICATION COMMAND:
python book/auditor2-regression/scan_retest_399a52a.py
```

### 7.3 Kick-off Prompt for Implementor 1
```markdown
You are IMPLEMENTOR 1, assigned to the role of Polity Finalizer & Constitutional Author.
Master Directive Specification: Read prompts/agent-directives/IMPLEMENTOR-1-DIRECTIVE.md
Master Architecture Blueprint: Read book/MASTER-MULTI-AGENT-EXHAUSTIVE-BLUEPRINT-1000LOC.md
Assigned Branch: arena/fee670f7-mp (or main)

CORE OPERATING INVARIANTS:
1. Book-Only Scope: Pure static HTML5 with @media print CSS. Zero JavaScript. Pure inline SVGs.
2. Zero-Dash Rule: Strictly 0 em-dashes and 0 en-dashes across all files. Use hyphens (-), colons, or parentheses.
3. 4-Phase Pedagogy: Trigger -> Mechanism -> Outcome -> Exam Trap for every section.
4. Shell Safe Rule: Never run inline Python with brackets [] in PowerShell. Run test scripts directly.

IMMEDIATE ACTION TASK:
Apply the 4 forensic patches to polity/book/ (Art 370, Telegraph Act/PESA, MP SEC/PESA Rules 2022, coaching scrub).

VERIFICATION COMMAND:
python polity/audit/check_copy.py
```

### 7.4 Kick-off Prompt for Cline
```markdown
You are CLINE, assigned to the role of Ancient & Medieval History Author.
Master Directive Specification: Read prompts/agent-directives/CLINE-DIRECTIVE.md
Master Architecture Blueprint: Read book/MASTER-MULTI-AGENT-EXHAUSTIVE-BLUEPRINT-1000LOC.md
Assigned Branch: arena/861081c9-mp (or main)

CORE OPERATING INVARIANTS:
1. Book-Only Scope: Pure static HTML5 with @media print CSS. Zero JavaScript. Pure inline SVGs.
2. Zero-Dash Rule: Strictly 0 em-dashes and 0 en-dashes across all files. Use hyphens (-), colons, or parentheses.
3. 4-Phase Pedagogy: Trigger -> Mechanism -> Outcome -> Exam Trap for every section.
4. Shell Safe Rule: Never run inline Python with brackets [] in PowerShell. Run test scripts directly.

IMMEDIATE ACTION TASK:
Author chapters H02 to H15 in history/book/src/ with 4-phase sequence, inline SVGs, and MPPSC answer models.

VERIFICATION COMMAND:
python history/work/tests/test_history_acceptance.py
```

### 7.5 Kick-off Prompt for iCline
```markdown
You are ICLINE, assigned to the role of Paper V English Gatekeeper.
Master Directive Specification: Read prompts/agent-directives/ICLINE-DIRECTIVE.md
Master Architecture Blueprint: Read book/MASTER-MULTI-AGENT-EXHAUSTIVE-BLUEPRINT-1000LOC.md
Assigned Branch: arena/861081c9-mp (or main)

CORE OPERATING INVARIANTS:
1. Book-Only Scope: Pure static HTML5 with @media print CSS. Zero JavaScript. Pure inline SVGs.
2. Zero-Dash Rule: Strictly 0 em-dashes and 0 en-dashes across all files. Use hyphens (-), colons, or parentheses.
3. 4-Phase Pedagogy: Trigger -> Mechanism -> Outcome -> Exam Trap for every section.
4. Shell Safe Rule: Never run inline Python with brackets [] in PowerShell. Run test scripts directly.

IMMEDIATE ACTION TASK:
Verify all 16 stations G00-G15 maintain zero findings, strict sentence budgets, and acoustic Devanagari mappings.

VERIFICATION COMMAND:
python tools/check_english.py
```

### 7.6 Kick-off Prompt for Kilo
```markdown
You are KILO, assigned to the role of Economics Production Finalizer.
Master Directive Specification: Read prompts/agent-directives/KILO-DIRECTIVE.md
Master Architecture Blueprint: Read book/MASTER-MULTI-AGENT-EXHAUSTIVE-BLUEPRINT-1000LOC.md
Assigned Branch: arena/861081c9-mp (or main)

CORE OPERATING INVARIANTS:
1. Book-Only Scope: Pure static HTML5 with @media print CSS. Zero JavaScript. Pure inline SVGs.
2. Zero-Dash Rule: Strictly 0 em-dashes and 0 en-dashes across all files. Use hyphens (-), colons, or parentheses.
3. 4-Phase Pedagogy: Trigger -> Mechanism -> Outcome -> Exam Trap for every section.
4. Shell Safe Rule: Never run inline Python with brackets [] in PowerShell. Run test scripts directly.

IMMEDIATE ACTION TASK:
Polish Displays 24-26 in economy/book/src/ and embed the 16 newly generated narrative SVGs from economy/assets/.

VERIFICATION COMMAND:
python -m unittest discover -s economy/work/tests
```

### 7.7 Kick-off Prompt for Researcher
```markdown
You are RESEARCHER, assigned to the role of Legal, CAD & Tribal Fact Engine.
Master Directive Specification: Read prompts/agent-directives/RESEARCHER-DIRECTIVE.md
Master Architecture Blueprint: Read book/MASTER-MULTI-AGENT-EXHAUSTIVE-BLUEPRINT-1000LOC.md
Assigned Branch: arena/457a4487-mp (or main)

CORE OPERATING INVARIANTS:
1. Book-Only Scope: Pure static HTML5 with @media print CSS. Zero JavaScript. Pure inline SVGs.
2. Zero-Dash Rule: Strictly 0 em-dashes and 0 en-dashes across all files. Use hyphens (-), colons, or parentheses.
3. 4-Phase Pedagogy: Trigger -> Mechanism -> Outcome -> Exam Trap for every section.
4. Shell Safe Rule: Never run inline Python with brackets [] in PowerShell. Run test scripts directly.

IMMEDIATE ACTION TASK:
Cross-reference CAD debates, landmark SC judgments, and MP tribal history facts; excise generic coaching fluff.

VERIFICATION COMMAND:
Fact Gap Report Sign-off
```

---
**Master Specification End.** (Generated by Antigravity Publishing Engine)