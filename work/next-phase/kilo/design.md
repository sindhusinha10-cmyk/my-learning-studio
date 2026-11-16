# Design Document -  Kilo TR-01 Webapp Implementation

**Branch**: `arena/f3417d95-mp`  
**Commit**: `e99031ddcf6a12c0992a5053f70c2e1a50512b2f`  
**Date**: 2026-11-16  
**Owner**: Kilo (App Implementor & Validator)

---

## 1. Architecture Overview

### Current Architecture (Next.js 14 App Router)
```
webapp/
├── src/
│   ├── app/                    # App Router pages
│   │   ├── page.tsx                    # Dashboard
│   │   ├── subject/[subject]/page.tsx  # Subject overview
│   │   ├── subject/[subject]/blueprints/
│   │   │   ├── page.tsx                # Blueprint index
│   │   │   ├── [blueprintId]/page.tsx  # Blueprint detail
│   │   │   └── [blueprintId]/[subtopicId]/page.tsx  # Subtopic detail (STUB)
│   │   └── subject/[subject]/chapters/[chapterId]/page.tsx
│   ├── components/
│   │   ├── SubjectDetail.tsx      # Subject detail card
│   │   └── UnifiedNavbar.tsx
│   ├── lib/
│   │   ├── polityData.ts          # Static chapter/subtopic data (SOURCE OF TRUTH)
│   │   ├── polityApi.ts           # API layer (placeholder)
│   │   └── utils.ts               # Utilities
│   └── components/
│       ├── SubjectDetail.tsx
│       └── UnifiedNavbar.tsx
```

### Data Flow
```
polityData.ts (SOURCE OF TRUTH)
    ↓
Page Components (Server Components)
    ↓
Client Components (SVG Renderer, Image Placeholder, Station Components)
    ↓
Browser Render
```

---

## 2. Component Architecture

### New Components to Create

| Component | Path | Purpose |
|-----------|------|---------|
| `SVGRenderer` | `src/components/SVGRenderer.tsx` | Parse `svg_spec` string, render inline SVG + accessible twin |
| `ImagePlaceholder` | `src/components/ImagePlaceholder.tsx` | Render scene_image + image_prompt as styled placeholder |
| `StationCatalyst` | `src/components/stations/StationCatalyst.tsx` | Station 1: Human Catalyst |
| `StationFacts` | `src/components/stations/StationFacts.tsx` | Station 2: Statutory Fact Engine |
| `StationVisual` | `src/components/stations/StationVisual.tsx` | Station 3: SVG + Image |
| `StationTraps` | `src/components/stations/StationTraps.tsx` | Station 4: Exam Traps + Sketch |
| `StationContemporary` | `src/components/stations/StationContemporary.tsx` | Station 5: Contemporary Evolution |
| `StationAnswers` | `src/components/stations/StationAnswers.tsx` | Station 6: Model Answers |
| `SubtopicPage` | `app/subject/[subject]/blueprints/[blueprintId]/[subtopicId]/page.tsx` | Main subtopic page composing all stations |

---

## 2. Component Specifications

### 1. SVGRenderer Component

```typescript
// src/components/SVGRenderer.tsx
interface SVGRendererProps {
  svgSpec: string;           // Raw svg_spec string from subtopic data
  title: string;             // Subtopic title for aria-label
  className?: string;        // Optional custom classes
}

interface SVGRendererOutput {
  svgElement: JSX.Element;           // Inline SVG element
  accessibleTwin: JSX.Element;       // Text equivalent for accessibility
  viewBox: string;                    // Parsed viewBox (e.g., "0 0 1000 680")
}
```

**Parsing Rules for svg_spec string:**
| Spec Element | Pattern | Extraction |
|--------------|---------|------------|
| viewBox | `viewBox='(\d+\s+\d+\s+\d+\s+\d+)'` | Extract 4 numbers |
| Layout Type | `Dual-track comparison swimlane` \| `Timeline` \| `Stepper` \| `Courtroom` \| `Comparison Matrix` \| `Architecture Diagram` \| `Comic Panel` | Layout component selection |
| Structure Description | Free text after type | Pass to layout component |

**Output Requirements:**
- Inline `<svg>` with `viewBox`, `role="img"`, `aria-labelledby`
- Accessible text twin (`<div class="sr-only">` or visible prose)
- No em-dashes/en-dashes in text content
- Responsive: `width: 100%; height: auto; max-width: 100%`
- Print: `@media print { svg { max-width: 100% !important; } }`

---

## 2. ImagePlaceholder Component

```typescript
interface ImagePlaceholderProps {
  sceneImage?: string;      // e.g., "polity/assets/img/scene-01a-01.jpg"
  imagePrompt: string;      // "Period accurate editorial engraving..."
  sceneImage?: string;      // Optional: actual asset path
  aspectRatio?: string;     // "16:9" default
  className?: string;
}

interface ImagePlaceholderProps {
  sceneImage?: string;      // Asset path
  imagePrompt: string;      // Descriptive prompt
  sceneImage?: string;      // Optional asset path
  aspectRatio?: string;     // "16:9" default
  className?: string;
}
```

**Rendering Rules:**
- Aspect ratio container (16:9 default)
- If `sceneImage` exists → render `<img>` with `alt` text
- Always render prompt as styled caption below frame
- "Scene plate pending" badge if no asset
- Aspect ratio container: `aspect-[16/9]` (Tailwind)
- Caption: `text-sm text-ink-500 italic`
- Badge: `badge-warning` style "Scene plate pending" if no asset

---

## 3. Station Components

### Station 1: Human Catalyst (`StationCatalyst`)
```typescript
interface StationCatalystProps {
  trigger: string;              // Historical catalyst narrative
  cognitiveLadder: string[];    // 5-step: Remember → Understand → Apply → Analyze → Evaluate
  householdAnalogy: string;     // Relatable analogy
}
```
**Render**: Narrative card with cognitive ladder steps + household analogy box

### Station 2: Statutory Fact Engine
```typescript
interface StationFactsProps {
  mechanism: string;              // Full mechanism text with citations
  sourceCitations?: string[];     // Source citations array
}
```
Renders: Structured fact list with inline source citations

### Station 3: Visual Scaffolding
```typescript
interface StationVisualProps {
  svgSpec: string;           // svg_spec from subtopic data
  imagePrompt: string;       // Scene plate prompt
  sceneImage?: string;       // Optional asset path
  title: string;             // Subtopic title
}
```
Composes: `<SVGRenderer>` + `<ImagePlaceholder>` side-by-side (lg) or stacked (mobile)

### Station 4: Exam Traps & Sketch
```typescript
interface StationTrapsProps {
  examTrap: string;              // Exam trap narrative
  sketchInstructions?: string;  // 45-second sketch instructions
  traps?: string[];             // Parsed trap items
}
```
Renders: Trap narrative + Exam trap cards + 45-second sketch code block

### Station 5: Contemporary Evolution
```typescript
interface StationContemporaryProps {
  contemporary: string;  // Current affairs context paragraph
}
```

### Station 6: Model Answers
```typescript
interface StationAnswersProps {
  modelAnswers: {
    marker3: string;  // 15-20 words
    marker5: string;  // 50-60 words
    marker11: string; // ~200 words
  };
}
```
Renders three cards: 3-marker (15-20w), 5-marker (50-60w), 11-marker (200w) -  all full prose

---

## 2. Subtopic Detail Page Composition

### Page: `/subject/[subject]/blueprints/[blueprintId]/[subtopicId]/page.tsx`

```tsx
// Server Component (fetch data)
export default async function SubtopicPage({
  params: { subject, blueprintId, subtopicId }
}) {
  const subtopic = getSubtopicData(subject, blueprintId, subtopicId);
  
  return (
    <div className="prose prose-ink max-w-4xl mx-auto py-8">
      <header>
        <h1>{subtopic.title}</h1>
        <nav className="subtopic-nav">Station Navigator</nav>
      </header>
      
      <StationCatalyst trigger={data.trigger} ... />
      <StationFacts mechanism={data.mechanism} />
      <StationVisual svgSpec={data.svg_spec} imagePrompt={data.image_prompt} />
      <StationTraps examTrap={data.exam_trap} sketchInstructions={...} />
      <StationContemporary contemporary={data.contemporary} />
      <StationAnswers modelAnswers={data.model_answers} />
    </div>
  );
}
```

### URL Structure
```
/subject/polity/blueprints/01A/01A.1
/subject/polity/blueprints/01B/01B.1
/subject/history/blueprints/H25/25.1
```

### Data Fetching
```typescript
// src/lib/polityApi.ts
export async function getSubtopicData(
  subject: string,
  blueprintId: string,
  subtopicId: string
): Promise<SubtopicData | null> {
  // 1. Look up in polityData.ts (static)
  // 2. Fallback: fetch from filesystem (markdown files)
  // 3. Return typed SubtopicData
}
```

---

## 4. SVG Asset Pipeline

### Directory Structure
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

### SVG Naming Convention
```
{subtopic_id}-{type}.svg
Examples:
  01A.1-flowchart.svg
  01A.1-stepper.svg
  01A.1-courtroom.svg
  01B.1-courtroom.svg
  01A.4-comparison.svg
```

### SVG Requirements
- **viewBox**: Explicit `viewBox="0 0 1000 680"` (or appropriate)
- **No raster text**: All text as `<text>` elements
- **Accessible**: `<title>`, `<desc>`, and visible text twin
- **Print-ready**: `@media print { svg { max-width: 100% !important } }`
- **Responsive**: `width: 100%; height: auto; max-width: 100%`

---

## 5. Data Contracts (TypeScript)

```typescript
// src/lib/types.ts
export interface SubtopicData {
  subtopic_id: string;
  title: string;
  trigger: string;              // Station 1
  cognitiveLadder?: string[];   // 5 steps
  householdAnalogy?: string;
  mechanism: string;            // Station 2
  outcome: string;              // Station 3 outcome
  svg_spec: string;             // SVG specification text
  image_prompt: string;         // Omni Flow 16:9 prompt
  scene_image?: string;         // Asset path
  exam_trap: string;            // Station 4
  sketch_instructions?: string; // 45-sec sketch
  contemporary?: string;        // Station 5
  model_answers: {
    marker_3: string;  // 15-20 words
    marker_5: string;  // 50-60 words
    marker_11: string; // ~200 words
  };
  svg_spec: string;
  image_prompt: string;
  scene_image?: string;
}
```

---

## 6. Routing & Navigation

### URL Structure
```
/subject/polity/blueprints/01A/01A.1
/subject/polity/blueprints/01B/01B.1
/subject/history/blueprints/H25/25.1
```

### Navigation Component
```tsx
// components/SubtopicNavigator.tsx
interface SubtopicNavigatorProps {
  current: string;           // "01A.1"
  siblings: string[];        // ["01A.1", "01A.2", ...]
  onNavigate: (id: string) => void;
}
```

---

## 7. Testing Strategy

| Layer | Tool | Coverage Target |
|--------|------|-----------------|
| Unit | Vitest | 80% components |
| Integration | Playwright | 5 critical paths |
| E2E | Playwright | 5 critical paths |
| Accessibility | axe-core | 100% pages |
| Visual Regression | Playwright + Percy | Key pages |
| Print/PDF | Manual | Key pages |

---

*Generated: 2026-11-16 | Branch: arena/f3417d95-mp | Owner: Kilo*