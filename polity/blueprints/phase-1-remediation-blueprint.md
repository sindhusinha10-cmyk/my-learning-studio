# Phase 1 Solution Blueprint: Remediation of Built Surfaces, Fact Gap Closure & SVG Architecture

* **Phase Code**: `PHASE-01`
* **Target Workspaces**: `polity/work/01/`, `polity/work/gaps/`, `polity/work/figures-remediation/`, and book chapters `01` to `19`.
* **Primary Objective**: Elevate all existing surfaces from conditional status to full publication compliance (Score >= 90/100). Close all lingering stage gates, resolve fact-level absences G-22 to G-33, and refactor 52 contract-failing SVG diagrams.
* **Invariant Enforcements**: Zero em-dash (`\u2014`) and zero en-dash (`\u2013`) characters; statutory phrasing; zero coaching slang; pure senior civil servant prose.

---

## 1. Chapter 01 Stage Gate Clearance Blueprint (`polity/work/01/`)

### Topic 1.1: Regulating Act of 1773: Committee Proposals vs Statutory Assent
* **H1 Title**: Constitutional Foundations: The Regulating Act of 1773
* **H2 Subtitle**: Statutory Demarcation: Burgoyne Secret Committee Inquiries versus Enacted Imperial Text
* **Coverage of Legal Data**:
  * **Trigger**: East India Company financial collapse (1772), Bengal famine of 1770, Lord North's intervention to avert default on British Treasury obligations.
  * **Mechanism**: Dual-track presentation. Column A presents the Burgoyne Select Committee and General Carnac inquiries exposing company corruption; Column B presents the final enacted statutory clauses of 13 Geo. III, c. 63 (creation of Governor-General in Council, 4 councilors with equal voting, Supreme Court at Fort William).
  * **Outcome**: Establishment of parliamentary control over chartered commercial companies; curtailment of private trade.
  * **Exam Trap**: Warren Hastings held title of Governor-General of the Presidency of Fort William in Bengal, not Governor-General of India. Council decisions were by majority with GG holding casting vote only.
* **Vector SVG Specification**:
  * **Figure ID**: `fig-01-1773-mechanics`
  * **Layout Kind**: `delta`
  * **ViewBox**: `0 0 920 380`
  * **Geometry**: Left card (Burgoyne Committee Draft Recommendations) versus Right card (Enacted 13 Geo. III c. 63 Provisions), center arrow detailing crown compromise. Dynamic CSS tokens (`var(--bg-card)`, `var(--border-subtle)`).
* **Omni Flow Visual Plate Specification**:
  * **Plate ID**: `01-p01-burgoyne-inquiry.webp`
  * **Visual Kind**: Historical Scene Plate (Ratio: 16:9)
  * **Prompt Strategy**: Steel-engraving cross-hatchings of the British House of Commons committee room in 1772, General Burgoyne presenting the secret report before Lord North, archival woodcut finish, zero typography, period powdered wigs and parliamentary benches.

---

### Topic 1.2: Government of India Act 1858: Central India Military & Administrative Stationing
* **H1 Title**: The Transfer to the British Crown: The Act for the Better Government of India (1858)
* **H2 Subtitle**: Strategic Reorganization: Garrison Reallocation and Administrative Benches across Central Provinces
* **Coverage of Legal Data**:
  * **Trigger**: The Great Uprising of 1857, collapse of Company sepoy battalions, royal proclamation of 1 November 1858 at Allahabad.
  * **Mechanism**: Section 56 of the 1858 Act (transfer of naval and military forces to the Crown). Integration into Ledger D (Madhya Pradesh Special Jurisprudence) detailing permanent military stations in Central India: Mhow Cantonment (Malwa), Jabalpur (ancestor of Central Command installations), Sagar (Equine and Artillery), Pachmarhi (British military sanatorium).
  * **Outcome**: Direct Crown administration via Secretary of State in London and Viceroy in Calcutta. Abolition of Court of Directors and Board of Control.
  * **Exam Trap**: The title "Viceroy" was a crown diplomatic designation for relations with Princely States; statutory executive acts in British India were promulgated in the name of the "Governor-General in Council".
* **Vector SVG Specification**:
  * **Figure ID**: `fig-01-1858-garrisons`
  * **Layout Kind**: `matrix`
  * **ViewBox**: `0 0 960 420`
  * **Geometry**: 4-column comparative matrix detailing Station Name, Geographic Division, Military Regiments Deployed post-1858, and Post-Revolt Administrative Jurisdiction under Central Provinces Commissionership.
* **Omni Flow Visual Plate Specification**:
  * **Plate ID**: `01-p08-canning-allahabad-durbar.webp`
  * **Visual Kind**: Historical Scene Plate (Ratio: 16:9)
  * **Prompt Strategy**: Lord Canning on 1 November 1858 standing under imperial canopies at Allahabad reading Queen Victoria's Proclamation, British officers, Indian princes in regal robes, vintage steel engraving, zero textual inscriptions.

---

## 2. Fact-Level Gap Closure Blueprint: G-22 to G-33 (`polity/work/gaps/`)

### Topic 2.1: The Second Schedule: Emoluments & Constitutional Dignitaries (Gap G-22)
* **Target Chapters**: Chapter 12 (Basic Structure), Chapter 13 (Parliament), Chapter 16 (Inter-State), Chapter 17 (Emergency).
* **H1 Title**: The Constitutional Balance Sheet: The Second Schedule
* **H2 Subtitle**: Non-Votable Statutory Emoluments Charged upon the Consolidated Fund of India
* **Coverage of Legal Data**:
  * **Trigger**: Necessity to insulate key constitutional arbiters from legislative coercion through annual budget votes.
  * **Mechanism**: Explicit enumeration of dignitaries listed in Parts A, C, D, E of the Second Schedule: President of India (Rs 5,00,000/mo), Governors of States (Rs 3,50,000/mo), Chief Justice of India (Rs 2,80,000/mo), Supreme Court Judges (Rs 2,50,000/mo), High Court Chief Justices (Rs 2,50,000/mo), High Court Judges (Rs 2,25,000/mo), Comptroller and Auditor General of India (Rs 2,50,000/mo), Speaker/Deputy Speaker of Lok Sabha and Chairman/Deputy Chairman of Rajya Sabha. Charged under Articles 112(3) and 202(3).
  * **Outcome**: Complete financial immunity from legislative salary cuts except under Article 360 (Financial Emergency).
  * **Exam Trap**: The Prime Minister and Chief Ministers are NOT listed in the Second Schedule; their salaries are determined by parliamentary/state law under Articles 75(6) and 164(5).
* **Vector SVG Specification**:
  * **Figure ID**: `fig-gap-second-schedule`
  * **Layout Kind**: `cascade`
  * **ViewBox**: `0 0 880 360`
  * **Geometry**: Tiered waterfall diagram tracking consolidated fund charges down to individual institutional offices.

---

### Topic 2.2: The Composition of the House of the People: 545 vs 543 Mechanics (Gap G-23)
* **Target Chapter**: Chapter 13 (Parliamentary System & House of the People).
* **H1 Title**: Composition of the House of the People (Lok Sabha)
* **H2 Subtitle**: Constitutional Evolution: Article 81 Allocation and the 104th Amendment Act
* **Coverage of Legal Data**:
  * **Trigger**: Demographic expansion and eventual constitutional sunset of transitional Anglo-Indian nominations.
  * **Mechanism**: Maximum ceiling under Article 81 (550 members: 530 from States, 20 from Union Territories). Historical allocation: 545 members (530 States + 13 UTs + 2 Anglo-Indian nominated by President under Article 331). The 104th Constitutional Amendment Act 2019 discontinued Anglo-Indian nomination; current elective strength stands at 543.
  * **Outcome**: Elimination of non-elective element in Lok Sabha; revision of Delimitation Freeze until post-2026 census under 84th and 87th Amendments.
  * **Exam Trap**: The 104th Amendment extended SC/ST reservation in Lok Sabha and Vidhan Sabhas until 2030, but simultaneously allowed Anglo-Indian nomination to expire.
* **Vector SVG Specification**:
  * **Figure ID**: `fig-gap-loksabha-seats`
  * **Layout Kind**: `seats`
  * **ViewBox**: `0 0 900 340`
  * **Geometry**: Proportional semicircular seating diagram contrasting pre-104th structure (530 + 13 + 2) with post-104th structure (543).

---

### Topic 2.3: Abolition of Privy Purses: The 26th Amendment Act 1971 (Gap G-24)
* **Target Chapter**: Chapter 12 (Basic Structure Doctrine & Judicial Evolution).
* **H1 Title**: The Demise of Feudal Privilege: The 26th Constitutional Amendment Act
* **H2 Subtitle**: De-recognition of Rulers and the Deletion of Articles 291 and 362
* **Coverage of Legal Data**:
  * **Trigger**: Presidential Order of September 1970 de-recognizing all princely rulers struck down by Supreme Court in *Madhav Rao Jivaji Rao Scindia v. Union of India* (1971).
  * **Mechanism**: Parliament passed the 26th Amendment Act 1971: repealed Article 291 (Privy purse sums of Rulers) and Article 362 (Rights and privileges of Rulers); inserted Article 363A (Cessation of recognition of Rulers and termination of privy purses).
  * **Outcome**: Total statutory egalitarianism under Article 14; termination of annual imperial cash payouts to 565 former dynasts.
  * **Exam Trap**: Scindia of Gwalior was the primary named petitioner in the landmark Supreme Court constitutional challenge.
* **Vector SVG Specification**:
  * **Figure ID**: `fig-gap-26th-amendment`
  * **Layout Kind**: `story`
  * **ViewBox**: `0 0 850 320`
  * **Geometry**: Chronological 4-stage stepping card: 1947 Covenants -> 1970 Presidential Derecognition -> 1971 Scindia Case Ratio -> 26th Amendment Statutory Deletion.

---

### Topic 2.4: Asymmetric Tribal Autonomy: Article 244A (Gap G-27)
* **Target Chapters**: Chapter 14 (Federal System), Chapter 29 (Special Provisions).
* **H1 Title**: Asymmetric Autonomy: Article 244A
* **H2 Subtitle**: Formation of an Autonomous Sub-State within the Boundaries of Assam
* **Coverage of Legal Data**:
  * **Trigger**: Demands by tribal hill leaders in Assam (Karbi Anglong, Dima Hasao) for administrative independence without complete statehood.
  * **Mechanism**: Inserted by 22nd Constitutional Amendment Act 1969. Authorizes Parliament by law to form an autonomous State within Assam comprising all or any of the tribal areas specified in Part I of the Sixth Schedule table, creating a local legislature or Council of Ministers.
  * **Outcome**: Unique sub-state constitutional model distinct from Fifth and Sixth Schedules.
  * **Exam Trap**: Article 244A applies exclusively to Assam; it cannot be invoked for Fifth Schedule states like Madhya Pradesh.
* **Vector SVG Specification**:
  * **Figure ID**: `fig-gap-art-244a`
  * **Layout Kind**: `ladder`
  * **ViewBox**: `0 0 800 300`
  * **Geometry**: 3-step hierarchy comparing District Councils (Sixth Sched) -> Autonomous Sub-State (Art 244A) -> Full State (Art 3).

---

### Topic 2.5: High Court Retired Judges: Article 224A (Gap G-28)
* **Target Chapters**: Chapter 17 (Emergency), Chapter 26 (High Courts).
* **H1 Title**: Emergency Judicial Quorum: Article 224A
* **H2 Subtitle**: Appointment of Retired Judges at Sittings of High Courts
* **Coverage of Legal Data**:
  * **Trigger**: Chronic backlog of civil and criminal appeals in High Courts exceeding ten years of pendency.
  * **Mechanism**: Re-inserted by 15th Constitutional Amendment Act 1963. Chief Justice of a High Court, with previous consent of the President, may request any person who has held the office of a Judge of that High Court or any other High Court to sit and act as a Judge of the High Court for that State.
  * **Outcome**: Temporary ad-hoc judicial benches with full jurisdiction and powers, but not deemed otherwise to be a Judge of that High Court.
  * **Exam Trap**: Requires consent of both the President AND the person requested to sit.
* **Vector SVG Specification**:
  * **Figure ID**: `fig-gap-art-224a`
  * **Layout Kind**: `flow`
  * **ViewBox**: `0 0 840 280`
  * **Geometry**: Sequential 4-stage authorization flow: Chief Justice Proposal -> Presidential Consent -> Appointee Willingness -> Bench Gazette Notification.

---

### Topic 2.6: Claims of Scheduled Castes & Scheduled Tribes: Article 335 (Gap G-29)
* **Target Chapters**: Chapter 09 (DPSP), Chapter 23 (Public Services).
* **H1 Title**: Affirmative Action and Efficiency: Article 335
* **H2 Subtitle**: The Constitutional Synthesis of Social Justice and Administrative Efficiency
* **Coverage of Legal Data**:
  * **Trigger**: Conflict between reservation in promotions and administrative competence standards in *Indra Sawhney* (1992).
  * **Mechanism**: Claims of SCs and STs to services and posts shall be taken into consideration, consistently with the maintenance of efficiency of administration. Modified by 82nd Amendment Act 2000 (inserted proviso permitting relaxing qualifying marks or lowering evaluation standards for promotion).
  * **Outcome**: Constitutional override of judicial limits on relaxation in departmental qualifying exams.
  * **Exam Trap**: Article 335 applies to SCs and STs, NOT to OBCs or EWS quotas.
* **Vector SVG Specification**:
  * **Figure ID**: `fig-gap-art-335`
  * **Layout Kind**: `delta`
  * **ViewBox**: `0 0 880 320`
  * **Geometry**: Scale of justice balancing Social Representation (Art 16(4)/335) against Administrative Efficiency (Art 335 proviso).

---

### Topic 2.7: Hyderabad-Karnataka Special Provisions: Article 371J (Gap G-30)
* **Target Chapters**: Chapter 14 (Federal System), Chapter 29 (Special Provisions).
* **H1 Title**: Regional Asymmetry: Article 371J
* **H2 Subtitle**: Special Provisions for the Hyderabad-Karnataka Region (Kalyana-Karnataka)
* **Coverage of Legal Data**:
  * **Trigger**: Backwardness of six northeastern Karnataka districts (Bidar, Ballari, Kalaburagi, Koppal, Raichur, Yadgir).
  * **Mechanism**: Inserted by 98th Constitutional Amendment Act 2012. Empowers the Governor of Karnataka to establish a separate development board, allocate equitable funds, and reserve seats in educational institutions and state government jobs for persons belonging to this region.
  * **Outcome**: Intrastate reservation and regional development board model mirroring Article 371D (Andhra Pradesh).
  * **Exam Trap**: Requires explicit Presidential authorization to the Governor; powers are exercised subject to Governor's discretion.
* **Vector SVG Specification**:
  * **Figure ID**: `fig-gap-art-371j`
  * **Layout Kind**: `tree`
  * **ViewBox**: `0 0 840 340`
  * **Geometry**: Central nodal hub (Governor's Special Responsibility) branching into Development Board, Budget Allocation, Education Quota, and Employment Quota.

---

### Topic 2.8: Contempt of Court Jurisdiction: Articles 129 and 215 (Gap G-31)
* **Target Chapters**: Chapter 16 (Supreme Court), Chapter 17 (High Courts).
* **H1 Title**: Courts of Record: Contempt Jurisdiction
* **H2 Subtitle**: Inherent Punitive Authority under Articles 129 and 215
* **Coverage of Legal Data**:
  * **Trigger**: Need to uphold the majesty, impartiality, and enforcement authority of the superior judiciary.
  * **Mechanism**: Supreme Court (Article 129) and High Courts (Article 215) are designated as "Courts of Record" having all the powers of such a court including the power to punish for contempt of itself. Governed procedurally by the Contempt of Courts Act 1971 (Civil Contempt: willful disobedience; Criminal Contempt: scandalizing the court or prejudicing judicial proceedings).
  * **Outcome**: Inherent constitutional jurisdiction that cannot be abrogated or abridged by ordinary legislation.
  * **Exam Trap**: Supreme Court can punish for contempt of subordinate courts across India, whereas High Court punishes for contempt of courts subordinate to it within its territorial jurisdiction.
* **Vector SVG Specification**:
  * **Figure ID**: `fig-gap-contempt`
  * **Layout Kind**: `matrix`
  * **ViewBox**: `0 0 900 360`
  * **Geometry**: 2x2 comparison card: Civil Contempt vs Criminal Contempt crossed against Article 129 (SC) vs Article 215 (HC).

---

### Topic 2.9: Immunity of Legislative Proceedings: Articles 122 and 212 (Gap G-32)
* **Target Chapters**: Chapter 13 (Parliament), Chapter 15 (State Legislature).
* **H1 Title**: Institutional Autonomy: Judicial Bar on Inquiring into Legislative Proceedings
* **H2 Subtitle**: Separation of Powers under Articles 122 and 212
* **Coverage of Legal Data**:
  * **Trigger**: Tensions between judicial review and parliamentary sovereignty (*Raja Ram Pal v. Hon'ble Speaker, Lok Sabha*, 2007).
  * **Mechanism**: Article 122(1) (Parliament) and Article 212(1) (State Legislature) mandate: "The validity of any proceedings in Parliament / Legislature shall not be called in question on the ground of any alleged irregularity of procedure." Sub-clause (2) insulates officers and members exercising powers for regulating procedure.
  * **Outcome**: Procedural irregularities are non-justiciable; substantive illegalities or constitutional violations remain open to judicial review.
  * **Exam Trap**: Judicial review is barred only for "irregularity of procedure", NOT for gross illegality or unconstitutionality.
* **Vector SVG Specification**:
  * **Figure ID**: `fig-gap-art-122-212`
  * **Layout Kind**: `bench`
  * **ViewBox**: `0 0 860 320`
  * **Geometry**: Judicial Review Threshold Stepper: Non-Justiciable Zone (Procedural Irregularity) vs Justiciable Zone (Gross Illegality, Breach of Fundamental Rights).

---

### Topic 2.10: Parliamentary & Legislative Privileges: Articles 105 and 194 (Gap G-33)
* **Target Chapters**: Chapter 13 (Parliament), Chapter 15 (State Legislature).
* **H1 Title**: Sovereign Immunity of Lawmakers: Articles 105 and 194
* **H2 Subtitle**: Collective and Individual Privileges of Members of Parliament and State Legislatures
* **Coverage of Legal Data**:
  * **Trigger**: Bribery and speech protections in *JMM Bribery Case* (1998) overruled in *Sita Soren v. Union of India* (2024).
  * **Mechanism**: Article 105 (Parliament) and Article 194 (State Legislatures). Freedom of speech in the legislature (subject to rules of procedure); absolute immunity from any court proceedings in respect of anything said or any vote given in the legislature. Collective privileges: power to exclude strangers, right to publish proceedings (and forbid others), power to punish members and outsiders for breach of privilege.
  * **Outcome**: Independence of legislative debate. In *Sita Soren* (7-judge bench, 2024), Supreme Court held bribery is complete upon taking money and is NOT protected by legislative privilege under Articles 105/194.
  * **Exam Trap**: Privileges do not apply to criminal acts committed inside the House; speech is subject to Article 121/211 (bar on discussing conduct of judges).
* **Vector SVG Specification**:
  * **Figure ID**: `fig-gap-privileges`
  * **Layout Kind**: `tree`
  * **ViewBox**: `0 0 940 380`
  * **Geometry**: Central trunk (Articles 105/194) splitting into Branch A (Individual Privileges: Freedom of Speech, Freedom from Civil Arrest) and Branch B (Collective Privileges: Right to Punish, Right to Exclude Strangers, Right to Regulate Internal Affairs).

---

## 3. SVG Contract Refactoring Blueprint: 52 Failing Diagrams (`polity/work/figures-remediation/`)

All 52 failing diagrams identified in `00-VISUAL-GSD.md` must be systematically replaced with valid, responsive vector engines matching `tools/figkit.py` rules:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                        GEOMETRIC REFACTORING PIPELINE (52 SVGS)                        │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. RECTANGULAR VIEWBOX STANDARDS                                                       │
│    • Linear Process / Flowcharts: viewBox="0 0 880 320"                                │
│    • Radial Trees / Hierarchies: viewBox="0 0 940 400"                                 │
│    • Comparative Matrices / Deltas: viewBox="0 0 900 360"                              │
│    • Quorum Bench Ratios: viewBox="0 0 860 300"                                        │
│    • 45-Second Exam Sketches: viewBox="0 0 640 240"                                    │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ 2. DYNAMIC CSS DESIGN TOKENS (ZERO HARD-CODED PALETTES)                                │
│    • Container Background: var(--bg-card, #0f172a)                                     │
│    • Canvas Inset: var(--bg-inset, #090f1d)                                            │
│    • Primary Stroke / Boundary: var(--border-subtle, #1e293b)                          │
│    • Accent Active Element: var(--accent-blue, #3b82f6)                                │
│    • Milestone / Historical Node: var(--accent-gold, #f59e0b)                          │
│    • Warning / Exception Clause: var(--accent-rose, #f43f5e)                           │
│    • Typography Font Family: 'Inter', system-ui, -apple-system                         │
│    • Statutory Citation Font: 'JetBrains Mono', monospace                              │
├────────────────────────────────────────────────────────────────────────────────────────┤
│ 3. CONTRACT PROHIBITIONS                                                               │
│    • No inline raster base64 bitmaps inside SVG tags.                                  │
│    • No raw fixed-pixel width/height without viewBox attributes.                       │
│    • No unclosed text elements or raw HTML spans inside SVG definitions.               │
└────────────────────────────────────────────────────────────────────────────────────────┘
```
