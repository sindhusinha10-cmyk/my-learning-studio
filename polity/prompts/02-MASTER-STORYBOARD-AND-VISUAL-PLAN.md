# MASTER STORYBOARD & VISUAL BLUEPRINT
## CHAPTER 02: MAKING OF THE CONSTITUTION (1946 TO 1950)
### Technical Specification for All 9 Vector SVGs & 5 Historical Scene Overlays

```
========================================================================================
VISUAL GRAMMAR STANDARD & EMBEDDED ASSET SPECIFICATION
TARGET MODULE: CHAPTER 02 (MAKING OF THE CONSTITUTION)
MANDATED ENGINE: NATIVE INLINE RESPONSIVE SVGS + OPTIMIZED 16:9 WEBP SCENE PLATES
PEDAGOGICAL INVARIANT: EVERY VISUAL MUST PROVE A CAUSAL CONSTITUTIONAL DOCTRINE.
ZERO-DASH COMPLIANCE: ZERO EM-DASH CHARACTERS AND ZERO EN-DASH CHARACTERS ACROSS ALL CODE & COPY.
========================================================================================
```

---

## 1. Executive Visual Inventory

Chapter 02 features 14 integrated visual assets structured to eliminate monolithic text walls and make constitutional machinery instantly clear:

* **Part 1 (Demand and Design)**:
  - **Figure 2.1 (SVG `ladder`)**: Five Stages Between a British Plan and a Written Constitution (1946 to 1949).
  - **Figure 2.2 (SVG `seats`)**: The Assembly of 1946, Seat by Seat (389 planned, 296 elected, 93 nominated).
  - **Figure 2.3 (SVG `flow`)**: How a Vote Became a Seat: The Two Indirect Communal Filters.
  - **Plate 02-I1 (Scene)**: The Inaugural Assembly (9 December 1946).
* **Part 2 (The Assembly at Work)**:
  - **Figure 2.4 (SVG `stack`)**: The Objectives Resolution, Clause by Clause (13 December 1946).
  - **Figure 2.5 (SVG `delta`)**: What Partition Did to the Arithmetic of the House (389 to 299).
  - **Plate 02-I2 (Scene)**: Jawaharlal Nehru Moving the Objectives Resolution (13 December 1946).
* **Part 3 (Committees and Drafting)**:
  - **Figure 2.6 (SVG `tree`)**: The Eight Major Committees and Four Steering Chairmen.
  - **Figure 2.7 (SVG `flow`)**: How the Draft Was Made, Circulated, and Debated (1947 to 1948).
  - **Plate 02-I3 (Scene)**: Dr. Ambedkar and the Drafting Committee in Room 29.
* **Part 4 (Adoption, Artistry & Commencement)**:
  - **Figure 2.8 (SVG `timeline`)**: Three Readings, Thirteen Months, One Text.
  - **Figure 2.9 (SVG `story`)**: The Final Three Months: Adoption, Signature, and Commencement.
  - **Plate 02-I4 (Scene)**: Prem Behari Raizada and Beohar Rammanohar Sinha (Calligraphy & Art).
  - **Plate 02-I5 (Scene)**: Dr. Rajendra Prasad and Members Signing the Constitution (24 Jan 1950).

---

## 2. Technical Blueprint: The 9 Embedded Responsive SVGs

---

### Figure 2.1: The Custody Chain (1946 to 1949)
* **DOM ID**: `making-of-constitution-fig-1`
* **Layout Geometry**: `ladder` (vertical ascending stepper).
* **ViewBox**: `0 0 980 694`. Background: `#fbf7ef`.
* **Data Hierarchy**:
  1. Tier 1 (1946 The Design): Cabinet Mission paragraph allots 389 seats and invents the indirect electoral college. Fill: `#f7f0dc`, Stroke: `#8a6d1f`.
  2. Tier 2 (1946 The Election): Provincial assemblies choose members, 1 seat per million, by community. Fill: `#fdf0e6`, Stroke: `#c2410c`.
  3. Tier 3 (1946 The Room): 207 members sit on 9 December; League stays away, and arithmetic shifts. Fill: `#ececf7`, Stroke: `#3b3b98`.
  4. Tier 4 (1947 The Drafting): Sovereignty arrives on 15 August; seven men turn resolution into clauses. Fill: `#e6f2ec`, Stroke: `#14684f`.
  5. Tier 5 (1949 The Text): Three readings, 165 sitting days, adopted on 26 November. Fill: `#fbeaec`, Stroke: `#a51d2d`.
* **Analytical Note Band (`WHAT THIS SHOWS`)**:
  "Read the rungs as a chain of custody. The Mission writes arithmetic, provincial assemblies write membership, membership writes resolution, resolution becomes draft, and draft becomes text. Every later constitutional controversy attacks one of these five links."

---

### Figure 2.2: The Seating Grid (389 Seats in Seating Order)
* **DOM ID**: `making-of-constitution-fig-2`
* **Layout Geometry**: `seats` (matrix grid of 389 distinct rectangular tiles).
* **ViewBox**: `0 0 980 441`. Background: `#fbf7ef`.
* **Data Mapping**:
  - 208 Congress seats: Solid indigo (`#3b3b98`).
  - 73 Muslim League seats: Deep forest green (`#14684f`).
  - 15 Independents and minor parties: Amber gold (`#8a6d1f`).
  - 93 Princely States nominated seats: Terracotta burnt orange (`#c2410c`).
* **Analytical Note Band (`WHAT THIS SHOWS`)**:
  "Visualizes the balance of power on the floor. While the Congress commanded a strong working majority, the nominated princely block represented nearly a quarter of the House, explaining the careful federal concessions made to princely rulers."

---

### Figure 2.3: The Two Indirect Communal Filters
* **DOM ID**: `making-of-constitution-fig-3`
* **Layout Geometry**: `flow` (horizontal 4-stage pipeline).
* **ViewBox**: `0 0 980 304`. Background: `#fbf7ef`.
* **Data Pipeline**:
  - Step 1: Registered voters on 1935 Act property/education roll (~15% of adult population).
  - Arrow to Step 2: Provincial Legislative Assemblies elected in spring 1946.
  - Arrow to Step 3: Proportional representation by single transferable vote inside communal caucuses (General, Muslims, Sikhs).
  - Arrow to Step 4: Final delegate seated in Constituent Assembly at 1 seat per million population.
* **Analytical Note Band (`WHAT THIS SHOWS`)**:
  "Shows why the Assembly was criticized as indirectly elected. Two successive institutional filters separated the common citizen from the delegate, yet this very body chose to grant universal, direct adult franchise to every Indian citizen."

---

### Figure 2.4: The Objectives Resolution Stack
* **DOM ID**: `making-of-constitution-fig-4`
* **Layout Geometry**: `stack` (five horizontal expanding foundation strata).
* **ViewBox**: `0 0 980 608`. Background: `#fbf7ef`.
* **The 5 Philosophical Strata**:
  - Band 1: Sovereignty: Power derived solely from the people of India (bypassing the British Crown).
  - Band 2: Justice: Social, economic, and political justice guaranteed in unity.
  - Band 3: Equality: Equality of status, opportunity, and equality before the law.
  - Band 4: Freedom: Thought, expression, belief, faith, worship, vocation, association, and action.
  - Band 5: Safeguards: Explicit constitutional protections for minorities, backward classes, and tribal areas.
* **Analytical Note Band (`WHAT THIS SHOWS`)**:
  "The Objectives Resolution structured the core goals before any machinery was designed. The 1950 Preamble is this document, distilled and made legally operative."

---

### Figure 2.5: Partition and the Arithmetic Shift (389 to 299)
* **DOM ID**: `making-of-constitution-fig-5`
* **Layout Geometry**: `delta` (side-by-side comparative balance ledger).
* **ViewBox**: `0 0 980 442`. Background: `#fbf7ef`.
* **Data Comparison**:
  - Left Column (Cabinet Mission Blueprint, May 1946): 389 total seats (292 Governor provinces + 4 Chief Commissioners + 93 Princely states). Weak center, compulsory provincial grouping, communal vetoes.
  - Center Vector (The Crucible of 1947): Partition, withdrawal of Muslim League territories, Mountbatten Plan, Indian Independence Act 1947.
  - Right Column (Sovereign Assembly, 31 December 1947): 299 total seats (229 provincial delegates + 70 acceding princely states). Strong Center, single citizenship, indissoluble Union with unitary tilt.
* **Analytical Note Band (`WHAT THIS SHOWS`)**:
  "The departure of ninety members fundamentally reshaped the constitutional architecture. An unworkable, decentralized confederation was converted by the reality of Partition into a strong, centralized Union capable of preserving national integrity."

---

### Figure 2.6: The Eight Major Committees & Four Chairmen
* **DOM ID**: `making-of-constitution-fig-6`
* **Layout Geometry**: `tree` (radial organizational network).
* **ViewBox**: `0 0 980 644`. Background: `#fbf7ef`.
* **The 4 Functional Clusters**:
  1. Jawaharlal Nehru Cluster: Union Powers Committee, Union Constitution Committee, States Negotiating Committee (Federal Architecture).
  2. Sardar Vallabhbhai Patel Cluster: Provincial Constitution Committee, Advisory Committee on Fundamental Rights, Minorities, and Tribal Areas (Rights and Integration).
  3. Dr. Rajendra Prasad Cluster: Steering Committee, Rules of Procedure Committee (House Governance and Procedural Neutrality).
  4. Dr. B.R. Ambedkar Cluster: Drafting Committee (Legal Synthesis and Statutory Drafting).
* **Analytical Note Band (`WHAT THIS SHOWS`)**:
  "Demonstrates Granville Austin's observation of an oligarchy of consensus. Four leaders distributed the institutional responsibilities, debated contentious issues informally, and steered the text through the Assembly."

---

### Figure 2.7: The Life Cycle of the Draft (1947 to 1948)
* **DOM ID**: `making-of-constitution-fig-7`
* **Layout Geometry**: `flow` (iterative legal lifecycle).
* **ViewBox**: `0 0 980 322`. Background: `#fbf7ef`.
* **Five Evolutionary Milestones**:
  - Milestone 1: Sir B.N. Rau compiles initial constitutional draft (243 Articles, 13 Schedules, Oct 1947).
  - Milestone 2: Drafting Committee appointed (29 Aug 1947) sits for 141 days revising text.
  - Milestone 3: First Draft published (February 1948) and opened to nationwide public scrutiny for eight months.
  - Milestone 4: Special Committee incorporates public suggestions and prints revised Draft (October 1948).
  - Milestone 5: Clause-by-clause Second Reading opens in Constitution Hall (15 November 1948).
* **Analytical Note Band (`WHAT THIS SHOWS`)**:
  "No colonial statute had ever been opened to public notice. The circulation of the Draft in 1948 invited hundreds of memorandums from universities, bar associations, and municipal bodies, democratizing the draft before the final vote."

---

### Figure 2.8: The Three Readings Vector
* **DOM ID**: `making-of-constitution-fig-8`
* **Layout Geometry**: `timeline` (horizontal legislative milestone axis).
* **ViewBox**: `0 0 980 320`. Background: `#fbf7ef`.
* **Milestone Chronology**:
  - First Reading (4 to 9 November 1948): General debate on the Draft as a whole; introducing the philosophy and structure.
  - Second Reading (15 November 1948 to 17 October 1949): Clause-by-clause scrutiny; 7,635 amendments tabled, 2,473 actually moved and debated across 114 sittings.
  - Third Reading (14 to 26 November 1949): Final review of polished text; passage of Ambedkar's motion: 'that the Constitution as settled by the Assembly be passed'.
* **Analytical Note Band (`WHAT THIS SHOWS`)**:
  "Proves that the text was rigorously scrutinized. The eleven months spent on the Second Reading demonstrate that the Assembly did not merely rubber-stamp the Drafting Committee's clauses."

---

### Figure 2.9: Adoption, Signature, and Commencement
* **DOM ID**: `making-of-constitution-fig-9`
* **Layout Geometry**: `story` (four distinct constitutional thresholds).
* **ViewBox**: `0 0 980 362`. Background: `#fbf7ef`.
* **Sequence**:
  1. Adoption: 26 November 1949: Assembly adopts Constitution; Article 394 immediately brings fifteen provisions into active force (Citizenship, Elections, Provisional Parliament).
  2. Signature: 24 January 1950: 284 members append original signatures to calligraphed master copies in Central Hall.
  3. First Executive: 24 January 1950: Dr. Rajendra Prasad unanimously elected first President of India.
  4. Commencement: 26 January 1950: Full Constitution comes into force, commemorating the 1930 Lahore declaration of Purna Swaraj.
* **Analytical Note Band (`WHAT THIS SHOWS`)**:
  "Clarifies the distinct legal meaning of adoption, signature, and commencement, eliminating the common examination error of conflating 26 November 1949 with 26 January 1950."

---

## 3. Integration with Production Assets

1. All SVG diagrams must be written directly into `polity/book/02-making-of-constitution.html` using the established CSS classes: `.fig`, `.fig svg`, `.note_band`, `.fignum`, and `figcaption`.
2. All 5 scene artworks must be generated via the master operational prompts in `polity/prompts/02-MASTER-OPERATIONAL-IMAGE-PROMPT.md`, placed in `image repo/02 chapter/`, and symlinked into `polity/assets/img/`.
3. The scenes gallery in `polity/scenes.html` must be updated with an H2 section for Chapter 02 containing figures `02-i1` through `02-i5`.
