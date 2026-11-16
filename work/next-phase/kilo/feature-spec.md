# Feature Specification -  Kilo TR-01 Webapp Implementation

**Branch**: `arena/f3417d95-mp`  
**Commit**: `e99031ddcf6a12c0992a5053f70c2e1a50512b2f`  
**Date**: 2026-11-16  
**Owner**: Kilo (App Implementor & Validator)

---

## 1. Feature Specification -  Subtopic Detail Page (`/subject/[subject]/blueprints/[blueprintId]/[subtopicId]`)

### User Story
> As an MPPSC aspirant, I want to view a complete subtopic with all 6 pedagogical stations so I can understand the historical trigger, statutory mechanism, constitutional outcome, exam traps, current affairs linkages, and model answers -  with visual SVG scaffolding and scene plates.

### Acceptance Criteria (BDD Format)

```gherkin
Feature: Subtopic Detail Page
  As an MPPSC aspirant
  I want to view a complete subtopic with all 6 pedagogical stations
  So that I can master the topic for Prelims and Mains

  Scenario: View Subtopic with All 6 Stations
    Given I navigate to /subject/polity/blueprints/01A/01A.1
    Then I see Station 1: Human Catalyst with Trigger, Cognitive Ladder, Household Analogy
    And I see Station 2: Statutory Fact Engine with all facts and source citations
    And I see Station 3: Visual Scaffolding with rendered SVG and scene plate
    And I see Station 4: Exam Traps with 45-second sketch instructions
    And I see Station 5: Contemporary Evolution with current affairs context
    And I see Station 6: Model Answers (3/5/11-marker) in full prose

  Scenario: SVG Renders Correctly
    Given I view a subtopic with svg_spec
    Then the SVG renders with correct viewBox
    And SVG has accessible text twin (aria-label + text equivalent)
    And SVG has no em-dashes or en-dashes in text content

  Scenario: Scene Plate Renders
    Given a subtopic with image_prompt
    Then a styled image placeholder renders with prompt description
    And scene_image renders if asset exists

  Scenario: Exam Traps Display
    Given a subtopic with exam_trap
    Then exam traps render in a distinct visual card
    And 45-second sketch instructions render as code block

  Scenario: Model Answers Display
    Given subtopic with model_answers object
    Then 3-marker (15-20 words), 5-marker (50-60 words), 11-marker (200 words) render
    And answers are in full prose, not bullet points

  Scenario: Mobile Responsive
    Given I view on mobile viewport (375px)
    Then all stations stack vertically
    And SVG scales to container width
    And text remains readable (min 14px)

  Scenario: Print View
    Given I print the page
    Then SVG scales to page width
    And model answers fit on page
    And no background colors waste ink
```

### Data Requirements (from polityData.ts)

Each subtopic must provide:
```typescript
interface SubtopicData {
  subtopic_id: string;           // e.g., "01A.1"
  title: string;                 // "Royal Charter of 1600"
  trigger: string;               // Station 1: Historical catalyst
  mechanism: string;             // Station 2: Mechanism
  outcome: string;               // Station 3: Outcome
  exam_trap: string;             // Station 4: Exam trap + 45-sec sketch
  svg_spec: string;              // SVG specification text
  image_prompt: string;          // Scene plate prompt
  scene_image: string;           // Optional: asset path
  model_answers: {
    marker_3: string;   // 15-20 words
    marker_5: string;   // 50-60 words
    marker_11: string;  // 200 words
  };
  svg_spec: string;              // SVG specification text
  image_prompt: string;          // Omni Flow 16:9 prompt
  scene_image: string;           // Optional asset path
}
```

---

## 2. Feature Specification -  SVG Renderer Component

### User Story
> As a student, I want SVG diagrams to render inline with accessible text twins so I can understand constitutional processes visually and accessibly.

### Acceptance Criteria

```gherkin
Feature: SVG Renderer Component
  Scenario: Render SVG from spec string
    Given a subtopic with svg_spec containing viewBox and structure description
    When the SVG Renderer component mounts
    Then an inline SVG element renders with correct viewBox
    And SVG has role="img" and aria-labelledby
    And accessible text twin renders below SVG
    And SVG scales to container width (max-width: 100%)

  Scenario: SVG Accessibility
    Given a rendered SVG
    Then SVG has role="img" and aria-labelledby
    And accessible text twin renders below SVG
    And text twin contains all textual information from SVG
    And SVG has no em-dashes or en-dashes in text content

  Scenario: SVG Responsiveness
    Given a rendered SVG in a flexible container
    When container width changes
    Then SVG scales proportionally (preserveAspectRatio="xMidYMid meet")
    And text remains readable (min 12px equivalent)
```

### SVG Renderer Component Spec

```typescript
interface SVGRendererProps {
  svgSpec: string;           // Raw svg_spec string from subtopic data
  title: string;             // Subtopic title for aria-label
  className?: string;        // Optional custom classes
  fallback?: React.ReactNode; // Fallback if SVG fails to parse
}

interface SVGRendererOutput {
  svgElement: JSX.Element;           // Inline SVG element
  accessibleTwin: JSX.Element;       // Text equivalent for accessibility
  viewBox: string;                    // Parsed viewBox (e.g., "0 0 1000 680")
  parsedElements: ParsedSVGElement[]; // Parsed structure for validation
}
```

### SVG Spec Parsing Rules

| Spec Element | Parsing Rule | Output |
|--------------|--------------|--------|
| `viewBox='0 0 1000 680'` | Extract from `viewBox='...'` | `viewBox` prop on `<svg>` |
| `Structure: Dual-track comparison swimlane` | Parse as layout hint | Render as dual-column flex layout |
| `Coordinates: viewBox='0 0 1000 680'` | Extract coordinates | `viewBox="0 0 1000 680"` on `<svg>` |
| `Includes accessible semantic twin div` | Flag for twin | Render twin div below SVG |
| `Includes accessible text twin` | Extract text content | Render as prose below SVG |

---

## 3. Image Placeholder Component Spec

### User Story
> As a student, I want to see scene plate placeholders with descriptive prompts so I can visualize historical scenes even before final artwork is ready.

### Acceptance Criteria

```gherkin
Feature: Image Placeholder Component
  Scenario: Render Scene Image Placeholder
    Given a subtopic with image_prompt and optional scene_image
    When the ImagePlaceholder component mounts
    Then a styled frame renders with:
     - Aspect ratio 16:9 (or from image_prompt metadata)
     - Prompt text as descriptive caption
     - "Image pending" or "Scene plate pending" badge
     - Period-accurate visual style (sepia/engraving overlay)

  Scenario: Scene Image Asset Exists
    Given scene_image path exists in polity/assets/img/
    When component mounts
    Then actual image renders with alt text
    And caption from image_prompt renders below

  Scenario: Responsive Image
    Given image renders in flexible container
    When container resizes
    Then image scales with object-fit: contain
    And aspect ratio preserved (16:9 default)
```

---

## 4. Station Content Components

### Station Specifications

| Station | ID | Content Source | Rendering |
|---------|----|----------------|-----------|
| 1 | Human Catalyst | `trigger` + cognitive ladder + household analogy | Narrative card with cognitive ladder steps + analogy box |
| 2 | Statutory Fact Engine | `mechanism` + source citations | Structured fact list with source citations |
| 3 | Visual Scaffolding | `svg_spec` + `image_prompt` | SVG Renderer + Image Placeholder |
| 4 | Exam Trap | `exam_trap` + sketch | Trap card + 45-sec sketch code block |
| 4 | Contemporary Evolution | `contemporary` (if exists) | CA card with context paragraph |
| 6 | Model Answers | `model_answers` object | 3 cards: 3/5/11-marker in full prose |

### Station Component Props

```typescript
interface StationProps {
  title: string;
  content: string;
  variant: 'catalyst' | 'facts' | 'visual' | 'traps' | 'contemporary' | 'answers';
  metadata?: {
    cognitiveLadder?: string[];
    householdAnalogy?: string;
    sourceCitations?: string[];
    examTraps?: string[];
    sketchInstructions?: string;
    modelAnswers?: { marker3: string; marker5: string; marker11: string };
  };
}
```

---

## 4. Asset Pipeline Specification

### Image Asset Pipeline

```
Omni Flow Prompt → OpenRouter (free) → Image File → webapp/public/assets/img/ → CDN/Static Serve
                                    ↓
                              webapp/public/assets/img/
                                    ↓
                              Next.js Static Serve → Browser
```

### SVG Asset Pipeline

```
SVG Spec (in data) → SVG Renderer Component → Inline SVG + Accessible Twin
                                    ↓
                              Static Export → HTML + Inline SVG
```

### Asset Directory Structure
```
webapp/public/assets/
├── img/
│   ├── scene-01a-01.jpg
│   ├── scene-01a-02.jpg
│   └── ...
├── svg/
│   ├── 01A.1-flowchart.svg
│   ├── 01A.1-stepper.svg
│   └── ...
└── diagrams/
    └── ...
```

---

## 5. Acceptance Test Matrix

| Feature | Unit Test | Integration Test | E2E Test | Manual Check |
|---------|-----------|------------------|----------|--------------|
| SVG Renderer | ✅ Unit test with spec strings | ✅ Render in subtopic page | ✅ Browser render | ✅ Print preview |
| Image Placeholder | ✅ Unit test | ✅ Render in subtopic | ✅ Browser render | ✅ Print preview |
| Subtopic Page | ✅ Data shape test | ✅ Page renders | ✅ Full flow | ✅ Print/PDF |
| Station 1-6 | ✅ Content shape | ✅ Content renders | ✅ Full flow | ✅ Print/PDF |
| SVG Accessibility | ✅ a11y test | ✅ aXe core | ✅ Screen reader | ✅ Print |
| Mobile Responsive | ✅ Unit test | ✅ Viewport test | ✅ Device test | -  |
| Print/PDF | ✅ CSS test | ✅ @media print | ✅ Browser print | ✅ Visual check |

---

*Generated: 2026-11-16 | Branch: arena/f3417d95-mp | Owner: Kilo*