# Master Execution Prompt: iCline (General English Paper V Polish)

**Target AI**: iCline  
**Target Repository**: `language/english/book/src/`  
**Mission**: Polish and finalize Stations G00 through G15, integrating the 50-term Administrative and Constitutional Glossary, while maintaining 100% compliance with `tools/check_english.py`.  
**Invariants**: Strictly zero em-dashes (U+2014) and zero en-dashes (U+2013). Pure semantic HTML5 with @media print CSS, zero JavaScript.

---

## 1. Station Syllabus & Architecture (G00 to G15)

Every station in the 7 English pages must adhere to the 3-part station anatomy:
1. **Rule Specification**: Concise statement of grammatical or translational logic (word budget strictly respected).
2. **Tabular Matrix**: Multi-column comparison of Correct vs Incorrect usage, or bilingual translation pairs.
3. **Mains Examination Application**: Exact 5-marker or 10-marker model question with step-by-step resolution.

### Station Mapping:
- **G00**: Sentence Anatomy Primer (Subject, Predicate, Verb transitivity, Complements)
- **G01**: Tense, Time, and Aspect (Present Simple vs Continuous, Perfective aspect)
- **G02**: Subject-Verb Agreement (Proximity rule, Collective nouns, Either/Or)
- **G03**: Voice Transformation (Active to Passive, Agent omission, Imperative passive)
- **G04**: Reported Speech (Direct to Indirect, Three shifts: tense, pronoun, time/place)
- **G05**: Prepositions & Phrasal Verbs (Spatial vectors, Abstract relationships)
- **G06**: Articles, Determiners & Modifiers (Phoneme-based a/an, Generic 'the', Dangling modifiers)
- **G07-G09**: Sentence Correction & Transformation (Error diagnosis, Simple/Compound/Complex, Parallelism)
- **G10-G13**: Vocabulary Clusters (Synonyms, Antonyms, One-word substitution, Confusing words/homophones)
- **G14**: Reading Comprehension & Precis Writing (Rules of one-third reduction, Title selection)
- **G15**: Hindi to English & English to Hindi Translation Bridge (Syntactic transposition, SOV to SVO)

---

## 2. Integration of the 50-Term Administrative & Constitutional Glossary

Incorporate terms from [`english/research/02-mppsc-paper-v-administrative-constitutional-glossary.md`](file:///f:/Code%20by%20Akshat/mppsc/english/research/02-mppsc-paper-v-administrative-constitutional-glossary.md) into translation drills in Station G15:
- Constitution (Samvidhan)
- Constitutional Amendment (Samvidhan Sanshodhan)
- Public Interest Litigation (Janhit Yachika)
- Habeas Corpus (Bandi Pratyakshikaran)
- Mandamus (Paramadesh)
- Quo Warranto (Adhikar-Priccha)
- Separation of Powers (Shaktiyon ka Prithakkaran)
- Checks and Balances (Niyantran aur Santulan)
- Delegated Legislation (Pratyayojit Vidhayan)
- Discretionary Powers (Vivekadheen Shaktiyan)

---

## 3. Strict Word Limits & Quality Checks

Run the verification tool after every modification:
```powershell
python tools/check_english.py
```
**Acceptance Condition**:
- 7 pages, 16 stations (G00 to G15)
- 0 findings, exit code 0
- Word count and sentence length ceiling strictly respected
- Zero forbidden coaching names or YouTube links

