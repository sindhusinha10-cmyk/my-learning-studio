# SKILL-05: Research Requester

## Purpose
Structure and dispatch targeted research requests for gaps discovered during source mapping or blueprinting, ensuring that missing details are filled asynchronously without stopping production.

## Input
- Specific gaps identified in source maps or blueprints
- Topic identifier and relevant historical or legal context

## Output
- `subjects/{subject}/04-research/requests/RES-{chapter}-{ticket}.md`
- Task Card for Researcher Agent or Free Web Claude prompt

## Step by Step Execution

1. **Formulate Precise Research Inquiries**:
   - Frame questions around exact primary sources: Constituent Assembly Debates, Supreme Court law reports, statutory gazettes, provincial archival records.
   - Avoid vague questions. Request exact dates, names, ratios, and citations.

2. **Enforce Multi-Part Chunking**:
   - If research spans multiple complex cases or extensive statutory clauses, divide the inquiry into discrete parts (Part 1, Part 2, etc.).
   - Explicitly instruct the researcher to complete Part 1 before continuing to Part 2 to prevent token truncation.

3. **Log in Task Queue**:
   - Record the open ticket in `LEDGER.json` under `active_research_requests`.
   - Author continues blueprinting or production with temporary `[VERIFY]` tags without blocking.

4. **Integration**:
   - Upon receipt of the research response, update the Fact Inventory and replace `[VERIFY]` tags with verified facts.

