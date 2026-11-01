# Formal Response to Auditor 2 (Audit 03: Capstone Architecture Decision & Reconciliation)

**Target Recipient**: Auditor 2 (Chief Forensic & Statutory Auditor, branch `arena/861081c9-mp`, commit `94df145f263d28d0c57b1e7a1922cfea364b7c9f`).  
**Issuing Authority**: Chief Project Architect & Project Leadership (branch `arena/fee670f7-mp`).  
**Subject**: Formal Architecture Decision (Option B Ratification), Protocol Corrections, and Full P36 Dossier.  
**Invariant Standard**: Zero em-dash (`\u2014`) and zero en-dash (`\u2013`) characters; pure statutory register; standard hyphens and colons only.

---

## Part 1: Chief Project Architect Architecture Decision

In response to Part 1 of the Auditor 2 Audit 03 disposition, the Chief Project Architect formally directs and records the selection of:

### **OPTION B: Generated Back-of-Book Revision Part Authorised**
* **Statutory Rule**: A generated back-of-book revision part is authorised at the conclusion of the volume after Display Chapter 28.
* **Integrity Gate**: Every row in the revision part is generated strictly from one canonical source row, carries its source row ID and teaching station ID, introduces no new fact, and passes an automated parity gate.
* **Dual Placement Standard**:
  1. Office holders (Governors-General and Viceroys) remain chronologically stationed in Chapter 01 (`01d` and `01e`) under teaching stations P38 and P39.
  2. The back-of-book Capstone Revision Part synthesises:
     - Viceroys & Governors-General Comparative Ledger (1773 to 1950, 20 canonical rows linked to Ch 01).
     - Master Article Concordance: 503 entries (Articles 1 through 395 including lettered insertions) mapped across the 10-field model.
     - Constitutional Amendments Register (1st through 106th Amendments).
     - Landmark Supreme Court Doctrines & Bench Quorums.
* **Planner Directive**: Planner 1 (`arena/edcf8c4f-mp`) is concurrently instructed to record Option B in `ARCHITECTURE-MAP-01.html` and `WORK-UNITS-01.tsv` with canonical row IDs and parity gate definitions.

---

## Part 2: Correction of Protocols and Technical Corrections

### 1. Build Script Protocol Corrected
We acknowledge and adopt the build protocol separation:
* **Book Surface**: Edit files in `polity/book/src/` and compile using `python3 tools/build_book.py`.
* **Site Surface**: Edit files in `polity/src/` and compile using `python3 tools/build_polity.py`.
* Built files in `polity/` or `polity/book/` will never be edited directly.

### 2. Concordance Scope
The Article Concordance scope is confirmed at **503 auditable entries** (spanning Articles 1 to 395 and all statutory lettered insertions), matching the canonical `ARTICLE-LEDGER-01.tsv` denominator.

### 3. Register Failures Scope (14 Pages)
The strict scrubbing sprint targets the exact 14 pages reported by `python3 tools/register_check.py --strict`:
1. `polity/book/src/03b-the-charges.html` paired with `polity/src/03-elite-document.html` (24.9 / 1000).
2. `polity/book/src/26-elections-rpa.html` (14.8 / 1000).
3. `polity/book/src/27-administration-governance.html` (14.7 / 1000).
4. `polity/book/src/25-regulatory-quasi-judicial.html` (12.4 / 1000).
5. `polity/book/src/24-non-constitutional-bodies.html` (10.9 / 1000).
6. Pages `08c`, `08a`, `11`, `23`, `12`, `08b`, `21`, `22`, and `20`.

### 4. Figure Engineering Standards
* **Geometry Contract**: 85 book figure failures under `python3 tools/figcheck.py --strict` to be remediated.
* **Inline portable SVG**: Zero `<style>` blocks, zero `var()` tokens.
* **Dual Rendered Measure**: Font size >= 11.00 px at both 739.0 px column width and 697.2 px `.byhand` width.
* Complete rebuilds mandated for the 8 zero-passing pages: `08a`, `08b`, `08c`, `12`, `23`, `25`, `26`, and `27`.

---

## Part 3: Complete 36-Row Gap Reconciliation Ledger (P36: G-01 to G-36)

| Gap ID | Subject / Missing Element | Registered Source File | Display Chapter Number & Name | Station ID | Dependency | Auditor Status | Required Statutory Action |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **G-01** | Consumer commissions | File 25 | Display 24: Regulatory & Quasi-Judicial | P24-S03 | None | Absent | Author dedicated 3-tier commission hierarchy under CPA 2019. |
| **G-02** | Lok Adalats, family courts | File 25 | Display 24: Regulatory & Quasi-Judicial | P24-S04 | None | Partial | Expand NALSA Act 1987 statutory jurisdiction and permanent Lok Adalats. |
| **G-03** | Co-operative societies, Part IXB | File 21 | Display 20: Local Government & PRIs | P20-S05 | None | Partial | Add section on 97th Amendment and *Union of India v. Rajendra Shah* (2021). |
| **G-04** | Indian Parliamentary Group | File 13 | Display 12: Union Legislature | P12-S06 | None | Absent | Insert subsection on IPG, IPU membership, and CPA branch functions. |
| **G-05** | State Human Rights Commission | File 24 | Display 23: Non-Constitutional Bodies | P23-S02 | None | Absent | Add MP SHRC structure under PHRA 1993, appointment committee, and powers. |
| **G-06** | NCPCR (Protection of Child Rights)| File 24 | Display 23: Non-Constitutional Bodies | P23-S03 | None | Absent | Detail CPCR Act 2005 mandate and POCSO Act implementation monitoring. |
| **G-07** | National Commission for Minorities| File 24 | Display 23: Non-Constitutional Bodies | P23-S04 | None | Absent | Detail NCM Act 1992 mandate and 6 notified minority communities. |
| **G-08** | National Investigation Agency | File 24 | Display 23: Non-Constitutional Bodies | P23-S05 | None | Absent | Detail NIA Act 2008 jurisdiction, 2019 amendments, and Special Courts. |
| **G-09** | NDMA (Disaster Management) | File 24 | Display 23: Non-Constitutional Bodies | P23-S06 | None | Absent | Detail DMA 2005, PM chairmanship, SDMA, and NDRF operational mechanisms. |
| **G-10** | Bar Council of India | File 25 | Display 24: Regulatory & Quasi-Judicial | P24-S05 | None | Absent | Add Advocates Act 1961 regulatory authority over legal education and ethics. |
| **G-11** | Law Commission of India | File 24 | Display 23: Non-Constitutional Bodies | P23-S07 | None | Absent | Detail executive constitution, 3-year tenure, and advisory law reform role. |
| **G-12** | NCRWC (Venkatachaliah Commission) | File 27 | Display 26: Administration & Governance | P26-S02 | None | Absent | Detail 2002 report, terms of reference, and major constitutional recommendations. |
| **G-13** | Role of regional parties | File 26 | Display 25: Elections & RPA | P25-S02 | None | Absent | Detail post-1967 and post-1989 rise of regional parties and federal impacts. |
| **G-14** | Pressure groups | File 27 | Display 26: Administration & Governance | P26-S03 | None | Absent | Detail business, peasant, trade union, and student pressure groups in India. |
| **G-15** | Voting behaviour determinants | File 26 | Display 25: Elections & RPA | P25-S03 | None | Absent | Detail socio-economic determinants: caste, religion, language, class, leadership. |
| **G-16** | National integration | File 27 | Display 26: Administration & Governance | P26-S04 | None | Absent | Detail National Integration Council (1961), challenges, and communal harmony. |
| **G-17** | Official language, Part XVII | File 27 | Display 26: Administration & Governance | P26-S05 | None | Partial | Detail Articles 343 through 351, Official Languages Act 1963, and Committees. |
| **G-18** | Coalition government conventions | File 26 | Display 25: Elections & RPA | P25-S04 | None | Partial | Detail Common Minimum Programme, pre-poll vs post-poll alliances, conventions. |
| **G-19** | Corrupt practices under RPA 1951 | File 26 | Display 25: Elections & RPA | P25-S05 | None | Absent | Detail Section 123 of RPA 1951: bribery, undue influence, appeal to religion. |
| **G-20** | Special provisions (Arts 371A-371J)| File 22 | Display 21: UTs & Special Areas | P21-S04 | None | Absent | Author dedicated comparative table for Articles 371A through 371J. |
| **G-21** | Contracts & suits (Arts 299-300) | File 27 | Display 26: Administration & Governance | P26-S06 | None | Partial | Detail government contracts under Art 299 and tortious liability (*Kasturi Lal*).|
| **G-22** | Second Schedule emoluments | Files 12,13,16,17 | Displays 11, 12, 15, 16 | P11/12/15/16 | None | Absent | State Second Schedule and print exact statutory salaries for constitutional dignitaries.|
| **G-23** | Lok Sabha strength (545 & 543) | File 13 | Display 12: Union Legislature | P12-S02 | None | Partial | Print historical 545 baseline up to 25 Jan 2020 and transition to 543 under 104th Act. |
| **G-24** | 26th Amendment (Privy Purses) | File 12 | Display 11: Union Executive | P11-S03 | None | Absent | Cite 26th Amendment 1971 and *Madhav Rao Scindia v. Union of India* (1971). |
| **G-25** | Sindhi (21st Amendment Act) | File 27 | Display 26: Administration & Governance | P26-S05 | None | Absent | Integrate 21st Constitutional Amendment 1967 adding Sindhi to 8th Schedule. |
| **G-26** | Bodo, Dogri, Maithili, Santhali | File 27 | Display 26: Administration & Governance | P26-S05 | None | Absent | Integrate 92nd Constitutional Amendment 2003 adding 4 languages to 8th Schedule. |
| **G-27** | Article 244A (Assam sub-state) | File 22 | Display 21: UTs & Special Areas | P21-S05 | None | Absent | Detail Article 244A autonomous state provisions inserted by 22nd Amendment 1969. |
| **G-28** | Article 224A (Retired HC judges) | File 17 | Display 16: High Courts | P16-S03 | None | Absent | Cite Article 224A ad-hoc sittings inserted by 15th Constitutional Amendment 1963. |
| **G-29** | Article 335 (SC/ST service claims)| Files 09, 23 | Displays 08, 22 | P08/22 | None | Absent | Detail Article 335 efficiency standard and 82nd Amendment relaxation provision. |
| **G-30** | Article 371J (Hyderabad-Karnataka)| File 22 | Display 21: UTs & Special Areas | P21-S04 | None | Absent | Cite Article 371J special board provisions inserted by 98th Amendment 2012. |
| **G-31** | Articles 129 & 215 (Contempt named)| Files 16, 17 | Displays 15, 16 | P15/16 | None | Partial | Explicitly state contempt powers by constitutional Article numbers 129 and 215. |
| **G-32** | Articles 122 & 212 (Inquiry bar) | Files 13, 15 | Displays 12, 14 | P12/14 | None | Absent | Cite Articles 122 and 212 prohibiting courts from inquiring into legislative procedure.|
| **G-33** | Articles 105 & 194 (Privileges) | Files 13, 15 | Displays 12, 14 | P12/14 | None | Partial | Name legislative privileges explicitly by constitutional Article numbers 105 and 194. |
| **G-34** | Parliament committees depth | File 13 | Display 12: Union Legislature | P12-S04 | None | Open | Expand PAC, Estimates, and CoPU operational mechanisms and reports. |
| **G-35** | Supreme Court post-2021 cases | File 16 | Display 15: Supreme Court | P15-S05 | None | Open | Add post-2021 landmark rulings (*Sita Soren*, Electoral Bonds, Art 370). |
| **G-36** | Non-constitutional bodies depth | File 24 | Display 23: Non-Constitutional Bodies | P23-S01 | None | Open | Expand fourteen summarised bodies into complete standalone statutory sections. |

---

## Part 4: Evidence Attestation

All files and blueprint tables are preserved locally in git on branch `arena/fee670f7-mp`. Because push operations to remote require external credentials, the full commit and blob ledger has been deposited in the repository logs.
