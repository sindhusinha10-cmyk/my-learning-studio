---
phase: 1
plan: 3
wave: 2
depends_on: ["02"]
files_modified:
  - subjects/polity/01-blueprints/part-01/ch-01c/00-chapter-01c-master-blueprint.md
  - subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.1-act-of-1858-and-councils-act-1861.md
  - subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.2-councils-act-1892-and-morley-minto-1909.md
  - subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.3-goi-act-1919-dyarchy-and-poona-pact.md
  - subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.4-goi-act-1935-and-independence-act-1947.md
autonomous: true
user_setup: []

must_haves:
  truths:
    - "Four modular atom blueprints authored matching the 4-pillar pedagogical architecture (Trigger, Mechanism, Outcome, Exam Trap)."
    - "Three visual representation options (Option A table, Option B primary SVG, Option C alternative SVG) specified with accessible text twins and 45-second sketches per atom."
    - "Full prose model answers for 3-marker (15 to 20 words), 5-marker (50 to 60 words), and 11-marker (200 words) questions in each atom."
    - "Zero em-dashes and zero en-dashes across all blueprint files."
  artifacts:
    - subjects/polity/01-blueprints/part-01/ch-01c/00-chapter-01c-master-blueprint.md
    - subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.1-act-of-1858-and-councils-act-1861.md
    - subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.2-councils-act-1892-and-morley-minto-1909.md
    - subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.3-goi-act-1919-dyarchy-and-poona-pact.md
    - subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.4-goi-act-1935-and-independence-act-1947.md
---

# Plan 1.3: Chapter 01C 4-Atom Pedagogical Blueprints & 3 Visual Options

<objective>
Author the comprehensive master blueprint and four atomic blueprints for Chapter 01C (Crown Rule and Transfer of Power 1858 to 1947). Structure each atom around the 4-pillar pedagogical framework (Trigger, Mechanism, Outcome, Exam Trap), specify three distinct visual representation options with 80-100 word accessible text twins and 45-second ballpoint sketches, and write complete MPPSC model answers.

Purpose: Deliver locked pedagogical specifications ready for immediate HTML fragment assembly.
Output: Master blueprint `00-chapter-01c-master-blueprint.md` and four atom blueprints `01C.1` through `01C.4`.
</objective>

<context>
Load for context:
- .gsd/SPEC.md
- subjects/polity/00-source-vault/keymap-01c.md
- subjects/polity/00-source-vault/chapter-01c-cross-book-gap-analysis.md
- subjects/polity/01-blueprints/part-01/ch-01b/00-chapter-01b-master-blueprint.md
</context>

<tasks>

<task type="auto">
  <name>Author Atom Blueprints 01C.1 and 01C.2</name>
  <files>
    subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.1-act-of-1858-and-councils-act-1861.md
    subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.2-councils-act-1892-and-morley-minto-1909.md
  </files>
  <action>
    Draft Atom Blueprints 01C.1 and 01C.2 following the sovereign StudyForge template:
    1. 01C.1 (1858 &amp; 1861):
       - Trigger: 1857 Great Revolt and failure of Company military governance.
       - Mechanism: Abolition of Double Government; Secretary of State + 15 Council; Viceroy; Portfolio System; Bombay/Madras devolution; Ordinances.
       - Visual Spec: Option A (1858 vs 1861 Table), Option B (Imperial Crown Command Architecture SVG, viewBox 0 0 950 400), Option C (Council Geometry Network SVG).
       - Model Answers: 3m (Secretary of State), 5m (Significance of 1861 Act), 11m (Contrasting 1858 Centralization with 1861 Devolution).
    2. 01C.2 (1892 &amp; 1909):
       - Trigger: Rise of Indian National Congress (1885) and demand for representative councils.
       - Mechanism: 1892 Budget discussion &amp; indirect nomination; 1909 Central Council expansion (16 to 60), non-official majorities in provinces, supplementary questions, S.P. Sinha, separate electorates for Muslims.
       - Visual Spec: Option A (1892 vs 1909 Table), Option B (Separate Electorates &amp; Deliberative Expansion Matrix SVG, viewBox 0 0 950 400), Option C (Provincial vs Central Circle Hierarchy SVG).
       - Model Answers: 3m (Morley-Minto Reforms), 5m (Dual Character of 1909 Act), 11m (Evaluation of Communal Electorates and Legislative Rights).
    AVOID: Any em-dash or en-dash characters.
  </action>
  <verify>
    python tools/nodash.py "f:/Code by Akshat/mppsc/subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.1-act-of-1858-and-councils-act-1861.md"
  </verify>
  <done>
    01C.1 and 01C.2 blueprints exist with all 4 pillars, 3 visual options, model answers, and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Atom Blueprints 01C.3 and 01C.4</name>
  <files>
    subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.3-goi-act-1919-dyarchy-and-poona-pact.md
    subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.4-goi-act-1935-and-independence-act-1947.md
  </files>
  <action>
    Draft Atom Blueprints 01C.3 and 01C.4:
    1. 01C.3 (1919 Dyarchy &amp; 1932 Poona Pact):
       - Trigger: World War I, Home Rule agitation, Montagu Declaration (August 1917).
       - Mechanism: Provincial Dyarchy (Transferred vs Reserved subjects); Central Bicameralism; Central PSC (1926); Communal Award &amp; Poona Pact (Yerwada Jail, joint electorates + 147 reserved seats).
       - Visual Spec: Option A (Transferred vs Reserved Matrix), Option B (Provincial Dyarchy Two-Track Friction Swimlane SVG, viewBox 0 0 950 400), Option C (Central Bicameral Stepper SVG).
       - Model Answers: 3m (Dyarchy Definition), 5m (Flaws of Provincial Dyarchy), 11m (Montford Reforms and Poona Pact Compromise).
    2. 01C.4 (1935 Federal Chassis &amp; 1947 Independence):
       - Trigger: Simon Commission Report, Round Table Conferences, White Paper of 1933.
       - Mechanism: Proposed All-India Federation and central dyarchy (unimplemented); Provincial Autonomy (1937 to 1939); Three Lists (Federal 59, Provincial 54, Concurrent 36); Federal Court 1937; Reserve Bank of India 1935; Indian Independence Act 1947 (Partition, lapsing paramountcy, sovereign Constituent Assembly).
       - Visual Spec: Option A (1935 vs 1947 Grid), Option B (The 1935 Federal Chassis to 1950 Republic Blueprint Stepper SVG, viewBox 0 0 950 400), Option C (Partition Boundary &amp; Dominion Flowchart SVG).
       - Model Answers: 3m (GOI Act 1935), 5m (Salient Features of 1935 Act), 11m (The 1935 Act as the Administrative Chassis of the 1950 Indian Constitution).
    AVOID: Any em-dash or en-dash characters.
  </action>
  <verify>
    python tools/nodash.py "f:/Code by Akshat/mppsc/subjects/polity/01-blueprints/part-01/ch-01c/atoms/01C.4-goi-act-1935-and-independence-act-1947.md"
  </verify>
  <done>
    01C.3 and 01C.4 blueprints exist with all required pedagogical scaffolding and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Chapter 01C Master Blueprint & Synthesis Matrix</name>
  <files>
    subjects/polity/01-blueprints/part-01/ch-01c/00-chapter-01c-master-blueprint.md
  </files>
  <action>
    Consolidate all atoms into the master chapter blueprint:
    1. Synthesis of the 90-year transition from direct Crown autocracy (1858) to sovereign constitutional democracy (1947).
    2. Master Crown Rule Comparison Matrix across all 6 statutes (Head of Govt, London Office, Indian Representation, Provincial Status, Constitutional Legacy).
    3. Update `subjects/polity/blueprint-studio.html` to lock Chapter 01C blueprint state.
  </action>
  <verify>
    python tools/nodash.py "f:/Code by Akshat/mppsc/subjects/polity/01-blueprints/part-01/ch-01c/00-chapter-01c-master-blueprint.md"
  </verify>
  <done>
    Master blueprint 00-chapter-01c-master-blueprint.md is complete, clean of dashes, and ready for production assembly.
  </done>
</task>

</tasks>
