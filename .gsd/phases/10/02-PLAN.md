---
phase: 10
plan: 2
wave: 2
gap_closure: false
---

# Plan 10.2: Basic Structure Doctrine & Judicial Review (Chapter 11)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 11: Basic Structure of the Constitution and Judicial Review. Covers the historical duel between Parliament and the Judiciary over the scope of amending power: Shankari Prasad v. Union of India (1951, Parliament can amend FRs under Art 368), Sajjan Singh (1965), I.C. Golaknath v. State of Punjab (1967, FRs are transcendental and cannot be amended by Parliament, Art 13 applies to Art 368), 24th Amendment 1971 (retaliation, amending Art 13 and 368), Kesavananda Bharati v. State of Kerala (1973, 13-judge bench 7:6 majority overruling Golaknath, propounding Basic Structure Doctrine: Parliament can amend any part including FRs but CANNOT alter or destroy the Basic Structure), Indira Nehru Gandhi (1975, Rule of law and democracy as basic structure), 42nd Amendment 1976 (clauses 4 and 5 in Art 368 giving unlimited amending power), Minerva Mills v. Union of India (1980, striking down clauses 4 and 5, limited amending power is itself basic structure), Waman Rao (1981, cut-off date 24 April 1973 for Ninth Schedule judicial review), and I.R. Coelho (2007, 9-judge bench reaffirming Ninth Schedule scrutiny).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 11, pp. 145-155)
- Landmark Supreme Court Judgments (Kesavananda Bharati 1973, Minerva Mills 1980, IR Coelho 2007)
- Granville Austin, Working a Democratic Constitution: A History of the Indian Experience

## Tasks

<task type="auto">
  <name>Basic Structure Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-11-basic-structure.md
  </files>
  <action>
    Extract all judicial and constitutional milestones:
    1. Shankari Prasad (1951): Challenged 1st Amendment 1951; SC held that Parliament can amend any part of the Constitution including Fundamental Rights under Article 368; "law" in Article 13(2) includes only ordinary laws, not constitutional amendments.
    2. Sajjan Singh (1965): Challenged 17th Amendment 1964; reiterated Shankari Prasad; Justice J.R. Mudholkar dissent first mooted the concept of "basic features" from Pakistani Chief Justice A.R. Cornelius.
    3. Golaknath (1967): 11-judge bench (6:5 majority); overruled Shankari Prasad and Sajjan Singh; held that Fundamental Rights are given a "transcendental and immutable" position; Parliament cannot take away or abridge any FR; "law" under Article 13 includes constitutional amendments; applied doctrine of prospective overruling.
    4. 24th Amendment 1971: Parliament amended Article 13 and 368; declared that Parliament has power to abridge or take away any FR under Article 368, and such an act will not be "law" under Article 13; mandatory presidential assent.
    5. Kesavananda Bharati (24 April 1973):
       - Largest bench in Indian history (13 judges); decided by narrow majority of 7:6; Chief Justice S.M. Sikri.
       - Overruled Golaknath; upheld validity of 24th Amendment; held that Parliament can amend any part of Constitution including Fundamental Rights; BUT the amending power under Article 368 is subject to an implied limitation: it CANNOT alter the "Basic Structure" or basic framework of the Constitution.
       - Basic features enumerated by judges: Supremacy of Constitution, Republican and Democratic form of government, Secular character, Separation of Powers, Federal character, Unity and integrity of the nation, Judicial review, Dignity of the individual.
    6. Post-Kesavananda Affirmations:
       - Indira Nehru Gandhi (1975): SC struck down Article 329A(4) added by 39th Amendment (immunizing PM election from judicial review) as violative of Democracy and Judicial Review.
       - Minerva Mills (1980): SC struck down Article 368(4) and (5) added by 42nd Amendment (excluding judicial review and granting unlimited amending power); held that "A limited amending power is one of the basic features of the Indian Constitution, and therefore, the limitations on that power cannot be destroyed."
       - Waman Rao (1981): SC drew the cut-off date: all laws placed in Ninth Schedule after 24 April 1973 are open to judicial review on touchstone of Basic Structure.
       - I.R. Coelho (2007): 9-judge unanimous bench reaffirmed Waman Rao; laws placed in Ninth Schedule after 24 April 1973 violate basic structure if they damage the rights guaranteed by Articles 14, 19, 21 or the core values thereof ("Rights Test" and "Essence of Rights Test").
    Catalog with Fact IDs F-11-001 through F-11-065.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-11-basic-structure.md
  </verify>
  <done>
    keymap-11-basic-structure.md created with over 65 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Basic Structure Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-10-amendments-review/ch-11/00-basic-structure-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: The Parliament vs Judiciary Hegemony Duel & Basic Structure Evolution Stepper SVG (viewBox="0 0 1200 700", 1951 Shankari Prasad -> 1967 Golaknath -> 1971 24th Amendment -> 1973 Kesavananda -> 1980 Minerva Mills -> 2007 IR Coelho Ninth Schedule filter).
    3. Model Answers: 3-markers (Doctrine of Prospective Overruling, Kesavananda Bharati bench size and date, Waman Rao cut-off date), 5-markers (Evolution of amending power from Shankari Prasad to Kesavananda Bharati, Minerva Mills ratio on limited amending power), 11-markers ("The Basic Structure doctrine is the greatest contribution of the Indian judiciary to constitutional jurisprudence." Trace the historical conflict between Parliament and the Judiciary that culminated in the Kesavananda Bharati judgment and analyze its enduring constitutional significance).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-10-amendments-review/ch-11/00-basic-structure-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

