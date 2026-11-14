---
phase: 2
batch: Batch 2 (Chapters 08, 09, 10, 11, 12)
researched_at: 2026-11-15T01:41:00+05:30
discovery_level: Level 2 (Standard Research & Empirical Fact Extraction)
---

# Phase 2 Technical Research Dossier: Batch 2 Governance Machinery

## 1. Statutory Facts & Jurisprudential Anchors

1. **Chapter 08: Directive Principles of State Policy (Articles 36 to 51)**:
   - Part IV derived from Irish Constitution 1937 (which borrowed from Spanish Constitution).
   - Threefold classification (informal academic): Socialist (Arts 38, 39, 39A, 41, 42, 43, 43A, 47), Gandhian (Arts 40, 43, 43B, 46, 47, 48), Liberal-Intellectual (Arts 44, 45, 48, 48A, 49, 50, 51).
   - Article 31C lineage: Inserted by 25th CAA 1971; Kesavananda Bharati (1973) struck down judicial review immunity; 42nd CAA 1976 expanded 31C to all DPSPs; Minerva Mills (1980) restored protection only to Articles 39(b) and 39(c).
   - 2024 Landmark Supreme Court Ruling: *Property Owners Association v. State of Maharashtra* (9-judge bench, 5 Nov 2024, 8:1 majority): Overruled Justice Krishna Iyer's interpretation in *Sanjeev Coke (1983)*; held that not all private property falls within the meaning of "material resources of the community" under Article 39(b).
   - MP Connection: Article 40 Gram Panchayats implemented via MP Panchayati Raj Adhiniyam 1993; Article 47 prohibition trials in MP.

2. **Chapter 09: Fundamental Duties (Article 51A)**:
   - Part IVA inserted by 42nd CAA 1976 on recommendation of Swaran Singh Committee (1976).
   - Originally 10 duties; 11th duty (Article 51A(k) education 6 to 14 years) added by 86th CAA 2002.
   - Non-justiciable but enforceable via specific statutes (Justice Verma Committee on Fundamental Duties 1999: Prevention of Insults to National Honour Act 1971, Wildlife Protection Act 1972, Forest Conservation Act 1980, RPA 1951).
   - Landmark Case: *AIIMS Students Union v. AIIMS (2002)*: Fundamental duties are equally important as fundamental rights; collective duties balance individual freedoms.

3. **Chapter 10: Amendment of the Constitution & Basic Structure (Article 368)**:
   - Part XX, Article 368: Procedure for constitutional amendment (two types under 368: Special majority, Special majority + 50% State legislatures ratification).
   - Constitutional Jurisprudential Battle:
     * Shankari Prasad (1951, 5 judges) & Sajjan Singh (1965, 5 judges): Parliament can amend Part III.
     * Golaknath (1967, 11 judges, 6:5): Fundamental Rights cannot be amended; Art 368 only gave procedure, not constituent power.
     * 24th CAA 1971: Explicitly empowered Parliament to amend any part of the Constitution under Art 368.
     * Kesavananda Bharati (1973, 13 judges, 7:6): Upheld 24th CAA, but created the **Basic Structure Doctrine**.
     * 42nd CAA 1976: Added 368(4) and 368(5) declaring no limitation on constituent power.
     * Minerva Mills (1980, 5 judges): Struck down 368(4) and (5); Indian Constitution founded on the bedrock of balance between Part III and Part IV.
     * Fourth Judges Case / NJAC (2015, 5 judges, 4:1): Struck down 99th CAA 2014 as violating judicial independence (a basic structure component).

4. **Chapter 11: System of Government: Parliamentary vs Presidential & Federalism**:
   - British Parliamentary Model (Westminster) vs US Presidential Model: Executive responsible to legislature (Article 75(3) Council of Ministers collectively responsible to Lok Sabha).
   - Indian Federalism Models: Quasi-federal (K.C. Wheare), Bargaining federalism (Morris-Jones), Cooperative federalism (Granville Austin), Federation with centralizing tendency (Ivor Jennings).
   - Landmark Ruling: *S.R. Bommai v. Union of India (1994, 9 judges)*: Federalism is a basic feature of the Indian Constitution.

5. **Chapter 12: Union Executive: President, VP, PM & Council of Ministers**:
   - President (Articles 52 to 62): Elected by Electoral College (elected members of Lok Sabha, Rajya Sabha, and State Legislative Assemblies including Delhi and Puducherry - 70th CAA 1992).
   - Value of MLA vote formula: [Total Population of State / Total Elected MLAs in Assembly] * [1 / 1000]. (Based on 1971 census until 2026 - 84th CAA 2001).
   - Value of MP vote formula: Total value of all MLA votes / Total number of elected MPs of Lok Sabha and Rajya Sabha.
   - Impeachment (Article 61): 14 days notice signed by 1/4th members of the House; passed by 2/3rd majority of the **total membership** of that House.
   - Ordinance power (Article 123): Satisfaction of President subject to judicial review (D.C. Wadhwa 1987, Krishna Kumar Singh 2017).
   - Clemency powers (Article 72): Pardon, Commutation, Remission, Respite, Reprieve; exercised on advice of Council of Ministers; subject to limited judicial review (Kehar Singh 1989, Maru Ram 1980, Shatrughan Chauhan 2014).

---

## 2. Programmatic SVG & Image Token Map for Batch 2

| Chapter | Source File | Existing Figure Tokens | New Tokens to Wire in `tools/figures_all.py` | Carrier Type |
|:---|:---|:---|:---|:---|
| **Ch 08 & 09** | `09-dpsp.html` | `<!--FIG:ch09-trinity-->`<br>`<!--FIG:ch09-ladder-->` | `<!--FIG:ch09-dpsp-classification-->`<br>`<!--FIG:ch09-verma-committee-->` | Matrix (Socialist vs Gandhian vs Liberal)<br>Ladder (Statutory enforcement of 51A) |
| **Ch 10** | `10-amendment-basic-structure.html` | `<!--FIG:ch10-route-->`<br>`<!--FIG:ch10-cases-->` | `<!--FIG:ch10-basic-structure-elements-->`<br>`<!--FIG:ch10-amendment-fork-->` | Radial Tree (Core Basic Features)<br>Fork (Article 368 Amendment Paths) |
| **Ch 11** | `11-system-of-government.html` | `<!--FIG:ch11-separation-->`<br>`<!--FIG:ch11-federal-->` | `<!--FIG:ch11-parliamentary-vs-presidential-->`<br>`<!--FIG:ch11-federal-spectrum-->` | Comparative Matrix (UK vs US vs India)<br>Ladder (Federal to Unitary Bias) |
| **Ch 12** | `12-union-executive.html` | `<!--FIG:ch12-election-->`<br>`<!--FIG:ch12-impeach-->` | `<!--FIG:ch12-vote-value-arithmetic-->`<br>`<!--FIG:ch12-clemency-matrix-->` | Sheet (Arithmetic of MLA/MP Votes)<br>Matrix (Art 72 President vs Art 161 Governor) |
