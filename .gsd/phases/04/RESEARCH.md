---
phase: 4
batch: Batch 4 (Chapters 18, 19, 20, 21, 22)
researched_at: 2026-11-15T01:42:00+05:30
discovery_level: Level 2 (Standard Research & Empirical Fact Extraction)
---

# Phase 4 Technical Research Dossier: Batch 4 Federal Relations & Decentralization

## 1. Statutory Facts & Jurisprudential Anchors

1. **Chapter 18: Emergency Provisions (Articles 352 to 360)**:
   - National Emergency (Article 352): Grounds (War, External Aggression, Armed Rebellion - replaced internal disturbance by 44th CAA 1978); requires written advice of Cabinet (inserted by 44th CAA); approved by both Houses within 1 month by special majority (2/3 present & voting + majority total membership); effect on Fundamental Rights (Article 358 suspends Art 19 automatically on war/aggression; Article 359 suspends enforcement of other FRs, but Articles 20 and 21 can NEVER be suspended).
   - President's Rule / State Emergency (Article 356 & 365): Failure of constitutional machinery in state (356) or failure to comply with Union directions (365); approved within 2 months by simple majority; maximum duration 3 years (subject to Election Commission certificate after 1 year under 44th CAA); Landmark ruling: *S.R. Bommai (1994, 9 judges)* - proclamation subject to judicial review, floor test mandatory, Assembly cannot be dissolved until Parliament approves.
   - Financial Emergency (Article 360): Threat to financial stability or credit of India; approved within 2 months by simple majority; executive can direct reduction of salaries of all public servants including Supreme Court and High Court judges (Art 360(4)(b)); never declared in India.

2. **Chapter 19: Centre-State Relations (Articles 245 to 293)**:
   - Legislative Relations (Articles 245 to 255): Seventh Schedule (Union List 100 items, State List 61 items, Concurrent List 52 items); Residuary powers with Centre (Article 248); Parliamentary power to legislate on State List (Article 249 national interest, Article 250 emergency, Article 252 two or more states, Article 253 international agreements, Article 356 President's rule); Doctrines: Pith and Substance, Harmonious Construction, Colourable Legislation.
   - Administrative Relations (Articles 256 to 263): Obligation of States under Article 256; compliance with Union directions under Article 257; All India Services under Article 312 (IAS, IPS, IFS).
   - Financial Relations (Articles 264 to 293): Taxation powers; GST Council (Article 279A - 101st CAA 2016); Finance Commission (Article 280 - 16th FC chaired by Dr. Arvind Panagariya).
   - Commissions: Sarkaria Commission (1983-1988), M.M. Punchhi Commission (2007-2010).
   - MP Deficit Remediation: Add dedicated MP station on Central taxes devolution share to MP and MP grants-in-aid under Article 275.

3. **Chapter 20: Inter-State Relations (Articles 261 to 263)**:
   - Full Faith and Credit Clause (Article 261): Public acts, records, and judicial proceedings of the Union and every State.
   - Inter-State River Water Disputes (Article 262): Parliament enacted Inter-State River Water Disputes Act 1956; excludes jurisdiction of Supreme Court and other courts. MP landmark: Narmada Water Dispute Tribunal (NWDT award 1979 - MP, Gujarat, Maharashtra, Rajasthan).
   - Inter-State Council (Article 263): Established in 1990 on Sarkaria Commission recommendation; chaired by Prime Minister; includes Chief Ministers of all States.
   - Zonal Councils: Statutory bodies created by States Reorganisation Act 1956 (Five councils: Northern, Central, Eastern, Western, Southern); Madhya Pradesh is a key member of the **Central Zonal Council** (headquartered at Prayagraj / Allahabad, comprising MP, UP, Uttarakhand, Chhattisgarh).

4. **Chapter 21: Local Government: Panchayati Raj & Municipalities (Articles 243 to 243ZG)**:
   - 73rd Constitutional Amendment Act 1992: Part IX, Articles 243 to 243O, Eleventh Schedule (29 functional items). Three-tier structure: Gram Panchayat, Panchayat Samiti / Janpad Panchayat, Zila Parishad. State Election Commission (243K), State Finance Commission (243I).
   - 74th Constitutional Amendment Act 1992: Part IXA, Articles 243P to 243ZG, Twelfth Schedule (18 functional items). Nagar Panchayat, Municipal Council, Municipal Corporation. District Planning Committee (Article 243ZD).
   - MP Pioneer Status:
     * Madhya Pradesh was the **first state in India** to enact and conduct elections under the 73rd CAA via the **Madhya Pradesh Panchayati Raj Avam Gram Swaraj Adhiniyam, 1993**.
     * First State to provide **50 percent reservation for women** in Panchayats (MP Panchayati Raj Amendment Act 2007).
     * MP State Election Commission constituted on 1 February 1994 (first SEC in India; N.B. Lohani first Commissioner).
     * Jabalpur Municipal Corporation: One of the oldest in Central India (established 1864).

5. **Chapter 22: Union Territories & Scheduled/Tribal Areas (Articles 239 to 244A)**:
   - Union Territories: Administration under Article 239; Article 239AA special provisions for National Capital Territory of Delhi (69th CAA 1991, 70-member assembly).
   - Scheduled Areas (Fifth Schedule, Article 244(1)): Applies to 10 States including Madhya Pradesh. Governor has power to direct that an Act of Parliament/State Legislature shall not apply or apply with exceptions; Tribes Advisory Council (max 20 members, 3/4th ST MLAs).
   - PESA Act 1996 (Panchayats Extension to Scheduled Areas): Dilip Singh Bhuria Committee recommendations; self-governance through Gram Sabha; ownership of Minor Forest Produce, planning of water bodies, prevention of land alienation.
   - MP Landmark: **Madhya Pradesh PESA Rules 2022** notified on 15 November 2022 (Janjatiya Gaurav Divas) at Shahdol, MP, transferring sovereign control over community resources and minor forest produce to tribal Gram Sabhas.

---

## 2. Programmatic SVG & Image Token Map for Batch 4

| Chapter | Source File | Existing Figure Tokens | New Tokens to Wire in `tools/figures_all.py` | Carrier Type |
|:---|:---|:---|:---|:---|
| **Ch 18** | `18-emergency.html` | `<!--FIG:ch18-types-->`<br>`<!--FIG:ch18-356-->` | `<!--FIG:ch18-352-vs-356-matrix-->`<br>`<!--FIG:ch18-bommai-guidelines-->` | Matrix (National vs State vs Financial)<br>Ladder (S.R. Bommai 1994 6 tests) |
| **Ch 19** | `19-centre-state-relations.html` | `<!--FIG:ch19-lists-->` | `<!--FIG:ch19-seventh-schedule-matrix-->`<br>`<!--FIG:ch19-tax-distribution-sheet-->` | Matrix (Union vs State vs Concurrent)<br>Sheet (Divisible Pool & Art 275 Grants) |
| **Ch 20** | `20-inter-state-relations.html` | `<!--FIG:ch20-mechanisms-->` | `<!--FIG:ch20-zonal-councils-map-->`<br>`<!--FIG:ch20-narmada-tribunal-flow-->` | Map (Central Zonal Council boundary)<br>Flow (River Water Dispute adjudication) |
| **Ch 21** | `21-local-government.html` | `<!--FIG:ch21-tiers-->` | `<!--FIG:ch21-mp-panchayat-architecture-->`<br>`<!--FIG:ch21-73rd-vs-74th-matrix-->` | Chart (MP 3-tier Zila/Janpad/Gram)<br>Comparative Matrix (11th vs 12th Schedule) |
| **Ch 22** | `22-uts-scheduled-tribal-areas.html` | `<!--FIG:ch22-areas-->` | `<!--FIG:ch22-fifth-schedule-machinery-->`<br>`<!--FIG:ch22-mp-pesa-rules-2022-->` | Chart (Governor & Tribes Advisory Council)<br>Tile (MP PESA Rules 2022 6 powers) |
