# SKILL-03: SVG Architect

## Purpose
Design high-density, accessible, self-explanatory educational SVGs. Diagrams must be informative enough that a student can revise the concept entirely from the visual.

## Input
- Visual specifications from blueprint (Station 3)
- Fact IDs and statutory mechanism data

## Output
- Standalone inline SVG code block with accessible text twin
- 45-second ballpoint exam sketch instructions

## Step by Step Execution

1. **Geometry and Layout**:
   - Standard viewBox: `viewBox="0 0 1200 800"` (or horizontal `viewBox="0 0 1400 600"` for steppers).
   - Responsive scaling: use percentages or viewBox scaling without fixed width/height constraints.

2. **Semantic Density Requirements**:
   - Numbered Reading Order: Mark visual nodes sequentially (1, 2, 3...) so the eye path is unmistakable.
   - Verbs on Arrows: Every directional connector must state the legal, financial, or jurisdictional action.
   - Embedded Facts: Every container card must display the actor, date, and statutory clause.
   - Colour Palette:
     - Authority / State: Navy `#1e3a8a` / Slate `#334155`
     - Resistance / Friction: Crimson `#991b1b` / Amber `#d97706`
     - Resolution / Law: Emerald `#065f46`
     - Canvas Background: Warm parchment `#fefae0` or `#f8fafc`

3. **Accessible Text Twin**:
   - Provide an 80 to 100 word comprehensive text paragraph immediately below the SVG explaining the complete mechanism for screen readers and quick revision.

4. **Self-Check 60-Second Blind Test**:
   - [ ] Can a student describe the core institutional mechanism without reading the surrounding prose?
   - [ ] Are all coordinates non-overlapping?
   - [ ] Are question marks completely absent?
   - [ ] Zero em-dashes and zero en-dashes in any text node.

