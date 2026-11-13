---
updated: 2026-11-14T00:43:00+05:30
---

# REQUIREMENTS.md

## Core Architectural Requirements

### REQ-01: Zero Dash Rule
Every published HTML, markdown blueprint, code string, and SVG text node must contain zero em-dashes and zero en-dashes.
- Verification: `python tools/nodash.py <file>` must return exit code 0.

### REQ-02: Canonical Source Attribution
All historical, legal, and constitutional claims must cite verified authorities (Laxmikanth 8e, D.D. Basu, Bare Acts, CAD, State PSC past papers).
- Prohibition: No citation or borrowing of phrasing from informal coaching YouTube handles or unverified study portals.

### REQ-03: Four-Pillar Pedagogical Scaffolding
Every subtopic module must contain:
1. Trigger: Real historical incident or crisis.
2. Mechanism: Statutory rules, seat counts, voting formulas, jurisdictions.
3. Outcome: Constitutional impact and subsequent legislation.
4. Exam Trap: Common student misconceptions and distinction tables.

### REQ-04: High-Density Semantic SVGs
Every diagram must have:
- Declared responsive viewBox (e.g. `viewBox="0 0 1200 800"`).
- Numbered reading order (1 to N).
- Action verbs on all directional arrows.
- Fact and date badges inside nodes.
- Accessible text twin (80 to 100 words).
- 45-second ballpoint exam sketch instructions.
- 60-second visual blind test retell pass.
- Zero question marks anywhere in diagram.

### REQ-05: Model Answer Word Discipline
Every atom must include ready-to-memorize model answers in full prose:
- 3-marker: 15 to 20 words.
- 5-marker: 50 to 60 words.
- 11-marker: 200 words (Introduction, Analytical Core, Conclusion).

### REQ-06: Resumable Memory & State Persistence
System state must persist across agent sessions in `LEDGER.json` and `.gsd/STATE.md`. Fresh sessions resume from checkpoints without re-planning.

