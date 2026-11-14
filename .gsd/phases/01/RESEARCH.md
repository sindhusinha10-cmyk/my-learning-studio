---
phase: 1
batch: Batch 1 (Chapters 03, 04, 05, 06, 07)
researched_at: 2026-11-15T01:40:00+05:30
discovery_level: Level 2 (Standard Research & Empirical Fact Extraction)
---

# Phase 1 Technical Research Dossier: Batch 1 Foundations

## 1. Questions Investigated & Resolved

1. **Chapter 03 (The Assembly, Charges and Legacy)**:
   - What are the exact primary citations for refuting the Six Charges?
   - Resolution: Granville Austin's forensic data (*The Indian Constitution: Cornerstone of a Nation*): 28 out of 30 Congress candidates on the Drafting and Expert committees were non-Congress experts (e.g. Ambedkar, Alladi, Munshi, N. Madhava Rau, T.T. Krishnamachari); Assembly met for 11 sessions, 165 days over 2 years 11 months 18 days; 7,635 amendments tabled, 2,473 discussed.

2. **Chapter 04 (The Preamble)**:
   - What specific syllabus topic was flagged absent in `00-INDEX.md` line 87?
   - Resolution: `Article 51A and the machinery of fraternity`. Article 51A(e) mandates every citizen to promote harmony and the spirit of common brotherhood amongst all the people of India transcending religious, linguistic, regional or sectional diversities. Single citizenship (Article 9 & Part II) is the structural machinery, while 51A(e) is the behavioral duty making fraternity operative.
   - 2024 SC Ruling: On 25 November 2024, Supreme Court dismissed petitions challenging the words "Socialist" and "Secular" in the Preamble, upholding the 42nd Amendment Act 1976.

3. **Chapter 05 (The Union and its Territory)**:
   - What is the exact statutory mechanics of Article 3 and MP territorial evolution?
   - Resolution: Under Article 3, Parliament can form new states, alter areas, boundaries, or names by ordinary legislative process (simple majority). The bill requires prior recommendation of the President and reference to affected state legislatures (views are advisory, not binding).
   - MP Milestones:
     * States Reorganisation Act 1956 (Fazal Ali Commission): Merged CP & Berar (Mahakoshal), Madhya Bharat, Vindhya Pradesh, and Bhopal State. Capital established at Bhopal, High Court at Jabalpur with benches at Gwalior and Indore.
     * Madhya Pradesh Reorganisation Act 2000: Enacted under 84th Constitutional Amendment Act, bifurcated 16 eastern districts into Chhattisgarh on 1 November 2000.

4. **Chapter 06 (Citizenship)**:
   - What is the latest 2024 landmark constitutional jurisprudence on citizenship?
   - Resolution: *In Re Section 6A of the Citizenship Act, 1955* (Constitution Bench judgment delivered on 17 October 2024, 4:1 majority): Upheld the constitutional validity of Section 6A of the Citizenship Act 1955 (enacted pursuant to the 1985 Assam Accord). Held that Parliament possessed legislative competence under Article 11, and fixing 24 March 1971 as cutoff date was reasonable classification under Article 14.

5. **Chapter 07 (Fundamental Rights)**:
   - What are the major 2024 Constitution Bench rulings modifying Part III?
   - Resolution 1: *State of Punjab v. Davinder Singh* (7-judge bench, 1 August 2024, 6:1 majority): Overruled *E.V. Chinnaiah (2005)*; held that State governments have power to sub-classify Scheduled Castes and Scheduled Tribes for reservation under Articles 15(4) and 16(4) to ensure substantive equality, provided empirical data proves sub-group backwardness.
   - Resolution 2: *Property Owners Association v. State of Maharashtra* (9-judge bench, 5 November 2024, 8:1 majority): Overruled Justice Krishna Iyer's interpretation in *Sanjeev Coke (1983)*; held that not all private property falls within the meaning of "material resources of the community" under Article 39(b).

---

## 2. Programmatic SVG & Image Token Map for Batch 1

| Chapter | Source File | Existing Figure Tokens | New Tokens to Wire in `tools/figures_all.py` | Carrier Type |
|:---|:---|:---|:---|:---|
| **Ch 03** | `03a-the-assembly.html`<br>`03b-the-charges.html` | `<!--FIG:ch03-math-->`<br>`<!--FIG:ch03-social-->` | `<!--FIG:ch03-charges-matrix-->` | Matrix (Six Charges vs Forensic Refutations) |
| **Ch 04** | `05-preamble.html` | `<!--FIG:ch04-jobs-->`<br>`<!--FIG:ch04-text-->`<br>`<!--FIG:ch04-origins-->` | `<!--FIG:ch04-doctrine-ladder-->`<br>`<!--FIG:ch04-fraternity-machinery-->` | Ladder (Case law 1950 to 2024)<br>Tile (Fraternity & Art 51A) |
| **Ch 05** | `07-union-and-territories.html` | `<!--FIG:ch05-map-->`<br>`<!--FIG:ch05-indestructible-->` | `<!--FIG:ch05-art3-stepper-->`<br>`<!--FIG:ch05-mp-bifurcation-->` | Flow (Article 3 Bill Passage)<br>Map/Sheet (MP 1956 & 2000) |
| **Ch 06** | `06-citizenship.html` | `<!--FIG:ch06-modes-->`<br>`<!--FIG:ch06-loss-->` | `<!--FIG:ch06-assam-accord-timeline-->` | Timeline / Ladder (Section 6A 1966-1971-2024) |
| **Ch 07** | `08a-architecture-of-rights.html`<br>`08b-equality-and-freedom.html` | `<!--FIG:ch07-pyramid-->`<br>`<!--FIG:ch07-writs-->` | `<!--FIG:ch07-art13-doctrines-->`<br>`<!--FIG:ch07-subclassification-ladder-->` | Matrix (Severability, Eclipse, Non-Waiver)<br>Ladder (Articles 15/16 Sub-classification) |

---

## 3. Ready for Implementation
- [x] All 5 chapters researched with primary legal authorities and CAD citations.
- [x] Missing syllabus topics pinpointed and draft prose prepared.
- [x] Programmatic SVG carrier specifications and figure token mappings defined.
- [x] Zero-dash invariant preserved across all candidate texts.
