---
phase: 3
batch: Batch 3 (Chapters 13, 14, 15, 16, 17)
researched_at: 2026-11-15T01:42:00+05:30
discovery_level: Level 2 (Standard Research & Empirical Fact Extraction)
---

# Phase 3 Technical Research Dossier: Batch 3 Legislative & Judicial Organs

## 1. Statutory Facts & Jurisprudential Anchors

1. **Chapter 13: Union Legislature: Parliament of India (Articles 79 to 122)**:
   - Composition: President, Council of States (Rajya Sabha - max 250: 238 representatives + 12 nominated), House of the People (Lok Sabha - max 550: 530 states + 20 UTs; 2 Anglo-Indian seats abolished by 104th CAA 2019).
   - Legislative Procedures: Ordinary Bill (simple majority, 6 months deadlock -> Article 108 Joint Sitting presided by Speaker), Money Bill (Article 110: Speaker's certification final, introduced only in Lok Sabha on President's recommendation, Rajya Sabha has 14 days), Financial Bills Type I (Art 117(1)) and Type II (Art 117(3)).
   - Parliamentary Motions: Censure Motion (specific policies, no resignation required) vs No-Confidence Motion (against entire Council of Ministers, supported by 50 members, defeat forces PM resignation under Art 75(3)).
   - Parliamentary Committees: Public Accounts Committee (22 members: 15 LS + 7 RS, Chairman appointed by Speaker from opposition since 1967, examines CAG audit), Estimates Committee (30 members, all from Lok Sabha, largest committee), Committee on Public Undertakings (22 members: 15 LS + 7 RS).

2. **Chapter 14: State Executive: Governor of Madhya Pradesh & CM (Articles 153 to 167)**:
   - Appointment & Term: Appointed by President under Article 155; holds office during pleasure of President under Article 156(1).
   - Discretionary Powers: Constitutional discretion (Article 163(1) - Governor's decision final, cannot be called into question) vs Situational discretion (appointment of CM when no clear majority, dismissal of ministry, dissolution of Assembly).
   - Article 200 (Assent to Bills): Assent, Withhold assent, Return bill (if not Money Bill), or Reserve bill for consideration of President (mandatory if bill endangers position of High Court).
   - Landmark Cases: *Shamsher Singh v. State of Punjab (1974)*, *S.R. Bommai (1994)*, *Nabam Rebia (2016)*, *State of Punjab v. Principal Secretary to Governor (2023)* (Governor cannot sit indefinitely on bills).
   - MP Context: Historical Governors of MP (Dr. Pattabhi Sitaramayya first Governor; H.V. Pataskar longest tenure; Anandiben Patel, Mangubhai C. Patel present).

3. **Chapter 15: State Legislature: MP Vidhan Sabha (Articles 168 to 212)**:
   - Unicameral Legislature in Madhya Pradesh: Article 168(1)(b). MP Legislative Assembly consists of 230 elected members. (Anglo-Indian nomination abolished by 104th CAA 2019).
   - Speaker of MP Vidhan Sabha: Pandit Kunji Lal Dubey was the first Speaker (known as Vidhi Purush of MP).
   - Legislative Process: Only Assembly passes bills; no Legislative Council exists in MP (proposal under Article 169 approved in 1967 but never enacted by Parliament).

4. **Chapter 16: Supreme Court of India (Articles 124 to 147)**:
   - Composition: Chief Justice of India + 33 Judges (Supreme Court (Number of Judges) Amendment Act 2019).
   - Appointment & Collegium Lineage: First Judges Case (1981, SP Gupta - executive primacy), Second Judges Case (1993, SCARA - CJI + 2 senior-most judges collegium), Third Judges Case (1998, Advisory Opinion - CJI + 4 senior-most judges), Fourth Judges Case / NJAC (2015 - struck down 99th CAA).
   - Jurisdiction Pyramid:
     * Original (Article 131: federal disputes between Centre and States, exclusive).
     * Writ Jurisdiction (Article 32: fundamental rights, cannot be denied, remedial basic feature).
     * Appellate Jurisdiction (Articles 132, 133, 134, 136 - Special Leave Petition).
     * Advisory Jurisdiction (Article 143: Presidential reference on questions of law/fact or pre-constitutional treaties; Court may decline under 143(1) but bound to answer under 143(2)).
     * Court of Record (Article 129: power to punish for contempt).
     * Complete Justice (Article 142: plenary equitable power).

5. **Chapter 17: High Courts & Subordinate Courts (Articles 214 to 237)**:
   - Madhya Pradesh High Court: Established under Section 49 of States Reorganisation Act 1956 at Jabalpur (historic building designed by Henry Irwin).
   - Permanent Benches: Established under Section 51(2) at Gwalior and Indore (notified on 28 November 1968). First Chief Justice of MP was Justice M. Hidayatullah (who later became CJI, Vice-President, and acting President of India).
   - Comparison of Writ Jurisdiction: Article 32 (Supreme Court, narrow scope - Fundamental Rights only, mandatory) vs Article 226 (High Court, wider scope - Fundamental Rights AND any other legal right, discretionary).

---

## 2. Programmatic SVG & Image Token Map for Batch 3

| Chapter | Source File | Existing Figure Tokens | New Tokens to Wire in `tools/figures_all.py` | Carrier Type |
|:---|:---|:---|:---|:---|
| **Ch 13** | `13-union-legislature.html` | `<!--FIG:ch13-stages-->`<br>`<!--FIG:ch13-money-->` | `<!--FIG:ch13-committee-architecture-->`<br>`<!--FIG:ch13-motions-matrix-->` | Chart (PAC, Estimates, COPU)<br>Comparative Matrix (Censure vs No-Confidence) |
| **Ch 14 & 15** | `14-state-executive.html`<br>`15-state-legislature.html` | `<!--FIG:ch14-governor-->`<br>`<!--FIG:ch15-unicameral-->` | `<!--FIG:ch14-art200-flowchart-->`<br>`<!--FIG:ch15-mp-assembly-seat-matrix-->` | Flow (Governor's 4 choices under Art 200)<br>Matrix (MP 230 seats SC/ST breakdown) |
| **Ch 16 & 17** | `16-supreme-court.html`<br>`17-high-courts.html` | `<!--FIG:ch16-pyramid-->`<br>`<!--FIG:ch17-writs-->` | `<!--FIG:ch16-collegium-evolution-->`<br>`<!--FIG:ch17-art32-vs-art226-->` | Ladder (1st, 2nd, 3rd, 4th Judges Cases)<br>Matrix (Writ powers SC vs HC) |
