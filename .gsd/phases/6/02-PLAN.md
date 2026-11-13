---
phase: 6
plan: 2
wave: 2
gap_closure: false
---

# Plan 6.2: High Courts & Subordinate Courts (Chapters 34 & 35)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 34: High Courts (Articles 214 to 231) and Chapter 35: Subordinate Courts (Articles 233 to 237). Covers appointment of HC judges (Article 217, CJI + 2 senior SC judges collegium + Governor/HC CJ consultation), transfer of HC judges (Article 222), retirement age (62 years), Writ jurisdiction under Article 226 (broader than Supreme Court Article 32: covers fundamental rights AND ordinary legal rights, Chandra Kumar 1997), supervisory jurisdiction (Article 227), Subordinate judiciary structure (District Judge, Sessions Judge, Civil Judge, Judicial Magistrate), appointment of District Judges (Article 233 by Governor in consultation with High Court), and Madhya Pradesh High Court specific details (Principal Seat at Jabalpur, Benches at Gwalior and Indore, First Chief Justice M. Hidayatullah).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapters 34 and 35, pp. 481-514)
- High Court of Madhya Pradesh Official Handbook & History
- Constitution of India (Articles 214 to 237)

## Tasks

<task type="auto">
  <name>High Courts & Subordinate Courts Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-34-35-high-courts.md
  </files>
  <action>
    Extract all constitutional, statutory, and MP-specific facts:
    1. High Court Origin: Indian High Courts Act 1861 set up Calcutta, Bombay, and Madras High Courts (1862); 4th HC at Allahabad (1866); currently 25 High Courts in India (Telangana HC at Hyderabad and Andhra Pradesh HC at Amaravati established in 2019).
    2. Article 226 vs Article 32:
       - Article 226 is a constitutional right; Article 32 is itself a Fundamental Right.
       - Article 226 writ jurisdiction is WIDER than Article 32 because High Court can issue writs for enforcement of Fundamental Rights AS WELL AS for "any other purpose" (ordinary legal rights).
       - Supreme Court cannot refuse an Art 32 petition; High Court's jurisdiction under Art 226 is discretionary.
    3. Article 227 (Supervisory Jurisdiction): Power of superintendence over all courts and tribunals throughout the territories in relation to which it exercises jurisdiction (administrative + judicial superintendence, except military tribunals).
    4. Subordinate Judiciary Structure:
       - District Level: District Judge (highest civil court) / Sessions Judge (highest criminal court - can award death sentence, but requires confirmation by High Court before execution).
       - Below District Level: Civil side = Subordinate Judge Court -> Munsiff Court. Criminal side = Chief Judicial Magistrate Court -> Judicial Magistrate Court.
       - Appointment of District Judges (Art 233): Appointed by Governor of State in consultation with the High Court.
    5. Madhya Pradesh High Court Specific Nuances:
       - Origin: Established on 2 January 1936 at Nagpur under Government of India Act 1935 as High Court of Judicature at Nagpur; relocated to Jabalpur after States Reorganization Act 1956 (1 November 1956).
       - Principal Seat: Jabalpur. Permanent Benches: Gwalior and Indore (established in 1968).
       - First Chief Justice: Justice Mohammad Hidayatullah (later became Chief Justice of India, Vice-President of India, and Acting President of India).
       - Iconic Building: Designed by Henry Irwin in 1899 (Victorian and Gothic revival architectural fusion).
    Catalog with Fact IDs F-34-001 through F-34-060 and F-35-001 through F-35-030.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-34-35-high-courts.md
  </verify>
  <done>
    keymap-34-35-high-courts.md created with over 60 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author High Courts Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-06-judiciary/ch-34/00-high-courts-blueprint.md
    subjects/polity/01-blueprints/part-06-judiciary/ch-35/00-subordinate-courts-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: Article 226 vs Article 32 Writ Jurisdiction Comparative Balance SVG & MP High Court Hierarchy Chart (viewBox="0 0 1200 680").
    3. Model Answers: 3-markers (Article 226 vs Article 32 scope, Justice M. Hidayatullah, District Judge appointment under Art 233), 5-markers (Supervisory jurisdiction of High Court under Art 227, Subordinate court civil and criminal hierarchy), 11-markers ("The writ jurisdiction of the High Court under Article 226 is wider than that of the Supreme Court under Article 32." Critically analyze this statement with landmark judgments and compare their respective scopes).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-06-judiciary/ch-34/00-high-courts-blueprint.md
    python tools/nodash.py subjects/polity/01-blueprints/part-06-judiciary/ch-35/00-subordinate-courts-blueprint.md
  </verify>
  <done>
    Both blueprint files validated with zero dashes.
  </done>
</task>

