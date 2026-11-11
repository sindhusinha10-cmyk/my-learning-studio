# BLUEPRINT-ST02-SVA: Subject-Verb Agreement & Collective Nouns

**Station ID:** ST02  
**Station Title:** Subject-Verb Agreement & Collective Nouns  
**Volume:** MPPSC General English (Paper 5) - Volume 5  
**Branch:** arena/861081c9-mp  
**Author:** Implementor 3 (Clime)  
**Supervising Auditor:** Auditor 2  

---

## 1. Station Scope & Logic Map

This station teaches Subject-Verb Agreement (SVA) as a formal logic engine for Indian competitive examinations. Every rule is derived from a linguistic axiom and expressed as a binary decision tree.

**Sub-topics covered:**
- Proximity rule vs. Distributive heads (*Neither...nor*, *Either...or*, *As well as*)
- Collective nouns and quantification set logic (*The committee is/are*, *A number of* vs. *The number of*)
- Indefinite pronouns as subjects (*Everyone, Someone, Nobody, All, Some, Most*)
- Singular/plural verb with *Each* and *Every*
- SVA with relative pronouns (*who/which/that*)
- SVA with existential constructions (*There is/There are*)
- SVA in questions and inverted structures
- SVA with compound subjects joined by *and* vs. *or/nor*

---

## 2. Layer 1 - The Logical & Mathematical Axiom

**Axiom:** Verb agreement is determined not by the nearest noun, but by the grammatical subject as the head of the determiner phrase (DP). The verb must agree with the subject in number (singular/plural) and person (1st/2nd/3rd), subject to quantificational constraints.

| Dimension | Logical Operator | Set-Theory Interpretation |
|-----------|------------------|---------------------------|
| Tense (Past / Present / Future) | Event time E ≶ Speech time S | E before S / E simultaneous with S / E after S |
| Subject Number (Singular / Plural) | DP-internal number feature | [uNum: sg] / [uNum: pl] |
| Quantifier Scope | Quantifier NP ⊃ Subject DP | Wide / Narrow scope interaction |

**Core formula:**
- *The committee **is**...* → Singular subject, singular verb (committee as unit)
- *The committee **are**...* → Plural verb, notional agreement (members acting individually)
- *A number of students **are**...* → Quantifier raising: *a number of* = plural
- *The number of students **is**...* → The number = singular head

**Core axiom for Indian competitive exams:** When a quantifier quantifies over a plural noun, the verb agrees with the quantifier's number feature, not the noun within its complement.

---

## 3. Layer 2 - Embedded SVG Logic Tree Specification

**SVG container:** `<svg viewBox="0 0 1100 600" xmlns="http://www.w3.org/2000/svg">`

**Decision flow (binary):**

```
START: Input Sentence
  |
  v
[Diamond 1] Is the subject a quantifier phrase (A number of, A lot of, Most, Some)?
  | YES                          | NO
  v                              v
[Terminal: Quantifier-agreement] [Diamond 2] Is the subject a collective noun (committee, team, jury, crowd, government)?
                                  | YES                     | NO
                                  v                         v
                            [Diamond 3] Do members act as unit or individuals?   [Terminal: Standard SVA]
                                                              | singular verb           | plural verb
                                                              v                         v
                                                        [Terminal: Singular]          [Terminal: Plural]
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
| Proximity rule (*Neither A nor B*) | Verb agrees with B (closest) | Verb agrees with B | Verb agrees with B | Verb agrees with B | High-frequency error-spotting trap |
| Distributive heads (*Either...or, Both...and*) | Verb agrees with closest/nor element | Verb agrees with closest | Verb agrees with closest | Verb agrees with closest | Tested in transformation questions |
| Collective nouns (*committee, team*) | Singular verb preferred | British: plural possible if individuals act separately | Singular preferred, plural in context | Singular preferred | MPPSC: always singular unless context clearly indicates individual action |
| *A number of* + plural | Plural verb | Plural verb | Plural verb | Plural verb | Consistent in PYQs |
| *The number of* + singular | Singular verb | Singular verb | Singular verb | Singular verb | Consistent in PYQs |
| Indefinite pronouns (*Everyone, Someone*) | Always singular | Always singular | Always singular | Always singular | Consistent in PYQs |
| *There is/are* + compound subject | Verb agrees with grammatical subject | Verb agrees with grammatical subject | Verb agrees with grammatical subject | Verb agrees with grammatical subject | Tested in error-spotting |
| *As well as / Along with / Together with* | Singular verb (head rule) | Singular verb (head rule) | Singular verb (head rule) | Singular verb (head rule) | MPPSC: singular verb required |

**Consensus:** All five authorities agree on the core hierarchy: quantifiers determine agreement, collective nouns default to singular, proximity rule applies only with *neither/nor* and *either/or*, and *as well as/along with/together with* always take singular verb.

**Divergence:** Swan notes British English allows plural verb with collective nouns when members act separately. MPPSC follows the singular-default rule with narrow contextual exception.

---

## 5. Layer 4 - Mathematical Inversion & Trap Formulation

**Trap 1: Proximity Rule with Neither/Nor/Either/Or**

| Form | Formula | Status |
|------|---------|--------|
| Correct | *Neither the teacher nor the students* **was** absent. | Valid (verb agrees with closest noun) |
| Incorrect | *Neither the students nor the teacher* **were** absent. | Invalid (MPPSC standard) |
| Correction | *Neither the students nor the teacher* **was** absent. | Valid |

**Trap 2: Collective Nouns**

| Form | Formula | Status |
|------|---------|--------|
| Correct | *The committee* **has** approved the resolution. | Valid (committee as unit) |
| Incorrect | *The committee* **have** approved the resolution. | Invalid (MPPSC default) |
| Correction | *The committee members* **have** approved the resolution. | Valid (members as individuals) |

**Trap 3: Quantifier Agreement**

| Form | Formula | Status |
|------|---------|--------|
| Correct | *A number of students* **are** participating. | Valid |
| Incorrect | *The number of students* **are** participating. | Invalid |
| Correction | *The number of students* **is** participating. | Valid |

**Trap 4: As well as / Along with / Together with**

| Form | Formula | Status |
|------|---------|--------|
| Correct | *The teacher, along with the students, is* present. | Valid |
| Incorrect | *The teacher, along with the students, are* present. | Invalid |
| Correction | *The teacher, along with the students, is* present. | Valid |

**Trap 5: Indefinite Pronouns**

| Form | Formula | Status |
|------|---------|--------|
| Correct | *Everyone* **has** arrived. | Valid |
| Incorrect | *Everyone* **have** arrived. | Invalid |
| Correction | *Everyone* **has** arrived. | Valid |

---

## 6. Layer 5 - MPPSC Mains Transformation & Translation Lab

**Transformation A: Active → Passive (with SVA change)**

| Source (Active) | Target (Passive) | Logic |
|-----------------|------------------|-------|
| The teacher explains the rule. | The rule is explained by the teacher. | SVA unchanged (teacher → rule) |
| The boys play cricket. | Cricket is played by the boys. | SVA unchanged (boys → cricket) |

**Transformation B: SVA Correction**

| Incorrect Source | Correct Target | Logic |
|------------------|----------------|-------|
| *The committee have* decided. | *The committee has* decided. | Committee as unit |
| *A number of boy* **are** playing. | *A number of boys* **are** playing. | Quantifier + plural noun |
| *Neither Hari nor Ram* **are** here. | *Neither Hari nor Ram* **is** here. | Proximity rule |

**Translation Heuristic (Hindi → English):**

| Hindi Tense Marker | English Equivalent | Aspectual Note |
|--------------------|--------------------|----------------|
| समूह (samūh - committee, team) | Singular verb | Collective noun takes singular verb in MPPSC |
| बहुत सारे (bahut sāre - a number of) | Plural verb | Quantifier raises to plural |
| प्रत्येक / हर (pratiha / har - each, every) | Singular verb | Distributive singular |
| सभी / सब (sab - all) | Depends on following noun | Singular if uncountable, plural if countable |
| कोई / कुछ (kī kuch - nobody, something) | Singular verb | Indefinite pronouns |

**MPPSC Mains Translation Rule:** When Hindi uses समूह (samūh) for committee/team, always render as singular verb in English. When Hindi uses बहुत सारे (bahut sāre), render as plural verb.

---

## 7. Exam Traps (MPPSC Specific)

1. **Trap:** *Neither the boys nor the teacher* **were** absent. - Incorrect. Correct: *Neither the boys nor the teacher* **was** absent. (Verb agrees with closest noun *teacher*)
2. **Trap:** *The committee* **have** decided the matter. - Incorrect. Correct: *The committee* **has** decided the matter. (MPPSC: committee as institutional unit)
3. **Trap:** *A number of boys* **is** playing. - Incorrect. Correct: *A number of boys* **are** playing. (Quantifier *a number of* takes plural verb)
4. **Trap:** *The number of students* **are** missing. - Incorrect. Correct: *The number of students* **is** missing. (*The number* is singular)
5. **Trap:** *The teacher, along with the students, are* absent. - Incorrect. Correct: *The teacher, along with the students, is* absent. (*As well as* takes singular verb)
6. **Trap:** *Everyone* **have** submitted the assignment. - Incorrect. Correct: *Everyone* **has** submitted the assignment. (Indefinite pronouns are always singular)
7. **Trap:** *There *were* many students who *has* passed. - Incorrect. Correct: *There *were* many students who *have* passed. (Existential *there* agrees with following noun; *who has/have* agrees with its antecedent)
8. **Trap:** *Each of the girls* **have** won a prize. - Incorrect. Correct: *Each of the girls* **has** won a prize. (*Each* is always singular)

---

## 8. Word Budget & Deliverables

| Deliverable | Target | Actual |
|-------------|--------|--------|
| BLUEPRINT-ST02-SVA.md | ≤ 900 words | - |
| 02-subject-verb-agreement.html | ≤ 650 words (prose) | - |
| Embedded SVG decision tree | 1 figure | - |
| Cross-book consensus table | 1 table | - |
| Trap formulation table | 5 tables | - |
| Translation heuristic table | 1 table | - |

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