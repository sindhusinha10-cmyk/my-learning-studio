# SKILL-04: Fact Verifier

## Purpose
Conduct forensic, source-grounded verification of compiled chapter HTML files against primary authority texts and syllabus scope.

## Input
- Production HTML file in `subjects/{subject}/02-production/`
- Master Source Keymap in `00-source-vault/`
- Relevant textbook chapters and statutory provisions

## Output
- `subjects/{subject}/04-research/fact-check-{chapter}.md`
- Gate 5 Tri-Party Sign-Off Matrix

## Step by Step Execution

1. **Claim Extraction**:
   - Extract all factual statements, historical dates, institutional seat counts, and legal holdings from the production chapter.

2. **Cross-Check with Physical Sources**:
   - Match claims against cited books and page locators.
   - Verify that dates, names, and jurisdictions match canonical authorities.
   - Flag any unsubstantiated or contradictory claims as Tier C.

3. **Verify Compliance with Repository Invariants**:
   - Run `python tools/nodash.py` on the target HTML.
   - Verify zero mentions of prohibited coaching handles, YouTube channels, or unverified portals.
   - Verify presence of 45-second sketches and complete model answers.

4. **Tri-Party Matrix Execution**:
   - Table sign-off with Chief, Auditor, and Researcher before setting chapter status to PUBLISHED.

