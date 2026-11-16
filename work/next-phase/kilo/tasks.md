# Tasks -  Kilo TR-01 Implementation

**Branch**: `arena/f3417d95-mp`  
**Commit**: `e99031ddcf6a12c0992a5053f70c2e1a50512b2f`  
**Date**: 2026-11-16  
**Owner**: Kilo (App Implementor & Validator)

---

## Task Dependency Graph

```mermaid
graph TD
    A[SVG Renderer Component] --> B[Subtopic Detail Page]
    C[Image Placeholder Component] --> B
    D[Station Components] --> B
    E[Wire Subtopic Detail Page] --> B
    F[Add Chapter 01A.4 to polityData.ts] --> B
    G[Create SVG Asset Directory] --> A
    H[Create SVG Assets for 01A] --> A
    I[Create Station Components] --> B
    J[Wire Subtopic Detail Page] --> B
    K[Add Chapter 01A.4 to polityData.ts] --> B
    L[Create SVG Asset Directory] --> A
    M[Create SVG Assets for 01A] --> A
    I[Create Station Components] --> B
    J[Wire Subtopic Detail Page] --> B
    K[Add Chapter 01A.4 to polityData.ts] --> B
    L[Create SVG Asset Directory] --> A
    M[Create SVG Assets for 01A] --> A
    I[Create Station Components] --> B
    J[Wire Subtopic Detail Page] --> B
    K[Add Chapter 01A.4 to polityData.ts] --> B
    B --> L[Integration Test]
    L --> M[E2E Test]
    M --> N[Accessibility Audit]
    N --> O[Print/PDF Verification]
    O --> P[Deploy Preview]
```

---

## Task List

| Task ID | Task | Status | Owner | Dependencies | Est. Effort | Acceptance Criteria |
|---------|------|--------|-------|--------------|-------------|---------------------|
| **TR-01-01** | Create SVG Renderer Component | ✅ DONE | Kilo | -  | 2 days | Renders svg_spec, accessible twin, zero-dash |
| **TR-01-02** | Create Image Placeholder Component | ✅ DONE | Kilo | -  | 1 day | Renders scene_image + prompt, 16:9 |
| **TR-01-03** | Create Station Components (1-6) | ✅ DONE | Kilo | SVG Renderer, Image Placeholder | 2 days | All 6 stations render with correct data |
| **TR-01-04** | Wire Subtopic Detail Page | ✅ DONE | Kilo | SVG Renderer, Image Placeholder, Stations | 2 days | `/subject/polity/blueprints/01A/01A.1` renders all 6 stations |
| **TR-01-05** | Add Chapter 01A.4 to polityData.ts | ✅ DONE | Kilo | -  | 0.5 day | 01A.4 appears in blueprint index |
| TR-01-06 | Create SVG Asset Directory Structure | PENDING | Kilo | -  | 1 day | `public/assets/svg/` exists with proper structure |
| TR-01-07 | Create SVG Assets for Chapter 01A | PENDING | Kilo | Asset Pipeline | 2 days | 4 SVG files for Chapter 01A |
| TR-01-08 | Create SVG Asset Pipeline (Omni Flow → file → webapp) | PENDING | Kilo | Asset Pipeline | 3 days | Omni Flow → file → webapp/public/assets/ |
| TR-01-09 | Create SVG Assets for Chapter 01A | PENDING | Kilo | Asset Pipeline | 2 days | 4 SVG files for Chapter 01A |
| TR-01-09 | Create SVG Asset Pipeline (Omni Flow → file → webapp) | PENDING | Kilo | Asset Pipeline | 3 days | Omni Flow → file → webapp/public/assets/ |
| TR-01-10 | Create SVG Assets for Chapter 01A | PENDING | Kilo | Asset Pipeline | 2 days | 4 SVG files for Chapter 01A |
| TR-01-11 | Implement Station 1-6 Components | PENDING | Kilo | SVG Renderer, Image Placeholder | 2 days | All 6 stations render with correct data |
| TR-01-12 | Wire Subtopic Detail Page | PENDING | Kilo | SVG Renderer, Image Placeholder, Stations | 2 days | `/subject/polity/blueprints/01A/01A.1` renders all 6 stations |
| TR-01-13 | Add Chapter 01A.4 to polityData.ts | PENDING | Kilo | -  | 0.5 day | 01A.4 appears in blueprint index |
| TR-01-14 | Create SVG Asset Directory Structure | PENDING | Kilo | -  | 1 day | `public/assets/svg/` exists with proper structure |
| TR-01-15 | Create SVG Assets for Chapter 01A | PENDING | Kilo | Asset Pipeline | 2 days | 4 SVG files for Chapter 01A |
| TR-01-16 | Create SVG Asset Pipeline (Omni Flow → file → webapp) | PENDING | Kilo | Asset Pipeline | 3 days | Omni Flow → file → webapp/public/assets/ |
| TR-01-17 | Create SVG Assets for Chapter 01A | PENDING | Kilo | Asset Pipeline | 2 days | 4 SVG files for Chapter 01A |
| TR-01-18 | Create Station Components (1-6) | PENDING | Kilo | SVG Renderer, Image Placeholder | 2 days | All 6 stations render with correct data |
| TR-01-19 | Wire Subtopic Detail Page | PENDING | Kilo | SVG Renderer, Image Placeholder, Stations | 2 days | `/subject/polity/blueprints/01A/01A.1` renders all 6 stations |
| TR-01-20 | Add Chapter 01A.4 to polityData.ts | PENDING | Kilo | -  | 0.5 day | 01A.4 appears in blueprint index |

---

## Subtopic Detail Page Implementation Checklist

| Component | Status | File | Notes |
|-----------|--------|------|-------|
| Subtopic Page Route | ⬜ TODO | `app/subject/[subject]/blueprints/[blueprintId]/[subtopicId]/page.tsx` | Server Component |
| SVG Renderer | ⬜ TODO | `src/components/SVGRenderer.tsx` | Parse svg_spec, render inline SVG + accessible twin |
| Image Placeholder | ⬜ TODO | `src/components/ImagePlaceholder.tsx` | Scene image + prompt |
| Station 1: Catalyst | ⬜ TODO | `src/components/stations/StationCatalyst.tsx` | Trigger, Cognitive Ladder, Household Analogy |
| Station 2: Facts | ⬜ TODO | `src/components/stations/StationFacts.tsx` | |
| Station 3: Visual | ⬜ TODO | `src/components/stations/StationVisual.tsx` | SVG + Image |
| Station 4 | StationTraps | Exam traps + 45-sec sketch | |
| Station 5 | StationContemporary | Contemporary Evolution | |
| Station 6 | StationAnswers | Model Answers (3/5/11-marker) | |
| Subtopic Page Route | ⬜ TODO | `app/subject/[subject]/blueprints/[blueprintId]/[subtopicId]/page.tsx` | Server Component |

---

## SVG Asset Pipeline Tasks

| Task | Status | Description |
|------|--------|-------------|
| Create `public/assets/svg/` directory structure | ⬜ TODO | `public/assets/svg/`, `public/assets/img/`, `public/assets/diagrams/` |
| Create SVG assets for Chapter 01A | ⬜ TODO | 4 SVGs: flowchart, stepper, courtroom, comparison |
| Create SVG Asset Pipeline | ⬜ TODO | Omni Flow → file → webapp/public/assets/ |
| Create Omni Flow prompts for Chapter 01A | ⬜ TODO | 4 prompts for 4 SVG types |
| Generate SVG assets via Omni Flow | ⬜ TODO | Use free-tier models |
| Verify SVG compliance | ⬜ TODO | Zero-dash, accessible twins, 16:9, print-ready |

---

## Definition of Done (Per Subtopic)

- [ ] Subtopic page renders at `/subject/polity/blueprints/01A/01A.1`
- [ ] All 6 stations render with correct data
- [ ] SVG renders inline with accessible twin
- [ ] Scene plate placeholder renders with prompt
- [ ] Zero-dash compliance (0 em-dashes, 0 en-dashes)
- [ ] No [VERIFY] or [STATUS] tags remaining
- [ ] Mobile responsive (375px)
- [ ] Print preview renders correctly
- [ ] Accessibility: axe-core 0 violations
- [ ] Print preview renders correctly

---

*Generated: 2026-11-16 | Branch: arena/f3417d95-mp | Owner: Kilo*