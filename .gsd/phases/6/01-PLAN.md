---
phase: 6
plan: 1
wave: 1
gap_closure: false
---

# Plan 6.1: Supreme Court of India (Chapter 26)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 26: Supreme Court of India (Part V Chapter IV, Articles 124 to 147). Covers appointment of judges and evolution of the Collegium system (First Judges Case 1981, Second Judges Case 1993, Third Judges Case 1998, 99th Amendment & NJAC struck down in Fourth Judges Case 2015), qualifications, tenure, removal procedure under Judges (Inquiry) Act 1968, salaries and independence safeguards, jurisdictions: Original (Article 131), Writ (Article 32), Appellate (Articles 132-136), Advisory (Article 143), Review (Article 137), Court of Record (Article 129), and Complete Justice under Article 142.

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 26, pp. 367-396)
- Constitution of India (Articles 124 to 147)
- Landmark Supreme Court Judgments (SP Gupta 1981, Advocates-on-Record 1993, Special Reference 1998, NJAC 2015, Union Carbide 1991 on Art 142)

## Tasks

<task type="auto">
  <name>Supreme Court Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-26-supreme-court.md
  </files>
  <action>
    Extract all constitutional, statutory, and judicial facts:
    1. Establishment: Inaugurated on 28 January 1950, succeeded Federal Court of India (under GOI Act 1935) and British Privy Council; strength increased by Parliament from original 8 (1 CJI + 7) to 34 (1 CJI + 33) via Supreme Court (Number of Judges) Amendment Act 2019.
    2. Appointment & Collegium:
       - Article 124(2): Appointed by President after consultation.
       - First Judges Case (1981, SP Gupta): Consultation does NOT mean concurrence; executive has primacy.
       - Second Judges Case (1993): Consultation means CONCURRENCE; CJI + 2 senior-most judges collegium.
       - Third Judges Case (1998, Art 143 reference): Expanded collegium to CJI + 4 senior-most judges.
       - Fourth Judges Case (2015): Supreme Court struck down 99th Constitutional Amendment and NJAC Act as unconstitutional and violative of Judicial Independence (Basic Structure).
    3. Removal (Art 124(4) and Judges Inquiry Act 1968):
       - Grounds: Proved misbehavior or incapacity.
       - Motion signed by 100 LS members or 50 RS members; 3-member inquiry committee (SC judge, HC Chief Justice, distinguished jurist); passed by special majority in each House (majority of total membership + 2/3rd present and voting) in the SAME session; order signed by President. (No judge has ever been removed: V. Ramaswami, Soumitra Sen, Dipak Misra escaped completion).
    4. Jurisdictions:
       - Original Jurisdiction (Art 131): Purely federal disputes (Centre vs State, State vs State); excludes pre-constitution treaties, interstate water disputes, and commercial disputes.
       - Writ Jurisdiction (Art 32): Enforce Fundamental Rights (Habeas Corpus, Mandamus, Prohibition, Certiorari, Quo-Warranto); narrower than HC Art 226 because Art 32 is ONLY for Fundamental Rights.
       - Appellate Jurisdiction: Constitutional (Art 132), Civil (Art 133), Criminal (Art 134), Special Leave Petition (Art 136 - plenary discretionary power).
       - Advisory Jurisdiction (Art 143): Question of law/fact of public importance (Court may or may not give opinion); Pre-constitution treaties (Court MUST give opinion); opinion is advisory and not binding on President.
       - Court of Record (Art 129): Judgments have evidentiary value and cannot be questioned in subordinate courts; power to punish for contempt of itself (Contempt of Courts Act 1971).
       - Complete Justice (Art 142): Inherent power to pass any decree or order necessary for doing complete justice in any cause or matter pending before it.
    Catalog with Fact IDs F-26-001 through F-26-075.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-26-supreme-court.md
  </verify>
  <done>
    keymap-26-supreme-court.md created with over 75 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Supreme Court Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-06-judiciary/ch-26/00-supreme-court-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: The Supreme Court Jurisdiction Pyramid & Collegium Evolution Stepper SVG (viewBox="0 0 1200 700", Original -> Appellate -> Advisory -> Article 142 apex powers; 1st to 4th Judges Cases timeline).
    3. Model Answers: 3-markers (Article 131 Original jurisdiction, Article 142 complete justice, Third Judges Case 1998 formula), 5-markers (Appointment of judges and evolution of Collegium System, Judicial removal procedure under Judges Inquiry Act 1968), 11-markers ("The Supreme Court of India is more powerful than any other supreme court in the world." Critically examine the multifaceted jurisdiction and constitutional role of the Supreme Court).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-06-judiciary/ch-26/00-supreme-court-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

