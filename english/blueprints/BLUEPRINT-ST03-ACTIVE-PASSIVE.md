# BLUEPRINT-ST03-ACTIVE-PASSIVE: Active and Passive Voice

**Station ID:** ST03  
**Station Title:** Active and Passive Voice  
**Volume:** MPPSC General English (Paper 5) - Volume 5  
**Branch:** arena/861081c9-mp  
**Author:** Implementor 3 (Clime)  
**Supervising Auditor:** Auditor 2  

---

## 1. Station Scope & Logic Map

This station teaches Active and Passive Voice as a transformation system with well-defined constraints, not as a arbitrary rewrite exercise. Every transformation preserves meaning and grammatical function.

**Sub-topics covered:**
- Active → Passive Voice transformation rules (tense maintenance, auxiliary changes)
- Passive → Active Voice reversal
- By-agent demotion/omission and its constraints
- Passive with transitive vs. intransitive verbs
- Active and Passive in questions and complex sentences
- Sequence of Tenses in reported passive
- Mixed transformations (Active ↔ Passive ↔ Indirect Speech)

---

## 2. Layer 1 - The Logical & Mathematical Axiom

**Axiom:** Voice is a surface realization option, not a change of meaning. The grammatical subject of the active sentence becomes the oblique agent (introduced by "by") in the passive, or is omitted when irrelevant. The object of the active becomes the subject of the passive. Transformation preserves: tense, aspect, modality, and pragmatic force.

| Dimension | Logical Operator | Set-Theory Interpretation |
|-----------|------------------|---------------------------|
| Voice (Active / Passive) | Subject-Object swap | [uSubj: α] → [uObj: β] → [uSubj: β] / Ø |
| Tense (Past / Present / Future) | Unaffected by voice | E ≶ S preserved across transformation |
| Transitivity (Transitive / Intransitive) | Passive only with transitive | [uV: +tr] ↔ [uV: -tr] |

**Core formula - Active → Passive:**
- S + V + O → O + be + V3/ed + by S (when agent is retained)
- S + V + O → O + be + V3/ed (when agent is omitted)
- Inverse: Passive → Active: O + V + by S → S + V (if by-phrase present)

**Core axiom for Indian competitive exams:** Only transitive verbs can be passivized. The verb phrase (auxiliary + main verb) changes form according to tense, while the core argument structure (S-O relation) reconfigures predictably.

---

## 3. Layer 2 - Embedded SVG Logic Tree Specification

**SVG container:** `<svg viewBox="0 0 1100 600" xmlns="http://www.w3.org/2000/svg">`

**Decision flow (binary):**

```
START: Input Sentence
  |
  v
[Diamond 1] Is the verb transitive?
  | YES                          | NO
  v                              v
[Terminal: Intransitive]      [Terminal: Cannot be passivized]
    (Sleeps / arrives / exists)     (The sun rises)
                                  |
                              [Terminal: Active remains]

<!-- Edge YES (left) -->
[Diamond 2] Is the tense present, past, or future?
  | Present                          | Past                          | Future
  v                                  v                                  v
[Terminal: is/are + V3]      [Terminal: was/were + V3]   [Terminal: will be + V3]

<!-- Edge from Diamond 2 down to Diamond 3 -->
[Diamond 3] Is the agent retained or omitted?
  | Retained                         | Omitted
  v                                  v
[Terminal: by + NP]                [Terminal: Ø (no by-phrase)]

<!-- Inverse: Passive → Active -->
[Diamond 4] Is the "by"-agent present?
  | YES                              | NO
  v                                  v
[Terminal: Active restoration]    [Terminal: Subject promotion]
```

**Visual requirements:**
- Diamonds with 12px font, #2c3e50 fill, #34495e stroke
- Terminals as rounded rectangles with #27ae60 fill
- Arrows as #7f8c8d, 2px stroke
- All text embedded in SVG (zero external typography)
- Print-safe: stroke-based, no gradients, no opacity below 0.8

---

## 4. Layer 3 - Cross-Book Synthesis & Authority Consensus Table

| Rule / Usage | Wren & Martin | Swan (PEU) | Murphy (EGU) | Bakshi (OGE) | MPPSC PYQ Stance (2015-2023) |
|--------------|---------------|------------|--------------|--------------|------------------------------|
| Active → Passive ( Present) | S + is/are + V3 | S + is/are + V3 | S + is/are + V3 | S + is/are + V3 | Standard transformation |
| Active → Passive ( Past) | S + was/were + V3 | S + was/were + V3 | S + was/were + V3 | S + was/were + V3 | Standard transformation |
| Only transitive verbs passivized | Standard | Standard | Standard | Standard | Consistently tested |
| By-agent optional | Standard | Standard | Standard | Standard | MPPSC: often omitted |
| Tense retention mandatory | Standard | Standard | Standard | Standard | Core invariant |
| Passive → Active reversal | Standard | Standard | Standard | Standard | Standard |

**Consensus:** All five authorities agree on the core transformation mechanics: transitive verbs only, tense preservation, auxiliary verb changes according to tense, optional by-agent. MPPSC follows the British-standard pattern of optional agent omission.

**Divergence:** Swan notes that some statically transitive verbs (e.g., "be", "have", "occur") resist passivization in natural English. MPPSC treats these as "cannot be passivized" in error-spotting items.

---

## 5. Layer 4 - Mathematical Inversion & Trap Formulation

**Trap 1: Intransitive verbs passivized**

| Form | Formula | Status |
|------|---------|--------|
| Correct | The sun rises in the east. | Intransitive, cannot passivize |
| Incorrect | The sun is risen in the east. | Invalid (MPPSC error-spotting) |
| Correction | The sun rises in the active voice. | Valid |

**Trap 2: Tense transformation error**

| Active (Present) | Incorrect Passive | Correct Passive |
|------------------|-------------------|-----------------|
| He loves me. | He is loved by me. | He is loved by me. ✓ |
| He loved me. | He was loved by me. | He was loved by me. ✓ |
| He will love me. | He will be loved by me. | He will be loved by me. ✓ |

**Trap 3: False passive with past participle**

| Form | Status |
|------|--------|
| The book is written by tagore. | Valid (Past Participle used correctly) |
| The book is wrote by tagore. | Invalid (Wrong participle form) |
| Correction | The book is written by tagore. | Valid |

**Trap 4: Agent omission vs. inclusion**

| Active | Passive (Agent retained) | Passive (Agent omitted) |
|--------|--------------------------|-------------------------|
| The teacher explains the rule. | The rule is explained by the teacher. | The rule is explained. |
| The boys flew the kite. | The kite was flown by the boys. | The kite was flown. (Note: "fly" → "flown") |

---

## 6. Layer 5 - MPPSC Mains Transformation & Translation Lab

**Transformation A: Active → Passive (Present Tense)**

| Active Source | Passive Target | Logic |
|---------------|----------------|-------|
| The teacher explains the rule. | The rule is explained by the teacher. | Present: is/are + V3 |
| She writes the letter. | The letter is written by her. | Present: is/are + V3 |
| They love this film. | This film is loved by them. | Present: is/are + V3 |

**Transformation B: Active → Passive (Past Tense)**

| Active Source | Passive Target | Logic |
|---------------|----------------|-------|
| He killed the snake. | The snake was killed by him. | Past: was/were + V3 |
| She lost her keys. | Her keys were lost by her. | Past: was/were + V3 |
| The manager approved the plan. | The plan was approved by the manager. | Past: was/were + V3 |

**Transformation C: Passive → Active**

| Passive Source | Active Target | Logic |
|----------------|---------------|-------|
| The rule is explained by the teacher. | The teacher explains the rule. | Agent → Subject |
| The letter was written by her. | She wrote the letter. | Subject → Agent |

**Translation Heuristic (Hindi → English):**

| Hindi Construction | English Equivalent | Voice Note |
|-------------------|--------------------|------------|
| सक्रिय वाक्य (active) | Retain Active Voice | Direct translation |
| अनुत्तरक्रिय वाक्य (passive) | Convert to Passive | Object → Subject |
| करा (kara - causative) | Complex transformation | Requires analysis |

**MPPSC Mains Rule:** When converting Active ↔ Passive, always: (1) identify the verb's transitivity, (2) preserve the tense exactly, (3) retain or omit the agent as required, (4) never change the core meaning.

---

## 7. Exam Traps (MPPSC Specific)

1. **Trap:** *The sun rises* - Cannot be passivized. - Incorrect: *The sun is risen.* Correct: Active voice only.
2. **Trap:** *He has finished the work.* - Incorrect passive: *The work has finished by him.* Correct: *The work has been finished by him.*
3. **Trap:** *Iron melts at 1535°C.* - Cannot be passivized (intransitive sense). - Incorrect: *Iron is melted at 1535°C.* (Only if agency is contextually established)
4. **Trap:** *The news is interesting.* - Incorrect passive attempt: *The news are interested.* Correct: News is singular; cannot be passivized for "interest".
5. **Trap:** *The cake was baked.* - Incomplete: Missing agent if required. Correct: *The cake was baked by my mother.* or *The cake was baked.* (if agent irrelevant)
6. **Trap:** *The musician was died last year.* - Invalid: Died is intransitive. Correct: *The musician died last year.* (Active only).
7. **Trap:** *She was married to him in 2010.* - Valid passive of "He married her in 2010." Correct structure.
8. **Trap:** *The door is closed.* - Ambiguous: Can be state verb (adjective) or passive of "close". Context determines.

---

## 8. Word Budget & Deliverables

| Deliverable | Target | Actual |
|-------------|--------|--------|
| BLUEPRINT-ST03-ACTIVE-PASSIVE.md | ≤ 900 words | - |
| 03-active-passive.html | ≤ 650 words (prose) | - |
| Embedded SVG decision tree | 1 figure | - |
| Cross-book consensus table | 1 table | - |
| Trap formulation table | 4 tables | - |
| Transformation lab table | 3 tables | - |

---

## 9. Compliance Checklist

- [ ] Zero em-dashes (`-`) and zero en-dashes (`-`) - use hyphens (`-`)
- [ ] No `<script>` tags, no external CSS/fonts, no CDN links
- [ ] Relative forward-slash (`/`) paths only
- [ ] `@media print` CSS included
- [ ] Pure vector SVG, no raster images
- [ ] 5-layer anatomy present
- [ ] Cross-book consensus table includes all 4 authorities + MPPSC
- [ ] Hindi → English translation heuristic included
- [ ] No monolithic paragraph walls - subdivide into Trigger/Mechanism/Outcome/Exam Trap
- [ ] Hierarchical headings assertive and distinct (H1 chapter, H2 modules, H3 mechanisms, H4 exam clauses)