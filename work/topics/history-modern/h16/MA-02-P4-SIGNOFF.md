# MA-02 Phase P4 Visual Plan Ratification and Ruling

**Document Type:** Master Architect Signoff and Protocol Ruling
**Author:** Lead Chapter Architect (Gemini Flash High)
**Target Artifact:** work/topics/history-modern/h16/VISUAL-PLAN.md (sha256: b3a309b7b452f1fbca780fbb, 40,151 bytes)
**Governing Inputs:**
- work/topics/history-modern/h16/MASTER-DEEPAI-DIRECTIVE-CHIEF2.md
- work/topics/history-modern/h16/P4-VERIFICATION-NOTES.md
- work/topics/history-modern/h16/PHASE-PROTOCOL-ALIGNMENT.md
- rchitecture/kimi for webapp.md and rchitecture/rag claude for webapp.md
**Zero-Dash Certification:** Pure ASCII. 0 em dashes (U+2014), 0 en dashes (U+2013).

---

## 1. Formal Ruling: RATIFIED WITH CONDITIONS

The Phase P4 Visual and Representation Plan (work/topics/history-modern/h16/VISUAL-PLAN.md) submitted by H16-P4-01 is hereby **RATIFIED WITH CONDITIONS**.

The architectural scaffolding is fundamentally sound:
1. It defines seven concrete visual modalities with strict CSS classes and semantic markup.
2. It satisfies the core acceptance criteria that every station includes at least one figure with a complete, structured accessibility text twin (sr-only).
3. It provides argued, pedagogical refusals for S3 (debt loop vs costume drama) and S5 (Bengal fiscal engine vs combat drama).
4. Section 7 directly resolves the P12 technical audit defects (break-inside, orphans, widows, page-break rules, responsive fluid layouts).

However, because completeness is a gate against the architecture and not merely an internal property of a clean markdown file, this plan is **CONDITIONALLY FROZEN** pending remediation of five specific architectural defects before production dispatches to Chief 2 (Omni Flow) or Kilo.

---

## 2. Adjudication of Mechanical Findings (F1 to F5)

### F1. Declaration of Question Answered per Visual (MANDATORY GATE REQUIREMENT)
- **Finding:** No visual declared the precise learner question it answers. The architecture explicitly mandates that every visual must satisfy: *What question does this visual answer?*
- **Ruling:** **UPHELD AND REQUIRED.** In the station budget table and per-station allocation blocks, each visual component must be accompanied by its explicit target learner question.
- **Remediation:** Add the declared learner question to each station visual specification before Phase P7.5.

### F2. Three Structural Options for Real Choices (STRONGLY REQUIRED)
- **Finding:** Alternative structural representations were only documented for the two refusals (S3, S5), but omitted where real design choices existed (e.g. S4 Diwani cash flow).
- **Ruling:** **ACCEPTED FOR STEPPERS AND MECHANISM DIAGRAMS.** For S1, S2, S4, and S6, the visual plan must explicitly record why the chosen modality (e.g., stepper vs mechanism diagram vs comparison table) best serves the cognitive goal over two discarded alternatives.

### F3. Separation of Chief 2 Scene Images vs Vector SVGs and Missing Manifest (BLOCKING)
- **Finding:** Section 8.3 instituted a blanket ban on raster images and attempted to specify 16:9 historical scene cards as inline SVG geometry, omitting the Omni Flow image manifest required by Chief 2.
- **Ruling:** **OVERTURNED AND CORRECTED.**
  1. The blanket ban in Section 8.3 applies strictly to *unanchored, decorative, non-semantic raster illustrations*.
  2. For the four accepted 16:9 scene cards (Stations S1, S2, S4, S6), the **Composite Modality Pattern** defined in Architecture Section 4.4 is the binding standard:
     - Background: 16:9 generated photographic/engraving plate created by Chief 2 (zero typography, zero baked-in text, historical period fidelity).
     - Foreground: Clean SVG overlay frame containing numbered circular callouts, focal vectors, and structural tags.
     - Auxiliary: Caption, *Illustrative scene, not a historical photograph* indicator, callout reference key, and screen-reader table text twin.
  3. **Chief 2 Image Manifest Schema:** P4 must emit the structured prompt and parameter manifest for the four scene plates (S1 naval choke-point, S2 fortified factory warehouse, S4 Clive receiving Diwani, S6 Dalhousie durbar / surrender of weapons) to enable Chief 2 execution.

### F4. Unmeasurable 32 Percent Printed-Area Cap (STRONGLY REQUIRED)
- **Finding:** Section 6 stated visual budgets of 28% to 32% of printable station area without measurement formulas or tooling.
- **Ruling:** **DELETED AS UNVERIFIED METRIC.** Replaced by a qualitative structural guard: *A station visual block shall not exceed one physical printed A4 page equivalent, and every visual component must fit within a single viewport without forcing vertical overflow across section headings.*

### F5. Aspect Ratio Conflict Adjudication (BINDING)
- **Finding:** Visual Plan uses viewBox 0 0 960 540 (16:9). Owner directive previously noted viewBox 0 0 960 480 (2:1).
- **Ruling:** **WINNER IS 16:9 (0 0 960 540).** For all composite scene plates and cards, true 16:9 aspect ratio (960x540) is established as canonical to match modern web displays and standard card proportions. Kilo standalone vector diagrams and flow steppers may use flexible viewBox heights (e.g., 0 0 960 480 or 0 0 960 360) based on semantic density.

---

## 3. Rulings on Architecture Alignment Items (A to F)

- **Item A (21-Stop Progression):** P4 is stop 6 of 21. Ratification records status against the 21-stop ledger.
- **Item B (Five Question Flows):** Goal statements (G) must be recorded before station drafting. Visual questions (F1) satisfy the visual inquiry requirement.
- **Item C (Three Status Axes):** Status of P4 is ARTIFACT: RATIFIED_WITH_CONDITIONS, CLAIMS: NOT_APPLICABLE, TEST: CONDITIONAL_PASS.
- **Item D (Track A Claim Ledger):** The 231 rows in H16-CLAIM-EVIDENCE-TABLE.md must be ingested into work/topics/history-modern/h16/context-ledger.yaml with stable alphanumeric IDs (H16-CLM-001 through H16-CLM-231).
- **Item E (Refusals Preserved):** The scene card refusals for S3 (Carnatic proxy wars) and S5 (Mysore/Maratha military expansion) are formally confirmed and ratified.
- **Item F (Tailwind and WebApp Expressibility):** All CSS utility classes and layout primitives are verified natively compatible with Tailwind CSS and the Next.js 14 print stylesheet.

---

## 4. Operational Next Steps

1. Commit work/topics/history-modern/h16/MA-02-P4-SIGNOFF.md as the authoritative ruling.
2. Formulate Goal Statements (G) for all six stations.
3. Emit the Chief 2 Image Generation Manifest for S1, S2, S4, and S6 scene cards.
4. Dispatch Station S5 authoring to Free DeepSeek Worker with strict zero-dash and no-inline-citation invariants.
