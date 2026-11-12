import os

def expand_to_1050():
    path = "prompts/agent-directives/RESEARCHER-POLITY-CHIEF-VALIDATOR-PROTOCOL-1000LOC.md"
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    section8 = """
## SECTION 8: THE TEN FORENSIC AUDIT GATES AND SCORING WEIGHTAGE

To achieve formal sign-off, every audited chapter must be evaluated against the following ten quantitative audit gates, with a minimum passing threshold of 95/100 points:

1. **Gate 1: Canonical Statutory & Constitutional Citation (10 Points)**:
   - Every article, clause, schedule, and statutory act must cite the official Ministry of Law and Justice text or Gazette notification.
   - Zero informal names, coaching shortcuts, or fabricated section numbers.

2. **Gate 2: Constituent Assembly Debates (CAD) Attribution (10 Points)**:
   - All historical debates must cite the exact CAD volume, sitting date, and prominent speaker (Ambedkar, Patel, Nehru, Munshi, Kamath, Kunzru).

3. **Gate 3: Judicial Precedent & Case Law Ratios (10 Points)**:
   - Supreme Court judgments must include official citation (e.g. INSC, AIR, SCC), bench strength, majority-minority split, and date.
   - The ratio decidendi must be strictly distinguished from obiter dicta.

4. **Gate 4: Recent Legal Currency (2024 to 2026) (10 Points)**:
   - Mandatory incorporation of recent landmark rulings (*Davinder Singh* 2024, *MADA* 2024, *2025 INSC 1333*, *ADR* 2024).
   - Mandatory transition to BNS, BNSS, and BSA (1 July 2024) across all criminal and arrest references.

5. **Gate 5: Causal Storytelling & The 'Why' Before 'What' (10 Points)**:
   - Every major institutional module must begin with the historical crisis or administrative dilemma that triggered its creation.
   - Zero dry, unbroken lists of clauses presented in isolation without narrative purpose.

6. **Gate 6: Madhya Pradesh State-Specific Depth (10 Points)**:
   - Comprehensive integration of MP state acts, state institutions, 55 gazetted districts, and PESA 2022 rules.
   - State-level case studies illustrating how central constitutional principles operate on MP ground reality.

7. **Gate 7: Structural Scaffolding & Visual Scaffolding (10 Points)**:
   - Assertive tiered headings (H1, H2, H3, H4) with clean typographical hierarchy.
   - Integration of structured comparison tables, 45-second ballpoint sketches, and visual steppers.

8. **Gate 8: Word Budget & Question Pattern Alignment (10 Points)**:
   - Practice modules must strictly adhere to MPPSC 3-marker (15-20 words), 5-marker (50 words), and 11-marker (200 words) standards.
   - Zero sprawling monolithic text walls that exceed pre-printed booklet boundaries.

9. **Gate 9: Civil Service Tone & Neutrality (10 Points)**:
   - Objective, dignified, analytical, and constructive tone throughout.
   - Positive constitutional conclusions based on official committee reports (ARC, Sarkaria, Punchhi).

10. **Gate 10: Absolute Punctuation Compliance (Zero-Dash Invariant) (10 Points)**:
    - Strictly 0 em-dashes (U+2014) and 0 en-dashes (U+2013) across the entire text.
    - Automated byte-level verification required before certificate generation.

---
"""

    end_marker = "*(End of Master Researcher Directive: Chief Fact & Narrative Validator for Polity)*"
    content = content.replace(end_marker, section8 + "\n" + end_marker)

    # Check dashes
    em = content.count('\u2014')
    en = content.count('\u2013')
    print(f"Section 8 added. Dash check: em={em}, en={en}")
    assert em == 0 and en == 0

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    total_lines = len(content.split('\n'))
    print(f"Final protocol length: {total_lines} lines")

if __name__ == "__main__":
    expand_to_1050()
