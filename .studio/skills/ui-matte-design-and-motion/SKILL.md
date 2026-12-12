---
name: ui-matte-design-and-motion
description: Build the Book Studio frontend in the Warm Matte Editorial Desk style - palette, tactile 60fps micro-interactions, live SSE animations, and accessible layout.
version: 1.0.0
applies_to: studio-v2-frontend, webapp-engineering
---

# UI Matte Design and Motion

## 1. Purpose & When to Load

Load when building or restyling the `/studio-v2` frontend: colors, components, motion, live-updating panels, or accessibility. Skip for backend-only changes.

Load examples: adding a new workspace under /studio-v2, implementing a button press animation, wiring SSE updates to a pipeline track, adding keyboard triage shortcuts, implementing the human_locked stamp pulse.

Skip examples: writing FastAPI routers, modifying DB migrations, running db_snapshot_push.py, calibrating judge benchmarks.

## 2. Non-Negotiable Rules

- **Palette - Light Matte (default)**: canvas `#F6F3EC`, surface `#FDFBF7`, rail `#ECE7DC`, hairline `#E4DDD0`, ink `#1F2421`, muted ink `#5A625E`, accent `#C2654A` (hover `#A8523A`), sage `#3D6B5E`, ochre `#D99B38` (tint `#F6ECD4`), brick `#B84A4A` (tint `#F7E6E6`).
- **Palette - Dark Matte (optional)**: canvas `#181A18`, surface `#222522`, rail `#1D201D`, border `#323733`, ink `#ECEAE4`, accent `#D47A5E`, sage `#5C9484`.
- Zero harsh `#FFFFFF` / `#000000`, zero glossy neon gradients.
- Motion runs at 60fps: animate only `transform` and `opacity` (GPU-only).
- Micro-interactions 120-220ms: spring button press, SVG checkmark stroke-draw on Approve/Apply, card triage slide-out, gliding highlight.
- Keyboard: Ctrl+K quick-jump, J/K navigate, A approve, E edit, R reject.
- Live SSE updates throttle to 4 renders per second or fewer.
- Components: matte-sage pulse on human_locked stamp, X-Ray Grounding Lens sweep + popover, 180ms modal/drawer scale-in.
- Six lazy-loaded workspaces under `/studio-v2`; initial Vite bundle under 150 KB gzipped.
- Suggestions: 3-5 OPEN cards at top, older items in a collapsed drawer.
- WCAG AA contrast, full keyboard navigation, and `prefers-reduced-motion` fallbacks.

## 3. Step-by-Step Workflow

1. Pick the surface: canvas, surface, or rail. Use tokens, never raw hex in components.
2. Build the static layout with semantic elements and focus order first.
3. Add tactile micro-interactions at 120-220ms using transform/opacity only.
4. Wire keyboard triage (Ctrl+K, J/K/A/E/R) with visible focus rings.
5. Wire SSE updates through a throttled hook (max 4 renders/sec) with instant Cancel.
6. Animate active pipeline nodes (breathing ring, flowing connector) and dock events.
7. Lazy-load each workspace and check the gzipped initial bundle.
8. Test light and dark matte, reduced motion, and keyboard-only paths.
9. Run a contrast check for every text/background pair.
10. Verify 60fps on interactions using browser performance tab.
11. Ensure SVG checkmark stroke-draw completes in 120-220ms.
12. Test Cancel button snaps stream instantly with no residual renders.
13. Confirm matte-sage pulse on human_locked stamp runs at 2Hz with 50% opacity swing.
14. Validate X-Ray Lens sweep covers full card width and popover appears at cursor.
15. Measure modal/drawer scale-in from 0.95 to 1.0 over 180ms with spring easing.
16. Profile bundle size after each workspace addition; fail if over 150 KB gzipped.
17. Test focus trapping in modals and drawer; verify Tab cycles correctly.
18. Validate ARIA labels on all interactive elements including SVG icons.
19. Confirm breathing ring on active pipeline node uses keyframe animation.
20. Check flowing connector uses stroke-dashoffset for smooth progression.

## 4. Anti-Patterns to Reject

- Pure white or black backgrounds, neon gradients, glassmorphism gloss.
- Animating `width`, `height`, `top`, `left`, or `filter` instead of transform/opacity.
- Unthrottled SSE causing re-render storms.
- One duration for every interaction regardless of intent.
- Mouse-only interactions with no keyboard path.
- All six workspaces eagerly bundled.
- More than five suggestion cards pushed into the main view.
- Ignoring `prefers-reduced-motion`.
- Contrast below WCAG AA.
- Using raw hex colors instead of design tokens.
- Button press using transition instead of spring animation.
- X-Ray Lens without sweep animation and popover.
- Modal/drawer appearing instantly without 180ms scale-in.
- human_locked stamp without matte-sage pulse.
- Dragging highlight without gliding motion.
- Bundle size exceeding 150 KB gzipped initial load.
- Focus rings using outline instead of box-shadow for keyboard visibility.
- SVG animations running on main thread instead of CSS animations.
- Reduced motion fallback that removes animation but breaks layout.
- Dark matte using inverted light tokens instead of dedicated dark tokens.
- Suggestion drawer without collapse/expand animation.
- Missing ARIA labels on icon-only buttons.
- Focus trap missing in modal preventing escape.
- Breathing ring using setInterval instead of CSS keyframes.
- Flowing connector jumping instead of smooth dash animation.

## 5. Verification Checklist

- [ ] Only matte palette tokens used, no #FFFFFF/#000000
- [ ] Animations limited to transform/opacity at 60fps
- [ ] Micro-interactions within 120-220ms
- [ ] Ctrl+K, J/K/A/E/R all work
- [ ] SSE throttled to <= 4 renders/sec with Cancel
- [ ] human_locked stamp, X-Ray Lens, drawer animations present
- [ ] 6 workspaces lazy-loaded, initial bundle < 150 KB gzipped
- [ ] 3-5 OPEN suggestion cards plus collapsed drawer
- [ ] WCAG AA contrast verified
- [ ] Full keyboard navigation
- [ ] prefers-reduced-motion fallbacks work
- [ ] human_locked pulse at 2Hz with 50% opacity swing
- [ ] X-Ray Lens sweep + popover verified
- [ ] Modal/drawer 180ms spring scale-in confirmed
- [ ] Bundle size profiled after each workspace
- [ ] Focus trapping verified in modals and drawer
- [ ] ARIA labels on all interactive elements
- [ ] Breathing ring uses CSS keyframes
- [ ] Flowing connector uses stroke-dashoffset
