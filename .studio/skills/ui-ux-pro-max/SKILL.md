---
name: ui-ux-pro-max
description: UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixing interfaces, including pages, components, design systems, accessibility, interaction, responsive layout, typography, color, charts, and stack-specific UI implementation.
version: 1.0.0
applies_to: studio-v2-frontend, webapp-engineering
---

# UI/UX Pro Max - Design Intelligence

Searchable local UI/UX guidance: 80 searchable styles (51 active), 194 product palettes and exact reasoning profiles, 74 font pairings, 141 UX guidelines, 105 curated icons, 20 GSAP presets, 25 chart types, and 23 technology stacks.

## When to Apply

Use this Skill when the task involves **UI structure, visual design decisions, interaction patterns, or user experience quality control**: designing new pages, creating/refactoring UI components, choosing color/typography/spacing/layout systems, reviewing UI for UX/accessibility/consistency, implementing navigation/animation/responsive behavior, or improving perceived quality and usability.

Skip it for pure backend logic, API/database design, non-visual performance work, infrastructure/DevOps, or non-visual scripts -- unless the task changes how something **looks, feels, moves, or is interacted with**.

## Rule Categories by Priority

*Follow priority 1->10 to decide which category to focus on first; use `--domain <Domain>` to query full details. The full rule text for every category lives in `references/quick-reference.md` -- read it on demand rather than loading it every time.*

| Priority | Category | Impact | Domain | Key Checks (Must Have) | Anti-Patterns (Avoid) |
|----------|----------|--------|--------|------------------------|------------------------|
| 1 | Accessibility | CRITICAL | `ux` | Contrast 4.5:1, Alt text, Keyboard nav, Aria-labels | Removing focus rings, Icon-only buttons without labels |
| 2 | Touch & Interaction | CRITICAL | `ux` | Min size 44x44px, 8px+ spacing, Loading feedback | Reliance on hover only, Instant state changes (0ms) |
| 3 | Performance | HIGH | `ux` | WebP/AVIF, Lazy loading, Reserve space (CLS < 0.1) | Layout thrashing, Cumulative Layout Shift |
| 4 | Style Selection | HIGH | `style`, `product` | Match product type, Consistency, SVG icons (no emoji) | Mixing flat & skeuomorphic randomly, Emoji as icons |
| 5 | Layout & Responsive | HIGH | `ux` | Mobile-first breakpoints, Viewport meta, No horizontal scroll | Horizontal scroll, Fixed px container widths, Disable zoom |
| 6 | Typography & Color | MEDIUM | `typography`, `color` | Base 16px, Line-height 1.5, Semantic color tokens | Text < 12px body, Gray-on-gray, Raw hex in components |
| 7 | Animation | MEDIUM | `ux`, `gsap` | Context-aware timing, Motion conveys meaning, Spatial continuity | One duration for every transition, Animating width/height, No reduced-motion |
| 8 | Forms & Feedback | MEDIUM | `ux` | Visible labels, Error near field, Helper text, Progressive disclosure | Placeholder-only label, Errors only at top, Overwhelm upfront |
| 9 | Navigation Patterns | HIGH | `ux` | Predictable back, Bottom nav <=5, Deep linking | Overloaded nav, Broken back behavior, No deep links |
| 10 | Charts & Data | LOW | `chart` | Legends, Tooltips, Accessible colors | Relying on color alone to convey meaning |

For the full rule list per category (all 141 UX guidelines with rationale), read `references/quick-reference.md`. For app-specific polish rules (icons, touch feedback, dark mode contrast, safe areas) and the canonical pre-delivery checklist, read `references/pro-rules.md`.

## Before Delivering App UI

Read `references/pro-rules.md` and run through its canonical Pre-Delivery Checklist (icon/visual-element discipline, interaction feedback, light/dark contrast, safe-area layout, and accessibility -- scoped to native/mobile app UI such as iOS, Android, React Native, and Flutter). Also read `references/quick-reference.md` directly for the §1-§3 (CRITICAL + HIGH) final pass, or for full stack-agnostic rules on web and desktop UI.

## Verification Checklist

- [ ] Contrast 4.5:1 for all text/background pairs
- [ ] Alt text on all images
- [ ] Keyboard navigation works
- [ ] Aria-labels on interactive elements
- [ ] Min touch target 44x44px
- [ ] Loading feedback on all async actions
- [ ] WebP/AVIF for images
- [ ] Lazy loading below the fold
- [ ] Match product type for style selection
- [ ] SVG icons (no emoji)
- [ ] Mobile-first breakpoints
- [ ] Viewport meta tag present
- [ ] No horizontal scroll
- [ ] Base 16px body text
- [ ] Line-height 1.5
- [ ] Semantic color tokens (no raw hex)
- [ ] Context-aware animation timing
- [ ] Reduced-motion fallback
- [ ] Visible labels on all fields
- [ ] Error text near field
- [ ] Predictable back navigation
- [ ] Bottom nav <= 5 items
- [ ] Deep linking works
