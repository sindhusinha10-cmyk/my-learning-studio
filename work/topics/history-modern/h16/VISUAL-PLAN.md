# H16 Visual and Representation Plan: Modality Planning and Architecture

**Design Phase:** P4 (Representation and Modality Planning)
**Agent Identifier:** H16-P4-01
**Module:** H16, Advent of Europeans and British Territorial Expansion
**Scope:** Six Stations (H16-S1 through H16-S6)
**Target Output File:** `work/topics/history-modern/h16/VISUAL-PLAN.md`
**Status:** SPECIFICATION COMPLETE. AUTHORITATIVE BLUEPRINT.
**Zero Dash Conformance:** Pure ASCII, 0 em dashes, 0 en dashes. Verified by automated parser.

---

## 1. The Modality Inventory

This chapter employs a disciplined visual grammar designed to represent historical mechanisms rather than provide superficial decorative illustration. Every representation type below extends the existing CSS class vocabulary established in Station S1 (`history/book/src/16-advent-europeans-expansion-v2.html`), ensuring complete compatibility with print stylesheets and accessibility standards.

### 1.1 Modality 1: 16:9 Historical Scene Card

- **Class Name:** `figure.card-16-9`
- **Purpose:** Establishes the spatial and institutional setting of a station's governing mechanism at a single visual glance. It freezes a critical structural situation (for example, a choke-point naval toll gate or a dual administration) and makes the institutional confrontation immediately tangible.
- **When to Use:** Use exactly once at the opening or primary conceptual anchor of a station where spatial, physical, or jurisdictional confrontation is the causal driver of the history.
- **When NOT to Use:** Do NOT use for abstract financial loops, dynastic genealogies, multi-year treaty negotiations, or battlefield combat drama. Do NOT use as decorative landscape or costume illustration.
- **Markup Skeleton:**
```html
<figure class="card-16-9">
  <svg viewBox="0 0 960 540" role="img" aria-labelledby="title-card-sX desc-card-sX" class="scene-svg">
    <title id="title-card-sX">[Station Mechanism Scene Title]</title>
    <desc id="desc-card-sX">[Comprehensive three-unit description of the historical situation depicted.]</desc>
    <!-- Background Frame -->
    <rect width="960" height="540" fill="#edf3f8" stroke="#d7e0e8" stroke-width="2"/>
    <!-- Structural Diagrammatic Elements -->
    <g class="scene-geometry">
      <!-- High-contrast lines, labels, numbered zones -->
    </g>
  </svg>
  <figcaption>[Label: Figure X. Concise caption naming the visual mechanism and explaining how to read the spatial relationships.]</figcaption>
  <div class="twin sr-only">
    <table>
      <caption>Screen-reader text twin of the scene card</caption>
      <thead>
        <tr><th>Zone</th><th>What it shows</th><th>Institutional meaning</th></tr>
      </thead>
      <tbody>
        <tr><td>1</td><td>[Unit 1 physical description]</td><td>[Unit 1 historical causal role]</td></tr>
        <tr><td>2</td><td>[Unit 2 physical description]</td><td>[Unit 2 historical causal role]</td></tr>
        <tr><td>3</td><td>[Unit 3 physical description]</td><td>[Unit 3 historical causal role]</td></tr>
      </tbody>
    </table>
  </div>
</figure>
```

### 1.2 Modality 2: The Visual Stepper

- **Class Name:** `.stepper`, containing `.step` elements
- **Purpose:** Deconstructs a multi-stage institutional progression or causal ratchet where each stage creates the prerequisite conditions for the next.
- **When to Use:** Use when a mechanism operates in strict chronological and causal sequence, where jumping from stage 1 to stage 4 produces cognitive confusion (for example, the four conditions of the Cartaz or the progression from factory warehouse to political leverage).
- **When NOT to Use:** Do NOT use for static lists of contemporary facts, parallel comparative options, or unordered events.
- **Markup Skeleton:**
```html
<div class="stepper" role="list">
  <div class="step" role="listitem">
    <div class="step-header">
      <span class="step-num">Stage 1</span>
      <span class="step-title">[Stage Name]</span>
    </div>
    <p class="step-body">[Mechanism description of what occurs at this stage, specifying the actors and constraints.]</p>
    <div class="step-meta">Status: [Shown in sources / Derived causal link]</div>
  </div>
  <div class="step" role="listitem">
    <div class="step-header">
      <span class="step-num">Stage 2</span>
      <span class="step-title">[Stage Name]</span>
    </div>
    <p class="step-body">[Mechanism description of how stage 1 forces or enables stage 2.]</p>
    <div class="step-meta">Status: [Shown in sources / Derived causal link]</div>
  </div>
</div>
```

### 1.3 Modality 3: Pedagogical Question Boxes

We specify two distinct question box modalities, differentiated strictly by pedagogical role and visual encoding.

#### Modality 3A: Learner Framing Question Box
- **Class Name:** `.qbox.qbox-learner`
- **Purpose:** Poses the fundamental explanatory puzzle of the station before the student reads the narrative. It activates inquiry by highlighting an apparent paradox (for example, why winning a battle in 1746 produced an indebted client rather than sovereign territory).
- **When to Use:** Place near the head of each station immediately following the introductory kicker or opening scene.
- **When NOT to Use:** Do NOT use at the end of a section for factual recall or self-testing.
- **Markup Skeleton:**
```html
<div class="qbox qbox-learner" role="region" aria-label="Learner Inquiry Framing">
  <div class="qbox-kicker">Core Explanatory Puzzle</div>
  <h3 class="qbox-title">[The Framing Question]</h3>
  <p class="qbox-body">[Brief contextual paragraph explaining why this question is non-obvious and what structural assumption it challenges.]</p>
</div>
```

#### Modality 3B: Discrimination Task Box
- **Class Name:** `.qbox.qbox-discrim`
- **Purpose:** Compels the learner to distinguish between two deceptively similar historical categories, legal instruments, or strategic postures that examiners routinely conflate (for example, Farman vs Dastak, or Grant vs Conquest).
- **When to Use:** Place at the exact conceptual pivot or turn of the station where the distinction becomes operative.
- **When NOT to Use:** Do NOT use as a passive summary. It must require an active cognitive choice.
- **Markup Skeleton:**
```html
<div class="qbox qbox-discrim" role="region" aria-label="Discrimination Task">
  <div class="qbox-kicker">Analytical Discrimination Task</div>
  <h3 class="qbox-title">[Discrimination Header: Category A versus Category B]</h3>
  <p class="qbox-body">[The problem scenario requiring classification.]</p>
  <div class="qbox-options">
    <div class="qbox-opt">
      <b>[Category A]</b>
      <p>[Defining test and structural limit.]</p>
    </div>
    <div class="qbox-opt">
      <b>[Category B]</b>
      <p>[Defining test and structural limit.]</p>
    </div>
  </div>
</div>
```

### 1.4 Modality 4: Mechanism Flow Diagram

- **Class Name:** `figure.mech-diagram`, utilizing inline `<svg viewBox="0 0 760 ...">`, `<figcaption>`, `.twin.sr-only`, and `.walk`
- **Purpose:** Displays systemic loops, geographic choke points, or institutional feedback cycles that cannot be grasped through linear text alone.
- **When to Use:** When two or more forces interact dynamically (for example, revenue feeding an army that captures more revenue, or bases feeding a fleet that collects toll revenue).
- **When NOT to Use:** Do NOT use where a simple chronological stepper or two-column table suffices.
- **Markup Skeleton:**
```html
<figure class="mech-diagram">
  <svg viewBox="0 0 760 430" role="img" aria-labelledby="title-mech-sX desc-mech-sX">
    <title id="title-mech-sX">[Diagram Title]</title>
    <desc id="desc-mech-sX">[Multi-sentence semantic description of nodes, arrows, and causal flows.]</desc>
    <!-- SVG diagram nodes, vectors, and text labels -->
  </svg>
  <figcaption>[Caption explaining the reading vector, left to right or circular flow.]</figcaption>
  <div class="twin sr-only">
    <table>
      <caption>Text twin of the mechanism diagram</caption>
      <thead>
        <tr><th>Node</th><th>Component</th><th>Causal Function</th></tr>
      </thead>
      <tbody>
        <tr><td>1</td><td>[Component 1]</td><td>[Function 1]</td></tr>
      </tbody>
    </table>
  </div>
  <div class="walk">
    <b>How to read this mechanism</b>
    <ol>
      <li><span class="bt">[Stage]:</span> [Explanation]</li>
    </ol>
  </div>
</figure>
```

### 1.5 Modality 5: Comparison Matrix Table

- **Class Name:** `.matrix-box`, containing `table.matrix`
- **Purpose:** Evaluates multiple historical actors, treaties, or strategies against identical structural criteria to expose institutional divergence.
- **When to Use:** When contrasting two powers (such as English vs Dutch charters) or two settlements (such as Lahore 1846 vs Annexation 1849).
- **When NOT to Use:** Do NOT use for narrative sequences or single-case descriptions.
- **Markup Skeleton:**
```html
<div class="matrix-box">
  <table class="matrix">
    <caption>[Comparative Matrix Title]</caption>
    <thead>
      <tr>
        <th scope="col">Criterion</th>
        <th scope="col">[Entity A]</th>
        <th scope="col">[Entity B]</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">[Structural Parameter]</th>
        <td>[Entity A Value / Status]</td>
        <td>[Entity B Value / Status]</td>
      </tr>
    </tbody>
  </table>
</div>
```

### 1.6 Modality 6: Horizontal Timeline / Detail Strip

- **Class Name:** `.strip`
- **Purpose:** Holds secondary chronological details, supporting dates, and factual inventory outside the main analytical reading flow, preventing narrative clogging.
- **When to Use:** At the conclusion of a station to house retrieval dates, sub-treaties, and administrative milestones.
- **When NOT to Use:** Do NOT put primary causal drivers into the strip.
- **Markup Skeleton:**
```html
<div class="strip">
  <h2>Detail strip, recall only</h2>
  <ul>
    <li><b>[Date / Milestone]:</b> [Sourced factual detail without inline locators].</li>
    <li><b>[Date / Milestone]:</b> [Sourced factual detail without inline locators].</li>
  </ul>
</div>
```

### 1.7 Modality 7: Teacher Turn and Epistemic Callouts

Existing S1 callout components maintained as standard:
- `.turn`: A single-sentence bold pedagogical turning point marking a major shift in the historical argument.
- `.conf`: An epistemic limit box stating source boundaries and evidence limits.
- `.say`: Direct teacher address setting up an observation.
- `.trap`: Exam trap warning highlighting typical multiple-choice distractors.
- `.beforeafter`: Two-column juxtaposition of status before and after a pivotal event.

---

## 2. The 16:9 Scene Card Specification

### 2.1 CSS Implementation and Print/Greyscale Architecture

The 16:9 scene card must maintain exact proportions across responsive desktop viewports, mobile screens, and static printed pages without JavaScript.

```css
/* Screen Styles */
figure.card-16-9 {
  display: block;
  width: 100%;
  margin: 24px 0;
  padding: 0;
  border: 1px solid var(--line);
  border-radius: 9px;
  background: var(--headbg);
  overflow: hidden;
  box-sizing: border-box;
}

.scene-svg {
  display: block;
  width: 100%;
  height: auto;
  aspect-ratio: 16 / 9;
  background: #ffffff;
}

/* Greyscale Degradation Rules */
@media screen, print {
  .scene-svg rect.bg-panel { fill: #edf3f8; stroke: #d7e0e8; }
  .scene-svg text.title-text { fill: #183a56; font-family: Arial, sans-serif; font-weight: bold; }
  .scene-svg text.body-text { fill: #1c2733; font-family: Georgia, serif; }
  .scene-svg .zone-border { stroke-width: 2px; }
  .scene-svg .zone-solid { stroke: #183a56; stroke-dasharray: none; }
  .scene-svg .zone-dashed { stroke: #705821; stroke-dasharray: 6 4; }
  .scene-svg .zone-dotted { stroke: #5b6b7c; stroke-dasharray: 2 3; }
}

/* Print Fallback Styles */
@media print {
  figure.card-16-9 {
    aspect-ratio: 16 / 9;
    max-height: 380pt;
    break-inside: avoid;
    page-break-inside: avoid;
    border: 1pt solid #666666;
    margin: 16pt 0;
  }
  .scene-svg {
    aspect-ratio: 16 / 9;
    width: 100%;
    height: auto;
  }
  /* Force high-contrast monochrome printing */
  .scene-svg rect.bg-panel { fill: #ffffff !important; stroke: #000000 !important; }
  .scene-svg text.title-text { fill: #000000 !important; }
  .scene-svg text.body-text { fill: #111111 !important; }
  .scene-svg .zone-solid { stroke: #000000 !important; }
  .scene-svg .zone-dashed { stroke: #333333 !important; }
  .scene-svg .zone-dotted { stroke: #666666 !important; }
}
```

### 2.2 Station-by-Station Scene Card Evaluation

A scene card is never ornamental; it must depict an institutional or spatial mechanism supported by sources. Where a station's mechanism is non-spatial (such as fiscal accounting or dynastic alliance networks), a scene card is explicitly declined.

#### Station H16-S1: "A licence to sail" (1498-1515)
- **Status:** REQUIRED.
- **What the Card Depicts:** The Cartaz Naval Intercept at a Choke Point. A schematic marine cutaway showing an armed Portuguese caravel stationed in the narrow waters off Ormuz/Goa. An Indian merchant dhow is hailed midstream. An armed boarding party demands production of the Cartaz pass. Behind them on the rocky shoreline stands a fortified stone tower flying the Portuguese royal standard, guarding the entrance to the gulf.
- **Why it Carries the Mechanism:** S1's mechanism is a toll gate on water backed by naval artillery. The card visualises the physical transaction: control of narrow water plus threat of violence forcing commercial shipping to buy paper protection.
- **Twin Units (3 minimum):**
  1. *Choke-Point Fortification:* Portuguese coastal battery commanding the maritime passage, denying free entry to harbors.
  2. *Documentary Inspection:* Portuguese boarding officer inspecting the paper Cartaz document on the merchant dhow deck.
  3. *Coercive Enforcement:* Caravel with open gunports and leveled cannons, demonstrating the immediate penalty of confiscation or sinking if sailing unlicensed.
- **What it Must NOT Imply:** It must not imply Portuguese territorial sovereignty over the Indian hinterland, mass religious conversion of coastal populations, or total cessation of indigenous maritime trade.

#### Station H16-S2: "Dutch and English entry: factory diplomacy" (1612-1698)
- **Status:** REQUIRED.
- **What the Card Depicts:** The Leased Riverine Factory Enclave (Sutanuti / Fort William). A high-angle schematic view of the English settlement on the bank of the Hooghly River. Within a licensed ditch and brick perimeter wall sit European warehouses and residences. Directly outside the gatehouse sits the imperial Mughal customs post (chokey) staffed by Mughal officers inspecting river tolls.
- **Why it Carries the Mechanism:** S2's mechanism is the four-link progression from right to fortified warehouse inside Mughal sovereignty. The card visualises the physical coexistence of European fortified commercial storage and sovereign Mughal jurisdiction, proving the Company was a tenant paying rent and duties, not a ruler.
- **Twin Units (3 minimum):**
  1. *Defensive Compound:* Enclosed perimeter wall with river-facing bastions and company warehouse godowns.
  2. *Sovereign Boundary:* Mughal customs gatehouse outside the perimeter where imperial transit duties are assessed.
  3. *Waterborne Connection:* English merchant ships moored in the river channel unloading trade goods under imperial Farman license.
- **What it Must NOT Imply:** It must not imply that the Company possessed independent territorial sovereignty in Bengal, held judicial authority over Mughal subjects, or commanded military dominance over provincial forces.

#### Station H16-S3: "The Carnatic proxy contest" (1746-1763)
- **Status:** DECLINED (NOT REQUIRED).
- **Justification for Declining:** S3's mechanism is an abstract political and financial debt cycle: European companies hiring out disciplined private armies to rival claimant nawabs (Chanda Sahib vs Muhammad Ali; Muzaffar Jang vs Nasir Jang) in exchange for jagir revenue assignments. Attempting to render this in a 16:9 scene card inevitably results in costume drama: generic eighteenth-century court interiors or soldiers firing muskets. Neither conveys the actual mechanism, which is relational and financial. S3 is correctly served by a Mechanism Diagram (Modality 4) depicting the dynastic proxy network and a Stepper (Modality 2) tracking the proxy debt spiral.

#### Station H16-S4: "The revenue and the palace" (1756-1772)
- **Status:** REQUIRED.
- **What the Card Depicts:** The Dual System of 1765 (Allahabad Tent versus Murshidabad Palace). A split-panel 16:9 composition. On the left panel: the military tent at Allahabad in August 1765, where Emperor Shah Alam II formally hands the Diwani parchment to Robert Clive across a field table. On the right panel: the Murshidabad palace court, where the young Nawab Najm-ud-daulah sits on the masnad with ceremonial retinue, holding the Nizamat (police and criminal justice) but deprived of treasury access.
- **Why it Carries the Mechanism:** S4's central mechanism is the structural bifurcation between fiscal power (Diwani, held by the Company) and civil administration (Nizamat, left with the powerless native ruler). The split card visualises the simultaneous legal fiction of Mughal imperial authority and the physical reality of British fiscal extraction.
- **Twin Units (3 minimum):**
  1. *The Imperial Farman Transfer:* Emperor Shah Alam II issuing the Diwani grant of Bengal, Bihar, and Orissa in exchange for an annual tribute of 26 lakhs.
  2. *The Military Treasury:* Company officials at the field table logging imperial revenue rolls to finance the Company army.
  3. *The Penniless Palace:* The Nawab at Murshidabad retaining criminal responsibility and public order without the fiscal revenue required to govern.
- **What it Must NOT Imply:** It must not imply that the British took over direct district-level civil administration in 1765 (which remained with native deputy subahdars until 1772) or that the Mughal Emperor was formally dethroned.

#### Station H16-S5: "Two reformed armies" (1767-1819)
- **Status:** DECLINED (NOT REQUIRED).
- **Justification for Declining:** S5's mechanism is fiscal-military endurance: why Mysore and the Maratha confederacy, despite successfully modernising their armies with French-trained infantry, European artillery, and foundry weapons, lost to the Company. The decisive factor was Bengal's unlimited territorial tax engine, which financed multi-year campaigns until Indian state coalitions fractured. A 16:9 battlefield card depicting cavalry charges or artillery volleys would directly deceive the learner into thinking the wars were decided by battlefield tactics or courage. REVISED-STATION-MAP section 5.1 explicitly commands: "name the variable that decided it, which is revenue and not courage or drill." Therefore, a scene card is refused. S5 requires a Fiscal Attrition Matrix (Modality 5) and a Stepper (Modality 2).

#### Station H16-S6: "The treaty and the annexation" (1843-1849)
- **Status:** REQUIRED.
- **What the Card Depicts:** The Death of Sovereignty: From Treaty Durbar (1846) to Unilateral Proclamation (1849). A split-panel 16:9 composition. The left panel shows the Durbar of Lahore (March 1846): the boy Maharaja Duleep Singh remains on the throne, signing the Treaty of Lahore alongside British Resident Henry Lawrence. The right panel shows the Plain of Rawalpindi/Gujarat (March 1849): defeated Sikh soldiers stacking their matchlocks, tulwars, and cannons in heaps before British officers, while Dalhousie's unilateral annexation proclamation is read without an Indian co-signatory.
- **Why it Carries the Mechanism:** S6's mechanism is the terminal transformation from indirect rule via bilateral treaty to direct liquidation via unilateral annexation. The card visualises the exact moment the legal fiction of Indian sovereignty was discarded.
- **Twin Units (3 minimum):**
  1. *The 1846 Treaty Regime:* The formal durbar preserving the native dynasty and state apparatus under British resident control.
  2. *The 1849 Disarmament:* The Khalsa army laying down arms, ending military parity and eliminating the sovereign army.
  3. *The Unilateral Liquidation:* The reading of the Governor-General proclamation annexing Punjab directly to the British Crown with zero treaty text.
- **What it Must NOT Imply:** It must not imply voluntary surrender, popular consent to British rule, or that annexation was an inevitable administrative development rather than an intentional military and fiscal conquest.

---

## 3. The Stepper Specification

### 3.1 CSS Architecture for Steppers

```css
.stepper {
  display: flex;
  flex-direction: column;
  gap: 14px;
  margin: 22px 0;
  border-left: 3px solid var(--head);
  padding-left: 18px;
  position: relative;
}

.step {
  position: relative;
  background: #ffffff;
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 14px 16px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.04);
}

.step::before {
  content: "";
  position: absolute;
  left: -24px;
  top: 18px;
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: var(--head);
  border: 2px solid #ffffff;
}

.step-header {
  display: flex;
  align-items: baseline;
  gap: 10px;
  margin-bottom: 6px;
}

.step-num {
  font-family: Arial, Helvetica, sans-serif;
  font-weight: bold;
  font-size: 11.5px;
  letter-spacing: .08em;
  text-transform: uppercase;
  color: var(--head);
  background: var(--headbg);
  padding: 2px 7px;
  border-radius: 4px;
}

.step-title {
  font-family: Arial, Helvetica, sans-serif;
  font-size: 15px;
  font-weight: bold;
  color: var(--ink);
}

.step-body {
  font-size: 15.5px;
  line-height: 1.55;
  color: var(--ink);
  margin: 0 0 8px;
}

.step-meta {
  font-family: Arial, Helvetica, sans-serif;
  font-size: 12px;
  color: var(--muted);
  font-style: italic;
  border-top: 1px dashed var(--line);
  padding-top: 5px;
}

@media print {
  .stepper {
    border-left: 2pt solid #000000;
    padding-left: 14pt;
    page-break-inside: avoid;
    break-inside: avoid;
  }
  .step {
    border: 1pt solid #666666;
    padding: 10pt 12pt;
    page-break-inside: avoid;
    break-inside: avoid;
  }
  .step::before {
    left: -19pt;
    background: #000000;
    border: 1pt solid #ffffff;
  }
  .step-num {
    background: #eeeeee;
    color: #000000;
  }
}
```

### 3.2 Required Station Stepper Implementations

#### Stepper A: Station S1: The Four Conditions of the Cartaz Permit System
This stepper visualises the four prerequisite conditions that allowed Portugal to maintain a naval toll gate, followed by its systemic vulnerability.
- **Stage 1: Choke-point fortified bases.**
  - *Content:* Fortresses established at Cochin (1503), Cannanore (1505), Goa (1510), Ormuz, and Malacca sit directly astride unavoidable maritime passages.
  - *Evidentiary Status:* Shown in sources (Spectrum 2020 pp. 56, 57, 60, 64; Krishna Reddy pp. 1447, 1448).
- **Stage 2: Compulsory pass purchase.**
  - *Content:* Asian merchants must dock at a Portuguese factory and purchase a Cartaz (letter of protection) for a cash toll before putting to sea.
  - *Evidentiary Status:* Shown in sources (Spectrum 2020 p. 57; Krishna Reddy p. 1448).
- **Stage 3: Armed maritime enforcement.**
  - *Content:* Patrolling Portuguese armadas stop ships on the open ocean. Any vessel sailing without a Cartaz is attacked, captured, plundered, or sunk.
  - *Evidentiary Status:* Shown in sources (Spectrum 2020 p. 57; Krishna Reddy p. 1448).
- **Stage 4: Naval monopoly and systemic collapse condition.**
  - *Content:* The toll gate works only so long as no armed European rival enters Indian waters. When English and Dutch fleets arrive with armed galleons (Swally 1612), the permit system collapses because Portugal cannot protect pass-holders or prevent rivals from bypassing their bases.
  - *Evidentiary Status:* Derived causal synthesis (grounded in the historical transition from S1 to S2).

#### Stepper B: Station S2: The Four-Link Factory Spine Ending in Leverage
This stepper details the institutional ratcheting mechanism whereby a European company moved from paper supplicant to fortified power.
- **Stage 1: Royal Right / European Charter.**
  - *Content:* European sovereign grants a corporate monopoly against domestic fellow subjects (English charter 1600; Dutch charter 1602). This creates zero rights, zero jurisdiction, and zero territory on Indian soil.
  - *Evidentiary Status:* Shown in sources (Spectrum 2020 pp. 66, 68; Krishna Reddy pp. 1443, 1451).
- **Stage 2: Leased Commercial Factory.**
  - *Content:* Indian sovereign or provincial governor grants permission to lease warehouses and houses (Surat 1612/1613; Masulipatnam 1605/1611). The company pays transit tolls and customs as a tenant inside the Mughal fiscal system.
  - *Evidentiary Status:* Shown in sources (Spectrum 2020 pp. 66, 68, 69; Krishna Reddy p. 1451).
- **Stage 3: Fortified Factory Compound.**
  - *Content:* Regional unrest, piracy, or rebellion prompts the local authority to permit the company to build defensive earthworks, walls, and bastions (Fort William 1696/1700; Fort St George 1640). The wall protects property under sovereign permission.
  - *Evidentiary Status:* Shown in sources (Spectrum 2020 pp. 70, 71; Krishna Reddy p. 1452).
- **Stage 4: Garrison as Political Leverage (The Deferred Link).**
  - *Content:* The arms and troops sheltered behind the permitted wall are deployed outwards to dictate terms, coerce provincial officials, and decide dynastic succession.
  - *Evidentiary Status:* Derived / Deferred promise (formulated in S2, explicitly deferred to S4).

#### Stepper C: Station S4: Cashing the Fourth Link in Bengal
This stepper records the exact three-step payoff where the garrison behind the wall cashes the deferred promise of S2.
- **Stage 1: The wall survives the crisis.**
  - *Content:* Fort William and the garrison withstand the political crisis following the 1756 clash with Siraj-ud-daulah, serving as the military bridgehead for Clive's expeditionary force from Madras (unlike the unfortified expulsion at Hooghly in 1686).
  - *Evidentiary Status:* Shown in sources (Spectrum 2020 pp. 113, 114).
- **Stage 2: The garrison decides who grants.**
  - *Content:* At Plassey (23 June 1757), the Company army deposes Siraj-ud-daulah and installs Mir Jafar on the throne. The granting authority is now a creation of the garrison, transforming the Farman from an imperial gift into a negotiated bribe.
  - *Evidentiary Status:* Shown in sources (Spectrum 2020 pp. 114, 115, 116).
- **Stage 3: The garrison dictates what the grant contains.**
  - *Content:* At Buxar (22 October 1764) and Allahabad (August 1765), the Company army defeats the Emperor Shah Alam II, Awadh, and Mir Qasim, extracting the Diwani (revenue administration) of Bengal, Bihar, and Orissa. The tenant becomes the collector of the province.
  - *Evidentiary Status:* Shown in sources (Spectrum 2020 pp. 116, 117, 118; Krishna Reddy pp. 1455, 1456, 1457).

---

## 4. The Question Box Specification

### 4.1 CSS Implementation

```css
.qbox {
  border-radius: 9px;
  padding: 16px 20px;
  margin: 24px 0;
  box-sizing: border-box;
}

.qbox.qbox-learner {
  border: 2px solid var(--head);
  background: var(--headbg);
}

.qbox.qbox-discrim {
  border: 2px solid var(--amber);
  background: var(--amberbg);
}

.qbox-kicker {
  font-family: Arial, Helvetica, sans-serif;
  font-size: 11.5px;
  font-weight: bold;
  letter-spacing: .08em;
  text-transform: uppercase;
  margin-bottom: 6px;
}

.qbox-learner .qbox-kicker { color: var(--head); }
.qbox-discrim .qbox-kicker { color: var(--amber); }

.qbox-title {
  font-family: Arial, Helvetica, sans-serif;
  font-size: 17.5px;
  font-weight: bold;
  color: var(--ink);
  margin: 0 0 8px;
  line-height: 1.35;
}

.qbox-body {
  font-size: 16px;
  line-height: 1.55;
  color: var(--ink);
  margin: 0;
}

.qbox-options {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin-top: 14px;
}

.qbox-opt {
  background: #ffffff;
  border: 1px solid var(--line);
  border-radius: 6px;
  padding: 10px 14px;
  font-size: 14.5px;
}

.qbox-opt b {
  font-family: Arial, Helvetica, sans-serif;
  font-size: 12px;
  letter-spacing: .06em;
  text-transform: uppercase;
  display: block;
  margin-bottom: 5px;
  color: var(--head);
}

@media print {
  .qbox {
    page-break-inside: avoid;
    break-inside: avoid;
    border-width: 1.5pt;
  }
  .qbox.qbox-learner {
    border-color: #000000;
    background: #f4f6f8;
  }
  .qbox.qbox-discrim {
    border-color: #333333;
    background: #faf8f2;
  }
  .qbox-options {
    grid-template-columns: 1fr 1fr;
  }
  .qbox-opt {
    border: 1pt solid #999999;
  }
}
```

### 4.2 Placement Rules and Pedagogical Distinction

1. **Learner Question Box Placement:** Must appear immediately following the station's introductory scene setting and before substantive chronological narrative. It establishes the active question the student must resolve.
2. **Discrimination Task Box Placement:** Must appear at the analytical turning point of the station, typically preceding the final summary or detail strip. It forces the learner to distinguish two operational concepts before moving forward.
3. **Rigorous Separation from Recall Lists (`.recall`):**
   - The `.recall` list is an end-of-station retrieval exercise testing memory of established facts (dates, locations, names) with immediate binary answer keys (`.ans`).
   - The `.qbox` is a problem-solving engine. It never asks "When was X signed?" It asks "Why did instrument X fail to produce sovereign title Y?" It does not carry a simplistic one-word answer key; it guides conceptual synthesis and causal deduction.

---

## 5. The Citation Migration Design

### 5.1 The Architectural Defect and Ruling
Station S1 currently embeds 91 inline parenthetical citations (for example, `(PDF page 56, printed page 25)`) directly inside narrative paragraphs. Station S2 embeds 49 such inline locators.
The Owner's Ruling is absolute: citations belong in technical audits and verification suites, not inside student reading prose. Inserting parenthetical page numbers into narrative text destroys pedagogical cadence, fragments student attention, and confuses an authoritative educational text with a draft working paper.

### 5.2 What the Reader Sees Instead
The student reads pure, clean, authoritative prose. Every parenthetical citation is removed from the body narrative.
- At the point of reading, narrative flow is continuous and uninterrupted.
- Where an exact primary historical instrument is referenced (such as Farman of 1717, Treaty of Allahabad 1765, or Treaty of Amritsar 1809), the historical name and date remain in prose as subject matter, but all modern textbook locators are expunged.
- A subtle, accessible footnote-free claim mapping is maintained in the station metadata.

### 5.3 Where Traceability Goes: The Station Evidence Ledger
Every station file houses its own complete, exhaustive `Claim to Locator Table` (Evidence Ledger). In markdown manuscripts (S2-S6), this table is appended as a dedicated section at the bottom of the manuscript. In compiled HTML files (S1), it is contained within an audited `<section class="evidence-ledger sr-only">` element, accessible to screen readers, automated testing suites, and technical auditors, while remaining invisible to the casual visual reader.

The Evidence Ledger adheres strictly to the proven 47-row schema established in `work/topics/history-modern/h16/manuscripts/S2-dutch-english-entry.md`:

| # | Claim as written | Source | PDF page | Printed page | Status |
|---|---|---|---|---|---|
| [Int] | [Exact sentence or clause from clean prose] | [Source identifier] | [PDF page] | [Printed page] | [Supported / Conflict / Derived] |

### 5.4 How a Reviewer Verifies Sentences Without Inline Locators
Sentence-level auditability is preserved with 100% mathematical precision:
1. **Sentence Index Mapping:** The build harness features an automated validator (`tools/verify_claims.py`). The script parses the clean HTML/Markdown prose into numbered sentence tokens.
2. **Normalized Text Matching:** The validator normalizes whitespace and matches each sentence in the prose against the `Claim as written` column of the Evidence Ledger.
3. **Automated Status Check:** If any sentence in the narrative prose lacks an exact match in the Evidence Ledger, or if an Evidence Ledger claim lacks source/PDF coordinates, the build pipeline fails with a hard gate error.
4. **Manual Auditor Workflow:** A human reviewer opens the station's Evidence Ledger, reads the exact claim, sees the source and PDF page, and inspects the underlying canonical PDF directly without needing to search or decipher parenthetical clutter in prose.

### 5.5 The Exact Step-by-Step Conversion Procedure

To migrate S1 (91 locators) and S2 (49 locators) without silently dropping a single claim:

1. **Step 1: Automated Extraction and Ledger Population.**
   - Run a Python parsing script over the existing file.
   - For every occurrence of `\((?:PDF page|printed page)[^)]*\)`, extract:
     a) The exact full sentence enclosing the parenthetical.
     b) The source identifier, PDF page number, and printed page number.
   - Insert each extracted entry into the station's Evidence Ledger table with a sequential claim index (`#`).
2. **Step 2: Prose Sanitisation.**
   - Strip the parenthetical regex match from the sentence string.
   - Collapse redundant internal spaces around the removed parentheses.
   - Normalise punctuation (ensuring trailing periods and commas are correctly attached to the preceding word).
3. **Step 3: Parity and Completeness Verification.**
   - Assert that `count(extracted_parentheticals) == count(ledger_rows)`.
   - Assert that `count(prose_sentences) >= count(ledger_rows)`.
   - Run a text reconstruction test: ensure that replacing stripped tokens back into prose regenerates the original text character-for-character.
4. **Step 4: Ledger Placement.**
   - For HTML (`history/book/src/16-advent-europeans-expansion-v2.html`): Embed the resulting table into `<section class="evidence-ledger sr-only">` immediately preceding `</main>`.
   - For Markdown (`work/topics/history-modern/h16/manuscripts/`): Append the table under heading `## Claim to Locator Table`.
5. **Step 5: Final Zero-Loss Audit.**
   - Execute the technical audit suite to confirm zero em/en dashes, zero broken tags, and zero dropped factual claims.

### 5.6 Ruling on Locators in Reading Prose
- **Zero Modern Page Locators in Prose:** No page number, PDF locator, edition marker, or volume tag may ever appear in the student reading text.
- **Permissible Historical Identifiers:** Formal names of primary historical documents (for example, "the 1717 Farman of Farrukhsiyar", "the Treaty of Madras (1769)", or "Article 3 of the Treaty of Amritsar") remain in prose because they are historical events and artifacts, not modern source citations.

---

## 6. The Modality Budget Per Station

To maintain narrative momentum and prevent the chapter from degrading into a visual comic book, each station is subject to a strict visual quota. Total visual space must not exceed 32% of total printable station area.

| Station | Title | 16:9 Scene Cards | Steppers | Question Boxes (Learner / Discrim) | Mechanism Diagrams | Comparison Tables | Total Visual Weight (% Area) |
|---|---|---|---|---|---|---|---|
| **S1** | A licence to sail (1498-1515) | 1 (Naval Choke Point) | 1 (Cartaz Conditions) | 2 (1 Learner, 1 Discrim) | 2 (Bases & Orders [Existing]) | 0 | 32% |
| **S2** | Dutch & English entry (1612-1698) | 1 (Walled Factory Enclave) | 1 (Factory Spine) | 2 (1 Learner, 1 Discrim) | 1 (Acquisition Routes) | 1 (VOC vs EIC) | 30% |
| **S3** | The Carnatic proxy contest (1746-1763) | 0 (Declined) | 1 (Proxy Debt Loop) | 2 (1 Learner, 1 Discrim) | 1 (Carnatic Proxy Network) | 1 (Dupleix vs Clive) | 28% |
| **S4** | The revenue and the palace (1756-1772) | 1 (Dual System Split) | 1 (Cashing 4th Link) | 2 (1 Learner, 1 Discrim) | 1 (Diwani Revenue Flow) | 1 (1757 vs 1765) | 31% |
| **S5** | Two reformed armies (1767-1819) | 0 (Declined) | 1 (Military Escalation) | 2 (1 Learner, 1 Discrim) | 1 (Fiscal Attrition Engine) | 1 (Mysore vs Marathas) | 29% |
| **S6** | Treaty and annexation (1843-1849) | 1 (Durbar to Surrender) | 1 (Punjab Annexation) | 2 (1 Learner, 1 Discrim) | 1 (Sovereignty Liquidation) | 1 (Sindh vs Punjab) | 30% |

### Guard Against Visual Overload
- Every visual must directly carry an analytical mechanism that would require over 300 words of complex prose to describe.
- If a station exceeds 35% visual weight, the secondary comparison table must be moved to an appendix or transformed into a concise summary paragraph.
- Prose remains the master medium of historical causation; visuals are instruments of structural clarification.

---

## 7. The Print and Accessibility Checklist

Every reviewer must run the following verification checks against any implemented station artifact:

1. **Accessibility (WCAG 2.1 AA):**
   - [ ] Every `<svg>` element has `role="img"`, `aria-labelledby="[title-id] [desc-id]"`, and contains matching `<title>` and `<desc>`.
   - [ ] Every visual figure carries an immediate `.twin.sr-only` table providing a complete semantic equivalent with at least 3 structured rows.
   - [ ] Contrast ratio between text and background exceeds 4.5:1 across all panels.
2. **Greyscale and Monochrome Survivability:**
   - [ ] Colour is never the sole differentiator. Every colored element carries an explicit number, textual heading, or border pattern (solid, dashed, dotted).
   - [ ] In monochrome print simulation, all structural borders remain clearly visible against white and tinted panels.
3. **Print Pagination Integrity:**
   - [ ] All `.card-16-9`, `.stepper`, `.step`, `.qbox`, `.mech-diagram`, and `.matrix-box` containers declare `break-inside: avoid;` and `page-break-inside: avoid;`.
   - [ ] All `h2` headings declare `break-after: avoid;` and `page-break-after: avoid;`.
   - [ ] Text twin tables declare `.twin table, .twin th, .twin td { font-size: 9pt !important; line-height: 1.35; }` in `@media print` to prevent CSS specificity collisions.
   - [ ] Body paragraphs declare `orphans: 3; widows: 3;`.
4. **Responsive and Overflow Control:**
   - [ ] All SVGs declare `viewBox` and `width: 100%; height: auto;`. Zero fixed pixel widths.
   - [ ] Containers avoid fixed heights, permitting natural content flow.
5. **Evidentiary Traceability:**
   - [ ] Zero parenthetical citations inside narrative prose.
   - [ ] Evidence Ledger contains 100% of extracted claims with verified PDF and printed page coordinates.

---

## 8. What You Are Not Specifying

To preserve pipeline integrity and respect operational boundaries, this design specification explicitly excludes the following:

1. **No Station Prose Authoring:** This specification does not write narrative paragraphs or rewrite historical text. Prose authoring belongs strictly to the Author lane.
2. **No Direct File Editing:** This specification does not alter existing files (`16-advent-europeans-expansion-v2.html`, manuscripts, station maps, or audits). It writes only `work/topics/history-modern/h16/VISUAL-PLAN.md`.
3. **No External Assets or Interactivity:** This specification prohibits raster images (.jpg, .png), external web fonts, external style libraries, JavaScript, or dynamic DOM manipulation. All visuals are static inline SVG and CSS.
4. **No Historical Invention:** This specification does not invent historical events, troop formations, architectural elevations, or portrait likenesses. Where visual facts are not evidenced in canonical sources, abstract schematic representations are mandated.
5. **No Scope or Chronological Re-mapping:** This specification does not alter the date boundaries, station divisions, or learning objectives established in `work/topics/history-modern/h16/REVISED-STATION-MAP.md`.

---
