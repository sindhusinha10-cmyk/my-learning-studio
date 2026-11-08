# History Volume Architecture, Acceptance Criteria & Implementation Plan

**Volume:** Volume 2 / History of India & Madhya Pradesh  
**Target Syllabus:** MPPSC State Service Exam (Paper 1, Part A: History and Culture) & UPSC Civil Services (GS Paper 1)  
**Governing Documents:** `AGENTS.md` & `book/BOOK-ONLY-REALIGNMENT-01.md`  
**Execution Factory:** 5-Step Multi-Agent Pipeline (`[Step 1: Python Extraction] -> [Step 2: Claude Research] -> [Step 3: Arena Blueprint] -> [Step 4: Antigravity Assembly] -> [Step 5: Arena Validation]`)  
**Assigned Roles:**
- **Researcher (Arena/Claude):** Comprehensive source extraction, MP regional tribal/dynastic integration, and PYQ matrix.
- **Implementor 1:** Single-pass authoring of static HTML chapter displays, inline SVG maps/timelines, and exam tables.
- **Auditor 1:** Automated regression audits, Zero-Dash verification, XML well-formedness, and 100/100 acceptance sign-off.

---

## 1. Master Chapter & Module Inventory

The volume is divided into 4 chronological Parts comprising 28 Canonical Modules:

### Part I: Ancient India (Sources to Post-Gupta Harsha)
- **H01:** Sources of Ancient Indian History (Archaeological, Epigraphical, Numismatic, Literary) & Pre-historic Stone Age.
- **H02:** Indus Valley / Harappan Civilization (Town planning, trade networks, seals, decline hypotheses).
- **H03:** Vedic Civilization (Early Rigvedic vs Later Vedic: political bodies Sabha/Samiti, social transition, Upanishadic philosophy).
- **H04:** Mahajanapadas, Urbanisation, Heterodox Religions (Buddhism: 4 Councils, 8-fold path; Jainism: Triratna, sects).
- **H05:** The Mauryan Empire (Chandragupta, Kautilya's Arthashastra, Ashoka's Dhamma, 14 Major Rock Edicts, administration).
- **H06:** Post-Mauryan Dynasties (Shungas, Satavahanas, Kushanas, Gandhara/Mathura art, Indo-Roman trade).
- **H07:** The Gupta Empire & Vakatakas (Golden Age debate, administration, science, literature of Kalidasa, cave art).
- **H08:** Post-Gupta Period & Harshavardhana (Kannauj Assembly, Xuanzang records, tripartite struggle beginnings).

### Part II: Medieval India (Delhi Sultanate to Maratha Empire)
- **H09:** Early Medieval India & Tripartite Struggle (Gurjara-Pratiharas, Rashtrakutas, Palas; Chola naval & village autonomy).
- **H10:** Delhi Sultanate: Slave, Khalji & Tughlaq Dynasties (Alauddin's market regulations, Muhammad bin Tughlaq's experiments).
- **H11:** Sultanate Administration, Iqta System, and Cultural Synthesis (Amir Khusrau, Indo-Islamic architecture).
- **H12:** Religious Movements: Bhakti and Sufi Saints (Kabir, Guru Nanak, Mirabai, Chishti order, acoustic filters).
- **H13:** The Vijayanagara & Bahmani Empires (Rayas, Krishnadevaraya's Amuktamalyada, Nayankara system, Hampi architecture).
- **H14:** The Mughal Empire: Babur to Akbar (Akbar's Rajput policy, Sulh-i-Kul, Mansabdari system, Zabt land revenue).
- **H15:** Later Mughals, Mughal Decline & The Maratha Swarajya (Chhatrapati Shivaji's Ashtapradhan, Chauth and Sardeshmukhi, Peshwas).

### Part III: Modern India (European Arrival to Independence 1947)
- **H16:** European Penetration & Anglo-French Rivalry (Carnatic wars, Battle of Plassey 1757, Battle of Buxar 1764, Diwani 1765).
- **H17:** British Expansionist Policies (Ring Fence, Subsidiary Alliance of Wellesley, Doctrine of Lapse of Dalhousie).
- **H18:** Colonial Economic Exploitation & Drain of Wealth (Permanent, Ryotwari, Mahalwari settlements; Dadabhai Naoroji's Drain theory; de-industrialization).
- **H19:** Early Rebellions: Tribal, Peasant, and Civil Uprisings (Santhal, Kol, Munda, Sanyasi, Indigo rebellion).
- **H20:** The Great Revolt of 1857 (Causes, spread, leaders: Tatya Tope, Rani Lakshmibai, Bahadur Shah II; Crown Takeover 1858).
- **H21:** Socio-Religious Reform Movements (Brahmo Samaj, Arya Samaj, Ramakrishna Mission, Aligarh movement, Jyotiba Phule).
- **H22:** Rise of Indian National Congress & Moderate-Extremist Era (1885-1918, Partition of Bengal 1905, Swadeshi, Surat Split 1907).
- **H23:** The Gandhian Era I: Non-Cooperation & Civil Disobedience (Rowlatt, Jallianwala Bagh 1919, Khilafat, Dandi March 1930).
- **H24:** The Gandhian Era II: Towards Freedom (Quit India 1942, Subhas Chandra Bose & INA, Cabinet Mission 1946, Partition 1947).

### Part IV: Madhya Pradesh History, Dynasties & Culture (MPPSC Paper 1 Special)
- **H25:** Ancient MP: Rock Shelter Art of Bhimbetka, Avanti Mahajanapada (Ujjain/Mahishmati), Sanchi Stupa, Heliodorus Pillar (Vidisha).
- **H26:** Major Dynasties of MP: Chandelas (Khajuraho temples), Paramaras (Raja Bhoj of Dhar), Tomars of Gwalior (Man Singh), Kalachuris.
- **H27:** Gondwana & Bundelkhand Dynasties: Rani Durgavati (Garha-Katanga resistance to Akbar), Chhatrasal Bundela, Holkars of Indore (Ahilyabai), Scindias of Gwalior.
- **H28:** Freedom Movement in Madhya Pradesh: Tribal Heroes (Tanya Bhil, Bhima Nayak, Shankar Shah, Raghunath Shah), Jhanda Satyagraha 1923 (Jabalpur), Charan Paduka Massacre 1931.

---

## 2. Strict Acceptance Criteria (AC)

Every chapter module (`H01.html` to `H28.html`) authored by Implementor 1 and verified by Auditor 1 must satisfy:

1. **AC-1 (Zero-Dash Rule):** Strictly 0 em-dashes (`-`, U+2014) and 0 en-dashes (`-`, U+2013). Only standard hyphens (`-`), colons, or parentheses allowed.
2. **AC-2 (Book-Only Static Scope):** Pure HTML5 with `@media print` CSS. Zero JavaScript, zero WebGL/Canvas runtime dependencies. Complete teaching content accessible with scripts disabled.
3. **AC-3 (4-Phase Pedagogical Architecture):** Every historical station subdivided into:
   - **Trigger:** The catalyst/crisis.
   - **Mechanism:** The treaties, military maneuvers, administrative structures, or revenue formulas.
   - **Outcome:** The political or institutional aftermath.
   - **Exam Trap:** Explicit pitfalls, chronology tricks, and MPPSC/UPSC nuances.
4. **AC-4 (Visual Scaffolding):** Every station must contain at least 1 inline SVG visual:
   - Dynamic timeline steppers (SmartArt style).
   - Battle formation and territorial jurisdiction flowcharts.
   - 45-second ballpoint sketches for 5-marker and 11-marker Mains answer writing.
5. **AC-5 (Canonical Attribution):** No unverified coaching notes or YouTube channels. Strictly cite primary texts from `history/resource/` (Upinder Singh, Satish Chandra, B.L. Grover, Spectrum Rajiv Ahir, Tamil Nadu Board, and NCERT).
6. **AC-6 (MPPSC Answer Writing Framework):** Include 3-marker, 5-marker, and 11-marker model answer templates aligned with the latest MPPSC marking scheme (word limits: 10-20 words, 50 words, 200 words).

---

## 3. One-Pass Operational Protocol

```
[Phase 1: Antigravity Sets Ledger & Scanner] 
   └── Ingests H01-H28 schema and creates automated regression test script `test_history_acceptance.py`.
[Phase 2: Implementor 1 Authors Modules] 
   └── Implements H01 through H28 in continuous batches with inline SVGs and model answers.
[Phase 3: Auditor 1 Independent Audit] 
   └── Runs regression scanner, audits factual citations, and issues 100/100 acceptance certificate.
```

