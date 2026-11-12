# SPEC-HIS-H17: British Expansionist Policies & Administrative Machinery

**Volume:** Volume 2 (History of India & Madhya Pradesh)  
**Module:** H17 (`history/book/src/17-great-revolt-1857.html` / Colonial Machinery)  
**Assigned Implementor:** Implementor 3 (Arena History Swarm)  
**Assigned Auditor:** Auditor 3 / Auditor 1  
**Status:** APPROVED TOPIC SPECIFICATION  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## 1. Canonical Metadata & Station Ledger

- **Canonical File Path:** `history/book/src/17-great-revolt-1857.html` (and expansion stations).
- **Target Word Ceiling:** 3,200 words (approx 500 to 550 words per station across 6 stations).
- **Syllabus Mapping:** MPPSC Paper 1 Part A (Unit 2 & 3: British Expansion & 1857 Revolt); UPSC GS Paper 1.
- **Station Anchors Required in DOM:**
  1. `H17-S1`: The Policy of Ring Fence & Warren Hastings (1772 to 1785).
  2. `H17-S2`: Subsidiary Alliance of Lord Wellesley: Terms, Application & Chronology (1798 to 1805).
  3. `H17-S3`: Policy of Paramountcy & Lord Hastings (1813 to 1823).
  4. `H17-S4`: Doctrine of Lapse of Lord Dalhousie & Annexation Policy (1848 to 1856).
  5. `H17-S5`: Colonial Administrative Machinery: Steel Frame of Civil Service, Police & Army.
  6. `H17-S6`: Madhya Pradesh Princely States Subjugation, PYQ Bank & Model Answers.

---

## 2. Pedagogical Scaffolding & Repeatable 6-Station Anatomy

### Station 1 (`H17-S1`): Policy of Ring Fence
- **Trigger:** Threat of Afghan invasion (Zaman Shah) and Maratha expansion threatened Company Bengal borders.
- **Mechanism:** Warren Hastings policy of defending neighboring states borders to create buffer zones (e.g. Awadh maintained as a buffer state against Marathas and Afghans, Company troops stationed at Awadh expense).
- **Outcome:** Protected Bengal heartland from invasion without direct territorial expansion costs.

### Station 2 (`H17-S2`): Subsidiary Alliance of Wellesley
- **Trigger:** Fear of Napoleonic French designs on India (Napoleon in Egypt 1798) and desire for rapid British imperial supremacy.
- **Mechanism (The 5 Mandatory Terms):**
  1. Indian ruler must disband native army and maintain permanent British subsidiary force within territory.
  2. Native state must cede territory or pay annual subsidy to maintain subsidiary troops.
  3. Native state must post a British Resident at its court.
  4. Native ruler cannot employ any European without British permission.
  5. Native ruler cannot wage war or conduct foreign relations with another state without British mediation.
- **Chronological Roster of Alliances (Exam Trap):**
  - Hyderabad (1798 and 1800, first to accept).
  - Mysore (1799, after defeat of Tipu).
  - Tanjore (Oct 1799), Awadh (Nov 1801, ceded Rohilkhand and lower Doab).
  - Peshwa Baji Rao II (Dec 1802, Treaty of Bassein).
  - Bhonsle of Berar (Dec 1803, Treaty of Deogaon).
  - Scindia of Gwalior (Feb 1804, Treaty of Surji-Anjangaon).
  - Holkar of Indore (1818, Treaty of Mandasor).

### Station 3 (`H17-S3`): Policy of Paramountcy
- **Lord Hastings (1813-1823):** Declared that Company authority was paramount and supreme in India, and state sovereignty was subordinate to British Crown interest.

### Station 4 (`H17-S4`): Doctrine of Lapse of Dalhousie
- **Trigger:** Ideology of direct British governance and utilitarian annexationism under Lord Dalhousie.
- **Mechanism:** Hindu law permitted adoption of heirs for private property, but Dalhousie distinguished between personal property and political sovereignty (sanad states created or dependent on British). If a dependent ruler died without natural male heir, adoption required prior British sanction; without it, state lapsed to the paramount power.
- **Chronological Roster of Lapsed States:**
  1. Satara (1848, first state).
  2. Jaitpur in Bundelkhand and Sambalpur in Odisha (1849).
  3. Baghat (1850, later restored by Canning).
  4. Udaipur in Rajasthan (1852, later restored).
  5. Jhansi (1853, Raja Gangadhar Rao died; Rani Lakshmibai adopted Anand Rao / Damodar Rao rejected).
  6. Nagpur (1854, Raghoji III died without natural heir).
  - *Special Annexation:* Awadh (1856) annexed NOT by Doctrine of Lapse, but on charges of "misgovernment" based on Outram report, deposing Nawab Wajid Ali Shah.

### Station 5 (`H17-S5`): Colonial Administrative Machinery
- **Civil Services:** Cornwallis founded regular civil service; Charter Act 1853 introduced open competitive examination; Macaulay Committee 1854.
- **Police:** Cornwallis replaced Zamindari Thanas with official Daroga system under District Magistrate; Police Act 1861 established provincial police force under Inspector General.
- **Army:** Strict racial exclusion of Indians from officer ranks; Peel Commission 1859 after revolt reorganised army on "divide and rule" counterpoise of natives principle.

### Station 6 (`H17-S6`): MP Princely States & Model Exam Answers
- **Madhya Pradesh Subjugation:**
  - Gwalior: Mahadji Scindia death (1794), Daulat Rao Scindia forced into Subsidiary Alliance; later Jayaji Rao Scindia during 1857.
  - Indore: Yashwant Rao Holkar resisted; Treaty of Mandasor (1818) forced Subsidiary Alliance on Holkars.
  - Bundelkhand states: Jaitpur lapsed in 1849; Orchha remained tributary.
  - Jhansi: Bordering Bundelkhand, lapse in 1853 directly sparked Rani Lakshmibai revolt in 1857.
- **Model Answers:**
  - *3-Marker:* Doctrine of Lapse (15-20 words, keywords: Dalhousie, lack of natural male heir, Satara 1848, Jhansi 1853).
  - *5-Marker:* Outline the five principal conditions of the Subsidiary Alliance system (50 words, structured points).
  - *11-Marker:* Critically examine Lord Dalhousie annexation policy and assess how it served as a catalyst for the Great Revolt of 1857.

---

## 3. Visual Assets Specification

- **Master Panoramic Plate:** `history/assets/img/h17-revolt-1857-blowing-from-guns.jpg` embedded at Station 4.
- **Inline SVG Diagrams:**
  1. `svg-h17-expansion-tools-matrix`: Comparison matrix of Ring Fence vs Subsidiary Alliance vs Doctrine of Lapse.
  2. `svg-h17-lapse-chronology-stepper`: Stepper from Satara (1848) to Awadh (1856) with state flags/markers.
- **Anti-nesting Rule:** No `<figcaption>` inside `<svg>`.
- **Accessibility Twin:** `<div class="sr-only visual-twin">` present with full tabular data.

---

## 4. Binary Acceptance Criteria (AC-1 to AC-8)

- [ ] **AC-1:** Zero-dash check: 0 em-dashes and 0 en-dashes (`python tools/nodash.py`).
- [ ] **AC-2:** Station anchors present: `H17-S1` through `H17-S6` in HTML DOM.
- [ ] **AC-3:** Static HTML only: Zero `<script>` tags, zero canvas, pure CSS.
- [ ] **AC-4:** Factual accuracy: Awadh annexed in 1856 for misgovernance, not Doctrine of Lapse.
- [ ] **AC-5:** MP princely states: Gwalior, Indore, Jaitpur, and Jhansi accurately treated.
- [ ] **AC-6:** SVG XML well-formedness verified with zero nested `<figcaption>`.
- [ ] **AC-7:** Screen-reader text twin present for all SVGs.
- [ ] **AC-8:** Automated gatekeeper exits 0: `python tools/verify_topic_acceptance.py --file history/book/src/17-great-revolt-1857.html`.
