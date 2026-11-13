# SKILL-02: Blueprint Author

## Purpose
Convert source maps into modular, highly engaging pedagogical blueprints for a chapter or atom. Every concept must follow the 4-part architecture: Trigger, Mechanism, Outcome, Exam Trap.

## Input
- `subjects/{subject}/00-source-vault/keymap-{chapter}.md`
- Fact Inventory IDs `F-{chapter}-{001..n}`

## Output
- `subjects/{subject}/01-blueprints/part-XX/ch-XX/atoms/{atom-id}-blueprint.md`
- Chapter-level synthesis blueprint

## Step by Step Execution

1. **Establish 5-Level Relational Hierarchy**:
   - Map: Part > Chapter > Topic > Atom > Fact IDs.
   - Specify Backward Link: What crisis or preceding event caused this?
   - Specify Forward Link: Which future amendment, article, or policy evolves from this?
   - Specify Regional / MP Link: Relevant state geographic or administrative connection.

2. **Select Story Mode Archetype**:
   - Courtroom Drama: For landmark Supreme Court or provincial court conflicts.
   - Horizontal Timeline Stepper: For statutory evolution over time.
   - Dual Authority / Swimlane: For division of powers or administrative friction.
   - Cause-Effect Cognitive Ladder: For structural and economic policy shifts.

3. **Draft Contextual Stations**:
   - Station 1: Human Catalyst (Real historical incident, never dry abstraction).
   - Station 2: Statutory Fact Engine (All fact IDs embedded in narrative).
   - Station 3: Visual Scaffolding Specification (Detailed SVG layout, labels, text twin).
   - Station 4: Exam Traps (Common student confusions and 45-second ballpoint sketches).
   - Station 5: Contemporary Evolution (Modern Supreme Court judgment or current policy parallel).
   - Station 6: Model Answers (Full prose: 3-marker 15 to 20 words, 5-marker 50 to 60 words, 11-marker 200 words).

4. **Self-Check Definition of Done**:
   - [ ] No question marks inside diagrams or specs.
   - [ ] No [BLOCKED] tags (only [VERIFY] or [RESEARCH]).
   - [ ] All model answers are within specified word limits.

