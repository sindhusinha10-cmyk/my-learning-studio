---
phase: 5
batch: Batch 5 (Chapters 23, 24, 25, 26, 27, 28)
researched_at: 2026-11-15T01:42:00+05:30
discovery_level: Level 2 (Standard Research & Empirical Fact Extraction)
---

# Phase 5 Technical Research Dossier: Batch 5 Bodies, Elections & Exam Laboratories

## 1. Statutory Facts & Jurisprudential Anchors

1. **Chapter 23: Constitutional Bodies (Articles 148, 280, 315-323, 324, 338-338B)**:
   - Election Commission of India (Article 324): Multi-member body since October 1993 (CEC + 2 ECs, equal powers, decisions by majority); Chief Election Commissioner and other Election Commissioners (Appointment, Conditions of Service and Term of Office) Act 2023 (Search Committee headed by Law Minister, Selection Committee comprising PM, Union Cabinet Minister, and Leader of Opposition in Lok Sabha).
   - Union Public Service Commission & State PSC (Articles 315 to 323): Independent recruitment agency. Madhya Pradesh Public Service Commission (MPPSC) established at Indore under Section 118(3) of States Reorganisation Act 1956 (first notification 27 October 1956; D.V. Rege first Chairman). Members appointed by Governor, removed only by President on reference to Supreme Court under Article 317.
   - Comptroller and Auditor General of India (Articles 148 to 151): Guardian of the public purse; appointed by President; removed on like grounds and in like manner as a Supreme Court judge; submits audit reports (appropriation, finance, public undertakings) to President/Governor who lays them before Parliament/State Legislature (Article 151).
   - Finance Commission (Article 280): Quinquennial body; 1 Chairman + 4 Members; 16th Finance Commission constituted under Dr. Arvind Panagariya (recommendations cover 2026 to 2031).
   - Special Commissions: National Commission for Scheduled Castes (Article 338 - 89th CAA 2003 bifurcated), National Commission for Scheduled Tribes (Article 338A), National Commission for Backward Classes (Article 338B - constitutional status granted by 102nd CAA 2018).

2. **Chapter 24: Non-Constitutional & Statutory Bodies**:
   - NITI Aayog: Established on 1 January 2015 by Union Cabinet resolution (replacing Planning Commission 1950); Chairperson is Prime Minister, Governing Council includes all Chief Ministers and Lt. Governors; think-tank for cooperative federalism.
   - National Human Rights Commission (NHRC): Established under Protection of Human Rights Act 1993; Chairperson (retired CJI or Supreme Court Judge) + Members; appointed by President on recommendation of 6-member committee (PM, Home Minister, Speaker, Deputy Chairman RS, Leaders of Opposition in LS & RS).
   - MP State Human Rights Commission (MP SHRC): Constituted in September 1995 under Section 21 of PHRA 1993 at Bhopal.
   - Central Vigilance Commission (CVC): Established on Santhanam Committee (1964) recommendations; given statutory status by CVC Act 2003; Central Vigilance Commissioner + max 2 Vigilance Commissioners.
   - Central Information Commission (CIC): Established under Right to Information Act 2005.
   - Lokpal and Lokayukta: Lokpal and Lokayuktas Act 2013; **Madhya Pradesh Lokayukta and Up-Lokayukta Adhiniyam, 1981** (MP was an early pioneer in establishing the institution of Lokayukta; Justice P.V. Dixit first Lokayukta of MP).

3. **Chapter 25: Regulatory and Quasi-Judicial Bodies**:
   - National Green Tribunal (NGT): Established under NGT Act 2010 (Article 21 environmental jurisprudence); Principal Bench at New Delhi; **Central Zonal Bench located at Bhopal, Madhya Pradesh**.
   - Competition Commission of India (CCI): Competition Act 2002 (replacing MRTP Act 1969).
   - Telecom Regulatory Authority of India (TRAI): TRAI Act 1997.
   - Real Estate Regulatory Authority (RERA): RERA Act 2016; MP RERA established at Bhopal.

4. **Chapter 26: Elections & Representation of the People Acts**:
   - Representation of the People Act 1950: Preparation and revision of electoral rolls, allocation of seats in Parliament and State Legislatures, delimitation of constituencies.
   - Representation of the People Act 1951: Conduct of elections, qualifications and disqualifications of MPs/MLAs, corrupt practices, election disputes.
   - Disqualification Lineage: Section 8(4) struck down in *Lily Thomas v. Union of India (2013)*; automatic disqualification upon conviction of 2 or more years imprisonment.
   - Anti-Defection Law: Tenth Schedule added by 52nd CAA 1985; grounds for disqualification (voluntarily giving up party membership, voting against whip without 15 days condonation, independent joining a party, nominated member joining a party after 6 months); 91st CAA 2003 omitted split exception (only merger with 2/3rd members permitted); *Kihoto Hollohan (1992)*: Presiding officer's decision subject to judicial review.
   - MP State Election Commission: First SEC in India, created on 1 February 1994 (Article 243K & 243ZA); conducts elections to Panchayats and Urban Local Bodies.

5. **Chapter 27: Administration & Good Governance**:
   - Constitutional Services: Articles 308 to 323; Article 311 safeguards for civil servants (no dismissal by subordinate authority, reasonable opportunity of being heard; exceptions under 311(2) provisos a, b, c).
   - Administrative Tribunals: Article 323A (Administrative Tribunals Act 1985 - Central Administrative Tribunal CAT); Article 323B (Tribunals for other matters).
   - Landmark MP Governance Milestone: **Madhya Pradesh Lok Sewa Guarantee Adhiniyam, 2010** (MP Public Services Guarantee Act 2010) - enacted in August 2010, MP was the **first state in the world** to enact a statutory right to delivery of public services within notified time limits with financial penalties on defaulting officers; won the prestigious United Nations Public Service Award in 2012.

6. **Chapter 28: Examination Laboratories (Prelims & Mains Models)**:
   - Scoring formulas for MPPSC Mains:
     * 3-Marker: Exact statutory pin, 3 concise factual points, 15 to 20 words.
     * 5-Marker: 50 to 60 words, structured into Introduction (1 line), Core Mechanism (3 to 4 points), and Legal Conclusion (1 line).
     * 11-Marker: 200 words, structured into 4-pillar architectural layout (Historical Catalyst, Statutory Mechanism, Landmark Jurisprudence, Madhya Pradesh Administration & Critical Conclusion).

---

## 2. Programmatic SVG & Image Token Map for Batch 5

| Chapter | Source File | Existing Figure Tokens | New Tokens to Wire in `tools/figures_all.py` | Carrier Type |
|:---|:---|:---|:---|:---|
| **Ch 23** | `23-constitutional-bodies.html` | `<!--FIG:ch23-grid-->` | `<!--FIG:ch23-mppsc-statutory-chassis-->`<br>`<!--FIG:ch23-cag-audit-pathway-->` | Chart (MPPSC Section 118(3) organogram)<br>Flow (CAG audit to PAC report) |
| **Ch 24** | `24-non-constitutional-bodies.html` | `<!--FIG:ch24-tree-->` | `<!--FIG:ch24-nhrc-selection-panel-->`<br>`<!--FIG:ch24-mp-lokayukta-architecture-->` | Flow (NHRC 6-member selection panel)<br>Matrix (MP Lokayukta 1981 jurisdiction) |
| **Ch 25** | `25-regulatory-quasi-judicial.html` | `<!--FIG:ch25-overview-->` | `<!--FIG:ch25-ngt-zonal-benches-map-->`<br>`<!--FIG:ch25-quasi-judicial-powers-matrix-->` | Map (NGT Central Bench Bhopal)<br>Matrix (Civil court powers of regulators) |
| **Ch 26** | `26-elections-rpa.html` | `<!--FIG:ch26-cycle-->` | `<!--FIG:ch26-rpa-1950-vs-1951-matrix-->`<br>`<!--FIG:ch26-anti-defection-filter-->` | Comparative Matrix (1950 vs 1951 RPA)<br>Fork (Tenth Schedule disqualification paths) |
| **Ch 27** | `27-administration-governance.html`| `<!--FIG:ch27-civil-->` | `<!--FIG:ch27-art311-safeguards-fork-->`<br>`<!--FIG:ch27-mp-lok-sewa-guarantee-flow-->`| Fork (Article 311 inquiry & exceptions)<br>Flow (MP Public Service Guarantee 2010 timeline) |
| **Ch 28** | `28a` to `29e` | None | `<!--FIG:ch28-3marker-blueprint-->`<br>`<!--FIG:ch28-11marker-architecture-->` | Sheet (MPPSC Mains 3/5/11-marker scoring templates) |
