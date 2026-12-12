name: webapp-engineering
description: Frontend engineering for the Studio UI (studio_v2) - React, styling, accessibility, verification

---

## Purpose
Build and fix the Studio webapp in `paper new nov/frontend/src/studio_v2/` (served at http://localhost:8089/#/home), following the canonical stack.

## When to Use
- Adding/changing views, components, or styles
- Fixing UI bugs
- Wiring frontend to backend API

## Checklist
- [ ] Work only in the canonical UI tree; ignore `_legacy_archive/`
- [ ] Read the surrounding component before editing; match its patterns
- [ ] Keep components small; reuse existing design tokens
- [ ] Accessibility: labels, focus states, keyboard nav, sufficient contrast
- [ ] No en/em dashes in UI copy (ASCII `-` only)
- [ ] Call the real API; handle loading, empty, and error states
- [ ] Verify in the browser (headless on AVD): screenshot or inspect the DOM
- [ ] Check console for errors before declaring done
- [ ] Do not commit build output unless the repo expects it

## Anti-Patterns
- Editing archived/legacy views
- Hardcoded mock data left in production paths
- Styling by inline magic numbers instead of tokens
- Claiming a UI change works without viewing it