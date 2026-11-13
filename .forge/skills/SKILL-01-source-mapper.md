# SKILL-01: Source Mapper

## Purpose
Map a chapter or topic across canonical textbooks and past examination papers to produce an exhaustive Fact Inventory with unique identifiers. Zero facts may be missed.

## Input
- Subject Chapter Title and Scope
- Canonical References: Laxmikanth (Polity), D.D. Basu, J.N. Pandey, Bare Acts, Spectrum (Modern History), MPPSC Past Papers

## Output
- `subjects/{subject}/00-source-vault/keymap-{chapter}.md`
- Fact Inventory table with IDs `F-{chapter}-{001..n}`

## Step by Step Execution

1. **Extract Canonical Passages**:
   - Open primary textbook chapter (e.g. Laxmikanth Chapter 1).
   - Read cross-reference chapters in secondary texts (D.D. Basu, Spectrum).
   - Inspect MPPSC PYQs for state-specific question angles.

2. **Catalog Every Atomic Fact**:
   - Every date, actor, section, clause, committee, seat formula, quorum rule, and legal ratio gets a row.
   - Record book, chapter, and page locator.
   - Assign Confidence Tier:
     - Tier A: Confirmed in primary acts or two textbook authorities with page number.
     - Tier B: Confirmed in one standard reference.
     - Tier C: Requires verification (flagged for research).

3. **Identify Gaps**:
   - Any historical catalyst or regional detail missing from standard books is tagged `[RESEARCH: description]`.

4. **Self-Check Definition of Done**:
   - [ ] Every major statutory clause is cataloged with an ID.
   - [ ] No citation of third-party coaching handles or unverified online sources.
   - [ ] Zero em-dashes and zero en-dashes in the output.

