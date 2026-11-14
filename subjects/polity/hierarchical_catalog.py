"""
StudyForge Sovereign Polity Portal - Hierarchical Multi-Tier Blueprint & Visual Planning Catalog
Decomposes curriculum across 4 strict tiers:
Tier 1: Chapter Level (Thesis, Scope, Chapter Mindmap SVG, 16:9 Era Hero Scene Plate)
Tier 2: Topic Level (Topic Scope, Pedagogical Progression, Topic Stepper SVG, Historical Scene Image)
Tier 3: Subtopic Level (Statutory Machinery, 4-Pillar Scaffolding, Mechanism SVG)
Tier 4: Sub-Atomic Atom Level (Book Headings H1-H4, Full Substantive Content, Rendered SVG with Text Twin, 16:9 Scene Card, 45s Exam Sketch, 3/5/11 Model Answers)

Strict Zero-Dash Invariant enforced (0 em-dashes, 0 en-dashes).
"""

CHAPTERS_CATALOG = {
    "01": {
        "id": "01",
        "title": "Historical Background (1600 to 1947)",
        "part_id": "PART-1",
        "part_name": "Part I: Constitutional Foundations",
        "thesis": "The Indian Constitution did not spring de novo from the Constituent Assembly in 1947; it is an act of deliberate constitutional grafting where the administrative, federal, and regulatory architecture of the Government of India Act 1935 was retained while executive autocracy and communal electorates were replaced by popular sovereignty, fundamental rights, and judicial review.",
        "exam_scope": "MPPSC General Studies Paper 2, Part A (Constitution, Governance, Political & Administrative Structure). Weightage: 25 to 35 marks.",
        "primary_authorities": "M. Laxmikanth 8e (Ch 1), Constituent Assembly Debates (Vols 1 to 12), Dr. D.D. Basu 26e, Granville Austin, Bare Acts 1773 to 1947.",
        "topics": [
            "TOPIC-01.1", "TOPIC-01.2", "TOPIC-01.3", "TOPIC-01.4", "TOPIC-01.5", "TOPIC-01.6", "TOPIC-01.7"
        ],
        "visual_planning": {
            "svg_mindmap": {
                "title": "Master Constitutional Evolution Timeline (1600 to 1947)",
                "layout": "Horizontal Procedural Stepper & Phase Gate Radial Tree",
                "viewbox": "0 0 1200 600",
                "palette": ["#0f172a", "#2563eb", "#059669", "#d97706", "#7c3aed"],
                "nodes": [
                    {"id": "N1", "label": "1600: Royal Charter (Mercantile Monopoly)"},
                    {"id": "N2", "label": "1765: Allahabad Treaty (Diwani Settlement)"},
                    {"id": "N3", "label": "1773: Regulating Act (First Written Constitution)"},
                    {"id": "N4", "label": "1784: Pitt's India Act (Double Government)"},
                    {"id": "N5", "label": "1833: Charter Act (Governor-General of India)"},
                    {"id": "N6", "label": "1853: Charter Act (12-Member Mini-Parliament)"},
                    {"id": "N7", "label": "1858: Government of India Act (Crown Takeover)"},
                    {"id": "N8", "label": "1909: Morley-Minto Reforms (Separate Electorates)"},
                    {"id": "N9", "label": "1919: Montagu-Chelmsford (Provincial Dyarchy)"},
                    {"id": "N10", "label": "1935: GoI Act (Federal Scheme & Provincial Autonomy)"},
                    {"id": "N11", "label": "1947: Independence Act (Dominion Sovereignty)"}
                ],
                "accessible_twin": "Linear chronological sequence showing the evolution of British imperial administration from mercantile monopoly (1600) to corporate sovereignty (1765), parliamentary control (1773), bureaucratic centralization (1833), Crown rule (1858), gradual Indian representation (1909, 1919), federal structuring (1935), and complete independence (1947)."
            },
            "scene_plate_16_9": {
                "title": "Historical Crossroads: From Imperial Conquest to Constitutional Sovereignty",
                "prompt": "Historical panoramic engraving showing the transition of Indian governance, ceremonial military tent at Allahabad 1765 on left, Westminster Parliament in center, and Constituent Assembly hall in New Delhi 1946 on right, vintage monochrome etching style, period garments, zero typography, zero letters.",
                "student_guide": [
                    "Observe the spatial shift from military tents (1765) to bureaucratic councils (1853) and democratic assemblies (1946).",
                    "Notice the legal parchment scrolls representing successive parliamentary charters.",
                    "Examine the evolving balance between military power, revenue extraction, and civil administration.",
                    "Analyze how colonial institutional forms were repurposed for democratic governance."
                ]
            }
        }
    },
    "02": {
        "id": "02",
        "title": "Making of the Constitution (1946 to 1950)",
        "part_id": "PART-1",
        "part_name": "Part I: Constitutional Foundations",
        "thesis": "The Indian Constituent Assembly was a microcosm of the nation that functioned through consensus and accommodation rather than majoritarian imposition, transforming colonial administrative machinery into a transformative democratic charter.",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: 20 to 30 marks.",
        "primary_authorities": "CAD Official Reports (Vols 1 to 12), Granville Austin (Cornerstone of a Nation), B. Shiva Rao (Framing of India's Constitution).",
        "topics": [
            "TOPIC-02.1", "TOPIC-02.2", "TOPIC-02.3", "TOPIC-02.4"
        ],
        "visual_planning": {
            "svg_mindmap": {
                "title": "Constituent Assembly Machinery & Committee Architecture",
                "layout": "Radial Hierarchy Tree with 8 Major Committees",
                "viewbox": "0 0 1000 600",
                "palette": ["#0f172a", "#2563eb", "#059669", "#7c3aed"],
                "nodes": [
                    {"id": "CA-CORE", "label": "Constituent Assembly (389 -> 299 Seats)"},
                    {"id": "C1", "label": "Drafting Committee (Dr. B.R. Ambedkar, 7 Members)"},
                    {"id": "C2", "label": "Union Powers Committee (Jawaharlal Nehru)"},
                    {"id": "C3", "label": "Union Constitution Committee (Jawaharlal Nehru)"},
                    {"id": "C4", "label": "Provincial Constitution Committee (Sardar Patel)"},
                    {"id": "C5", "label": "Advisory Committee on FR & Minorities (Sardar Patel)"},
                    {"id": "C6", "label": "Rules of Procedure Committee (Dr. Rajendra Prasad)"},
                    {"id": "C7", "label": "States Committee (Jawaharlal Nehru)"},
                    {"id": "C8", "label": "Steering Committee (Dr. Rajendra Prasad)"}
                ],
                "accessible_twin": "Central hub representing the Constituent Assembly radiating into 8 major committees chaired by Dr. Ambedkar, Jawaharlal Nehru, Sardar Patel, and Dr. Rajendra Prasad, establishing the division of drafting labor."
            },
            "scene_plate_16_9": {
                "title": "The First Meeting of the Constituent Assembly (9 December 1946)",
                "prompt": "Historical scene inside Constitution Hall in New Delhi on 9 December 1946, Dr. Sachchidananda Sinha presiding as interim President, 207 members seated in concentric semicircular rows, Acharya Kripalani speaking at podium, vintage black and white engraving, zero typography, zero letters.",
                "student_guide": [
                    "Notice the semicircular seating arrangement adopted from democratic parliaments.",
                    "Observe the presence of diverse regional representatives in traditional attire.",
                    "Examine the absence of the Muslim League contingent (73 members boycotted).",
                    "Identify the central rostrum where the Objective Resolution was introduced."
                ]
            }
        }
    }
}

TOPICS_CATALOG = {
    "TOPIC-01.1": {
        "id": "TOPIC-01.1",
        "chapter_id": "01",
        "title": "Topic 1: Pre-Colonial Administrative Prototype & Early Mercantile Ingress (1400 to 1765)",
        "scope": "Establishes the administrative and fiscal baseline of the Mughal Empire (Mansabdari, Zabt, Dahsala) and examines how British royal charters transformed a London trading corporation into an armed territorial power.",
        "statutes": "Royal Charters of 1600, 1661, 1668, 1726; Farrukhsiyar Farman of 1717.",
        "subtopics": ["SUB-01.1.1", "SUB-01.1.2", "SUB-01.1.3"],
        "visual_planning": {
            "svg_topic": {
                "title": "Corporate Evolution: From Commercial Factory to Armed Territorial Sovereign",
                "layout": "Comparative Dual-Track Matrix (Trade Privileges vs Sovereign Powers)",
                "viewbox": "0 0 900 450",
                "palette": ["#0f172a", "#2563eb", "#d97706"],
                "accessible_twin": "Dual-column table contrasting Company commercial activities in 1600 (joint-stock capital, trading factories in Surat and Masulipatnam) against sovereign powers acquired by 1726 (coinage, Mayor's Courts, martial law, fortification)."
            },
            "scene_plate": {
                "title": "Emperor Jahangir Receiving Sir Thomas Roe (1615)",
                "prompt": "Historical scene in Mughal imperial court at Ajmer in 1615, Emperor Jahangir seated on ornate peacock throne, English ambassador Sir Thomas Roe bowing respectfully presenting gifts, courtiers and nobles standing, vintage engraving, zero text.",
                "student_guide": [
                    "Contrast the immense wealth and ceremony of the Mughal court with the humble status of the English envoy.",
                    "Observe the diplomatic protocol governing early Anglo-Mughal relations.",
                    "Recognize that trade concessions were granted as imperial favors, not treaties between equals."
                ]
            }
        }
    },
    "TOPIC-01.2": {
        "id": "TOPIC-01.2",
        "chapter_id": "01",
        "title": "Topic 2: Clive's Dual Government & Agrarian Collapse (1765 to 1772)",
        "scope": "Analyzes the Treaty of Allahabad (1765), the bifurcation of sovereignty into Diwani (revenue without duty) and Nizamat (duty without revenue), and the catastrophic Bengal Famine of 1770.",
        "statutes": "Treaty of Allahabad (12 August 1765); Court of Directors Secret Resolutions 1772.",
        "subtopics": ["SUB-01.2.1", "SUB-01.2.2", "SUB-01.2.3"],
        "visual_planning": {
            "svg_topic": {
                "title": "Architecture of Dual Government in Bengal (1765 to 1772)",
                "layout": "Vertical Parallel Pillars (Revenue Flow vs Administrative Responsibility)",
                "viewbox": "0 0 900 450",
                "palette": ["#0f172a", "#059669", "#dc2626"],
                "accessible_twin": "Two parallel pillars: Left Pillar represents East India Company holding Diwani (Revenue Collection, Civil Justice) receiving 250 Lakh Rupees with zero administrative responsibility. Right Pillar represents Nawab holding Nizamat (Police, Criminal Justice, Public Welfare) with a fixed 53 Lakh Rupee allowance and zero revenue power."
            },
            "scene_plate": {
                "title": "Shah Alam II Granting the Diwani of Bengal to Robert Clive (12 August 1765)",
                "prompt": "Historical scene inside military tent at Allahabad, Mughal Emperor Shah Alam II on elevated ceremonial throne handing scroll to Robert Clive, British soldiers and Indian nobles observing, vintage monochrome etching style, zero typography, zero letters.",
                "student_guide": [
                    "Identify the ceremonial scroll representing the legal grant of Diwani in perpetuity.",
                    "Notice the British military uniform of Clive juxtaposed with imperial Mughal court robes.",
                    "Analyze how an armed mercantile corporation obtained the legal sovereign right to collect land revenue over 30 million people."
                ]
            }
        }
    },
    "TOPIC-01.3": {
        "id": "TOPIC-01.3",
        "chapter_id": "01",
        "title": "Topic 3: Parliamentary Regulation & The Judicial Crisis (1773 to 1781)",
        "scope": "Examines the Regulating Act of 1773 as the first written constitution for British rule in India, the institutional clash between the Supreme Court and Council, and the corrective Act of Settlement 1781.",
        "statutes": "Regulating Act 1773 (13 Geo. III, c. 63); Charter of Justice 1774; Act of Settlement 1781 (21 Geo. III, c. 70).",
        "subtopics": ["SUB-01.3.1", "SUB-01.3.2", "SUB-01.3.3"],
        "visual_planning": {
            "svg_topic": {
                "title": "Constitutional Structure & Deadlock under Regulating Act 1773",
                "layout": "Triangular Power Balance (Governor-General in Council vs Supreme Court at Calcutta)",
                "viewbox": "0 0 900 450",
                "palette": ["#0f172a", "#2563eb", "#d97706", "#dc2626"],
                "accessible_twin": "Diagram showing Governor-General Warren Hastings and 4 Councilors subject to majority voting on left, Supreme Court under Chief Justice Impey on right with undefined jurisdiction, resulting in severe jurisdictional warfare resolved by 1781 Act."
            },
            "scene_plate": {
                "title": "The Trial of Raja Nand Kumar (1775)",
                "prompt": "Courtroom interior in 18th-century Calcutta, British judges in robes and wigs presiding, Indian defendant Raja Nand Kumar standing before court, spectators in gallery, vintage engraving, zero text.",
                "student_guide": [
                    "Notice the application of English statutory criminal law (forgery capital punishment) to an Indian subject.",
                    "Observe the jurisdictional overreach of the newly created Supreme Court.",
                    "Examine the political alliance between Governor-General Warren Hastings and Chief Justice Elijah Impey."
                ]
            }
        }
    }
}

SUBTOPICS_CATALOG = {
    "SUB-01.1.1": {
        "id": "SUB-01.1.1",
        "topic_id": "TOPIC-01.1",
        "title": "1.1: Pre-Colonial Administrative Prototype (Mansabdari, Zabt & Dahsala)",
        "scope": "Mughal administrative mechanisms that preceded British company rule, providing the bureaucratic foundation of land revenue and district administration.",
        "atoms": ["STATION-p1-s1", "STATION-p1-s2"],
        "visual_spec": {
            "svg_title": "Mughal Mansab Rank & Revenue Machinery",
            "layout": "Bifurcated Hierarchy Tree (Zat Status vs Sawar Quota)",
            "viewbox": "0 0 800 400",
            "palette": ["#0f172a", "#2563eb", "#059669"],
            "accessible_twin": "Flowchart showing Emperor at apex assigning numeric rank divided into Zat (personal rank and cash grade) and Sawar (cavalry troop requirement), remunerated through Jagir (temporary revenue assignment) or Naqd (cash)."
        }
    },
    "SUB-01.2.1": {
        "id": "SUB-01.2.1",
        "topic_id": "TOPIC-01.2",
        "title": "2.1: The 1765 Treaty of Allahabad & The Diwani Settlement",
        "scope": "The legal and financial mechanics of the 12 August 1765 treaty granting revenue collection rights over Bengal, Bihar, and Orissa to the East India Company.",
        "atoms": ["STATION-p2-s1", "STATION-p2-s2"],
        "visual_spec": {
            "svg_title": "Treaty of Allahabad Financial & Territorial Triad",
            "layout": "Triangular Fiscal Flowchart",
            "viewbox": "0 0 800 400",
            "palette": ["#0f172a", "#2563eb", "#d97706"],
            "accessible_twin": "Triad diagram linking Shah Alam II (receives 26 Lakh tribute and Allahabad/Kora), Nawab of Awadh (pays 50 Lakh war indemnity), and East India Company (receives perpetual Diwani over Bengal, Bihar, and Orissa)."
        }
    },
    "SUB-01.3.1": {
        "id": "SUB-01.3.1",
        "topic_id": "TOPIC-01.3",
        "title": "3.1: Regulating Act of 1773 & The Calcutta Supreme Court",
        "scope": "The first parliamentary statute asserting control over the Company, creating the Governor-General of Bengal, 4-member Executive Council, and Supreme Court of Judicature.",
        "atoms": ["STATION-p2-s3", "STATION-p2-s4"],
        "visual_spec": {
            "svg_title": "Institutional Architecture of the Regulating Act 1773",
            "layout": "Tiered Governance Stepper",
            "viewbox": "0 0 800 400",
            "palette": ["#0f172a", "#2563eb", "#059669"],
            "accessible_twin": "Box 1: British Crown & Parliament at apex. Box 2: Court of Directors in London submitting revenue dispatches. Box 3: Governor-General of Bengal (Warren Hastings) and 4 Councilors. Box 4: Supreme Court at Calcutta with 1 Chief Justice and 3 Puisne Judges."
        }
    }
}

SUBATOMIC_ATOMS_ENRICHED = {
    "STATION-p1-s1": {
        "id": "STATION-p1-s1",
        "num": "01.1",
        "chapter_id": "01",
        "topic_id": "TOPIC-01.1",
        "subtopic_id": "SUB-01.1.1",
        "headings": {
            "h1": "Chapter 01 : Historical Background, 1600 to 1947",
            "h2": "Module 1 : Pre-Colonial Baseline & Early Mercantile Ingress (1400 to 1765)",
            "h3": "Section 1.1 : Pre-Colonial Administrative Prototype",
            "h4": "Sub-Atomic Atom 1.1.1 : Mansabdari System (Rank, Salary & Zabt Land Revenue Assessment)"
        },
        "why": "Mughal imperial expansion necessitated a centralized administrative and military apparatus directly dependent on the Emperor rather than hereditary regional landed aristocracies, preventing localized rebellions while standardizing land tax extraction.",
        "how": "Instituted by Akbar in 1571 and perfected under Raja Todar Mal Dahsala system (1580). Officers held numeric ranks: Zat (personal status and cash salary grade) and Sawar (number of cavalry horses required to maintain). Remuneration was distributed either in cash (Naqdi) or through temporary land revenue assignments (Jagirs). Under Zabt, land was measured using bamboo rods linked with iron rings (Tanab), classified into four fertility categories (Polaj, Parauti, Chachar, Banjar), and taxed at one-third of average 10-year yield.",
        "outcome": "Formed the structural predecessor of modern Indian civil services. Established standardized revenue records (Khasra, Khatauni) and district subdivisions (Sarkar, Pargana) that the British East India Company adopted and preserved under District Collectors. Foreshadowed modern All-India Services under Article 312.",
        "trap": "Do not confuse Mansabdars with hereditary feudal landlords; a Mansab was strictly a personal, non-hereditary military-administrative appointment, and Jagirs were transferable assignments of revenue collection rights, NOT ownership of land.",
        "mp_link": "Mughal mansabdars garrisoned the strategic frontier fort of Gwalior, governed the Subah of Malwa from Ujjain, and maintained the imperial transit highway through the Burhanpur fortress (Gate of the Deccan).",
        "visual_render": {
            "svg_code": '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" width="100%" height="100%" style="background:#ffffff; border-radius:8px;">
  <desc>Mughal Mansabdari and Zabt Revenue Machinery: Central imperial apex branching into Zat rank and Sawar troop quota, funded by Zabt land measurement.</desc>
  <rect x="250" y="20" width="260" height="55" rx="6" fill="#0f172a"/>
  <text x="380" y="52" fill="#ffffff" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto" font-size="14" font-weight="800" text-anchor="middle">MUGHAL EMPEROR (Akbar 1571)</text>
  <line x1="380" y1="75" x2="380" y2="105" stroke="#94a3b8" stroke-width="2"/>
  <line x1="180" y1="105" x2="580" y2="105" stroke="#94a3b8" stroke-width="2"/>
  <line x1="180" y1="105" x2="180" y2="135" stroke="#94a3b8" stroke-width="2"/>
  <line x1="580" y1="105" x2="580" y2="135" stroke="#94a3b8" stroke-width="2"/>
  <rect x="70" y="135" width="220" height="65" rx="6" fill="#eff6ff" stroke="#2563eb" stroke-width="1.5"/>
  <text x="180" y="160" fill="#1e40af" font-family="sans-serif" font-size="13" font-weight="800" text-anchor="middle">ZAT RANK (Personal Status)</text>
  <text x="180" y="180" fill="#3b82f6" font-family="sans-serif" font-size="11" text-anchor="middle">Determines Salary &amp; Precedence</text>
  <rect x="470" y="135" width="220" height="65" rx="6" fill="#f0fdf4" stroke="#059669" stroke-width="1.5"/>
  <text x="580" y="160" fill="#065f46" font-family="sans-serif" font-size="13" font-weight="800" text-anchor="middle">SAWAR RANK (Military Quota)</text>
  <text x="580" y="180" fill="#10b981" font-family="sans-serif" font-size="11" text-anchor="middle">Determines Cavalry Troops Required</text>
  <line x1="380" y1="105" x2="380" y2="230" stroke="#94a3b8" stroke-width="2"/>
  <rect x="230" y="230" width="300" height="65" rx="6" fill="#fffbeb" stroke="#d97706" stroke-width="1.5"/>
  <text x="380" y="255" fill="#92400e" font-family="sans-serif" font-size="13" font-weight="800" text-anchor="middle">ZABT SYSTEM (Todar Mal Dahsala 1580)</text>
  <text x="380" y="275" fill="#b45309" font-family="sans-serif" font-size="11" text-anchor="middle">10-Year Average Yield &bull; Land Survey &bull; Cash Assessment</text>
</svg>''',
            "accessible_twin": "Structural tree diagram showing the Mughal Emperor at apex assigning dual numeric ranks: Zat (Personal rank establishing salary grade) and Sawar (Military quota establishing cavalry obligations). Both are funded through the Zabt Dahsala system (1580) measuring crop yield over a 10-year period.",
            "scene_plate_card": {
                "title": "Imperial Diwan-i-Khas: Akbar Conferring Mansab Titles (1571)",
                "description": "Historical scene in Fatehpur Sikri red sandstone audience hall, Emperor Akbar conferring jeweled turbans and numeric rank patents upon provincial nobles and Rajput princes, scribes recording Zat and Sawar numbers on parchment, zero letters.",
                "guide": [
                    "Notice the imperial scribes recording Zat and Sawar ranks in duplicate registers.",
                    "Observe the presence of both Mughal and Rajput nobility, indicating non-sectarian bureaucratic recruitment.",
                    "Examine the lack of hereditary insignia; ranks were conferred directly by royal decree."
                ]
            },
            "sketch_45s": {
                "title": "45-Second Ballpoint Exam Sketch (Mains 5/11-Markers)",
                "steps": [
                    "1. Draw top box: 'Mughal Emperor (Akbar 1571)'.",
                    "2. Draw two downward arrows branching to Box A: 'Zat (Rank/Salary)' and Box B: 'Sawar (Troop Quota)'.",
                    "3. Draw central bottom box: 'Jagir / Zabt (Revenue Extraction, NOT Land Ownership)'."
                ],
                "time_budget": "45 seconds with standard ballpoint pen."
            }
        },
        "model_answers": {
            "m3": "Mansabdari System: Mughal administrative-military system instituted by Akbar (1571); officers held numeric Zat (personal rank) and Sawar (cavalry quota) grades remunerated via cash or revenue assignments (Jagirs).",
            "m5": "Salient Features of the Mansabdari System:\n1. Dual Rank Metric: Bifurcated into Zat (personal status/salary) and Sawar (military cavalry obligation).\n2. Non-Hereditary Nature: Imperial appointments strictly dependent on royal will, preventing hereditary fiefdoms.\n3. Zabt Revenue Backbone: Financed through standardized land measurement and Dahsala 10-year yield averages.\n4. Administrative Dualism: Officers served alternately as civil administrators and battlefield commanders.\n5. Modern Legacy: Provided the structural and territorial precursor for the Indian Civil Services and District Collector system.",
            "m11": "Introduction:\nThe Mansabdari system instituted by Akbar in 1571 constituted the steel frame of Mughal imperial administration, synthesizing civil governance, military command, and agrarian fiscal extraction into a single unified bureaucratic hierarchy.\n\nInstitutional Architecture & Statutory Formulas:\nThe system operated on a dual numeric rank (Mansab):\n1. Zat Rank: Fixed the officer's personal status in the court hierarchy and determined his cash salary (Naqdi) or revenue assignment value (Jagir).\n2. Sawar Rank: Prescribed the exact quota of cavalrymen and horses the officer was legally bound to maintain for imperial service, verified through the Dagh (branding of horses) and Chehra (descriptive rolls) system.\n\nAgrarian Fiscal Backbone (Zabt & Dahsala):\nUnder Raja Todar Mal Dahsala system (1580), agricultural land was systematically surveyed using standard bamboo rods with iron links (Tanab). Soil was classified into four fertility tiers: Polaj (cultivated annually), Parauti (fallow temporarily), Chachar (fallow 3-4 years), and Banjar (uncultivated 5+ years). Revenue was fixed at one-third of the average yield of the preceding 10 years, paid predominantly in cash.\n\nConstitutional & Administrative Lineage (1950 Horizon):\nThe British East India Company adopted the territorial divisions (Subah -> Sarkar -> Pargana) and land revenue records (Khasra, Khatauni) created under this system. The non-hereditary, merit-evaluated nature of the Mansab directly influenced modern All-India Services codified under Article 312 of the Constitution of India.\n\nConclusion:\nThe Mansabdari system prevented feudal fragmentation and established institutional centralization, laying the bureaucratic groundwork upon which colonial and post-colonial Indian administrative structures were subsequently erected."
        }
    }
}
