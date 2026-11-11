# Master Execution Prompt: Implementor 1 (Indian Polity Validation & Causal Pedagogy)

**Target AI**: Implementor 1  
**Target Repository**: `polity/book/src/` (and built `polity/book/*.html`)  
**Mission**: Implement the 6-field Causal Learning Spine, 6 retrieval check questions per chapter, and validate all chapters against the 2024-2026 Constitutional and Current Affairs Research Dossier.  
**Invariants**: Strictly zero em-dashes (U+2014) and zero en-dashes (U+2013). Pure semantic HTML5 with @media print CSS, zero JavaScript.

---

## 1. The 6-Field Causal Learning Chain Specification

Every historical and institutional reform section across Chapters 01a through 03 must begin with an explicit 6-field causal chain block:

```
[Demand] ──> [Actor] ──> [Forum] ──> [Instrument] ──> [Outcome] ──> [Gap]
```

### The 6 Required Fields:
1. **Demand**: The specific popular grievance, political agitation, or governance breakdown that compelled reform.
2. **Actor**: The organized political entity, revolutionary cohort, or civil society coalition demanding the change (e.g. Swaraj Party, Home Rule League, All India Muslim League, Congress Working Committee).
3. **Forum**: The institutional platform or conference where the demand was debated (e.g. Round Table Conferences, Imperial Legislative Council, Central Assembly, Constituent Assembly).
4. **Instrument**: The formal statutory enactment, white paper, or royal proclamation issued (e.g. Regulating Act 1773, Government of India Act 1935, Cabinet Mission Plan 1946).
5. **Outcome**: The tangible legal mechanism or institutional power granted (e.g. provincial autonomy, dyarchy in center, federal court).
6. **Gap (The Critical Exam Differentiator)**: The exact constitutional demand that was refused or deferred by the imperial authority, identifying when and how it resurfaced in subsequent legislation or the final Constitution of India. The Gap field must NEVER be blank or generic.

---

## 2. Retrieval Question Architecture

Every chapter must include a **Retrieval Check** block containing exactly 6 high-yield questions:
- Derived 100% from the verified page content.
- 3 factual / Prelims precision questions (dates, majorities, article clauses, section numbers).
- 3 analytical / Mains question prompts (institutional friction, comparative constitutional mechanisms, federal balance).

---

## 3. Mandatory Current Affairs & Jurisprudential Validation

Implementor 1 must audit and update the textbook chapters against [`polity/research/04-complete-polity-current-affairs-and-case-law-2024-2026.md`](file:///f:/Code%20by%20Akshat/mppsc/polity/research/04-complete-polity-current-affairs-and-case-law-2024-2026.md):

### A. Statutory Replacements (Chapters 01b, 01c, 27)
- **Telegraph Act 1885**: Note that the Indian Telegraph Act, 1885 was repealed and replaced by the **Telecommunications Act, 2023** (Act No. 44 of 2023).
- **Colonial Criminal Codes**: Note that the Indian Penal Code 1860, Code of Criminal Procedure 1973, and Indian Evidence Act 1872 were replaced operational from 1 July 2024 by:
  - Bharatiya Nyaya Sanhita (BNS), 2023
  - Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023
  - Bharatiya Sakshya Adhiniyam (BSA), 2023

### B. Constitutional Amendments (Chapters 10, 26, 28)
- **106th CAA, 2023** (*Nari Shakti Vandan Adhiniyam*): Verify Articles 330A, 332A, 334A and Article 239AA(2)(b) reserving 33% seats for women in Lok Sabha and Legislative Assemblies; explain the post-census delimitation trigger and 15-year sunset clause.
- **105th CAA, 2021**: Verify restoration of State power to maintain state SEBC lists under Article 342A(3).
- **104th CAA, 2020**: Verify discontinuation of Anglo-Indian nominated seats under Article 334.

### C. Landmark Supreme Court Holdings (Chapters 05, 07, 08b, 14, 17, 26)
- **Sub-Classification of SCs**: *State of Punjab v Davinder Singh (2024 INSC 562)* (7-judge bench overruling *E.V. Chinnaiah*).
- **Electoral Bonds Striking Down**: *ADR v Union of India (2024 INSC 113)* (5-judge bench striking down scheme under Article 19(1)(a) and corporate cap removal under Companies Act Section 182).
- **Article 370 Abrogation**: *In re: Article 370 (2023 INSC 1058)* (upheld presidential orders under Art 370(1)(d) and recorded SG assurance on statehood restoration).
- **Governor Assent Timeline**: *Special Reference 1 of 2025 (2025 INSC 1333)* (5-judge advisory opinion rejecting deemed assent under Art 142 while permitting mandamus for prolonged unexplained delay).
- **Mineral Rights Taxation**: *MADA v SAIL (2024 INSC 554)* (9-judge bench holding royalty is not tax; Entry 50 List II empowers States).

### D. Madhya Pradesh Grassroots Implementation (Chapter 21)
- **MP PESA Rules, 2022**: Notified on 15 November 2022 across all 89 tribal blocks in 20 districts, conferring statutory ownership of minor forest produce (including Tendu leaves) and minor minerals to Gram Sabhas.

---

## 4. Acceptance Gates

Before submitting any commit:
1. Run `python tools/nodash.py` on all modified files (must report 0 forbidden dashes).
2. Run `python tools/build_polity.py` to regenerate built HTML pages from source.
3. Verify all `<svg>` blocks parse cleanly under `xml.etree.ElementTree`.

