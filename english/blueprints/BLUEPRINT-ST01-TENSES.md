# BLUEPRINT-ST01-TENSES: Tenses & Aspectual Bounding

**Station ID:** ST01  
**Station Title:** Tenses & Aspectual Bounding  
**Volume:** MPPSC General English (Paper 5) - Volume 5  
**Branch:** arena/861081c9-mp  
**Author:** Implementor 3 (Clime)  
**Supervising Auditor:** Auditor 2  

---

## 1. Station Scope & Logic Map

This station teaches English tense-aspect as a formal logic engine rather than a rote memory list. Every rule is derived from a linguistic axiom and expressed as a binary decision tree.

**Sub-topics covered:**
- Present Perfect vs Simple Past logical continuum (present relevance vs past detachment)
- `Since` vs `For` temporal anchors (point-in-time vs duration)
- Aspectual bounding: perfective vs imperfective, continuous vs simple
- Tense consistency in subordinate clauses (Sequence of Tenses)
- Conditional tense patterning (zero, first, second, third)

---

## 2. Layer 1 - The Logical & Mathematical Axiom

**Axiom:** Tense locates an event in time relative to speech time; aspect locates the internal temporal constituency of the event (bounded vs unbounded).

| Dimension | Logical Operator | Set-Theory Interpretation |
|-----------|------------------|---------------------------|
| Tense (Past / Present / Future) | Event time E ≶ Speech time S | E before S / E simultaneous with S / E after S |
| Aspect (Simple / Continuous / Perfect) | Internal boundary present or absent | Bounded interval / Unbounded interval / Anterior interval |
| Polarity (Affirmative / Negative) | Set complement | Included set / Excluded set |

**Core formula:**
- Present Perfect: E before S, but result-state R holds at S (E ∩ R ≠ ∅)
- Simple Past: E before S, no result-state asserted at S (R = ∅)

---

## 3. Layer 2 - Embedded SVG Logic Tree Specification

**SVG container:** `<svg viewBox="0 0 1100 600" xmlns="http://www.w3.org/2000/svg">`

**Decision flow (binary):**

```
START: Input Sentence
  |
  v
[Diamond 1] Is there a time marker in the past? (yesterday, last week, in 2010)
  | YES                          | NO
  v                              v
[Terminal: Simple Past]      [Diamond 2] Is there present relevance?
                                  | YES              | NO
                                  v                  v
                            [Diamond 3] Duration or point?   [Terminal: Simple Present]
                                | for (duration) | since (point)
                                v                v
                          [Terminal: Present   [Terminal: Present Perfect]
                            Perfect Continuous]    (with since)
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
| Present Perfect with past time adverbial (*I have seen him yesterday*) | Incorrect | Incorrect | Incorrect | Incorrect | Consistently marked wrong in error-spotting |
| Since vs For (*since 2010* / *for ten years*) | Point vs duration | Point vs duration | Point vs duration | Point vs duration | High-frequency error-spotting trap |
| Past Simple for completed past actions | Standard | Standard | Standard | Standard | Default for narrated past events |
| Present Perfect for indefinite past (*I have been to Bhopal*) | Standard | Standard | Standard | Standard | Tested in transformation questions |
| Sequence of Tenses in indirect speech | Backshift mandatory | Backshift when reporting verb is past | Backshift when reporting verb is past | Backshift mandatory | MPPSC mains translation standard |

**Consensus:** All four authorities agree that Present Perfect cannot co-occur with a definite past time adverbial. All four agree `since` marks a point and `for` marks a duration.

**Divergence:** Swan notes American English increasingly accepts Past Simple where British English requires Present Perfect (*Did you have breakfast?* vs *Have you had breakfast?*). MPPSC follows British standard.

---

## 5. Layer 4 - Mathematical Inversion & Trap Formulation

**Trap 1: Present Perfect + Definite Past Adverbial**

| Form | Formula | Status |
|------|---------|--------|
| Correct | S + has/have + V3 + [indefinite time / no time] | Valid |
| Incorrect | S + has/have + V3 + [yesterday / last week / in 2010] | Invalid (MPPSC error-spotting) |
| Correction | S + V2 + [definite past time] | Valid |

**Trap 2: Since vs For inversion**

| Anchor | Formula | Example |
|--------|---------|---------|
| `since` | S + has/have + V3 + since + Point-in-Time | He has lived here since 2010. |
| `for` | S + has/have + V3 + for + Duration | He has lived here for ten years. |
| Inversion trap | `since` + Duration / `for` + Point | Marked wrong |

**Trap 3: Present Perfect vs Simple Past with `just`, `already`, `yet`**

| Adverbial | Preferred Aspect | MPPSC Pattern |
|-----------|-----------------|---------------|
| `just` | Present Perfect | He has just arrived. |
| `already` | Present Perfect | She has already left. |
| `yet` | Present Perfect (negative / question) | Have you finished yet? |

---

## 6. Layer 5 - MPPSC Mains Transformation & Translation Lab

**Transformation 1: Simple Past → Present Perfect (when result-state holds)**

| Source (Simple Past) | Target (Present Perfect) | Logic |
|----------------------|--------------------------|-------|
| He lost his keys. (and still hasn't found them) | He has lost his keys. | Result-state at speech time |
| She wrote the letter. (focus on completion) | She has written the letter. | Focus on present result |

**Transformation 2: Present Perfect → Simple Past (when definite past time is added)**

| Source (Present Perfect) | Target (Simple Past) | Logic |
|--------------------------|----------------------|-------|
| I have seen that film. | I saw that film last night. | Definite past time overrides perfect |

**Translation Heuristic (Hindi → English):**

| Hindi Tense Marker | English Equivalent | Aspectual Note |
|--------------------|--------------------|----------------|
| हुआ / हुई / हुए (hua / hui / hue) | Simple Past | Completed action, no present relevance |
| चुका है / चुकी है / चुके हैं (chuka hai / chuki hai / chuke hain) | Present Perfect | Completed action with present relevance |
| रहा है / रही है / रहे हैं (raha hai / rahi hai / rahe hain) | Present Continuous | Unbounded, ongoing at speech time |
| रहे--ा / रहे--ी / रहें--े (rahega / rahegi / rahenge) | Future Simple / Future Continuous | Unbounded future |

**MPPSC Mains Translation Rule:** When Hindi uses चुका है (chuka hai), always render as Present Perfect in English. When Hindi uses था / थे (tha / the), render as Simple Past.

---

## 7. Exam Traps (MPPSC Specific)

1. **Trap:** *I am living in Bhopal since 2010.* - Incorrect. Correct: *I have been living in Bhopal since 2010.* (since + point requires perfect continuous)
2. **Trap:** *He has gone to Delhi yesterday.* - Incorrect. Correct: *He went to Delhi yesterday.* (definite past time excludes present perfect)
3. **Trap:** *I have seen him last Monday.* - Incorrect. Correct: *I saw him last Monday.*
4. **Trap:** *For* used with point-in-time (*for 2010*) - Incorrect. Correct: *since 2010.*

---

## 8. Word Budget & Deliverables

| Deliverable | Target | Actual |
|-------------|--------|--------|
| BLUEPRINT-ST01-TENSES.md | ≤ 900 words | - |
| 01-tenses-and-aspect.html | ≤ 650 words (prose) | - |
| Embedded SVG timeline | 1 figure | - |
| Cross-book consensus table | 1 table | - |
| Trap formulation table | 3 tables | - |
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
