---
phase: 3
plan: 1
wave: 1
gap_closure: false
---

# Plan 3.1: Fundamental Rights Blueprint Architecture (Part III Articles 12 to 35)

## Objective
Author the exhaustive source keymap, relational hierarchy, and atom blueprints for Chapter 07: Fundamental Rights (Part III, Articles 12 to 35). Covers definition of State (Art 12), laws inconsistent with FRs & Judicial Review (Art 13, doctrine of severability, eclipse, waiver), 6 categories of rights (Equality Arts 14-18, Freedom Arts 19-22, Exploitation Arts 23-24, Religion Arts 25-28, Culture/Education Arts 29-30, Constitutional Remedies Art 32), the 5 Prerogative Writs (Habeas Corpus, Mandamus, Prohibition, Certiorari, Quo-Warranto), Armed forces & Martial law (Arts 33-34), and landmark case law (A.K. Gopalan, Champakam Dorairajan, Golaknath, Kesavananda, Maneka Gandhi, Puttaswamy).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 7, pp. 95-155)
- D.D. Basu, Introduction to the Constitution (Part III)
- Landmark Supreme Court Judgments (Maneka Gandhi 1978, Puttaswamy 2017)

## Tasks

<task type="auto">
  <name>Fundamental Rights Source Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-07-fundamental-rights.md
  </files>
  <action>
    Extract all statutory, constitutional, and case law facts:
    1. Nature: Magna Carta of India, justiciable, negative obligations on State, non-absolute (reasonable restrictions), suspended during national emergency (except Articles 20 & 21 via 44th Amendment 1978).
    2. Article 12: Definition of State (Government and Parliament, State Govt and Legislature, local authorities, other authorities under control of Govt of India: Ajay Hasia and Pradeep Kumar Biswas tests).
    3. Article 13: Judicial Review origin; Doctrine of Severability (A.K. Gopalan); Doctrine of Eclipse (Bhikaji Narain); Doctrine of Waiver (Basheshar Nath: Indians cannot waive FRs).
    4. Right to Equality: Art 14 (Equality before Law from UK vs Equal Protection of Laws from USA; Rule of Law A.V. Dicey); Art 15 (Prohibition of discrimination on 5 grounds: religion, race, caste, sex, place of birth; sub-classification EWS 103rd Amendment); Art 16 (Equality in public employment; Mandal case Indra Sawhney 1992); Art 17 (Abolition of Untouchability, Protection of Civil Rights Act 1955); Art 18 (Abolition of titles).
    5. Right to Freedom: Art 19 (6 Democratic freedoms; reasonable restrictions under Art 19(2)-(6)); Art 20 (Protection in respect of conviction: ex-post facto law, double jeopardy, self-incrimination); Art 21 (Protection of life and personal liberty: Procedure established by law vs Due process of law; A.K. Gopalan 1950 vs Maneka Gandhi 1978; Right to Privacy Puttaswamy 2017); Art 21A (Right to Education, 86th Amendment 2002); Art 22 (Protection against arrest and preventive detention).
    6. Right against Exploitation: Art 23 (Human trafficking and forced labor/begar); Art 24 (Prohibition of child labor in hazardous employment).
    7. Freedom of Religion: Art 25 (Conscience, profession, practice, propagation; doctrine of essential religious practices); Art 26 (Manage religious affairs); Art 27 (Freedom from taxes for promotion of religion); Art 28 (Attendance in religious instruction).
    8. Cultural & Educational Rights: Art 29 (Protection of interests of minorities); Art 30 (Right of minorities to establish and administer educational institutions).
    9. Right to Constitutional Remedies: Art 32 (Heart and soul of the Constitution - Dr. Ambedkar; Basic structure). The 5 Writs: Habeas Corpus, Mandamus, Prohibition, Certiorari, Quo-Warranto (Article 32 vs Article 226 scope comparison).
    Catalog with Fact IDs F-07-001 through F-07-120.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-07-fundamental-rights.md
  </verify>
  <done>
    keymap-07-fundamental-rights.md created with over 100 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Fundamental Rights Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-03-rights-and-duties/ch-07/atoms/07.1-equality-and-state-definition.md
    subjects/polity/01-blueprints/part-03-rights-and-duties/ch-07/atoms/07.2-freedom-and-personal-liberty.md
    subjects/polity/01-blueprints/part-03-rights-and-duties/ch-07/atoms/07.3-religion-exploitation-culture.md
    subjects/polity/01-blueprints/part-03-rights-and-duties/ch-07/atoms/07.4-writs-and-remedies.md
  </files>
  <action>
    Author 4 atom blueprints with high-density visual specifications:
    1. 07.1: Equality Matrix (Articles 14-18) & State Definition Boundary SVG.
    2. 07.2: Article 21 Expansion Ladder (Gopalan to Maneka Gandhi to Puttaswamy) & 6 Freedoms Radial SVG.
    3. 07.3: Secularism & Minority Rights Swimlane SVG (Articles 25-30).
    4. 07.4: The 5 Constitutional Writs Anatomy & Jurisdiction Matrix SVG (Article 32 vs Article 226).
    Include 45-second sketches and full model answers (3m, 5m, 11m) in each atom.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-03-rights-and-duties/ch-07/atoms/
  </verify>
  <done>
    All four atom blueprints complete with 3 visual options, text twins, sketches, and model answers.
  </done>
</task>

## Success Criteria
- [ ] Complete Part III coverage (Articles 12 to 35).
- [ ] 5 Prerogative Writs clearly differentiated with comparison table.
- [ ] Zero dashes on all files.

