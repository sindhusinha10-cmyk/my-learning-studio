"""
StudyForge Sovereign Polity Portal - Hierarchical Multi-Tier Blueprint & Visual Planning Catalog
CANONICAL_CHAPTER_01A_IDS = ["01A.1", "01A.2", "01A.3", "01A.4", "01A.5"]
Decomposes curriculum across 4 strict tiers:
Tier 1: Chapter Level (Thesis, Scope, Chapter Mindmap SVG, 16:9 Era Hero Scene Plate)
Tier 2: Topic Level (Topic Scope, Pedagogical Progression, Topic Stepper SVG, Historical Scene Image)
Tier 3: Subtopic Level (Statutory Machinery, 4-Pillar Scaffolding, Mechanism SVG)
Tier 4: Sub-Atomic Atom Level (Book Headings H1-H4, Full Substantive Content, Rendered SVG with Text Twin, 16:9 Scene Card, 45s Exam Sketch, 3/5/11 Model Answers)

Strict Zero-Dash Invariant enforced (0 em-dashes, 0 en-dashes).
"""

import glob
import os
import re

CHAPTERS_CATALOG = {
"01A": {
        "id": "01A",
        "title": "Trading Company Rule (1600-1765)",
        "part_id": "PART-01",
        "part_name": "Part I: Constitutional Foundations",
        "thesis": "From Queen Elizabeth Charter 1600 to Treaty of Allahabad 1765",
        "exam_scope": "MPPSC General Studies Paper 2, Part A (Unit 1). Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "visual_planning": {
                "svg_mindmap": {
                        "title": "Master Historical & Constitutional Evolution Mindmap (1600-1947)",
                        "layout": "Radial Mindmap",
                        "viewbox": "0 0 1200 600",
                        "nodes": [
                                {
                                        "id": "N1",
                                        "label": "1600: Royal Charter Monopoly"
                                },
                                {
                                        "id": "N2",
                                        "label": "1765: Diwani of Bengal (Allahabad)"
                                },
                                {
                                        "id": "N3",
                                        "label": "1773: Regulating Act (First Control)"
                                },
                                {
                                        "id": "N4",
                                        "label": "1784: Pitt's Double Government"
                                },
                                {
                                        "id": "N5",
                                        "label": "1833: Apex Centralization (GG of India)"
                                },
                                {
                                        "id": "N6",
                                        "label": "1853: Mini-Parliament & Open Merit"
                                },
                                {
                                        "id": "N7",
                                        "label": "1858: Direct Crown Rule (Viceroy)"
                                },
                                {
                                        "id": "N8",
                                        "label": "1861: Portfolio System & Devolution"
                                },
                                {
                                        "id": "N9",
                                        "label": "1909: Separate Electorates (Minto)"
                                },
                                {
                                        "id": "N10",
                                        "label": "1919: Provincial Dyarchy (Montford)"
                                },
                                {
                                        "id": "N11",
                                        "label": "1935: Provincial Autonomy & 3 Lists"
                                },
                                {
                                        "id": "N12",
                                        "label": "1947: Independence & Partition"
                                },
                                {
                                        "id": "N13",
                                        "label": "1950: Republic & Art 372 Survival"
                                }
                        ],
                        "accessible_twin": "Comprehensive chronological mindmap connecting English chartered trade monopoly (1600), through parliamentary regulation (1773-1853) and direct Crown rule (1858-1947), culminating in the sovereign 1950 Republic."
                },
                "scene_plate_16_9": {
                        "title": "1765 Treaty of Allahabad: The Transfer of Diwani",
                        "prompt": "Historical political cartoon engraving in vintage editorial style. Lord Robert Clive standing inside an opulent Mughal ceremonial pavilion tent, receiving the imperial scroll of the Diwani of Bengal, Bihar, and Orissa from Mughal Emperor Shah Alam II. British redcoat soldiers and Persian court scribes present. Sombre mood, period accurate 18th century attire, strictly zero typography, zero text, zero watermark.",
                        "student_guide": [
                                "Observe the imperial firman scroll representing the cession of revenue rights.",
                                "Note the presence of British military bayonets behind civil negotiations.",
                                "Examine the separation of fiscal Diwani from sovereign titular dignity.",
                                "Contrast corporate mercantilism with imperial Mughal court protocol."
                        ]
                }
        },
        "topics": [
                {
                        "topic_id": "01.1",
                        "namespace": "legacy_whole_syllabus_overview",
                        "namespace_note": "Legacy lineage overview across chapter boundaries; not a canonical chapter decomposition.",
                        "title": "Topic 1: The Mercantile Prelude & Territorial Transition (1600 to 1772)",
                        "scope": "From Queen Elizabeth's 1600 trade monopoly to Clive's Dual Government and the 1770 Bengal Famine.",
                        "statutes": "Royal Charter of 1600, Farrukhsiyar Farman of 1717, Treaty of Allahabad 1765",
                        "visual_planning": {
                                "svg_topic": {
                                        "title": "Topic 1 Stepper: Corporate to Sovereign Transition (1600-1772)",
                                        "layout": "Chronological Stepper",
                                        "accessible_twin": "Three-stage transition: Chartered Monopoly (1600) -> Territorial Revenue Diwani (1765) -> Famine & Insolvency Crisis (1770-1772)."
                                },
                                "scene_plate": {
                                        "title": "1765 Allahabad Diwani Cession",
                                        "prompt": "Period engraving of Robert Clive receiving Diwani scroll from Emperor Shah Alam II inside a Mughal tent, vintage copperplate style, strictly zero text.",
                                        "student_guide": [
                                                "Notice the scroll transfer.",
                                                "Observe the redcoat guards.",
                                                "Examine the Mughal scribes."
                                        ]
                                }
                        },
                        "subtopics": [
                                {
                                        "subtopic_id": "01.1.1",
                                        "title": "Subtopic 1.1: The Royal Charter of 1600 & The Mercantile Monopoly",
                                        "trigger": "English merchant adventurers seeking direct maritime spice trade route to bypass Iberian and Dutch monopolies.",
                                        "mechanism": "Queen Elizabeth I Royal Charter (31 Dec 1600) granting 15-year exclusive commercial monopoly in East Indies to Governor and Company of Merchants of London. Managed by Court of Directors.",
                                        "outcome": "Purely commercial chartered enterprise operating extraterritorial factory enclaves (Surat 1612, Madras 1639, Bombay 1668, Calcutta 1690).",
                                        "exam_trap": "Company was NOT a sovereign political power in 1600; it was a commercial trade monopoly operating under Mughal imperial farmans (Jahangir 1615, Farrukhsiyar 1717).",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Timeline Stepper)",
                                                        "desc": "1600 Charter -> 1612 Surat -> 1639 Madras -> 1668 Bombay -> 1690 Calcutta -> 1717 Farrukhsiyar Farman."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Corporate Matrix)",
                                                        "desc": "Court of Proprietors vs Court of Directors vs Royal Crown Charters."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Enclave Jurisdiction Tree)",
                                                        "desc": "Factory warehouse to fortified settlement to municipal presidency."
                                                }
                                        ],
                                        "svg_spec": "SVG Flowchart for 1600 Charter (viewBox 0 0 1000 600)",
                                        "sketch": "Draw a 4-box horizontal chain: [1600 Charter: Monopoly] -> [1615 Surat Factory] -> [Presidency Enclaves] -> [1717 Farrukhsiyar Dastak].",
                                        "image_prompt": "Editorial vintage engraving of Queen Elizabeth I handing royal charter scroll to English merchant adventurers, strictly zero text.",
                                        "models": {
                                                "m3": "Royal Charter of 1600: Royal decree issued by Queen Elizabeth I on 31 December 1600 granting 15-year trade monopoly in East Indies to East India Company, initiating British commercial presence.",
                                                "m5": "Evolution of East India Company (1600 to 1765): (1) 1600: Royal Charter granted 15-year trade monopoly; (2) 1615: Sir Thomas Roe secured trading rights from Jahangir; (3) Presidency towns established: Madras (1639), Bombay (1668), Calcutta (1690); (4) 1717: Farrukhsiyar Farman granted duty-free trade (Dastak); (5) 1757-1764: Plassey and Buxar transformed merchants into territorial rulers.",
                                                "m11": "Analyze the constitutional and institutional transformation of the East India Company from a chartered trading firm to a territorial sovereign between 1600 and 1765."
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.1.1",
                                                        "title": "Subtopic 1.1: The Royal Charter of 1600 & The Mercantile Monopoly",
                                                        "why": "English merchant adventurers seeking direct maritime spice trade route to bypass Iberian and Dutch monopolies.",
                                                        "how": "Queen Elizabeth I Royal Charter (31 Dec 1600) granting 15-year exclusive commercial monopoly in East Indies to Governor and Company of Merchants of London. Managed by Court of Directors.",
                                                        "outcome": "Purely commercial chartered enterprise operating extraterritorial factory enclaves (Surat 1612, Madras 1639, Bombay 1668, Calcutta 1690).",
                                                        "trap": "Company was NOT a sovereign political power in 1600; it was a commercial trade monopoly operating under Mughal imperial farmans (Jahangir 1615, Farrukhsiyar 1717).",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 1: The Mercantile Prelude & Territorial Transition (1600 to 1772)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 1.1: The Royal Charter of 1600 & The Mercantile Monopoly"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Timeline Stepper)",
                                                                        "desc": "1600 Charter -> 1612 Surat -> 1639 Madras -> 1668 Bombay -> 1690 Calcutta -> 1717 Farrukhsiyar Farman."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Corporate Matrix)",
                                                                        "desc": "Court of Proprietors vs Court of Directors vs Royal Crown Charters."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Enclave Jurisdiction Tree)",
                                                                        "desc": "Factory warehouse to fortified settlement to municipal presidency."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Royal Charter of 1600: Royal decree issued by Queen Elizabeth I on 31 December 1600 granting 15-year trade monopoly in East Indies to East India Company, initiating British commercial presence.",
                                                                "m5": "Evolution of East India Company (1600 to 1765): (1) 1600: Royal Charter granted 15-year trade monopoly; (2) 1615: Sir Thomas Roe secured trading rights from Jahangir; (3) Presidency towns established: Madras (1639), Bombay (1668), Calcutta (1690); (4) 1717: Farrukhsiyar Farman granted duty-free trade (Dastak); (5) 1757-1764: Plassey and Buxar transformed merchants into territorial rulers.",
                                                                "m11": "Analyze the constitutional and institutional transformation of the East India Company from a chartered trading firm to a territorial sovereign between 1600 and 1765."
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 1.1: The Royal Charter of 1600 & The Mercantile Monopoly</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">English merchant adventurers seeking direct maritime spice trade route to bypass Iberian and Dutch monopolies.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Queen Elizabeth I Royal Charter (31 Dec 1600) granting 15-year exclusive commercial monopoly in East Indies to Governor and Company of Merchants of London. Managed by Court of Directors.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Purely commercial chartered enterprise operating extraterritorial factory enclaves (Surat 1612, Madras 1639, Bombay 1668, Calcutta 1690).</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 1.1: The Royal Charter of 1600 & The Mercantile Monopoly displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: English merchant adventurers seeking direct maritime spice t...",
                                                                                "Step 2: Draw middle legal block: Queen Elizabeth I Royal Charter (31 Dec 1600) granting 15-ye...",
                                                                                "Step 3: Draw outcome box on right: Purely commercial chartered enterprise operating extraterrit..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 1.1: The Royal Charter of 1600 & The Mercantile Monopoly",
                                                                        "prompt": "Editorial vintage engraving of Queen Elizabeth I handing royal charter scroll to English merchant adventurers, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.1.2",
                                        "title": "Subtopic 1.2: The Treaty of Allahabad (1765) & The Acquisition of Diwani",
                                        "trigger": "Decisive victory of British forces under Major Hector Munro at Battle of Buxar (22 Oct 1764) over joint forces of Mir Qasim, Shuja-ud-Daula, and Shah Alam II.",
                                        "mechanism": "Treaty of Allahabad (12 & 16 Aug 1765) signed by Robert Clive. Mughal Emperor Shah Alam II granted Diwani (fiscal and land revenue collection rights) of Bengal, Bihar, and Orissa to EIC in exchange for Rs 26 lakh annual tribute.",
                                        "outcome": "Transformation of EIC from trading firm to territorial revenue collector; birth of colonial agrarian extraction.",
                                        "exam_trap": "Diwani was granted by Mughal Emperor, NOT enacted by British Parliament; Nizamat (police and criminal justice) remained nominally with puppet Nawab.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Dual-Pillar Transfer Stepper)",
                                                        "desc": "1764 Buxar Victory -> 1765 Allahabad Treaty -> Rs 26 Lakh Tribute -> Fiscal Sovereignty."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Diwani vs Nizamat Matrix)",
                                                        "desc": "Diwani (Company revenue extraction) vs Nizamat (Nawab law and order without funds)."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Revenue Extraction Funnel)",
                                                        "desc": "Agrarian wealth from 30 million peasants funneled into EIC treasury."
                                                }
                                        ],
                                        "svg_spec": "SVG Matrix for Diwani vs Nizamat (viewBox 0 0 1000 600)",
                                        "sketch": "Draw a split circle: Left hemisphere 'Diwani (EIC: Purse)', Right hemisphere 'Nizamat (Nawab: Sword)'. Connect with downward arrow: 'Power without Responsibility'.",
                                        "image_prompt": "Historical political cartoon engraving of Robert Clive receiving Diwani scroll from Emperor Shah Alam II in a Mughal pavilion tent, strictly zero text.",
                                        "models": {
                                                "m3": "Treaty of Allahabad (1765): Treaty signed between Robert Clive and Mughal Emperor Shah Alam II granting East India Company the Diwani (revenue collection rights) of Bengal, Bihar, and Orissa for Rs 26 lakh tribute.",
                                                "m5": "Significance of Acquisition of Diwani (1765): (1) Converted private trading company into territorial ruling power; (2) Indian land revenue financed Company trade and military conquests; (3) Established Clive's Dual Government in Bengal; (4) Subordinated Mughal Emperor to Company pensioner status; (5) Directly necessitated Parliamentary regulation in 1773.",
                                                "m11": "Examine the Treaty of Allahabad (1765) as the constitutional turning point in British Indian history. How did it inaugurate the dual system of governance?"
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.1.2",
                                                        "title": "Subtopic 1.2: The Treaty of Allahabad (1765) & The Acquisition of Diwani",
                                                        "why": "Decisive victory of British forces under Major Hector Munro at Battle of Buxar (22 Oct 1764) over joint forces of Mir Qasim, Shuja-ud-Daula, and Shah Alam II.",
                                                        "how": "Treaty of Allahabad (12 & 16 Aug 1765) signed by Robert Clive. Mughal Emperor Shah Alam II granted Diwani (fiscal and land revenue collection rights) of Bengal, Bihar, and Orissa to EIC in exchange for Rs 26 lakh annual tribute.",
                                                        "outcome": "Transformation of EIC from trading firm to territorial revenue collector; birth of colonial agrarian extraction.",
                                                        "trap": "Diwani was granted by Mughal Emperor, NOT enacted by British Parliament; Nizamat (police and criminal justice) remained nominally with puppet Nawab.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 1: The Mercantile Prelude & Territorial Transition (1600 to 1772)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 1.2: The Treaty of Allahabad (1765) & The Acquisition of Diwani"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Dual-Pillar Transfer Stepper)",
                                                                        "desc": "1764 Buxar Victory -> 1765 Allahabad Treaty -> Rs 26 Lakh Tribute -> Fiscal Sovereignty."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Diwani vs Nizamat Matrix)",
                                                                        "desc": "Diwani (Company revenue extraction) vs Nizamat (Nawab law and order without funds)."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Revenue Extraction Funnel)",
                                                                        "desc": "Agrarian wealth from 30 million peasants funneled into EIC treasury."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Treaty of Allahabad (1765): Treaty signed between Robert Clive and Mughal Emperor Shah Alam II granting East India Company the Diwani (revenue collection rights) of Bengal, Bihar, and Orissa for Rs 26 lakh tribute.",
                                                                "m5": "Significance of Acquisition of Diwani (1765): (1) Converted private trading company into territorial ruling power; (2) Indian land revenue financed Company trade and military conquests; (3) Established Clive's Dual Government in Bengal; (4) Subordinated Mughal Emperor to Company pensioner status; (5) Directly necessitated Parliamentary regulation in 1773.",
                                                                "m11": "Examine the Treaty of Allahabad (1765) as the constitutional turning point in British Indian history. How did it inaugurate the dual system of governance?"
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 1.2: The Treaty of Allahabad (1765) & The Acquisition of Diwani</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Decisive victory of British forces under Major Hector Munro at Battle of Buxar (22 Oct 1764) over joint forces of Mir Qasim, Shuja-ud-Daula, and Shah Alam II.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Treaty of Allahabad (12 & 16 Aug 1765) signed by Robert Clive. Mughal Emperor Shah Alam II granted Diwani (fiscal and land revenue collection rights) of Bengal, Bihar, and Orissa to EIC in exchange for Rs 26 lakh annual tribute.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Transformation of EIC from trading firm to territorial revenue collector; birth of colonial agrarian extraction.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 1.2: The Treaty of Allahabad (1765) & The Acquisition of Diwani displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Decisive victory of British forces under Major Hector Munro ...",
                                                                                "Step 2: Draw middle legal block: Treaty of Allahabad (12 & 16 Aug 1765) signed by Robert Cliv...",
                                                                                "Step 3: Draw outcome box on right: Transformation of EIC from trading firm to territorial reven..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 1.2: The Treaty of Allahabad (1765) & The Acquisition of Diwani",
                                                                        "prompt": "Historical political cartoon engraving of Robert Clive receiving Diwani scroll from Emperor Shah Alam II in a Mughal pavilion tent, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.1.3",
                                        "title": "Subtopic 1.3: Clive's Dual Government (1765-1772) & The Great Bengal Famine of 1770",
                                        "trigger": "Separation of revenue collection (held by Company) from public order and civil administration (held by Nawab without funds).",
                                        "mechanism": "Power divorced from responsibility. Company extracted maximum revenue while Nawab had zero budget to maintain public order, canal works, or famine relief. Unchecked private trade by Company servants.",
                                        "outcome": "1770 Great Bengal Famine causing an estimated 10 million deaths; collapse of agrarian economy; Company faced bankruptcy and petitioned British government for a 1,000,000 pound emergency bailout.",
                                        "exam_trap": "Warren Hastings formally terminated Dual Government in 1772, bringing Company into direct revenue management, which directly forced Parliament to pass the Regulating Act of 1773.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Causal Catastrophe Flowchart)",
                                                        "desc": "Dual Rule -> Rampant Corruption -> 1770 Famine -> EIC Bankruptcy -> 1773 Regulating Act."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Institutional Vacuum Matrix)",
                                                        "desc": "Company (Power, Revenue, Immunity) vs Nawab (Responsibility, Penury, Powerlessness)."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Dialectic Reform Cycle)",
                                                        "desc": "Clive Dual Rule (1765) -> Famine Crisis (1770) -> Hastings Direct Rule (1772) -> North Regulating Act (1773)."
                                                }
                                        ],
                                        "svg_spec": "SVG Flowchart of Dual Government Catastrophe (viewBox 0 0 1000 600)",
                                        "sketch": "Draw a triangle: Top 'EIC (Power without Responsibility)', Left 'Nawab (Responsibility without Power)', Right 'Peasantry (10M Famine Deaths)'. Center: 'Dual Govt 1765-1772'.",
                                        "image_prompt": "Editorial vintage engraving showing the agrarian devastation of the 1770 Bengal famine alongside corrupt East India Company merchant ledger offices, strictly zero text.",
                                        "models": {
                                                "m3": "Dual Government in Bengal (1765-1772): System introduced by Robert Clive wherein East India Company controlled revenue (Diwani) while Nawab maintained civil administration (Nizamat) without funds.",
                                                "m5": "Why did Clive's Dual Government fail in Bengal? (1) Complete divorce of power from administrative responsibility; (2) Rampant corruption and illegal private trade by Company servants; (3) Neglect of public welfare leading to 1770 Bengal Famine (10 million dead); (4) Severe loss of revenue and financial insolvency of EIC; (5) Abolished by Warren Hastings in 1772.",
                                                "m11": "Critically analyze Clive's Dual Government in Bengal (1765-1772). How did its administrative collapse compel the British Parliament to pass the Regulating Act of 1773?"
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.1.3",
                                                        "title": "Subtopic 1.3: Clive's Dual Government (1765-1772) & The Great Bengal Famine of 1770",
                                                        "why": "Separation of revenue collection (held by Company) from public order and civil administration (held by Nawab without funds).",
                                                        "how": "Power divorced from responsibility. Company extracted maximum revenue while Nawab had zero budget to maintain public order, canal works, or famine relief. Unchecked private trade by Company servants.",
                                                        "outcome": "1770 Great Bengal Famine causing an estimated 10 million deaths; collapse of agrarian economy; Company faced bankruptcy and petitioned British government for a 1,000,000 pound emergency bailout.",
                                                        "trap": "Warren Hastings formally terminated Dual Government in 1772, bringing Company into direct revenue management, which directly forced Parliament to pass the Regulating Act of 1773.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 1: The Mercantile Prelude & Territorial Transition (1600 to 1772)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 1.3: Clive's Dual Government (1765-1772) & The Great Bengal Famine of 1770"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Causal Catastrophe Flowchart)",
                                                                        "desc": "Dual Rule -> Rampant Corruption -> 1770 Famine -> EIC Bankruptcy -> 1773 Regulating Act."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Institutional Vacuum Matrix)",
                                                                        "desc": "Company (Power, Revenue, Immunity) vs Nawab (Responsibility, Penury, Powerlessness)."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Dialectic Reform Cycle)",
                                                                        "desc": "Clive Dual Rule (1765) -> Famine Crisis (1770) -> Hastings Direct Rule (1772) -> North Regulating Act (1773)."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Dual Government in Bengal (1765-1772): System introduced by Robert Clive wherein East India Company controlled revenue (Diwani) while Nawab maintained civil administration (Nizamat) without funds.",
                                                                "m5": "Why did Clive's Dual Government fail in Bengal? (1) Complete divorce of power from administrative responsibility; (2) Rampant corruption and illegal private trade by Company servants; (3) Neglect of public welfare leading to 1770 Bengal Famine (10 million dead); (4) Severe loss of revenue and financial insolvency of EIC; (5) Abolished by Warren Hastings in 1772.",
                                                                "m11": "Critically analyze Clive's Dual Government in Bengal (1765-1772). How did its administrative collapse compel the British Parliament to pass the Regulating Act of 1773?"
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 1.3: Clive's Dual Government (1765-1772) & The Great Bengal Famine of 1770</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Separation of revenue collection (held by Company) from public order and civil administration (held by Nawab without funds).</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Power divorced from responsibility. Company extracted maximum revenue while Nawab had zero budget to maintain public order, canal works, or famine relief. Unchecked private trade by Company servants.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">1770 Great Bengal Famine causing an estimated 10 million deaths; collapse of agrarian economy; Company faced bankruptcy and petitioned British government for a 1,000,000 pound emergency bailout.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 1.3: Clive's Dual Government (1765-1772) & The Great Bengal Famine of 1770 displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Separation of revenue collection (held by Company) from publ...",
                                                                                "Step 2: Draw middle legal block: Power divorced from responsibility. Company extracted maximu...",
                                                                                "Step 3: Draw outcome box on right: 1770 Great Bengal Famine causing an estimated 10 million dea..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 1.3: Clive's Dual Government (1765-1772) & The Great Bengal Famine of 1770",
                                                                        "prompt": "Editorial vintage engraving showing the agrarian devastation of the 1770 Bengal famine alongside corrupt East India Company merchant ledger offices, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                }
                        ]
                },
                {
                        "topic_id": "01.2",
                        "namespace": "legacy_whole_syllabus_overview",
                        "namespace_note": "Legacy lineage overview across chapter boundaries; not a canonical chapter decomposition.",
                        "title": "Topic 2: The Company Rule & Statutory Centralization (1773 to 1858)",
                        "scope": "The statutory evolution of British parliamentary control from Regulating Act 1773 to Charter Act 1853.",
                        "statutes": "Regulating Act 1773, Act of Settlement 1781, Pitt's India Act 1784, Charter Acts 1793, 1813, 1833, 1853",
                        "visual_planning": {
                                "svg_topic": {
                                        "title": "Topic 2 Stepper: Centralization Arc (1773 to 1853)",
                                        "layout": "Ascending Stepper",
                                        "accessible_twin": "1773 (First Regulation) -> 1784 (Double Govt) -> 1833 (Apex Centralization) -> 1853 (Mini-Parliament)."
                                },
                                "scene_plate": {
                                        "title": "1779 Cossijurah & Patna Legal Standoff",
                                        "prompt": "Historical political cartoon engraving in vintage editorial style showing Supreme Court bailiffs facing Warren Hastings's sepoys in Calcutta, strictly zero text.",
                                        "student_guide": [
                                                "Notice the royal warrants.",
                                                "Observe the military sepoys.",
                                                "Examine the clash of authority."
                                        ]
                                }
                        },
                        "subtopics": [
                                {
                                        "subtopic_id": "01.2.1",
                                        "title": "Subtopic 2.1: The Regulating Act of 1773 & Calcutta Supreme Court (1774)",
                                        "trigger": "Company insolvency, 1,000,000 pound bailout petition, servant corruption, and Lord North's Burgoyne parliamentary inquiry.",
                                        "mechanism": "Elevated Governor of Bengal to Governor-General of Bengal (Warren Hastings). Created 4-member Council deciding by majority vote. Subordinated Bombay and Madras. Established Supreme Court at Calcutta (1774). Banned private trade. Required Directors to report to British Treasury.",
                                        "outcome": "First statutory parliamentary control over Indian administration; first centralized executive and judicial apparatus.",
                                        "exam_trap": "Warren Hastings had NO veto power over his Council in 1773; councillors routinely outvoted him. Supreme Court jurisdiction was undefined, provoking conflict.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Centralization Radial Tree)",
                                                        "desc": "GG of Bengal at center -> 4 Councillors -> Bombay/Madras Subordination -> Supreme Court 1774."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Executive vs Judiciary Matrix)",
                                                        "desc": "Governor-General in Council vs Supreme Court of Judicature at Fort William."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Parliamentary Supervision Stepper)",
                                                        "desc": "Bankrupt EIC -> Burgoyne Committee -> North Statute -> Reporting to Treasury."
                                                }
                                        ],
                                        "svg_spec": "SVG Radial Tree for 1773 Centralization (viewBox 0 0 1000 600)",
                                        "sketch": "Draw central box: 'GG of Bengal + 4 Councillors'. Branch left: 'Subordinated: Madras & Bombay'. Branch right: 'Supreme Court 1774 (Elijah Impey)'. Label top: 'Regulating Act 1773'.",
                                        "image_prompt": "Editorial vintage engraving of Warren Hastings seated with his 4 executive councillors in Calcutta debating the 1773 Regulating Act, strictly zero text.",
                                        "models": {
                                                "m3": "Regulating Act of 1773: First statute enacted by British Parliament to regulate East India Company affairs, creating Governor-General of Bengal and Calcutta Supreme Court (1774).",
                                                "m5": "Key provisions of the Regulating Act of 1773: (1) Governor of Bengal designated Governor-General of Bengal (Warren Hastings); (2) Created 4-member Executive Council deciding by majority; (3) Subordinated Bombay and Madras Presidencies; (4) Established Supreme Court at Calcutta (1774, Chief Justice Elijah Impey); (5) Prohibited private trade and bribes; (6) Established Parliamentary oversight via Treasury reporting.",
                                                "m11": "Critically evaluate the Regulating Act of 1773 as the foundation stone of British constitutional machinery in India. Why did its executive-judicial arrangements break down?"
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.2.1",
                                                        "title": "Subtopic 2.1: The Regulating Act of 1773 & Calcutta Supreme Court (1774)",
                                                        "why": "Company insolvency, 1,000,000 pound bailout petition, servant corruption, and Lord North's Burgoyne parliamentary inquiry.",
                                                        "how": "Elevated Governor of Bengal to Governor-General of Bengal (Warren Hastings). Created 4-member Council deciding by majority vote. Subordinated Bombay and Madras. Established Supreme Court at Calcutta (1774). Banned private trade. Required Directors to report to British Treasury.",
                                                        "outcome": "First statutory parliamentary control over Indian administration; first centralized executive and judicial apparatus.",
                                                        "trap": "Warren Hastings had NO veto power over his Council in 1773; councillors routinely outvoted him. Supreme Court jurisdiction was undefined, provoking conflict.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 2: The Company Rule & Statutory Centralization (1773 to 1858)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 2.1: The Regulating Act of 1773 & Calcutta Supreme Court (1774)"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Centralization Radial Tree)",
                                                                        "desc": "GG of Bengal at center -> 4 Councillors -> Bombay/Madras Subordination -> Supreme Court 1774."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Executive vs Judiciary Matrix)",
                                                                        "desc": "Governor-General in Council vs Supreme Court of Judicature at Fort William."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Parliamentary Supervision Stepper)",
                                                                        "desc": "Bankrupt EIC -> Burgoyne Committee -> North Statute -> Reporting to Treasury."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Regulating Act of 1773: First statute enacted by British Parliament to regulate East India Company affairs, creating Governor-General of Bengal and Calcutta Supreme Court (1774).",
                                                                "m5": "Key provisions of the Regulating Act of 1773: (1) Governor of Bengal designated Governor-General of Bengal (Warren Hastings); (2) Created 4-member Executive Council deciding by majority; (3) Subordinated Bombay and Madras Presidencies; (4) Established Supreme Court at Calcutta (1774, Chief Justice Elijah Impey); (5) Prohibited private trade and bribes; (6) Established Parliamentary oversight via Treasury reporting.",
                                                                "m11": "Critically evaluate the Regulating Act of 1773 as the foundation stone of British constitutional machinery in India. Why did its executive-judicial arrangements break down?"
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 2.1: The Regulating Act of 1773 & Calcutta Supreme Court (1774)</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Company insolvency, 1,000,000 pound bailout petition, servant corruption, and Lord North's Burgoyne parliamentary inquiry.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Elevated Governor of Bengal to Governor-General of Bengal (Warren Hastings). Created 4-member Council deciding by majority vote. Subordinated Bombay and Madras. Established Supreme Court at Calcutta (1774). Banned private trade. Required Directors to report to British Treasury.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">First statutory parliamentary control over Indian administration; first centralized executive and judicial apparatus.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 2.1: The Regulating Act of 1773 & Calcutta Supreme Court (1774) displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Company insolvency, 1,000,000 pound bailout petition, servan...",
                                                                                "Step 2: Draw middle legal block: Elevated Governor of Bengal to Governor-General of Bengal (W...",
                                                                                "Step 3: Draw outcome box on right: First statutory parliamentary control over Indian administra..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 2.1: The Regulating Act of 1773 & Calcutta Supreme Court (1774)",
                                                                        "prompt": "Editorial vintage engraving of Warren Hastings seated with his 4 executive councillors in Calcutta debating the 1773 Regulating Act, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.2.2",
                                        "title": "Subtopic 2.2: The Act of Settlement 1781 (Declaratory Act)",
                                        "trigger": "Jurisdictional warfare between Calcutta Supreme Court and Governor-General in Council (Patna Case, Cossijurah Case, execution of Raja Nand Kumar).",
                                        "mechanism": "Exempted Governor-General and Council from Supreme Court jurisdiction for official acts. Excluded land revenue collection and revenue officers from Supreme Court purview. Preserved personal religious laws of Hindus and Muslims in property, succession, and contract disputes.",
                                        "outcome": "Established institutional boundary between executive revenue machinery and royal judiciary.",
                                        "exam_trap": "Did NOT abolish Supreme Court; confined its territorial jurisdiction strictly to Calcutta and protected provincial revenue courts.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Jurisdictional Boundary Matrix)",
                                                        "desc": "Supreme Court Jurisdiction vs Executive Immunity vs Personal Religious Laws."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Cossijurah Case Stepper)",
                                                        "desc": "Judicial Writs -> Sepoy Standoff -> Governance Paralysis -> 1781 Settlement Act."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Separation of Powers Flowchart)",
                                                        "desc": "Immunizing Governor-General in Council for official acts."
                                                }
                                        ],
                                        "svg_spec": "SVG Matrix of 1781 Jurisdictional Boundaries (viewBox 0 0 1000 600)",
                                        "sketch": "Draw 2 columns: Left 'Supreme Court 1774 (Calcutta Only)', Right 'GG in Council (Immune from Court for Official Acts & Revenue)'. Banner: 'Act of Settlement 1781'.",
                                        "image_prompt": "Editorial vintage engraving showing the drafting of the Act of Settlement 1781 resolving legal conflict between judges and administrators, strictly zero text.",
                                        "models": {
                                                "m3": "Act of Settlement 1781: Declaratory Act passed by British Parliament to rectify defects of 1773 Act, exempting Governor-General and Council from Supreme Court jurisdiction for official acts.",
                                                "m5": "Significance of the Act of Settlement 1781: (1) Resolved jurisdictional clash between Executive Council and Supreme Court; (2) Immunized Governor-General, councillors, and Company servants for official acts; (3) Excluded land revenue matters from court jurisdiction; (4) Recognized Hindu and Muslim personal laws; (5) Re-established unhindered executive revenue collection.",
                                                "m11": "Discuss the institutional conflict between the Supreme Court of Calcutta and the Governor-General in Council (1774-1781). How did the Act of Settlement 1781 redefine colonial legal jurisdiction?"
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.2.2",
                                                        "title": "Subtopic 2.2: The Act of Settlement 1781 (Declaratory Act)",
                                                        "why": "Jurisdictional warfare between Calcutta Supreme Court and Governor-General in Council (Patna Case, Cossijurah Case, execution of Raja Nand Kumar).",
                                                        "how": "Exempted Governor-General and Council from Supreme Court jurisdiction for official acts. Excluded land revenue collection and revenue officers from Supreme Court purview. Preserved personal religious laws of Hindus and Muslims in property, succession, and contract disputes.",
                                                        "outcome": "Established institutional boundary between executive revenue machinery and royal judiciary.",
                                                        "trap": "Did NOT abolish Supreme Court; confined its territorial jurisdiction strictly to Calcutta and protected provincial revenue courts.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 2: The Company Rule & Statutory Centralization (1773 to 1858)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 2.2: The Act of Settlement 1781 (Declaratory Act)"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Jurisdictional Boundary Matrix)",
                                                                        "desc": "Supreme Court Jurisdiction vs Executive Immunity vs Personal Religious Laws."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Cossijurah Case Stepper)",
                                                                        "desc": "Judicial Writs -> Sepoy Standoff -> Governance Paralysis -> 1781 Settlement Act."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Separation of Powers Flowchart)",
                                                                        "desc": "Immunizing Governor-General in Council for official acts."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Act of Settlement 1781: Declaratory Act passed by British Parliament to rectify defects of 1773 Act, exempting Governor-General and Council from Supreme Court jurisdiction for official acts.",
                                                                "m5": "Significance of the Act of Settlement 1781: (1) Resolved jurisdictional clash between Executive Council and Supreme Court; (2) Immunized Governor-General, councillors, and Company servants for official acts; (3) Excluded land revenue matters from court jurisdiction; (4) Recognized Hindu and Muslim personal laws; (5) Re-established unhindered executive revenue collection.",
                                                                "m11": "Discuss the institutional conflict between the Supreme Court of Calcutta and the Governor-General in Council (1774-1781). How did the Act of Settlement 1781 redefine colonial legal jurisdiction?"
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 2.2: The Act of Settlement 1781 (Declaratory Act)</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Jurisdictional warfare between Calcutta Supreme Court and Governor-General in Council (Patna Case, Cossijurah Case, execution of Raja Nand Kumar).</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Exempted Governor-General and Council from Supreme Court jurisdiction for official acts. Excluded land revenue collection and revenue officers from Supreme Court purview. Preserved personal religious laws of Hindus and Muslims in property, succession, and contract disputes.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Established institutional boundary between executive revenue machinery and royal judiciary.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 2.2: The Act of Settlement 1781 (Declaratory Act) displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Jurisdictional warfare between Calcutta Supreme Court and Go...",
                                                                                "Step 2: Draw middle legal block: Exempted Governor-General and Council from Supreme Court jur...",
                                                                                "Step 3: Draw outcome box on right: Established institutional boundary between executive revenue..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 2.2: The Act of Settlement 1781 (Declaratory Act)",
                                                                        "prompt": "Editorial vintage engraving showing the drafting of the Act of Settlement 1781 resolving legal conflict between judges and administrators, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.2.3",
                                        "title": "Subtopic 2.3: Pitt's India Act of 1784 & The Double Government System",
                                        "trigger": "Collapse of Fox's India Bill (1783) and realization that commercial and political functions must be statutorily bifurcated.",
                                        "mechanism": "Created 6-member Board of Control appointed by Crown (Chancellor of Exchequer, Secretary of State, 4 Privy Councillors) to supervise civil, military, and revenue affairs. Left Court of Directors in charge of commercial affairs (System of Double Government). Designated Company territories as 'British Possessions in India' for first time in statute. Reduced GG Council from 4 to 3 members.",
                                        "outcome": "Crown assumed direct political control while utilizing Company as administrative instrument.",
                                        "exam_trap": "Do not confuse Double Government of 1784 (Board of Control vs Court of Directors in London) with Clive's Dual Government of 1765 (Company vs Nawab in Bengal) or Montford Dyarchy of 1919 (Provincial Reserved vs Transferred).",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Double Government Diagram)",
                                                        "desc": "British Crown -> Board of Control (Civil, Military, Revenue) vs Court of Directors (Commercial Affairs)."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Council Reconstitution Stepper)",
                                                        "desc": "4 Members -> 3 Members -> GG Casting Vote Mastery."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Imperial Possession Matrix)",
                                                        "desc": "Introduction of statutory phrase 'British Possessions in India'."
                                                }
                                        ],
                                        "svg_spec": "SVG Double Government Flowchart (viewBox 0 0 1000 600)",
                                        "sketch": "Draw 2 boxes at apex: Left 'Board of Control (Crown: Politics/Revenue)', Right 'Court of Directors (Company: Commerce)'. Arrow down to: 'Governor-General in Council (3 members)'. Label: 'Pitt's India Act 1784'.",
                                        "image_prompt": "Editorial vintage engraving of British Prime Minister William Pitt the Younger presenting his India Bill in Parliament, strictly zero text.",
                                        "models": {
                                                "m3": "Pitt's India Act of 1784: Enactment establishing the System of Double Government by creating a 6-member Crown Board of Control for political affairs while leaving Court of Directors in charge of commerce.",
                                                "m5": "Key features of Pitt's India Act 1784: (1) Established Double Government: Board of Control (political) and Court of Directors (commercial); (2) Designated Company lands as 'British Possessions in India'; (3) Reduced Governor-General's Council from 4 to 3 members; (4) Subordinated Bombay and Madras completely in war, peace, and revenue; (5) Crown assumed supreme control over Indian administration.",
                                                "m11": "Analyze the constitutional structure established by Pitt's India Act of 1784. How did the system of Double Government balance Company autonomy and Crown sovereignty?"
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.2.3",
                                                        "title": "Subtopic 2.3: Pitt's India Act of 1784 & The Double Government System",
                                                        "why": "Collapse of Fox's India Bill (1783) and realization that commercial and political functions must be statutorily bifurcated.",
                                                        "how": "Created 6-member Board of Control appointed by Crown (Chancellor of Exchequer, Secretary of State, 4 Privy Councillors) to supervise civil, military, and revenue affairs. Left Court of Directors in charge of commercial affairs (System of Double Government). Designated Company territories as 'British Possessions in India' for first time in statute. Reduced GG Council from 4 to 3 members.",
                                                        "outcome": "Crown assumed direct political control while utilizing Company as administrative instrument.",
                                                        "trap": "Do not confuse Double Government of 1784 (Board of Control vs Court of Directors in London) with Clive's Dual Government of 1765 (Company vs Nawab in Bengal) or Montford Dyarchy of 1919 (Provincial Reserved vs Transferred).",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 2: The Company Rule & Statutory Centralization (1773 to 1858)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 2.3: Pitt's India Act of 1784 & The Double Government System"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Double Government Diagram)",
                                                                        "desc": "British Crown -> Board of Control (Civil, Military, Revenue) vs Court of Directors (Commercial Affairs)."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Council Reconstitution Stepper)",
                                                                        "desc": "4 Members -> 3 Members -> GG Casting Vote Mastery."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Imperial Possession Matrix)",
                                                                        "desc": "Introduction of statutory phrase 'British Possessions in India'."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Pitt's India Act of 1784: Enactment establishing the System of Double Government by creating a 6-member Crown Board of Control for political affairs while leaving Court of Directors in charge of commerce.",
                                                                "m5": "Key features of Pitt's India Act 1784: (1) Established Double Government: Board of Control (political) and Court of Directors (commercial); (2) Designated Company lands as 'British Possessions in India'; (3) Reduced Governor-General's Council from 4 to 3 members; (4) Subordinated Bombay and Madras completely in war, peace, and revenue; (5) Crown assumed supreme control over Indian administration.",
                                                                "m11": "Analyze the constitutional structure established by Pitt's India Act of 1784. How did the system of Double Government balance Company autonomy and Crown sovereignty?"
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 2.3: Pitt's India Act of 1784 & The Double Government System</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Collapse of Fox's India Bill (1783) and realization that commercial and political functions must be statutorily bifurcated.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Created 6-member Board of Control appointed by Crown (Chancellor of Exchequer, Secretary of State, 4 Privy Councillors) to supervise civil, military, and revenue affairs. Left Court of Directors in charge of commercial affairs (System of Double Government). Designated Company territories as 'British Possessions in India' for first time in statute. Reduced GG Council from 4 to 3 members.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Crown assumed direct political control while utilizing Company as administrative instrument.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 2.3: Pitt's India Act of 1784 & The Double Government System displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Collapse of Fox's India Bill (1783) and realization that com...",
                                                                                "Step 2: Draw middle legal block: Created 6-member Board of Control appointed by Crown (Chance...",
                                                                                "Step 3: Draw outcome box on right: Crown assumed direct political control while utilizing Compa..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 2.3: Pitt's India Act of 1784 & The Double Government System",
                                                                        "prompt": "Editorial vintage engraving of British Prime Minister William Pitt the Younger presenting his India Bill in Parliament, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.2.4",
                                        "title": "Subtopic 2.4: Act of 1786 & Charter Act of 1793",
                                        "trigger": "Lord Cornwallis's refusal to accept Governor-Generalship without supreme military command and power to overrule his council.",
                                        "mechanism": "Act of 1786 gave GG power to override Council decisions in extraordinary emergencies and united offices of GG and Commander-in-Chief. Charter Act 1793 extended Company trade monopoly for 20 years and institutionalized Home Charges (paying Board of Control salaries from Indian revenues).",
                                        "outcome": "Established executive autocracy; Indian revenues permanently burdened with imperial supervisory expenses.",
                                        "exam_trap": "Cornwallis veto power was an emergency override, not the ordinary legislative procedure.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Cornwallis Veto Flowchart)",
                                                        "desc": "Emergency Override vs Ordinary Council Consensus."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Home Charges Transmission Stepper)",
                                                        "desc": "Indian Revenues -> Board of Control Salaries -> Drain of Wealth."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (20-Year Charter Cycle Matrix)",
                                                        "desc": "1793 -> 1813 -> 1833 -> 1853."
                                                }
                                        ],
                                        "svg_spec": "SVG Ladder of Executive Override (viewBox 0 0 1000 600)",
                                        "sketch": "Draw a scale: GG on one side with Veto Sword balancing 3 Councillors on other. Label: 'Act of 1786 Cornwallis Veto'.",
                                        "image_prompt": "Editorial vintage engraving of Lord Cornwallis arriving in India with military regalia and governor-general commission, strictly zero text.",
                                        "models": {
                                                "m3": "Act of 1786: Special legislation passed to satisfy Lord Cornwallis, empowering Governor-General to override his council in extraordinary cases and uniting GG and Commander-in-Chief offices.",
                                                "m5": "Provisions of Act of 1786 and Charter Act of 1793: (1) 1786: Governor-General granted veto power over council in matters of public safety; (2) 1786: Combined Governor-General and Commander-in-Chief offices; (3) 1793: Extended Company commercial monopoly for 20 years; (4) 1793: Salaries of Board of Control mandated to be paid from Indian revenues (Home Charges); (5) Established autocratic executive stability.",
                                                "m11": "Trace the concentration of autocratic authority in the office of the Governor-General through the Act of 1786 and the Charter Act of 1793."
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.2.4",
                                                        "title": "Subtopic 2.4: Act of 1786 & Charter Act of 1793",
                                                        "why": "Lord Cornwallis's refusal to accept Governor-Generalship without supreme military command and power to overrule his council.",
                                                        "how": "Act of 1786 gave GG power to override Council decisions in extraordinary emergencies and united offices of GG and Commander-in-Chief. Charter Act 1793 extended Company trade monopoly for 20 years and institutionalized Home Charges (paying Board of Control salaries from Indian revenues).",
                                                        "outcome": "Established executive autocracy; Indian revenues permanently burdened with imperial supervisory expenses.",
                                                        "trap": "Cornwallis veto power was an emergency override, not the ordinary legislative procedure.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 2: The Company Rule & Statutory Centralization (1773 to 1858)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 2.4: Act of 1786 & Charter Act of 1793"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Cornwallis Veto Flowchart)",
                                                                        "desc": "Emergency Override vs Ordinary Council Consensus."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Home Charges Transmission Stepper)",
                                                                        "desc": "Indian Revenues -> Board of Control Salaries -> Drain of Wealth."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (20-Year Charter Cycle Matrix)",
                                                                        "desc": "1793 -> 1813 -> 1833 -> 1853."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Act of 1786: Special legislation passed to satisfy Lord Cornwallis, empowering Governor-General to override his council in extraordinary cases and uniting GG and Commander-in-Chief offices.",
                                                                "m5": "Provisions of Act of 1786 and Charter Act of 1793: (1) 1786: Governor-General granted veto power over council in matters of public safety; (2) 1786: Combined Governor-General and Commander-in-Chief offices; (3) 1793: Extended Company commercial monopoly for 20 years; (4) 1793: Salaries of Board of Control mandated to be paid from Indian revenues (Home Charges); (5) Established autocratic executive stability.",
                                                                "m11": "Trace the concentration of autocratic authority in the office of the Governor-General through the Act of 1786 and the Charter Act of 1793."
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 2.4: Act of 1786 & Charter Act of 1793</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Lord Cornwallis's refusal to accept Governor-Generalship without supreme military command and power to overrule his council.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Act of 1786 gave GG power to override Council decisions in extraordinary emergencies and united offices of GG and Commander-in-Chief. Charter Act 1793 extended Company trade monopoly for 20 years and institutionalized Home Charges (paying Board of Control salaries from Indian revenues).</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Established executive autocracy; Indian revenues permanently burdened with imperial supervisory expenses.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 2.4: Act of 1786 & Charter Act of 1793 displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Lord Cornwallis's refusal to accept Governor-Generalship wit...",
                                                                                "Step 2: Draw middle legal block: Act of 1786 gave GG power to override Council decisions in e...",
                                                                                "Step 3: Draw outcome box on right: Established executive autocracy; Indian revenues permanently..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 2.4: Act of 1786 & Charter Act of 1793",
                                                                        "prompt": "Editorial vintage engraving of Lord Cornwallis arriving in India with military regalia and governor-general commission, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.2.5",
                                        "title": "Subtopic 2.5: Charter Act of 1813: End of Commercial Monopoly & Crown Sovereignty",
                                        "trigger": "Napoleon's Continental System closing European ports to British merchants; agitation by British free traders and Christian evangelical lobby (William Wilberforce).",
                                        "mechanism": "Abolished Company trade monopoly in India, opening trade to all British subjects (retained monopoly only in Tea and China trade). Expressly asserted constitutional sovereignty of British Crown over Indian territories. Permitted Christian missionaries to enter India under license. Allocated statutory grant of Rs 1 lakh annually for promotion of education and literature.",
                                        "outcome": "Transition from mercantilist corporate plunder to industrial capitalist exploitation and cultural intervention.",
                                        "exam_trap": "Trade with China and tea trade were NOT opened in 1813; they were retained until 1833.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Free Trade Stepper)",
                                                        "desc": "Continental System -> EIC Monopoly Abolished -> Tea & China Retained."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Cultural Policy Matrix)",
                                                        "desc": "Crown Sovereignty Clause, Christian Missionaries, Rs 1 Lakh Education Grant."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Capitalist Imperialism Flowchart)",
                                                        "desc": "From merchant monopolist to market for British manufactured textiles."
                                                }
                                        ],
                                        "svg_spec": "SVG Flowchart of 1813 Free Trade Transition (viewBox 0 0 1000 600)",
                                        "sketch": "Draw a split lock: 'Monopoly Broken: Indian Trade (All British Merchants)'. Remaining lock: 'Tea Trade & China Trade (EIC Only)'. Base: 'Rs 1 Lakh Education & Missionaries'. Label: 'Charter Act 1813'.",
                                        "image_prompt": "Editorial vintage engraving showing British merchant ships at port and missionaries arriving in 1813, strictly zero text.",
                                        "models": {
                                                "m3": "Charter Act of 1813: Enactment ending East India Company's trade monopoly in India (except tea and China trade), asserting British Crown sovereignty, and allocating Rs 1 lakh annually for education.",
                                                "m5": "Key provisions of the Charter Act of 1813: (1) Commercial Monopoly: Ended Company trade monopoly in India, introducing free trade for British merchants; (2) Exceptions: Retained Company monopoly in tea trade and trade with China; (3) Crown Sovereignty: Expressly declared constitutional sovereignty of Crown over British India; (4) Education: Mandated statutory allocation of Rs 1 lakh per annum for education; (5) Religion: Allowed Christian missionaries to enter India.",
                                                "m11": "Evaluate the Charter Act of 1813 as an instrument of British industrial capitalism and cultural transformation in India."
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.2.5",
                                                        "title": "Subtopic 2.5: Charter Act of 1813: End of Commercial Monopoly & Crown Sovereignty",
                                                        "why": "Napoleon's Continental System closing European ports to British merchants; agitation by British free traders and Christian evangelical lobby (William Wilberforce).",
                                                        "how": "Abolished Company trade monopoly in India, opening trade to all British subjects (retained monopoly only in Tea and China trade). Expressly asserted constitutional sovereignty of British Crown over Indian territories. Permitted Christian missionaries to enter India under license. Allocated statutory grant of Rs 1 lakh annually for promotion of education and literature.",
                                                        "outcome": "Transition from mercantilist corporate plunder to industrial capitalist exploitation and cultural intervention.",
                                                        "trap": "Trade with China and tea trade were NOT opened in 1813; they were retained until 1833.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 2: The Company Rule & Statutory Centralization (1773 to 1858)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 2.5: Charter Act of 1813: End of Commercial Monopoly & Crown Sovereignty"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Free Trade Stepper)",
                                                                        "desc": "Continental System -> EIC Monopoly Abolished -> Tea & China Retained."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Cultural Policy Matrix)",
                                                                        "desc": "Crown Sovereignty Clause, Christian Missionaries, Rs 1 Lakh Education Grant."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Capitalist Imperialism Flowchart)",
                                                                        "desc": "From merchant monopolist to market for British manufactured textiles."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Charter Act of 1813: Enactment ending East India Company's trade monopoly in India (except tea and China trade), asserting British Crown sovereignty, and allocating Rs 1 lakh annually for education.",
                                                                "m5": "Key provisions of the Charter Act of 1813: (1) Commercial Monopoly: Ended Company trade monopoly in India, introducing free trade for British merchants; (2) Exceptions: Retained Company monopoly in tea trade and trade with China; (3) Crown Sovereignty: Expressly declared constitutional sovereignty of Crown over British India; (4) Education: Mandated statutory allocation of Rs 1 lakh per annum for education; (5) Religion: Allowed Christian missionaries to enter India.",
                                                                "m11": "Evaluate the Charter Act of 1813 as an instrument of British industrial capitalism and cultural transformation in India."
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 2.5: Charter Act of 1813: End of Commercial Monopoly & Crown Sovereignty</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Napoleon's Continental System closing European ports to British merchants; agitation by British free traders and Christian evangelical lobby (William Wilberforce).</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Abolished Company trade monopoly in India, opening trade to all British subjects (retained monopoly only in Tea and China trade). Expressly asserted constitutional sovereignty of British Crown over Indian territories. Permitted Christian missionaries to enter India under license. Allocated statutory grant of Rs 1 lakh annually for promotion of education and literature.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Transition from mercantilist corporate plunder to industrial capitalist exploitation and cultural intervention.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 2.5: Charter Act of 1813: End of Commercial Monopoly & Crown Sovereignty displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Napoleon's Continental System closing European ports to Brit...",
                                                                                "Step 2: Draw middle legal block: Abolished Company trade monopoly in India, opening trade to ...",
                                                                                "Step 3: Draw outcome box on right: Transition from mercantilist corporate plunder to industrial..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 2.5: Charter Act of 1813: End of Commercial Monopoly & Crown Sovereignty",
                                                                        "prompt": "Editorial vintage engraving showing British merchant ships at port and missionaries arriving in 1813, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.2.6",
                                        "title": "Subtopic 2.6: Charter Act of 1833: Apex Centralization & First Law Commission",
                                        "trigger": "Industrial Revolution peak, utilitarian philosophy (Bentham, Macaulay), demand to codify laws and eliminate commercial relics.",
                                        "mechanism": "Elevated Governor-General of Bengal to Governor-General of India (William Bentinck). Vested exclusive legislative power for all British India in GG in Council, completely stripping Bombay and Madras of lawmaking powers. Liquidated all remaining commercial activities; Company became purely administrative agent holding territory 'in trust for His Majesty'. Added Law Member (Macaulay) to Council. Constituted First Law Commission (1834). Section 87 declared non-discrimination in public employment.",
                                        "outcome": "Complete legislative and financial centralization of the Indian subcontinent.",
                                        "exam_trap": "Section 87 was a statutory declaration, but open competition for civil services was blocked by Court of Directors and only implemented in 1853.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (All-India Centralization Tree)",
                                                        "desc": "GG of India Bentinck -> Bombay/Madras Lawmaking Extinguished -> All-India Acts."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Codification Matrix)",
                                                        "desc": "Macaulay Law Member -> First Law Commission 1834 -> Indian Penal Code."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Section 87 Banner)",
                                                        "desc": "No Disability in Employment by Religion, Race, Descent, or Place of Birth."
                                                }
                                        ],
                                        "svg_spec": "SVG Centralization Tree for 1833 (viewBox 0 0 1000 600)",
                                        "sketch": "Draw a large apex crown: 'Governor-General of India (Bentinck)'. Show 2 crossed-out pens below: 'Bombay & Madras (Lawmaking Stripped)'. Add side box: 'Law Member (Macaulay) & First Law Commission'. Label: 'Charter Act 1833'.",
                                        "image_prompt": "Editorial vintage engraving of Lord William Bentinck and Lord Macaulay drafting the 1833 legislative centralization enactments, strictly zero text.",
                                        "models": {
                                                "m3": "Charter Act of 1833: Saint Helena Act which made Governor-General of Bengal the Governor-General of India (Lord William Bentinck), centralized all legislative powers, and liquidated Company commercial functions.",
                                                "m5": "Constitutional significance of Charter Act 1833: (1) Apex Centralization: Governor-General of Bengal designated Governor-General of India; (2) Legislative Monopoly: Subordinated Bombay and Madras completely, stripping them of legislative powers; (3) Commercial Sunset: Liquidated tea and China monopolies, converting EIC into administrative trustee; (4) Law Member: Added Macaulay as fourth member for law-making; (5) Codification: Appointed First Law Commission; (6) Section 87: First statutory non-discrimination declaration.",
                                                "m11": "Explain how the Charter Act of 1833 completed the legislative, administrative, and financial centralization of British India. Analyze Section 87 and the role of the First Law Commission."
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.2.6",
                                                        "title": "Subtopic 2.6: Charter Act of 1833: Apex Centralization & First Law Commission",
                                                        "why": "Industrial Revolution peak, utilitarian philosophy (Bentham, Macaulay), demand to codify laws and eliminate commercial relics.",
                                                        "how": "Elevated Governor-General of Bengal to Governor-General of India (William Bentinck). Vested exclusive legislative power for all British India in GG in Council, completely stripping Bombay and Madras of lawmaking powers. Liquidated all remaining commercial activities; Company became purely administrative agent holding territory 'in trust for His Majesty'. Added Law Member (Macaulay) to Council. Constituted First Law Commission (1834). Section 87 declared non-discrimination in public employment.",
                                                        "outcome": "Complete legislative and financial centralization of the Indian subcontinent.",
                                                        "trap": "Section 87 was a statutory declaration, but open competition for civil services was blocked by Court of Directors and only implemented in 1853.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 2: The Company Rule & Statutory Centralization (1773 to 1858)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 2.6: Charter Act of 1833: Apex Centralization & First Law Commission"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (All-India Centralization Tree)",
                                                                        "desc": "GG of India Bentinck -> Bombay/Madras Lawmaking Extinguished -> All-India Acts."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Codification Matrix)",
                                                                        "desc": "Macaulay Law Member -> First Law Commission 1834 -> Indian Penal Code."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Section 87 Banner)",
                                                                        "desc": "No Disability in Employment by Religion, Race, Descent, or Place of Birth."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Charter Act of 1833: Saint Helena Act which made Governor-General of Bengal the Governor-General of India (Lord William Bentinck), centralized all legislative powers, and liquidated Company commercial functions.",
                                                                "m5": "Constitutional significance of Charter Act 1833: (1) Apex Centralization: Governor-General of Bengal designated Governor-General of India; (2) Legislative Monopoly: Subordinated Bombay and Madras completely, stripping them of legislative powers; (3) Commercial Sunset: Liquidated tea and China monopolies, converting EIC into administrative trustee; (4) Law Member: Added Macaulay as fourth member for law-making; (5) Codification: Appointed First Law Commission; (6) Section 87: First statutory non-discrimination declaration.",
                                                                "m11": "Explain how the Charter Act of 1833 completed the legislative, administrative, and financial centralization of British India. Analyze Section 87 and the role of the First Law Commission."
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 2.6: Charter Act of 1833: Apex Centralization & First Law Commission</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Industrial Revolution peak, utilitarian philosophy (Bentham, Macaulay), demand to codify laws and eliminate commercial relics.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Elevated Governor-General of Bengal to Governor-General of India (William Bentinck). Vested exclusive legislative power for all British India in GG in Council, completely stripping Bombay and Madras of lawmaking powers. Liquidated all remaining commercial activities; Company became purely administrative agent holding territory 'in trust for His Majesty'. Added Law Member (Macaulay) to Council. Constituted First Law Commission (1834). Section 87 declared non-discrimination in public employment.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Complete legislative and financial centralization of the Indian subcontinent.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 2.6: Charter Act of 1833: Apex Centralization & First Law Commission displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Industrial Revolution peak, utilitarian philosophy (Bentham,...",
                                                                                "Step 2: Draw middle legal block: Elevated Governor-General of Bengal to Governor-General of I...",
                                                                                "Step 3: Draw outcome box on right: Complete legislative and financial centralization of the Ind..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 2.6: Charter Act of 1833: Apex Centralization & First Law Commission",
                                                                        "prompt": "Editorial vintage engraving of Lord William Bentinck and Lord Macaulay drafting the 1833 legislative centralization enactments, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.2.7",
                                        "title": "Subtopic 2.7: Charter Act of 1853: Executive-Legislative Bifurcation & Mini-Parliament",
                                        "trigger": "Indian demand for representation and separation of executive from legislative functions; British demand to end Company patronage.",
                                        "mechanism": "Separated legislative and executive functions of GG's Council for the first time. Created 12-member Indian (Central) Legislative Council ('Mini-Parliament') with 6 additional legislative councillors. Introduced local representation: 4 members appointed by local governments of Madras, Bombay, Bengal, and Agra. Threw open Covenanted Civil Services to open competitive examination (Macaulay Committee of 1854). Allowed Company to govern 'in trust' without fixed 20-year charter renewal.",
                                        "outcome": "Embryonic birth of a distinct legislative body with parliamentary debate procedures; notice that Company rule was nearing termination.",
                                        "exam_trap": "The 6 legislative councillors were British officials, NOT elected Indian citizens.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Mini-Parliament Architecture)",
                                                        "desc": "12-Member Central Legislative Council with 4 Local Representatives."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Open Merit Civil Service Stepper)",
                                                        "desc": "Macaulay Committee 1854 -> Covenanted Civil Service Open Competition."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Indefinite Tenure Notice Matrix)",
                                                        "desc": "Holding Territory 'in trust' until Parliament otherwise determines."
                                                }
                                        ],
                                        "svg_spec": "SVG Flowchart of 1853 Legislative Bifurcation (viewBox 0 0 1000 600)",
                                        "sketch": "Draw Council splitting into 2 branches: Left 'Executive Council (6 members)', Right 'Legislative Council (+6 additional members including 4 local reps: Madras, Bombay, Bengal, Agra)'. Bottom: 'Macaulay Open Competition 1854'. Label: 'Charter Act 1853'.",
                                        "image_prompt": "Editorial vintage engraving showing the 12-member Indian Legislative Council in parliamentary debate session in Calcutta in 1853, strictly zero text.",
                                        "models": {
                                                "m3": "Charter Act of 1853: Last Charter Act which bifurcated executive and legislative functions of Governor-General's Council, created 12-member Mini-Parliament, and introduced open competition for civil services.",
                                                "m5": "Salient features of Charter Act 1853: (1) Functional Bifurcation: Separated executive and legislative functions for first time; (2) Mini-Parliament: Created 12-member Legislative Council following British parliamentary procedure; (3) Local Representation: Included 4 members from Madras, Bombay, Bengal, and Agra; (4) Open Merit: Introduced open competitive examination for Civil Services (Macaulay Committee 1854); (5) Indefinite Tenure: Did not renew charter for 20 years, signalling imminent Crown takeover.",
                                                "m11": "Critically analyze the Charter Act of 1853 as the embryonic origin of India's parliamentary machinery and merit-based civil services."
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.2.7",
                                                        "title": "Subtopic 2.7: Charter Act of 1853: Executive-Legislative Bifurcation & Mini-Parliament",
                                                        "why": "Indian demand for representation and separation of executive from legislative functions; British demand to end Company patronage.",
                                                        "how": "Separated legislative and executive functions of GG's Council for the first time. Created 12-member Indian (Central) Legislative Council ('Mini-Parliament') with 6 additional legislative councillors. Introduced local representation: 4 members appointed by local governments of Madras, Bombay, Bengal, and Agra. Threw open Covenanted Civil Services to open competitive examination (Macaulay Committee of 1854). Allowed Company to govern 'in trust' without fixed 20-year charter renewal.",
                                                        "outcome": "Embryonic birth of a distinct legislative body with parliamentary debate procedures; notice that Company rule was nearing termination.",
                                                        "trap": "The 6 legislative councillors were British officials, NOT elected Indian citizens.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 2: The Company Rule & Statutory Centralization (1773 to 1858)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 2.7: Charter Act of 1853: Executive-Legislative Bifurcation & Mini-Parliament"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Mini-Parliament Architecture)",
                                                                        "desc": "12-Member Central Legislative Council with 4 Local Representatives."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Open Merit Civil Service Stepper)",
                                                                        "desc": "Macaulay Committee 1854 -> Covenanted Civil Service Open Competition."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Indefinite Tenure Notice Matrix)",
                                                                        "desc": "Holding Territory 'in trust' until Parliament otherwise determines."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Charter Act of 1853: Last Charter Act which bifurcated executive and legislative functions of Governor-General's Council, created 12-member Mini-Parliament, and introduced open competition for civil services.",
                                                                "m5": "Salient features of Charter Act 1853: (1) Functional Bifurcation: Separated executive and legislative functions for first time; (2) Mini-Parliament: Created 12-member Legislative Council following British parliamentary procedure; (3) Local Representation: Included 4 members from Madras, Bombay, Bengal, and Agra; (4) Open Merit: Introduced open competitive examination for Civil Services (Macaulay Committee 1854); (5) Indefinite Tenure: Did not renew charter for 20 years, signalling imminent Crown takeover.",
                                                                "m11": "Critically analyze the Charter Act of 1853 as the embryonic origin of India's parliamentary machinery and merit-based civil services."
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 2.7: Charter Act of 1853: Executive-Legislative Bifurcation & Mini-Parliament</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Indian demand for representation and separation of executive from legislative functions; British demand to end Company patronage.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Separated legislative and executive functions of GG's Council for the first time. Created 12-member Indian (Central) Legislative Council ('Mini-Parliament') with 6 additional legislative councillors. Introduced local representation: 4 members appointed by local governments of Madras, Bombay, Bengal, and Agra. Threw open Covenanted Civil Services to open competitive examination (Macaulay Committee of 1854). Allowed Company to govern 'in trust' without fixed 20-year charter renewal.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Embryonic birth of a distinct legislative body with parliamentary debate procedures; notice that Company rule was nearing termination.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 2.7: Charter Act of 1853: Executive-Legislative Bifurcation & Mini-Parliament displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Indian demand for representation and separation of executive...",
                                                                                "Step 2: Draw middle legal block: Separated legislative and executive functions of GG's Counci...",
                                                                                "Step 3: Draw outcome box on right: Embryonic birth of a distinct legislative body with parliame..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 2.7: Charter Act of 1853: Executive-Legislative Bifurcation & Mini-Parliament",
                                                                        "prompt": "Editorial vintage engraving showing the 12-member Indian Legislative Council in parliamentary debate session in Calcutta in 1853, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                }
                        ]
                },
                {
                        "topic_id": "01.3",
                        "namespace": "legacy_whole_syllabus_overview",
                        "namespace_note": "Legacy lineage overview across chapter boundaries; not a canonical chapter decomposition.",
                        "title": "Topic 3: The Crown Rule & Representative Evolution (1858 to 1947)",
                        "scope": "From post-1857 imperial restructuring to the Indian Independence Act 1947.",
                        "statutes": "GOI Act 1858, Indian Councils Acts 1861, 1892, 1909, GOI Act 1919, GOI Act 1935, Indian Independence Act 1947",
                        "visual_planning": {
                                "svg_topic": {
                                        "title": "Topic 3 Ladder: Representative & Devolution Arc (1858-1947)",
                                        "layout": "Ascending Ladder",
                                        "accessible_twin": "1858 (Crown Despotism) -> 1861 (Portfolio & Nominated Indians) -> 1892 (Indirect Election) -> 1909 (Communal Electorates) -> 1919 (Dyarchy) -> 1935 (Provincial Autonomy) -> 1947 (Independence)."
                                },
                                "scene_plate": {
                                        "title": "1932 Poona Pact Negotiation",
                                        "prompt": "Historical political cartoon engraving in vintage editorial style showing Dr. B.R. Ambedkar and Mahatma Gandhi negotiating joint electorate reservations under a neem tree in Yerwada Jail, strictly zero text.",
                                        "student_guide": [
                                                "Notice the tense legal drafting.",
                                                "Observe the representatives of various communities.",
                                                "Examine the inkpot and agreement documents."
                                        ]
                                }
                        },
                        "subtopics": [
                                {
                                        "subtopic_id": "01.3.1",
                                        "title": "Subtopic 3.1: Government of India Act 1858 & Queen Victoria's Proclamation",
                                        "trigger": "Revolt of 1857 (First War of Independence), collapse of Company legitimacy, and demand for direct imperial governance.",
                                        "mechanism": "Transferred government, territories, and revenues of India from EIC to British Crown. Liquidated Court of Directors and Board of Control, ending 1784 Double Government. Created office of Secretary of State for India (Cabinet Minister responsible to British Parliament), assisted by 15-member Council of India. Redesignated Governor-General as Viceroy of India (Lord Canning) as direct Crown representative. Queen Victoria's Proclamation (1 Nov 1858) promised religious non-intervention and respect for treaty rights of Princely States.",
                                        "outcome": "Direct bureaucratic despotism from Whitehall; termination of Company charter.",
                                        "exam_trap": "1858 Act altered apex supervising machinery in London, but left internal administrative machinery in India largely unchanged.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Imperial Sovereignty Tree)",
                                                        "desc": "Crown at Apex -> Secretary of State & 15-Member Council -> Viceroy of India."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Liquidation Matrix)",
                                                        "desc": "Board of Control & Court of Directors Abolished -> Double Government Liquidated."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Queen's Proclamation Analysis)",
                                                        "desc": "Religious Neutrality, Princely State Treaties, Public Employment Promises."
                                                }
                                        ],
                                        "svg_spec": "SVG Hierarchy Tree of 1858 Imperial Administration (viewBox 0 0 1000 600)",
                                        "sketch": "Draw apex: 'British Crown'. Arrow down to: 'Secretary of State for India + 15-Member Council in London'. Arrow down to: 'Viceroy & Governor-General of India (Canning)'. Stamped across: 'EIC Liquidated'. Label: 'GOI Act 1858'.",
                                        "image_prompt": "Editorial vintage engraving of Lord Canning reading Queen Victoria's Proclamation at the Allahabad Durbar on 1 November 1858, strictly zero text.",
                                        "models": {
                                                "m3": "Government of India Act 1858: Act for the Better Government of India transferring sovereignty from East India Company to British Crown, creating Secretary of State and designating Governor-General as Viceroy.",
                                                "m5": "Constitutional changes introduced by the Government of India Act 1858: (1) Crown Sovereignty: Transferred rule from East India Company to British Crown; (2) Liquidation of Double Government: Abolished Board of Control and Court of Directors; (3) Secretary of State: Created Cabinet Minister assisted by 15-member Council of India; (4) Viceroy Title: Governor-General became Viceroy (Lord Canning first Viceroy); (5) Queen's Proclamation: Promised religious neutrality and integrity of Princely States.",
                                                "m11": "Critically examine the Government of India Act 1858 and the Queen's Proclamation. Did it introduce a new constitutional era or merely formalize administrative imperialism?"
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.3.1",
                                                        "title": "Subtopic 3.1: Government of India Act 1858 & Queen Victoria's Proclamation",
                                                        "why": "Revolt of 1857 (First War of Independence), collapse of Company legitimacy, and demand for direct imperial governance.",
                                                        "how": "Transferred government, territories, and revenues of India from EIC to British Crown. Liquidated Court of Directors and Board of Control, ending 1784 Double Government. Created office of Secretary of State for India (Cabinet Minister responsible to British Parliament), assisted by 15-member Council of India. Redesignated Governor-General as Viceroy of India (Lord Canning) as direct Crown representative. Queen Victoria's Proclamation (1 Nov 1858) promised religious non-intervention and respect for treaty rights of Princely States.",
                                                        "outcome": "Direct bureaucratic despotism from Whitehall; termination of Company charter.",
                                                        "trap": "1858 Act altered apex supervising machinery in London, but left internal administrative machinery in India largely unchanged.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 3: The Crown Rule & Representative Evolution (1858 to 1947)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 3.1: Government of India Act 1858 & Queen Victoria's Proclamation"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Imperial Sovereignty Tree)",
                                                                        "desc": "Crown at Apex -> Secretary of State & 15-Member Council -> Viceroy of India."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Liquidation Matrix)",
                                                                        "desc": "Board of Control & Court of Directors Abolished -> Double Government Liquidated."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Queen's Proclamation Analysis)",
                                                                        "desc": "Religious Neutrality, Princely State Treaties, Public Employment Promises."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Government of India Act 1858: Act for the Better Government of India transferring sovereignty from East India Company to British Crown, creating Secretary of State and designating Governor-General as Viceroy.",
                                                                "m5": "Constitutional changes introduced by the Government of India Act 1858: (1) Crown Sovereignty: Transferred rule from East India Company to British Crown; (2) Liquidation of Double Government: Abolished Board of Control and Court of Directors; (3) Secretary of State: Created Cabinet Minister assisted by 15-member Council of India; (4) Viceroy Title: Governor-General became Viceroy (Lord Canning first Viceroy); (5) Queen's Proclamation: Promised religious neutrality and integrity of Princely States.",
                                                                "m11": "Critically examine the Government of India Act 1858 and the Queen's Proclamation. Did it introduce a new constitutional era or merely formalize administrative imperialism?"
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 3.1: Government of India Act 1858 & Queen Victoria's Proclamation</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Revolt of 1857 (First War of Independence), collapse of Company legitimacy, and demand for direct imperial governance.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Transferred government, territories, and revenues of India from EIC to British Crown. Liquidated Court of Directors and Board of Control, ending 1784 Double Government. Created office of Secretary of State for India (Cabinet Minister responsible to British Parliament), assisted by 15-member Council of India. Redesignated Governor-General as Viceroy of India (Lord Canning) as direct Crown representative. Queen Victoria's Proclamation (1 Nov 1858) promised religious non-intervention and respect for treaty rights of Princely States.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Direct bureaucratic despotism from Whitehall; termination of Company charter.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 3.1: Government of India Act 1858 & Queen Victoria's Proclamation displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Revolt of 1857 (First War of Independence), collapse of Comp...",
                                                                                "Step 2: Draw middle legal block: Transferred government, territories, and revenues of India f...",
                                                                                "Step 3: Draw outcome box on right: Direct bureaucratic despotism from Whitehall; termination of..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 3.1: Government of India Act 1858 & Queen Victoria's Proclamation",
                                                                        "prompt": "Editorial vintage engraving of Lord Canning reading Queen Victoria's Proclamation at the Allahabad Durbar on 1 November 1858, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.3.2",
                                        "title": "Subtopic 3.2: Indian Councils Act of 1861: Portfolio System & Legislative Devolution",
                                        "trigger": "Realization after 1857 that British administration could not govern safely without consulting Indian opinion.",
                                        "mechanism": "Viceroy Canning formalized Portfolio System (statutory basis for modern Cabinet system / Article 77). Added non-official members (6 to 12) to Viceroy's Council for legislation; Canning nominated 3 Indians (Raja of Benaras, Maharaja of Patiala, Sir Dinkar Rao). Commenced legislative decentralization by restoring lawmaking powers to Bombay and Madras Presidencies. Empowered Viceroy to issue Ordinances in emergencies without council concurrence, valid for 6 months (ancestor of Article 123).",
                                        "outcome": "Beginning of representative institutions and decentralization arc.",
                                        "exam_trap": "Non-official members had no deliberative power; could not discuss finance, question the executive, or initiate legislation without prior sanction.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Portfolio System Flowchart)",
                                                        "desc": "Canning Formalization -> Departmental Governance -> Modern Article 77 Cabinet Rules."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Devolution Pendulum)",
                                                        "desc": "1833 Centralization Reversed -> Bombay and Madras Lawmaking Restored."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Ordinance Power Tree)",
                                                        "desc": "Section 23 Emergency Ordinance (6 months) -> Ancestor of Article 123."
                                                }
                                        ],
                                        "svg_spec": "SVG Devolution Diagram for 1861 (viewBox 0 0 1000 600)",
                                        "sketch": "Draw 3 pillar boxes: [1. Portfolio System (Art 77)] | [2. Ordinance Power (Art 123)] | [3. Legislative Devolution (Madras & Bombay restored)]. Top: 'Indian Councils Act 1861'.",
                                        "image_prompt": "Editorial vintage engraving showing Lord Canning with the first three nominated Indian council members in 1862, strictly zero text.",
                                        "models": {
                                                "m3": "Indian Councils Act of 1861: Landmark legislation initiating representative institutions, formalizing Canning's Portfolio System, restoring legislative powers to Bombay and Madras, and creating Ordinance power.",
                                                "m5": "Key provisions of the Indian Councils Act of 1861: (1) Portfolio System: Statutory recognition of ministerial portfolio system; (2) Indian Representation: Nominated non-official Indians to Council (Raja of Benaras, Maharaja of Patiala, Sir Dinkar Rao); (3) Legislative Devolution: Restored lawmaking powers to Bombay and Madras Presidencies; (4) Ordinance Power: Empowered Viceroy to promulgate 6-month emergency ordinances (Section 23); (5) New Councils: Created legislative councils for Bengal (1862), NWFP (1886), Punjab (1897).",
                                                "m11": "Assess the Indian Councils Act of 1861 as the dual origin of the Cabinet portfolio system and legislative decentralization in India."
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.3.2",
                                                        "title": "Subtopic 3.2: Indian Councils Act of 1861: Portfolio System & Legislative Devolution",
                                                        "why": "Realization after 1857 that British administration could not govern safely without consulting Indian opinion.",
                                                        "how": "Viceroy Canning formalized Portfolio System (statutory basis for modern Cabinet system / Article 77). Added non-official members (6 to 12) to Viceroy's Council for legislation; Canning nominated 3 Indians (Raja of Benaras, Maharaja of Patiala, Sir Dinkar Rao). Commenced legislative decentralization by restoring lawmaking powers to Bombay and Madras Presidencies. Empowered Viceroy to issue Ordinances in emergencies without council concurrence, valid for 6 months (ancestor of Article 123).",
                                                        "outcome": "Beginning of representative institutions and decentralization arc.",
                                                        "trap": "Non-official members had no deliberative power; could not discuss finance, question the executive, or initiate legislation without prior sanction.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 3: The Crown Rule & Representative Evolution (1858 to 1947)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 3.2: Indian Councils Act of 1861: Portfolio System & Legislative Devolution"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Portfolio System Flowchart)",
                                                                        "desc": "Canning Formalization -> Departmental Governance -> Modern Article 77 Cabinet Rules."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Devolution Pendulum)",
                                                                        "desc": "1833 Centralization Reversed -> Bombay and Madras Lawmaking Restored."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Ordinance Power Tree)",
                                                                        "desc": "Section 23 Emergency Ordinance (6 months) -> Ancestor of Article 123."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Indian Councils Act of 1861: Landmark legislation initiating representative institutions, formalizing Canning's Portfolio System, restoring legislative powers to Bombay and Madras, and creating Ordinance power.",
                                                                "m5": "Key provisions of the Indian Councils Act of 1861: (1) Portfolio System: Statutory recognition of ministerial portfolio system; (2) Indian Representation: Nominated non-official Indians to Council (Raja of Benaras, Maharaja of Patiala, Sir Dinkar Rao); (3) Legislative Devolution: Restored lawmaking powers to Bombay and Madras Presidencies; (4) Ordinance Power: Empowered Viceroy to promulgate 6-month emergency ordinances (Section 23); (5) New Councils: Created legislative councils for Bengal (1862), NWFP (1886), Punjab (1897).",
                                                                "m11": "Assess the Indian Councils Act of 1861 as the dual origin of the Cabinet portfolio system and legislative decentralization in India."
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 3.2: Indian Councils Act of 1861: Portfolio System & Legislative Devolution</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Realization after 1857 that British administration could not govern safely without consulting Indian opinion.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Viceroy Canning formalized Portfolio System (statutory basis for modern Cabinet system / Article 77). Added non-official members (6 to 12) to Viceroy's Council for legislation; Canning nominated 3 Indians (Raja of Benaras, Maharaja of Patiala, Sir Dinkar Rao). Commenced legislative decentralization by restoring lawmaking powers to Bombay and Madras Presidencies. Empowered Viceroy to issue Ordinances in emergencies without council concurrence, valid for 6 months (ancestor of Article 123).</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Beginning of representative institutions and decentralization arc.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 3.2: Indian Councils Act of 1861: Portfolio System & Legislative Devolution displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Realization after 1857 that British administration could not...",
                                                                                "Step 2: Draw middle legal block: Viceroy Canning formalized Portfolio System (statutory basis...",
                                                                                "Step 3: Draw outcome box on right: Beginning of representative institutions and decentralizatio..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 3.2: Indian Councils Act of 1861: Portfolio System & Legislative Devolution",
                                                                        "prompt": "Editorial vintage engraving showing Lord Canning with the first three nominated Indian council members in 1862, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.3.3",
                                        "title": "Subtopic 3.3: Indian Councils Act of 1892: Indirect Elections & Budget Questioning",
                                        "trigger": "Establishment of Indian National Congress (1885) demanding council expansion, budget scrutiny, and elective representation.",
                                        "mechanism": "Increased non-official members in Central and Provincial Councils. Introduced indirect election principle: non-official seats filled on recommendation of universities, district boards, municipalities, and chambers of commerce (word 'election' omitted from statute). Granted right to discuss annual financial statement (budget) and address questions to executive with 6 days prior notice.",
                                        "outcome": "First crack in executive fiscal secrecy; parliamentary questioning entered statute.",
                                        "exam_trap": "Members could NOT vote on budget, could NOT move amendments, and could NOT ask supplementary questions.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Fiscal Scrutiny Ladder)",
                                                        "desc": "1861 (No Budget Role) -> 1892 (Discuss & Question) -> 1909 (Supplementaries) -> 1919 (Vote on Demands)."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Indirect Representation Matrix)",
                                                        "desc": "Universities, Municipalities, District Boards, Chambers of Commerce nominating members."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Nationalist Demand vs Concession Balance)",
                                                        "desc": "Congress Demands vs Imperial Concessions."
                                                }
                                        ],
                                        "svg_spec": "SVG Ladder of Fiscal Scrutiny (viewBox 0 0 1000 600)",
                                        "sketch": "Draw 2 ascending stairs: Stair 1 'Discuss Budget (No Voting)'. Stair 2 'Ask Questions (6 Days Notice, No Supplementaries)'. Base: 'Indirect Election via Municipalities'. Label: 'Indian Councils Act 1892'.",
                                        "image_prompt": "Editorial vintage engraving of Indian nationalist legislators discussing the colonial budget in the imperial council chamber in 1893, strictly zero text.",
                                        "models": {
                                                "m3": "Indian Councils Act of 1892: Statute expanding legislative councils, introducing indirect election on recommendation of local bodies, and granting members the right to discuss the budget and ask questions.",
                                                "m5": "Significance of the Indian Councils Act of 1892: (1) Council Expansion: Increased non-official members in central and provincial councils; (2) Elective Principle: Indirect election introduced via recommendations of district boards, municipalities, universities; (3) Financial Scrutiny: Empowered members to discuss annual budget; (4) Questioning: Permitted asking questions on public interest with 6 days notice; (5) Limitations: No voting on budget, no amendments, no supplementary questions.",
                                                "m11": "Analyze the Indian Councils Act of 1892 as an institutional response to early nationalist demands. How did it advance legislative control over the executive?"
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.3.3",
                                                        "title": "Subtopic 3.3: Indian Councils Act of 1892: Indirect Elections & Budget Questioning",
                                                        "why": "Establishment of Indian National Congress (1885) demanding council expansion, budget scrutiny, and elective representation.",
                                                        "how": "Increased non-official members in Central and Provincial Councils. Introduced indirect election principle: non-official seats filled on recommendation of universities, district boards, municipalities, and chambers of commerce (word 'election' omitted from statute). Granted right to discuss annual financial statement (budget) and address questions to executive with 6 days prior notice.",
                                                        "outcome": "First crack in executive fiscal secrecy; parliamentary questioning entered statute.",
                                                        "trap": "Members could NOT vote on budget, could NOT move amendments, and could NOT ask supplementary questions.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 3: The Crown Rule & Representative Evolution (1858 to 1947)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 3.3: Indian Councils Act of 1892: Indirect Elections & Budget Questioning"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Fiscal Scrutiny Ladder)",
                                                                        "desc": "1861 (No Budget Role) -> 1892 (Discuss & Question) -> 1909 (Supplementaries) -> 1919 (Vote on Demands)."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Indirect Representation Matrix)",
                                                                        "desc": "Universities, Municipalities, District Boards, Chambers of Commerce nominating members."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Nationalist Demand vs Concession Balance)",
                                                                        "desc": "Congress Demands vs Imperial Concessions."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Indian Councils Act of 1892: Statute expanding legislative councils, introducing indirect election on recommendation of local bodies, and granting members the right to discuss the budget and ask questions.",
                                                                "m5": "Significance of the Indian Councils Act of 1892: (1) Council Expansion: Increased non-official members in central and provincial councils; (2) Elective Principle: Indirect election introduced via recommendations of district boards, municipalities, universities; (3) Financial Scrutiny: Empowered members to discuss annual budget; (4) Questioning: Permitted asking questions on public interest with 6 days notice; (5) Limitations: No voting on budget, no amendments, no supplementary questions.",
                                                                "m11": "Analyze the Indian Councils Act of 1892 as an institutional response to early nationalist demands. How did it advance legislative control over the executive?"
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 3.3: Indian Councils Act of 1892: Indirect Elections & Budget Questioning</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Establishment of Indian National Congress (1885) demanding council expansion, budget scrutiny, and elective representation.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Increased non-official members in Central and Provincial Councils. Introduced indirect election principle: non-official seats filled on recommendation of universities, district boards, municipalities, and chambers of commerce (word 'election' omitted from statute). Granted right to discuss annual financial statement (budget) and address questions to executive with 6 days prior notice.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">First crack in executive fiscal secrecy; parliamentary questioning entered statute.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 3.3: Indian Councils Act of 1892: Indirect Elections & Budget Questioning displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Establishment of Indian National Congress (1885) demanding c...",
                                                                                "Step 2: Draw middle legal block: Increased non-official members in Central and Provincial Cou...",
                                                                                "Step 3: Draw outcome box on right: First crack in executive fiscal secrecy; parliamentary quest..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 3.3: Indian Councils Act of 1892: Indirect Elections & Budget Questioning",
                                                                        "prompt": "Editorial vintage engraving of Indian nationalist legislators discussing the colonial budget in the imperial council chamber in 1893, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.3.4",
                                        "title": "Subtopic 3.4: Indian Councils Act of 1909 (Morley-Minto Reforms) & Separate Electorates",
                                        "trigger": "Swadeshi movement (1905), Simla Deputation (1906), and imperial strategy to split moderates from extremists and create a communal counterpoise.",
                                        "mechanism": "Expanded Central Council from 16 to 60 members; retained official majority at Centre, but allowed non-official majority in provinces. Expanded council powers: members could ask supplementary questions, move resolutions on budget and matters of public interest. Admitted first Indian to Viceroy's Executive Council: Satyendra Prasanna Sinha (appointed Law Member). Introduced Separate Electorates for Muslims (statutory institutionalization of communal representation; Lord Minto called 'Father of Communal Electorate').",
                                        "outcome": "Codified communal divide-and-rule into constitutional architecture, sowing the statutory seeds of partition.",
                                        "exam_trap": "Non-official majority in provinces did not mean elected majority; non-officials included government-nominated non-officials who backed the Raj.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Communal Electorate Poison Tree)",
                                                        "desc": "1906 Simla Deputation -> Minto Concession -> Separate Electorates -> 1947 Partition."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Council Enlargement & Powers Matrix)",
                                                        "desc": "Central Council 16 to 60, Supplementary Questions, Budget Resolutions."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Executive Council Breakthrough)",
                                                        "desc": "Satyendra Prasanna Sinha First Indian Law Member."
                                                }
                                        ],
                                        "svg_spec": "SVG Matrix of Morley-Minto Reforms (viewBox 0 0 1000 600)",
                                        "sketch": "Draw a large poisonous tree labeled 'Separate Electorate (1909)'. Show 2 branches: Left 'SP Sinha enters Executive Council', Right 'Supplementary Questions & Budget Resolutions allowed'. Label: 'Morley-Minto Act 1909'.",
                                        "image_prompt": "Editorial vintage engraving showing the 1906 Simla Deputation meeting Lord Minto leading to the 1909 Morley-Minto Act, strictly zero text.",
                                        "models": {
                                                "m3": "Indian Councils Act of 1909 (Morley-Minto Reforms): Legislation expanding councils, admitting SP Sinha to Viceroy's Council, and introducing separate electorates for Muslims.",
                                                "m5": "Key provisions and impact of Morley-Minto Reforms 1909: (1) Council Expansion: Central Council increased from 16 to 60 members; (2) Deliberative Powers: Permitted supplementary questions and resolutions on budget; (3) Executive Inclusion: Satyendra Prasanna Sinha appointed first Indian member of Viceroy's Executive Council; (4) Separate Electorate: Introduced separate communal electorates for Muslims; (5) Critical Evaluation: Sowed seeds of communal discord and partition.",
                                                "m11": "Critically analyze the Indian Councils Act of 1909. How did the introduction of separate electorates transform Indian constitutional and political history?"
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.3.4",
                                                        "title": "Subtopic 3.4: Indian Councils Act of 1909 (Morley-Minto Reforms) & Separate Electorates",
                                                        "why": "Swadeshi movement (1905), Simla Deputation (1906), and imperial strategy to split moderates from extremists and create a communal counterpoise.",
                                                        "how": "Expanded Central Council from 16 to 60 members; retained official majority at Centre, but allowed non-official majority in provinces. Expanded council powers: members could ask supplementary questions, move resolutions on budget and matters of public interest. Admitted first Indian to Viceroy's Executive Council: Satyendra Prasanna Sinha (appointed Law Member). Introduced Separate Electorates for Muslims (statutory institutionalization of communal representation; Lord Minto called 'Father of Communal Electorate').",
                                                        "outcome": "Codified communal divide-and-rule into constitutional architecture, sowing the statutory seeds of partition.",
                                                        "trap": "Non-official majority in provinces did not mean elected majority; non-officials included government-nominated non-officials who backed the Raj.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 3: The Crown Rule & Representative Evolution (1858 to 1947)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 3.4: Indian Councils Act of 1909 (Morley-Minto Reforms) & Separate Electorates"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Communal Electorate Poison Tree)",
                                                                        "desc": "1906 Simla Deputation -> Minto Concession -> Separate Electorates -> 1947 Partition."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Council Enlargement & Powers Matrix)",
                                                                        "desc": "Central Council 16 to 60, Supplementary Questions, Budget Resolutions."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Executive Council Breakthrough)",
                                                                        "desc": "Satyendra Prasanna Sinha First Indian Law Member."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Indian Councils Act of 1909 (Morley-Minto Reforms): Legislation expanding councils, admitting SP Sinha to Viceroy's Council, and introducing separate electorates for Muslims.",
                                                                "m5": "Key provisions and impact of Morley-Minto Reforms 1909: (1) Council Expansion: Central Council increased from 16 to 60 members; (2) Deliberative Powers: Permitted supplementary questions and resolutions on budget; (3) Executive Inclusion: Satyendra Prasanna Sinha appointed first Indian member of Viceroy's Executive Council; (4) Separate Electorate: Introduced separate communal electorates for Muslims; (5) Critical Evaluation: Sowed seeds of communal discord and partition.",
                                                                "m11": "Critically analyze the Indian Councils Act of 1909. How did the introduction of separate electorates transform Indian constitutional and political history?"
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 3.4: Indian Councils Act of 1909 (Morley-Minto Reforms) & Separate Electorates</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Swadeshi movement (1905), Simla Deputation (1906), and imperial strategy to split moderates from extremists and create a communal counterpoise.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Expanded Central Council from 16 to 60 members; retained official majority at Centre, but allowed non-official majority in provinces. Expanded council powers: members could ask supplementary questions, move resolutions on budget and matters of public interest. Admitted first Indian to Viceroy's Executive Council: Satyendra Prasanna Sinha (appointed Law Member). Introduced Separate Electorates for Muslims (statutory institutionalization of communal representation; Lord Minto called 'Father of Communal Electorate').</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Codified communal divide-and-rule into constitutional architecture, sowing the statutory seeds of partition.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 3.4: Indian Councils Act of 1909 (Morley-Minto Reforms) & Separate Electorates displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Swadeshi movement (1905), Simla Deputation (1906), and imper...",
                                                                                "Step 2: Draw middle legal block: Expanded Central Council from 16 to 60 members; retained off...",
                                                                                "Step 3: Draw outcome box on right: Codified communal divide-and-rule into constitutional archit..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 3.4: Indian Councils Act of 1909 (Morley-Minto Reforms) & Separate Electorates",
                                                                        "prompt": "Editorial vintage engraving showing the 1906 Simla Deputation meeting Lord Minto leading to the 1909 Morley-Minto Act, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.3.5",
                                        "title": "Subtopic 3.5: Government of India Act 1919 (Montagu-Chelmsford Reforms) & Provincial Dyarchy",
                                        "trigger": "World War I sacrifices, Lucknow Pact (1916), Home Rule League agitation, Montagu Declaration (20 Aug 1917), and Rowlatt Act / Jallianwala Bagh crisis (1919).",
                                        "mechanism": "Introduced Dyarchy in Provincial Governments: divided provincial subjects into 'Reserved' (police, justice, land revenue, finance under Governor and Executive Council without legislative responsibility) and 'Transferred' (education, health, local self-government under Governor on advice of Indian ministers responsible to council). Established Bicameral Legislature at Centre (Council of State with 60 members, Legislative Assembly with 140 members) with direct elections for majority of seats. Separated Provincial Budgets from Central Budget for the first time. Extended separate electorates to Sikhs, Indian Christians, Anglo-Indians, and Europeans. Provided for establishment of a Public Service Commission (Central PSC created in 1926 on Lee Commission recommendations). Mandated appointment of statutory commission after 10 years to review working of Act (Simon Commission).",
                                        "outcome": "Partial ministerial responsibility; dyarchy failed because ministers lacked fiscal control, driving demand for full provincial autonomy.",
                                        "exam_trap": "Dyarchy was introduced ONLY at Provincial level, NEVER at Centre under 1919 Act.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Provincial Dyarchy Swimlane)",
                                                        "desc": "Reserved Subjects (Police/Finance: Governor + Council) vs Transferred Subjects (Health/Education: Governor + Indian Ministers)."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Central Bicameralism Stepper)",
                                                        "desc": "Council of State 60 seats, Legislative Assembly 140 seats, Direct Elections."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Devolution & Budget Separation Matrix)",
                                                        "desc": "Provincial Budgets Separated, Public Service Commission Envisaged."
                                                }
                                        ],
                                        "svg_spec": "SVG Swimlane of 1919 Dyarchy (viewBox 0 0 1000 600)",
                                        "sketch": "Draw 2 horizontal swimlanes under 'Provincial Government': Top lane 'Reserved Subjects (Police, Finance, Justice: Governor + Bureaucracy)'. Bottom lane 'Transferred Subjects (Education, Health: Indian Ministers without funds)'. Label: 'Dyarchy under GOI Act 1919'.",
                                        "image_prompt": "Editorial vintage engraving showing the opening of the bicameral Central Legislative Assembly in Delhi in 1921 under the Montford reforms, strictly zero text.",
                                        "models": {
                                                "m3": "Government of India Act 1919 (Montford Reforms): Enactment introducing Dyarchy in provinces (Reserved vs Transferred subjects), bicameralism and direct elections at Centre, and separate provincial budgets.",
                                                "m5": "Structural features of Dyarchy under Government of India Act 1919: (1) Division of Subjects: Provincial subjects bifurcated into Reserved and Transferred; (2) Reserved Subjects: Police, law, justice, finance administered by Governor and Executive Council without legislative accountability; (3) Transferred Subjects: Education, local government, health administered by Governor with Indian Ministers; (4) Fatal Flaw: Ministers had responsibility without financial purse; (5) Failure of Dyarchy necessitated 1935 provincial autonomy.",
                                                "m11": "Explain the concept, structural mechanics, and causes of failure of Dyarchy under the Government of India Act 1919. How did its breakdown lead to the Government of India Act 1935?"
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.3.5",
                                                        "title": "Subtopic 3.5: Government of India Act 1919 (Montagu-Chelmsford Reforms) & Provincial Dyarchy",
                                                        "why": "World War I sacrifices, Lucknow Pact (1916), Home Rule League agitation, Montagu Declaration (20 Aug 1917), and Rowlatt Act / Jallianwala Bagh crisis (1919).",
                                                        "how": "Introduced Dyarchy in Provincial Governments: divided provincial subjects into 'Reserved' (police, justice, land revenue, finance under Governor and Executive Council without legislative responsibility) and 'Transferred' (education, health, local self-government under Governor on advice of Indian ministers responsible to council). Established Bicameral Legislature at Centre (Council of State with 60 members, Legislative Assembly with 140 members) with direct elections for majority of seats. Separated Provincial Budgets from Central Budget for the first time. Extended separate electorates to Sikhs, Indian Christians, Anglo-Indians, and Europeans. Provided for establishment of a Public Service Commission (Central PSC created in 1926 on Lee Commission recommendations). Mandated appointment of statutory commission after 10 years to review working of Act (Simon Commission).",
                                                        "outcome": "Partial ministerial responsibility; dyarchy failed because ministers lacked fiscal control, driving demand for full provincial autonomy.",
                                                        "trap": "Dyarchy was introduced ONLY at Provincial level, NEVER at Centre under 1919 Act.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 3: The Crown Rule & Representative Evolution (1858 to 1947)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 3.5: Government of India Act 1919 (Montagu-Chelmsford Reforms) & Provincial Dyarchy"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Provincial Dyarchy Swimlane)",
                                                                        "desc": "Reserved Subjects (Police/Finance: Governor + Council) vs Transferred Subjects (Health/Education: Governor + Indian Ministers)."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Central Bicameralism Stepper)",
                                                                        "desc": "Council of State 60 seats, Legislative Assembly 140 seats, Direct Elections."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Devolution & Budget Separation Matrix)",
                                                                        "desc": "Provincial Budgets Separated, Public Service Commission Envisaged."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Government of India Act 1919 (Montford Reforms): Enactment introducing Dyarchy in provinces (Reserved vs Transferred subjects), bicameralism and direct elections at Centre, and separate provincial budgets.",
                                                                "m5": "Structural features of Dyarchy under Government of India Act 1919: (1) Division of Subjects: Provincial subjects bifurcated into Reserved and Transferred; (2) Reserved Subjects: Police, law, justice, finance administered by Governor and Executive Council without legislative accountability; (3) Transferred Subjects: Education, local government, health administered by Governor with Indian Ministers; (4) Fatal Flaw: Ministers had responsibility without financial purse; (5) Failure of Dyarchy necessitated 1935 provincial autonomy.",
                                                                "m11": "Explain the concept, structural mechanics, and causes of failure of Dyarchy under the Government of India Act 1919. How did its breakdown lead to the Government of India Act 1935?"
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 3.5: Government of India Act 1919 (Montagu-Chelmsford Reforms) & Provincial Dyarchy</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">World War I sacrifices, Lucknow Pact (1916), Home Rule League agitation, Montagu Declaration (20 Aug 1917), and Rowlatt Act / Jallianwala Bagh crisis (1919).</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Introduced Dyarchy in Provincial Governments: divided provincial subjects into 'Reserved' (police, justice, land revenue, finance under Governor and Executive Council without legislative responsibility) and 'Transferred' (education, health, local self-government under Governor on advice of Indian ministers responsible to council). Established Bicameral Legislature at Centre (Council of State with 60 members, Legislative Assembly with 140 members) with direct elections for majority of seats. Separated Provincial Budgets from Central Budget for the first time. Extended separate electorates to Sikhs, Indian Christians, Anglo-Indians, and Europeans. Provided for establishment of a Public Service Commission (Central PSC created in 1926 on Lee Commission recommendations). Mandated appointment of statutory commission after 10 years to review working of Act (Simon Commission).</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Partial ministerial responsibility; dyarchy failed because ministers lacked fiscal control, driving demand for full provincial autonomy.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 3.5: Government of India Act 1919 (Montagu-Chelmsford Reforms) & Provincial Dyarchy displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: World War I sacrifices, Lucknow Pact (1916), Home Rule Leagu...",
                                                                                "Step 2: Draw middle legal block: Introduced Dyarchy in Provincial Governments: divided provin...",
                                                                                "Step 3: Draw outcome box on right: Partial ministerial responsibility; dyarchy failed because m..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 3.5: Government of India Act 1919 (Montagu-Chelmsford Reforms) & Provincial Dyarchy",
                                                                        "prompt": "Editorial vintage engraving showing the opening of the bicameral Central Legislative Assembly in Delhi in 1921 under the Montford reforms, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.3.6",
                                        "title": "Subtopic 3.6: The Inter-Act Catalyst Arc (1927-1934): Simon Commission, Nehru Report, & Poona Pact",
                                        "trigger": "All-white Simon Commission (1927) boycotted across India; Lord Birkenhead challenge leading to Motilal Nehru Report (1928); Civil Disobedience Movement (1930); Round Table Conferences (1930-1932); Ramsay MacDonald Communal Award (1932); Gandhi fast and Poona Pact with Dr. B.R. Ambedkar (1932).",
                                        "mechanism": "Poona Pact substituted separate electorates for Depressed Classes with reserved seats within general joint electorates (increased reserved seats from 71 to 147 in provincial legislatures).",
                                        "outcome": "Direct constitutional bridge from British divide-and-rule to modern reservation mechanism in Articles 330, 332, and 334.",
                                        "exam_trap": "Poona Pact was an agreement between Indian leaders, NOT a British statute, but its terms were accepted by British and codified into Government of India Act 1935.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Crisis to Statute Stepper)",
                                                        "desc": "Simon Boycott -> Nehru Report 1928 -> Salt March 1930 -> RTCs 1930-32 -> Poona Pact 1932 -> 1935 Act."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Poona Pact Compromise Matrix)",
                                                        "desc": "Communal Award (Separate Electorates) vs Gandhi Fast vs Ambedkar Agreement (Joint Electorates with Reserved Seats)."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Constitutional Blueprint Convergence)",
                                                        "desc": "Birkenhead Challenge -> Fundamental Rights in Nehru Report -> Transmission to 1950 Constitution."
                                                }
                                        ],
                                        "svg_spec": "SVG Timeline of Inter-Act Catalysts (viewBox 0 0 1000 600)",
                                        "sketch": "Draw a 5-step timeline: [1927 Simon Commission] -> [1928 Nehru Report: Fundamental Rights] -> [1930-32 Round Table Conferences] -> [1932 Poona Pact: Reserved Seats] -> [1935 GOI Act].",
                                        "image_prompt": "Editorial vintage engraving showing Dr. B.R. Ambedkar and Mahatma Gandhi signing the Poona Pact in Yerwada Jail courtyard in September 1932, strictly zero text.",
                                        "models": {
                                                "m3": "Poona Pact (1932): Agreement between Mahatma Gandhi and Dr. B.R. Ambedkar replacing separate electorates for Depressed Classes with reserved seats in joint electorates, later codified into 1935 Act.",
                                                "m5": "Constitutional significance of the Poona Pact 1932: (1) Rejection of Separate Electorates: Prevented communal fragmentation of Hindu society; (2) Increased Reserved Seats: Depressed Classes seats increased from 71 (Communal Award) to 147 in provincial councils; (3) Joint Electorates: Established principle of reservations within joint electorates; (4) Codification: Embodied in Government of India Act 1935; (5) Republic Ancestry: Direct ancestor of Articles 330, 332, and 334.",
                                                "m11": "Trace the constitutional debates from the Simon Commission (1927) and the Nehru Report (1928) to the Poona Pact (1932). How did these milestones shape the Government of India Act 1935?"
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.3.6",
                                                        "title": "Subtopic 3.6: The Inter-Act Catalyst Arc (1927-1934): Simon Commission, Nehru Report, & Poona Pact",
                                                        "why": "All-white Simon Commission (1927) boycotted across India; Lord Birkenhead challenge leading to Motilal Nehru Report (1928); Civil Disobedience Movement (1930); Round Table Conferences (1930-1932); Ramsay MacDonald Communal Award (1932); Gandhi fast and Poona Pact with Dr. B.R. Ambedkar (1932).",
                                                        "how": "Poona Pact substituted separate electorates for Depressed Classes with reserved seats within general joint electorates (increased reserved seats from 71 to 147 in provincial legislatures).",
                                                        "outcome": "Direct constitutional bridge from British divide-and-rule to modern reservation mechanism in Articles 330, 332, and 334.",
                                                        "trap": "Poona Pact was an agreement between Indian leaders, NOT a British statute, but its terms were accepted by British and codified into Government of India Act 1935.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 3: The Crown Rule & Representative Evolution (1858 to 1947)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 3.6: The Inter-Act Catalyst Arc (1927-1934): Simon Commission, Nehru Report, & Poona Pact"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Crisis to Statute Stepper)",
                                                                        "desc": "Simon Boycott -> Nehru Report 1928 -> Salt March 1930 -> RTCs 1930-32 -> Poona Pact 1932 -> 1935 Act."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Poona Pact Compromise Matrix)",
                                                                        "desc": "Communal Award (Separate Electorates) vs Gandhi Fast vs Ambedkar Agreement (Joint Electorates with Reserved Seats)."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Constitutional Blueprint Convergence)",
                                                                        "desc": "Birkenhead Challenge -> Fundamental Rights in Nehru Report -> Transmission to 1950 Constitution."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Poona Pact (1932): Agreement between Mahatma Gandhi and Dr. B.R. Ambedkar replacing separate electorates for Depressed Classes with reserved seats in joint electorates, later codified into 1935 Act.",
                                                                "m5": "Constitutional significance of the Poona Pact 1932: (1) Rejection of Separate Electorates: Prevented communal fragmentation of Hindu society; (2) Increased Reserved Seats: Depressed Classes seats increased from 71 (Communal Award) to 147 in provincial councils; (3) Joint Electorates: Established principle of reservations within joint electorates; (4) Codification: Embodied in Government of India Act 1935; (5) Republic Ancestry: Direct ancestor of Articles 330, 332, and 334.",
                                                                "m11": "Trace the constitutional debates from the Simon Commission (1927) and the Nehru Report (1928) to the Poona Pact (1932). How did these milestones shape the Government of India Act 1935?"
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 3.6: The Inter-Act Catalyst Arc (1927-1934): Simon Commission, Nehru Report, & Poona Pact</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">All-white Simon Commission (1927) boycotted across India; Lord Birkenhead challenge leading to Motilal Nehru Report (1928); Civil Disobedience Movement (1930); Round Table Conferences (1930-1932); Ramsay MacDonald Communal Award (1932); Gandhi fast and Poona Pact with Dr. B.R. Ambedkar (1932).</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Poona Pact substituted separate electorates for Depressed Classes with reserved seats within general joint electorates (increased reserved seats from 71 to 147 in provincial legislatures).</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Direct constitutional bridge from British divide-and-rule to modern reservation mechanism in Articles 330, 332, and 334.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 3.6: The Inter-Act Catalyst Arc (1927-1934): Simon Commission, Nehru Report, & Poona Pact displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: All-white Simon Commission (1927) boycotted across India; Lo...",
                                                                                "Step 2: Draw middle legal block: Poona Pact substituted separate electorates for Depressed Cl...",
                                                                                "Step 3: Draw outcome box on right: Direct constitutional bridge from British divide-and-rule to..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 3.6: The Inter-Act Catalyst Arc (1927-1934): Simon Commission, Nehru Report, & Poona Pact",
                                                                        "prompt": "Editorial vintage engraving showing Dr. B.R. Ambedkar and Mahatma Gandhi signing the Poona Pact in Yerwada Jail courtyard in September 1932, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.3.7",
                                        "title": "Subtopic 3.7: Government of India Act 1935: Provincial Autonomy, Three Lists, & Federal Court",
                                        "trigger": "Failure of dyarchy, recommendations of Simon Commission and Joint Select Committee, and need for institutional structure capable of absorbing princely states.",
                                        "mechanism": "Proposed All-India Federation comprising British Indian Provinces and Princely States (never came into effect because princely states refused to join). Abolished dyarchy in provinces and introduced Provincial Autonomy (ministers responsible to elected legislatures in all provincial portfolios). Introduced Dyarchy at Centre for federal subjects (never operated). Three-Fold Legislative Distribution: Federal List (59 items), Provincial List (54 items), Concurrent List (36 items). Residuary powers vested in Governor-General's personal discretion (Section 104). Established Federal Court of India (1937) with appellate and original jurisdiction. Established Reserve Bank of India (RBI 1935) to control currency and credit. Established Federal Public Service Commission and Provincial Public Service Commissions. Retained overriding emergency and discretionary powers for Governors (Section 93) and GG (Section 102).",
                                        "outcome": "The structural blueprint for 1950 Constitution of India (nearly 250 provisions adapted).",
                                        "exam_trap": "The federal portion of the 1935 Act never came into force; only the provincial autonomy portion operated from 1937 to 1939.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Three-Tier Federalism Architecture)",
                                                        "desc": "Proposed All-India Federation, Provincial Autonomy, Dyarchy at Centre."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Three Lists to Seventh Schedule Pipeline)",
                                                        "desc": "Federal 59 -> Union 97; Provincial 54 -> State 66; Concurrent 36 -> Concurrent 47."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Institutional Quadrilateral)",
                                                        "desc": "Federal Court 1937, Reserve Bank 1935, Federal PSC, Section 93 Emergency."
                                                }
                                        ],
                                        "svg_spec": "SVG Three Lists Pipeline Diagram (viewBox 0 0 1000 600)",
                                        "sketch": "Draw 3 parallel streams: [Federal List 59 -> Union List 97] | [Provincial List 54 -> State List 66] | [Concurrent List 36 -> Concurrent List 47]. Show Residuary box: 1935 in GG vs 1950 in Parliament (Art 248). Label: 'GOI Act 1935 to Seventh Schedule'.",
                                        "image_prompt": "Editorial vintage engraving showing the Federal Court of India inaugural session in Chamber of Princes in New Delhi in 1937, strictly zero text.",
                                        "models": {
                                                "m3": "Government of India Act 1935: Landmark imperial statute providing for an All-India Federation, Provincial Autonomy, three legislative lists, and establishing the Federal Court and Reserve Bank of India.",
                                                "m5": "Why is the Government of India Act 1935 called the structural blueprint of the 1950 Constitution? (1) Federal Architecture: Three-fold distribution of powers (Seventh Schedule); (2) Executive Machinery: Provincial Autonomy and Governor emergency powers (Article 356); (3) Judiciary: Federal Court transformed into Supreme Court (Article 124); (4) Administrative Organs: Federal and Provincial PSCs (Article 315) and CAG (Article 148); (5) Volume: Nearly 250 provisions adapted verbatim or with modifications.",
                                                "m11": "Critically analyze the Government of India Act 1935. To what extent did it determine the administrative, federal, and institutional architecture of the 1950 Constitution of India?"
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.3.7",
                                                        "title": "Subtopic 3.7: Government of India Act 1935: Provincial Autonomy, Three Lists, & Federal Court",
                                                        "why": "Failure of dyarchy, recommendations of Simon Commission and Joint Select Committee, and need for institutional structure capable of absorbing princely states.",
                                                        "how": "Proposed All-India Federation comprising British Indian Provinces and Princely States (never came into effect because princely states refused to join). Abolished dyarchy in provinces and introduced Provincial Autonomy (ministers responsible to elected legislatures in all provincial portfolios). Introduced Dyarchy at Centre for federal subjects (never operated). Three-Fold Legislative Distribution: Federal List (59 items), Provincial List (54 items), Concurrent List (36 items). Residuary powers vested in Governor-General's personal discretion (Section 104). Established Federal Court of India (1937) with appellate and original jurisdiction. Established Reserve Bank of India (RBI 1935) to control currency and credit. Established Federal Public Service Commission and Provincial Public Service Commissions. Retained overriding emergency and discretionary powers for Governors (Section 93) and GG (Section 102).",
                                                        "outcome": "The structural blueprint for 1950 Constitution of India (nearly 250 provisions adapted).",
                                                        "trap": "The federal portion of the 1935 Act never came into force; only the provincial autonomy portion operated from 1937 to 1939.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 3: The Crown Rule & Representative Evolution (1858 to 1947)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 3.7: Government of India Act 1935: Provincial Autonomy, Three Lists, & Federal Court"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Three-Tier Federalism Architecture)",
                                                                        "desc": "Proposed All-India Federation, Provincial Autonomy, Dyarchy at Centre."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Three Lists to Seventh Schedule Pipeline)",
                                                                        "desc": "Federal 59 -> Union 97; Provincial 54 -> State 66; Concurrent 36 -> Concurrent 47."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Institutional Quadrilateral)",
                                                                        "desc": "Federal Court 1937, Reserve Bank 1935, Federal PSC, Section 93 Emergency."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Government of India Act 1935: Landmark imperial statute providing for an All-India Federation, Provincial Autonomy, three legislative lists, and establishing the Federal Court and Reserve Bank of India.",
                                                                "m5": "Why is the Government of India Act 1935 called the structural blueprint of the 1950 Constitution? (1) Federal Architecture: Three-fold distribution of powers (Seventh Schedule); (2) Executive Machinery: Provincial Autonomy and Governor emergency powers (Article 356); (3) Judiciary: Federal Court transformed into Supreme Court (Article 124); (4) Administrative Organs: Federal and Provincial PSCs (Article 315) and CAG (Article 148); (5) Volume: Nearly 250 provisions adapted verbatim or with modifications.",
                                                                "m11": "Critically analyze the Government of India Act 1935. To what extent did it determine the administrative, federal, and institutional architecture of the 1950 Constitution of India?"
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 3.7: Government of India Act 1935: Provincial Autonomy, Three Lists, & Federal Court</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Failure of dyarchy, recommendations of Simon Commission and Joint Select Committee, and need for institutional structure capable of absorbing princely states.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Proposed All-India Federation comprising British Indian Provinces and Princely States (never came into effect because princely states refused to join). Abolished dyarchy in provinces and introduced Provincial Autonomy (ministers responsible to elected legislatures in all provincial portfolios). Introduced Dyarchy at Centre for federal subjects (never operated). Three-Fold Legislative Distribution: Federal List (59 items), Provincial List (54 items), Concurrent List (36 items). Residuary powers vested in Governor-General's personal discretion (Section 104). Established Federal Court of India (1937) with appellate and original jurisdiction. Established Reserve Bank of India (RBI 1935) to control currency and credit. Established Federal Public Service Commission and Provincial Public Service Commissions. Retained overriding emergency and discretionary powers for Governors (Section 93) and GG (Section 102).</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">The structural blueprint for 1950 Constitution of India (nearly 250 provisions adapted).</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 3.7: Government of India Act 1935: Provincial Autonomy, Three Lists, & Federal Court displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Failure of dyarchy, recommendations of Simon Commission and ...",
                                                                                "Step 2: Draw middle legal block: Proposed All-India Federation comprising British Indian Prov...",
                                                                                "Step 3: Draw outcome box on right: The structural blueprint for 1950 Constitution of India (nea..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 3.7: Government of India Act 1935: Provincial Autonomy, Three Lists, & Federal Court",
                                                                        "prompt": "Editorial vintage engraving showing the Federal Court of India inaugural session in Chamber of Princes in New Delhi in 1937, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.3.8",
                                        "title": "Subtopic 3.8: Indian Independence Act 1947: Sovereign Transfer & Partition",
                                        "trigger": "Cabinet Mission Plan (1946), RIN Mutiny (1946), communal riots, Mountbatten Plan (3 June 1947), and British decision to exit India.",
                                        "mechanism": "Terminated British rule and declared India and Pakistan independent sovereign Dominions from 15 August 1947. Abolished offices of Viceroy and Secretary of State for India. Empowered Constituent Assemblies of both Dominions to frame constitutions and repeal any Act of British Parliament (including Independence Act itself). Lapsed British paramountcy over Princely States, giving them option to join India, Pakistan, or remain independent. Governed both Dominions under Government of India Act 1935 (as adapted) as interim constitutional instrument until new constitutions took effect.",
                                        "outcome": "Full sovereign transfer of power; Constituent Assembly became sovereign lawmaking and constitution-making body of independent India.",
                                        "exam_trap": "India was a British Dominion (with King George VI as King of India and Mountbatten as Governor-General) from 15 August 1947 until 26 January 1950, when Constitution of India declared India a sovereign democratic Republic.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Sovereign Transfer Flowchart)",
                                                        "desc": "British Paramountcy Lapsed -> India & Pakistan Dominions -> Constituent Assembly Sovereignty."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Dual Role of Constituent Assembly Matrix)",
                                                        "desc": "Constitution-Making under Prasad vs Interim Law-Making under Mavalankar."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (1935 Act as Interim Constitution Stepper)",
                                                        "desc": "Continuity from 15 Aug 1947 until 26 Jan 1950."
                                                }
                                        ],
                                        "svg_spec": "SVG Flowchart of 1947 Sovereign Transfer (viewBox 0 0 1000 600)",
                                        "sketch": "Draw 2 bifurcating streams from 'British Paramountcy Lapsed (15 Aug 1947)': Left 'Dominion of India (Sovereign CA)', Right 'Dominion of Pakistan'. Bridge below: 'Interim Constitution: 1935 Act as Adapted'. Label: 'Indian Independence Act 1947'.",
                                        "image_prompt": "Editorial vintage engraving showing the midnight session of the Constituent Assembly of India on 14-15 August 1947 with Dr. Rajendra Prasad and Jawaharlal Nehru, strictly zero text.",
                                        "models": {
                                                "m3": "Indian Independence Act 1947: British statute based on Mountbatten Plan ending British rule and partitioning British India into two independent sovereign Dominions of India and Pakistan from 15 August 1947.",
                                                "m5": "Key provisions of the Indian Independence Act 1947: (1) Sovereign Dominions: Created two independent Dominions of India and Pakistan; (2) Constituent Assembly Sovereignty: Empowered CAs to enact any constitution and repeal British laws; (3) Paramountcy Lapsed: British treaties with Princely States terminated; (4) Office Abolition: Abolished Viceroy and Secretary of State for India; (5) Interim Governance: Adapted GOI Act 1935 to govern until new constitutions took effect.",
                                                "m11": "Analyze the legal and constitutional significance of the Indian Independence Act 1947. How did it transfer complete sovereign power to the Constituent Assembly of India?"
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.3.8",
                                                        "title": "Subtopic 3.8: Indian Independence Act 1947: Sovereign Transfer & Partition",
                                                        "why": "Cabinet Mission Plan (1946), RIN Mutiny (1946), communal riots, Mountbatten Plan (3 June 1947), and British decision to exit India.",
                                                        "how": "Terminated British rule and declared India and Pakistan independent sovereign Dominions from 15 August 1947. Abolished offices of Viceroy and Secretary of State for India. Empowered Constituent Assemblies of both Dominions to frame constitutions and repeal any Act of British Parliament (including Independence Act itself). Lapsed British paramountcy over Princely States, giving them option to join India, Pakistan, or remain independent. Governed both Dominions under Government of India Act 1935 (as adapted) as interim constitutional instrument until new constitutions took effect.",
                                                        "outcome": "Full sovereign transfer of power; Constituent Assembly became sovereign lawmaking and constitution-making body of independent India.",
                                                        "trap": "India was a British Dominion (with King George VI as King of India and Mountbatten as Governor-General) from 15 August 1947 until 26 January 1950, when Constitution of India declared India a sovereign democratic Republic.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 3: The Crown Rule & Representative Evolution (1858 to 1947)",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 3.8: Indian Independence Act 1947: Sovereign Transfer & Partition"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Sovereign Transfer Flowchart)",
                                                                        "desc": "British Paramountcy Lapsed -> India & Pakistan Dominions -> Constituent Assembly Sovereignty."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Dual Role of Constituent Assembly Matrix)",
                                                                        "desc": "Constitution-Making under Prasad vs Interim Law-Making under Mavalankar."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (1935 Act as Interim Constitution Stepper)",
                                                                        "desc": "Continuity from 15 Aug 1947 until 26 Jan 1950."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Indian Independence Act 1947: British statute based on Mountbatten Plan ending British rule and partitioning British India into two independent sovereign Dominions of India and Pakistan from 15 August 1947.",
                                                                "m5": "Key provisions of the Indian Independence Act 1947: (1) Sovereign Dominions: Created two independent Dominions of India and Pakistan; (2) Constituent Assembly Sovereignty: Empowered CAs to enact any constitution and repeal British laws; (3) Paramountcy Lapsed: British treaties with Princely States terminated; (4) Office Abolition: Abolished Viceroy and Secretary of State for India; (5) Interim Governance: Adapted GOI Act 1935 to govern until new constitutions took effect.",
                                                                "m11": "Analyze the legal and constitutional significance of the Indian Independence Act 1947. How did it transfer complete sovereign power to the Constituent Assembly of India?"
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 3.8: Indian Independence Act 1947: Sovereign Transfer & Partition</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Cabinet Mission Plan (1946), RIN Mutiny (1946), communal riots, Mountbatten Plan (3 June 1947), and British decision to exit India.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Terminated British rule and declared India and Pakistan independent sovereign Dominions from 15 August 1947. Abolished offices of Viceroy and Secretary of State for India. Empowered Constituent Assemblies of both Dominions to frame constitutions and repeal any Act of British Parliament (including Independence Act itself). Lapsed British paramountcy over Princely States, giving them option to join India, Pakistan, or remain independent. Governed both Dominions under Government of India Act 1935 (as adapted) as interim constitutional instrument until new constitutions took effect.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Full sovereign transfer of power; Constituent Assembly became sovereign lawmaking and constitution-making body of independent India.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 3.8: Indian Independence Act 1947: Sovereign Transfer & Partition displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Cabinet Mission Plan (1946), RIN Mutiny (1946), communal rio...",
                                                                                "Step 2: Draw middle legal block: Terminated British rule and declared India and Pakistan inde...",
                                                                                "Step 3: Draw outcome box on right: Full sovereign transfer of power; Constituent Assembly becam..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 3.8: Indian Independence Act 1947: Sovereign Transfer & Partition",
                                                                        "prompt": "Editorial vintage engraving showing the midnight session of the Constituent Assembly of India on 14-15 August 1947 with Dr. Rajendra Prasad and Jawaharlal Nehru, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                }
                        ]
                },
                {
                        "topic_id": "01.4",
                        "namespace": "legacy_whole_syllabus_overview",
                        "namespace_note": "Legacy lineage overview across chapter boundaries; not a canonical chapter decomposition.",
                        "title": "Topic 4: The 1950 Constitutional Survival & Lineage Register",
                        "scope": "The comprehensive mapping of colonial statutory clauses into 1950 Articles.",
                        "statutes": "Constitution of India (Articles 13, 77, 123, 124, 148, 245-248, 315, 352, 356, 372, 395)",
                        "visual_planning": {
                                "svg_topic": {
                                        "title": "Topic 4 Transmission: Colonial Statutes to 1950 Articles",
                                        "layout": "Transmission Flow",
                                        "accessible_twin": "1861, 1919, 1935 statutory mechanisms filtered through Article 13 Fundamental Rights into 1950 Articles under Article 372."
                                },
                                "scene_plate": {
                                        "title": "Adoption of the Constitution (26 Nov 1949)",
                                        "prompt": "Editorial vintage engraving of Dr. B.R. Ambedkar presenting final draft of the Constitution of India to Dr. Rajendra Prasad in Constituent Assembly chamber, strictly zero text.",
                                        "student_guide": [
                                                "Notice the presentation of the draft.",
                                                "Observe the seated assembly members.",
                                                "Examine the emblem of India."
                                        ]
                                }
                        },
                        "subtopics": [
                                {
                                        "subtopic_id": "01.4.1",
                                        "title": "Subtopic 4.1: Article 372 Continuity vs Article 395 Clean Repeal",
                                        "trigger": "Need to avoid legal and administrative vacuum on 26 January 1950 while asserting sovereign severance from British Crown.",
                                        "mechanism": "Article 372(1) continues all laws in force immediately before commencement until altered or repealed by competent legislature (saving IPC 1860, Evidence Act 1872, CPC 1908). Filtered through Article 13 (inconsistent pre-constitutional laws void). Article 395 cleanly repealed Government of India Act 1935 and Indian Independence Act 1947.",
                                        "outcome": "Total institutional continuity combined with complete constitutional sovereignty originating strictly from 'We, the People of India'.",
                                        "exam_trap": "Article 395 repealed British constitutional acts, but did NOT repeal general legal codes, which survived via Article 372(1).",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Continuity Filter Funnel)",
                                                        "desc": "Article 372(1) Laws in Force filtered through Article 13 Fundamental Rights."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Clean Severance Matrix)",
                                                        "desc": "Article 395 Clean Repeal of 1935 and 1947 Imperial Acts."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Sovereign Origin Diagram)",
                                                        "desc": "Popular Sovereignty ('We, the People') as sole fountain of constitutional authority."
                                                }
                                        ],
                                        "svg_spec": "SVG Funnel of Article 372 Continuity (viewBox 0 0 1000 600)",
                                        "sketch": "Draw a funnel: Top 'Pre-1950 Colonial Legal Corpus (IPC, CrPC, CPC)'. Middle filter 'Article 13(1) Fundamental Rights Filter'. Bottom output 'Valid Law of the Republic under Article 372(1)'. Beside it, a crossed-out trashcan: 'Article 395 (1935 & 1947 Acts Repealed)'.",
                                        "image_prompt": "Editorial vintage engraving of Constituent Assembly signing the calligraphic Constitution of India on 24 January 1950, strictly zero text.",
                                        "models": {
                                                "m3": "Article 372(1) & Article 395: Dual mechanism of constitutional transition where Article 372(1) preserved operational pre-existing laws while Article 395 repealed colonial constitutional statutes (1935 and 1947 Acts).",
                                                "m5": "The constitutional mechanism of transition on 26 January 1950: (1) Administrative Continuity: Article 372(1) prevented legal chaos by keeping pre-existing laws in force; (2) Judicial Filter: Article 13(1) invalidated any pre-constitutional law violating Fundamental Rights; (3) Clean Severance: Article 395 repealed Government of India Act 1935 and Indian Independence Act 1947; (4) Popular Sovereignty: Ultimate authority derived from Preamble ('We, the People of India'); (5) Harmonious Balance: Orderly statecraft without imperial subservience.",
                                                "m11": "Explain how Articles 372 and 395 reconciled institutional continuity with revolutionary constitutional sovereignty on 26 January 1950."
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.4.1",
                                                        "title": "Subtopic 4.1: Article 372 Continuity vs Article 395 Clean Repeal",
                                                        "why": "Need to avoid legal and administrative vacuum on 26 January 1950 while asserting sovereign severance from British Crown.",
                                                        "how": "Article 372(1) continues all laws in force immediately before commencement until altered or repealed by competent legislature (saving IPC 1860, Evidence Act 1872, CPC 1908). Filtered through Article 13 (inconsistent pre-constitutional laws void). Article 395 cleanly repealed Government of India Act 1935 and Indian Independence Act 1947.",
                                                        "outcome": "Total institutional continuity combined with complete constitutional sovereignty originating strictly from 'We, the People of India'.",
                                                        "trap": "Article 395 repealed British constitutional acts, but did NOT repeal general legal codes, which survived via Article 372(1).",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 4: The 1950 Constitutional Survival & Lineage Register",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 4.1: Article 372 Continuity vs Article 395 Clean Repeal"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Continuity Filter Funnel)",
                                                                        "desc": "Article 372(1) Laws in Force filtered through Article 13 Fundamental Rights."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Clean Severance Matrix)",
                                                                        "desc": "Article 395 Clean Repeal of 1935 and 1947 Imperial Acts."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Sovereign Origin Diagram)",
                                                                        "desc": "Popular Sovereignty ('We, the People') as sole fountain of constitutional authority."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Article 372(1) & Article 395: Dual mechanism of constitutional transition where Article 372(1) preserved operational pre-existing laws while Article 395 repealed colonial constitutional statutes (1935 and 1947 Acts).",
                                                                "m5": "The constitutional mechanism of transition on 26 January 1950: (1) Administrative Continuity: Article 372(1) prevented legal chaos by keeping pre-existing laws in force; (2) Judicial Filter: Article 13(1) invalidated any pre-constitutional law violating Fundamental Rights; (3) Clean Severance: Article 395 repealed Government of India Act 1935 and Indian Independence Act 1947; (4) Popular Sovereignty: Ultimate authority derived from Preamble ('We, the People of India'); (5) Harmonious Balance: Orderly statecraft without imperial subservience.",
                                                                "m11": "Explain how Articles 372 and 395 reconciled institutional continuity with revolutionary constitutional sovereignty on 26 January 1950."
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 4.1: Article 372 Continuity vs Article 395 Clean Repeal</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Need to avoid legal and administrative vacuum on 26 January 1950 while asserting sovereign severance from British Crown.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Article 372(1) continues all laws in force immediately before commencement until altered or repealed by competent legislature (saving IPC 1860, Evidence Act 1872, CPC 1908). Filtered through Article 13 (inconsistent pre-constitutional laws void). Article 395 cleanly repealed Government of India Act 1935 and Indian Independence Act 1947.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Total institutional continuity combined with complete constitutional sovereignty originating strictly from 'We, the People of India'.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 4.1: Article 372 Continuity vs Article 395 Clean Repeal displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Need to avoid legal and administrative vacuum on 26 January ...",
                                                                                "Step 2: Draw middle legal block: Article 372(1) continues all laws in force immediately befor...",
                                                                                "Step 3: Draw outcome box on right: Total institutional continuity combined with complete consti..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 4.1: Article 372 Continuity vs Article 395 Clean Repeal",
                                                                        "prompt": "Editorial vintage engraving of Constituent Assembly signing the calligraphic Constitution of India on 24 January 1950, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.4.2",
                                        "title": "Subtopic 4.2: The 250 Borrowed Provisions Transmission Register",
                                        "trigger": "Need for proven administrative statecraft machinery to govern a diverse subcontinental nation facing post-partition distress.",
                                        "mechanism": "Mapping colonial enactments to 1950 Articles: 1861 s.23 -> Art 123 (Ordinance); 1861 s.8 -> Art 77(3) (Portfolio); 1935 Seventh Schedule -> Seventh Schedule (Arts 245-246); 1935 Part IX -> Art 124 (Supreme Court); 1935 s.93 & s.102 -> Arts 352 & 356 (Emergency); 1935 s.264 -> Art 315 (PSC); 1935 s.166 -> Art 148 (CAG).",
                                        "outcome": "Democratic decapitation: Preserved administrative and federal bones while infusing adult franchise, fundamental rights, and judicial review.",
                                        "exam_trap": "Residuary powers were vested in Governor-General's personal discretion in 1935 (Section 104), but transferred to Union Parliament in 1950 (Article 248).",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (Clause-to-Article Mapping Table)",
                                                        "desc": "Direct correlation matrix of colonial clauses to 1950 Articles."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Retainment vs Decapitation Matrix)",
                                                        "desc": "What was retained (Bones) vs what was decapitated (Autocracy, Communal Electorates)."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Lineage Radial Diagram)",
                                                        "desc": "1935 Act at center branching into Federalism, Judiciary, Emergency, and Watchdogs."
                                                }
                                        ],
                                        "svg_spec": "SVG Transmission Ledger of Borrowed Provisions (viewBox 0 0 1000 600)",
                                        "sketch": "Draw 2 parallel vertical columns connected by horizontal arrows: Left '1935 Colonial Statute' (Three Lists, Federal Court, Emergency, PSC, CAG), Right '1950 Republic Article' (Seventh Schedule, Art 124, Arts 352/356, Art 315, Art 148).",
                                        "image_prompt": "Editorial vintage engraving showing Dr. B.R. Ambedkar addressing the Constituent Assembly on 4 November 1948 explaining borrowings from the 1935 Act, strictly zero text.",
                                        "models": {
                                                "m3": "Constitutional Borrowing Register: The systematic derivation of nearly 250 provisions (approx 60%) of the 1950 Constitution from the Government of India Act 1935 and earlier colonial statutes.",
                                                "m5": "Five major institutional borrowings from Government of India Act 1935: (1) Federal Scheme: Three-fold legislative distribution (Seventh Schedule); (2) Office of Governor: Executive head with emergency rule (Article 356); (3) Judiciary: Federal Court transformed into Supreme Court (Article 124); (4) Public Service Commissions: Federal and State PSCs (Article 315); (5) Emergency Provisions: Security and breakdown mechanisms (Articles 352 and 356).",
                                                "m11": "'The Constitution of India is largely a reproduction of the Government of India Act 1935.' Critically examine this statement in light of Constituent Assembly Debates and structural borrowings."
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.4.2",
                                                        "title": "Subtopic 4.2: The 250 Borrowed Provisions Transmission Register",
                                                        "why": "Need for proven administrative statecraft machinery to govern a diverse subcontinental nation facing post-partition distress.",
                                                        "how": "Mapping colonial enactments to 1950 Articles: 1861 s.23 -> Art 123 (Ordinance); 1861 s.8 -> Art 77(3) (Portfolio); 1935 Seventh Schedule -> Seventh Schedule (Arts 245-246); 1935 Part IX -> Art 124 (Supreme Court); 1935 s.93 & s.102 -> Arts 352 & 356 (Emergency); 1935 s.264 -> Art 315 (PSC); 1935 s.166 -> Art 148 (CAG).",
                                                        "outcome": "Democratic decapitation: Preserved administrative and federal bones while infusing adult franchise, fundamental rights, and judicial review.",
                                                        "trap": "Residuary powers were vested in Governor-General's personal discretion in 1935 (Section 104), but transferred to Union Parliament in 1950 (Article 248).",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 4: The 1950 Constitutional Survival & Lineage Register",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 4.2: The 250 Borrowed Provisions Transmission Register"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (Clause-to-Article Mapping Table)",
                                                                        "desc": "Direct correlation matrix of colonial clauses to 1950 Articles."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Retainment vs Decapitation Matrix)",
                                                                        "desc": "What was retained (Bones) vs what was decapitated (Autocracy, Communal Electorates)."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Lineage Radial Diagram)",
                                                                        "desc": "1935 Act at center branching into Federalism, Judiciary, Emergency, and Watchdogs."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Constitutional Borrowing Register: The systematic derivation of nearly 250 provisions (approx 60%) of the 1950 Constitution from the Government of India Act 1935 and earlier colonial statutes.",
                                                                "m5": "Five major institutional borrowings from Government of India Act 1935: (1) Federal Scheme: Three-fold legislative distribution (Seventh Schedule); (2) Office of Governor: Executive head with emergency rule (Article 356); (3) Judiciary: Federal Court transformed into Supreme Court (Article 124); (4) Public Service Commissions: Federal and State PSCs (Article 315); (5) Emergency Provisions: Security and breakdown mechanisms (Articles 352 and 356).",
                                                                "m11": "'The Constitution of India is largely a reproduction of the Government of India Act 1935.' Critically examine this statement in light of Constituent Assembly Debates and structural borrowings."
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 4.2: The 250 Borrowed Provisions Transmission Register</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Need for proven administrative statecraft machinery to govern a diverse subcontinental nation facing post-partition distress.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Mapping colonial enactments to 1950 Articles: 1861 s.23 -> Art 123 (Ordinance); 1861 s.8 -> Art 77(3) (Portfolio); 1935 Seventh Schedule -> Seventh Schedule (Arts 245-246); 1935 Part IX -> Art 124 (Supreme Court); 1935 s.93 & s.102 -> Arts 352 & 356 (Emergency); 1935 s.264 -> Art 315 (PSC); 1935 s.166 -> Art 148 (CAG).</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Democratic decapitation: Preserved administrative and federal bones while infusing adult franchise, fundamental rights, and judicial review.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 4.2: The 250 Borrowed Provisions Transmission Register displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Need for proven administrative statecraft machinery to gover...",
                                                                                "Step 2: Draw middle legal block: Mapping colonial enactments to 1950 Articles: 1861 s.23 -> A...",
                                                                                "Step 3: Draw outcome box on right: Democratic decapitation: Preserved administrative and federa..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 4.2: The 250 Borrowed Provisions Transmission Register",
                                                                        "prompt": "Editorial vintage engraving showing Dr. B.R. Ambedkar addressing the Constituent Assembly on 4 November 1948 explaining borrowings from the 1935 Act, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                },
                                {
                                        "subtopic_id": "01.4.3",
                                        "title": "Subtopic 4.3: Madhya Pradesh Historical & Statutory Linkage",
                                        "trigger": "Establishment of colonial administrative apparatus and regional resistance movements in Central Provinces, Bundelkhand, Malwa, and Mahakoshal.",
                                        "mechanism": "Administrative Evolution: 1861 creation of Central Provinces (Nagpur capital); 1903 Berar leased perpetually and unified; 1842 Bundela Rebellion (Jawahar Singh Bundela); 1857 Uprisings in Sagar, Mandla, Amjhera, and Nimar; 1923 Jabalpur Flag Satyagraha; 1930 Jungle Satyagraha (Betul, Seoni); 1936 Letters Patent creating Nagpur High Court; 1956 States Reorganisation Act (Section 49) shifting High Court to Jabalpur and capital to Bhopal.",
                                        "outcome": "Deep institutional ancestry of modern Madhya Pradesh constitutional and judicial governance.",
                                        "exam_trap": "Nagpur High Court was established in 1936 under Letters Patent of King George V, NOT in 1861; it was relocated to Jabalpur in 1956 under States Reorganisation Act.",
                                        "options": [
                                                {
                                                        "id": "A",
                                                        "name": "Option A (MP Administrative Timeline)",
                                                        "desc": "1861 CP Created -> 1903 Berar Lease -> 1936 Nagpur HC -> 1956 Reorganization to Jabalpur."
                                                },
                                                {
                                                        "id": "B",
                                                        "name": "Option B (Freedom Trail Matrix)",
                                                        "desc": "1842 Bundela Revolt, 1857 Amjhera/Jhansi, 1923 Flag Satyagraha, 1930 Jungle Satyagraha."
                                                },
                                                {
                                                        "id": "C",
                                                        "name": "Option C (Jabalpur High Court Lineage Tree)",
                                                        "desc": "1936 Letters Patent -> Article 214 -> Section 49 States Reorganisation Act 1956."
                                                }
                                        ],
                                        "svg_spec": "SVG Timeline of MP Constitutional Birth (viewBox 0 0 1000 600)",
                                        "sketch": "Draw a 5-step timeline across Central India: [1861: Central Provinces formed] -> [1903: Berar added] -> [1923: Jabalpur Flag Satyagraha] -> [1936: High Court at Nagpur] -> [1956: MP Reorganisation: Capital Bhopal, HC Jabalpur].",
                                        "image_prompt": "Editorial vintage engraving showing the 1923 Jabalpur Flag Satyagraha with satyagrahis carrying the Swaraj Tricolour flag at Jabalpur Town Hall, strictly zero text.",
                                        "models": {
                                                "m3": "Constitutional Heritage of Madhya Pradesh: Administrative lineage tracing from Central Provinces (1861) and Berar (1903) to 1936 Nagpur High Court Letters Patent and 1956 States Reorganisation Act.",
                                                "m5": "Evolution of High Court of Madhya Pradesh: (1) 1861: Judicial Commissioner's Court established at Nagpur for Central Provinces; (2) 1936: King George V issued Letters Patent establishing High Court of Judicature at Nagpur (2 Jan 1936); (3) 1950: Continued under Article 214 of the Constitution; (4) 1956: Section 49 of States Reorganisation Act shifted principal seat to Jabalpur; (5) Benches: Permanent benches established at Gwalior and Indore.",
                                                "m11": "Trace the administrative and constitutional evolution of Madhya Pradesh from the formation of Central Provinces in 1861 to the States Reorganisation Act 1956. Highlight key nationalist resistance movements in the state."
                                        },
                                        "subatomic_atoms": [
                                                {
                                                        "atom_id": "ATOM-01.4.3",
                                                        "title": "Subtopic 4.3: Madhya Pradesh Historical & Statutory Linkage",
                                                        "why": "Establishment of colonial administrative apparatus and regional resistance movements in Central Provinces, Bundelkhand, Malwa, and Mahakoshal.",
                                                        "how": "Administrative Evolution: 1861 creation of Central Provinces (Nagpur capital); 1903 Berar leased perpetually and unified; 1842 Bundela Rebellion (Jawahar Singh Bundela); 1857 Uprisings in Sagar, Mandla, Amjhera, and Nimar; 1923 Jabalpur Flag Satyagraha; 1930 Jungle Satyagraha (Betul, Seoni); 1936 Letters Patent creating Nagpur High Court; 1956 States Reorganisation Act (Section 49) shifting High Court to Jabalpur and capital to Bhopal.",
                                                        "outcome": "Deep institutional ancestry of modern Madhya Pradesh constitutional and judicial governance.",
                                                        "trap": "Nagpur High Court was established in 1936 under Letters Patent of King George V, NOT in 1861; it was relocated to Jabalpur in 1956 under States Reorganisation Act.",
                                                        "mp_link": "Madhya Pradesh statutory footprint and relevant judicial precedents.",
                                                        "headings": {
                                                                "h1": "Chapter 01 : Historical Background (1600 to 1947)",
                                                                "h2": "Module : Topic 4: The 1950 Constitutional Survival & Lineage Register",
                                                                "h3": "Section : Statutory Framework",
                                                                "h4": "Subtopic 4.3: Madhya Pradesh Historical & Statutory Linkage"
                                                        },
                                                        "options": [
                                                                {
                                                                        "id": "A",
                                                                        "name": "Option A (MP Administrative Timeline)",
                                                                        "desc": "1861 CP Created -> 1903 Berar Lease -> 1936 Nagpur HC -> 1956 Reorganization to Jabalpur."
                                                                },
                                                                {
                                                                        "id": "B",
                                                                        "name": "Option B (Freedom Trail Matrix)",
                                                                        "desc": "1842 Bundela Revolt, 1857 Amjhera/Jhansi, 1923 Flag Satyagraha, 1930 Jungle Satyagraha."
                                                                },
                                                                {
                                                                        "id": "C",
                                                                        "name": "Option C (Jabalpur High Court Lineage Tree)",
                                                                        "desc": "1936 Letters Patent -> Article 214 -> Section 49 States Reorganisation Act 1956."
                                                                }
                                                        ],
                                                        "model_answers": {
                                                                "m3": "Constitutional Heritage of Madhya Pradesh: Administrative lineage tracing from Central Provinces (1861) and Berar (1903) to 1936 Nagpur High Court Letters Patent and 1956 States Reorganisation Act.",
                                                                "m5": "Evolution of High Court of Madhya Pradesh: (1) 1861: Judicial Commissioner's Court established at Nagpur for Central Provinces; (2) 1936: King George V issued Letters Patent establishing High Court of Judicature at Nagpur (2 Jan 1936); (3) 1950: Continued under Article 214 of the Constitution; (4) 1956: Section 49 of States Reorganisation Act shifted principal seat to Jabalpur; (5) Benches: Permanent benches established at Gwalior and Indore.",
                                                                "m11": "Trace the administrative and constitutional evolution of Madhya Pradesh from the formation of Central Provinces in 1861 to the States Reorganisation Act 1956. Highlight key nationalist resistance movements in the state."
                                                        },
                                                        "visual_render": {
                                                                "svg_code": "<svg viewBox=\"0 0 1000 600\" width=\"100%\" height=\"auto\" xmlns=\"http://www.w3.org/2000/svg\"><rect width=\"1000\" height=\"600\" fill=\"#f8fafc\" rx=\"8\"/><rect x=\"40\" y=\"40\" width=\"920\" height=\"80\" fill=\"#0f172a\" rx=\"6\"/><text x=\"500\" y=\"88\" fill=\"#ffffff\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">Subtopic 4.3: Madhya Pradesh Historical & Statutory Linkage</text><rect x=\"60\" y=\"160\" width=\"260\" height=\"380\" fill=\"#eff6ff\" stroke=\"#bfdbfe\" rx=\"6\"/><text x=\"190\" y=\"200\" fill=\"#1e40af\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Trigger / Catalyst</text><foreignObject x=\"80\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#1e3a8a;line-height:1.5;\">Establishment of colonial administrative apparatus and regional resistance movements in Central Provinces, Bundelkhand, Malwa, and Mahakoshal.</div></foreignObject><rect x=\"370\" y=\"160\" width=\"260\" height=\"380\" fill=\"#f0fdf4\" stroke=\"#bbf7d0\" rx=\"6\"/><text x=\"500\" y=\"200\" fill=\"#166534\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Institutional Mechanism</text><foreignObject x=\"390\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#14532d;line-height:1.5;\">Administrative Evolution: 1861 creation of Central Provinces (Nagpur capital); 1903 Berar leased perpetually and unified; 1842 Bundela Rebellion (Jawahar Singh Bundela); 1857 Uprisings in Sagar, Mandla, Amjhera, and Nimar; 1923 Jabalpur Flag Satyagraha; 1930 Jungle Satyagraha (Betul, Seoni); 1936 Letters Patent creating Nagpur High Court; 1956 States Reorganisation Act (Section 49) shifting High Court to Jabalpur and capital to Bhopal.</div></foreignObject><rect x=\"680\" y=\"160\" width=\"260\" height=\"380\" fill=\"#fffbeb\" stroke=\"#fde68a\" rx=\"6\"/><text x=\"810\" y=\"200\" fill=\"#92400e\" font-size=\"16\" font-weight=\"bold\" text-anchor=\"middle\">Outcome &amp; 1950 Continuity</text><foreignObject x=\"700\" y=\"220\" width=\"220\" height=\"300\"><div xmlns=\"http://www.w3.org/1999/xhtml\" style=\"font-size:13px;color:#78350f;line-height:1.5;\">Deep institutional ancestry of modern Madhya Pradesh constitutional and judicial governance.</div></foreignObject></svg>",
                                                                "accessible_twin": "Three-panel statutory mechanism flowchart for Subtopic 4.3: Madhya Pradesh Historical & Statutory Linkage displaying Trigger, Institutional Mechanism, and Outcome.",
                                                                "sketch_45s": {
                                                                        "title": "45-Second Exam Hall Ballpoint Sketch",
                                                                        "steps": [
                                                                                "Step 1: Draw box on left: Establishment of colonial administrative apparatus and regio...",
                                                                                "Step 2: Draw middle legal block: Administrative Evolution: 1861 creation of Central Provinces...",
                                                                                "Step 3: Draw outcome box on right: Deep institutional ancestry of modern Madhya Pradesh constit..."
                                                                        ]
                                                                },
                                                                "scene_plate_card": {
                                                                        "title": "Historical Setting: Subtopic 4.3: Madhya Pradesh Historical & Statutory Linkage",
                                                                        "prompt": "Editorial vintage engraving showing the 1923 Jabalpur Flag Satyagraha with satyagrahis carrying the Swaraj Tricolour flag at Jabalpur Town Hall, strictly zero text.",
                                                                        "guide": [
                                                                                "Observe the institutional authority and legal documents.",
                                                                                "Note the period attire and architectural setting.",
                                                                                "Examine the balance of imperial and colonial power."
                                                                        ]
                                                                }
                                                        }
                                                }
                                        ]
                                }
                        ]
                }
        ]
},
    "02": {
        "id": "02",
        "title": "Making of the Constitution (1946-1950)",
        "part_id": "PART-01",
        "part_name": "Part I: Constitutional Foundations",
        "thesis": "Cabinet Mission, Constituent Assembly, Committees, and Drafting",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~35 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "02.1",
                "title": "Foundation and Constitutional Genesis of Making of the Constitution (1946-1950)",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 02.1",
                "scene_image": "polity/assets/img/scene-02-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "02.1",
                        "title": "Making of the Constitution (1946-1950) : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Making of the Constitution (1946-1950)",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Making of the Constitution (1946-1950) : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Making of the Constitution (1946-1950), strictly zero raster text."
                    },
                    {
                        "subtopic_id": "02.2",
                        "title": "Making of the Constitution (1946-1950) : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Making of the Constitution (1946-1950)",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Making of the Constitution (1946-1950) : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Making of the Constitution (1946-1950), strictly zero raster text."
                    },
                    {
                        "subtopic_id": "02.3",
                        "title": "Making of the Constitution (1946-1950) : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Making of the Constitution (1946-1950)",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Making of the Constitution (1946-1950) : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Making of the Constitution (1946-1950), strictly zero raster text."
                    },
                    {
                        "subtopic_id": "02.4",
                        "title": "Making of the Constitution (1946-1950) : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Making of the Constitution (1946-1950)",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Making of the Constitution (1946-1950) : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Making of the Constitution (1946-1950), strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "03": {
        "id": "03",
        "title": "Preamble and Philosophical Foundations",
        "part_id": "PART-01",
        "part_name": "Part I: Constitutional Foundations",
        "thesis": "Ideals, Sovereignty, Socialist, Secular, Democratic, Republic, Amendability",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "03.1",
                "title": "Foundation and Constitutional Genesis of Preamble and Philosophical Foundations",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 03.1",
                "scene_image": "polity/assets/img/scene-03-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "03.1",
                        "title": "Preamble and Philosophical Foundations : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Preamble and Philosophical Foundations",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Preamble and Philosophical Foundations : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Preamble and Philosophical Foundations, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "03.2",
                        "title": "Preamble and Philosophical Foundations : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Preamble and Philosophical Foundations",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Preamble and Philosophical Foundations : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Preamble and Philosophical Foundations, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "03.3",
                        "title": "Preamble and Philosophical Foundations : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Preamble and Philosophical Foundations",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Preamble and Philosophical Foundations : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Preamble and Philosophical Foundations, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "03.4",
                        "title": "Preamble and Philosophical Foundations : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Preamble and Philosophical Foundations",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Preamble and Philosophical Foundations : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Preamble and Philosophical Foundations, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "04": {
        "id": "04",
        "title": "Salient Features and Constitutional Blends",
        "part_id": "PART-01",
        "part_name": "Part I: Constitutional Foundations",
        "thesis": "Rigidity vs Flexibility, Federal with Unitary Bias, Synthesis of Sovereignties",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "04.1",
                "title": "Foundation and Constitutional Genesis of Salient Features and Constitutional Blends",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 04.1",
                "scene_image": "polity/assets/img/scene-04-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "04.1",
                        "title": "Salient Features and Constitutional Blends : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Salient Features and Constitutional Blends",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Salient Features and Constitutional Blends : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Salient Features and Constitutional Blends, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "04.2",
                        "title": "Salient Features and Constitutional Blends : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Salient Features and Constitutional Blends",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Salient Features and Constitutional Blends : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Salient Features and Constitutional Blends, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "04.3",
                        "title": "Salient Features and Constitutional Blends : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Salient Features and Constitutional Blends",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Salient Features and Constitutional Blends : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Salient Features and Constitutional Blends, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "04.4",
                        "title": "Salient Features and Constitutional Blends : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Salient Features and Constitutional Blends",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Salient Features and Constitutional Blends : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Salient Features and Constitutional Blends, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "05": {
        "id": "05",
        "title": "Union and its Territory and State Reorganisation",
        "part_id": "PART-02",
        "part_name": "Part II: Territory and Citizenship",
        "thesis": "Articles 1-4, Integration of Princely States, Fazl Ali Commission, MP Creation",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~20 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "05.1",
                "title": "Foundation and Constitutional Genesis of Union and its Territory and State Reorganisation",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 05.1",
                "scene_image": "polity/assets/img/scene-05-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "05.1",
                        "title": "Union and its Territory and State Reorganisation : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Union and its Territory and State Reorganisation",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Union and its Territory and State Reorganisation : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Union and its Territory and State Reorganisation, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "05.2",
                        "title": "Union and its Territory and State Reorganisation : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Union and its Territory and State Reorganisation",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Union and its Territory and State Reorganisation : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Union and its Territory and State Reorganisation, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "05.3",
                        "title": "Union and its Territory and State Reorganisation : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Union and its Territory and State Reorganisation",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Union and its Territory and State Reorganisation : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Union and its Territory and State Reorganisation, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "05.4",
                        "title": "Union and its Territory and State Reorganisation : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Union and its Territory and State Reorganisation",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Union and its Territory and State Reorganisation : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Union and its Territory and State Reorganisation, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "06": {
        "id": "06",
        "title": "Citizenship and Nationality Law",
        "part_id": "PART-02",
        "part_name": "Part II: Territory and Citizenship",
        "thesis": "Articles 5-11, Citizenship Act 1955, Modes of Acquisition and Loss, CAA 2019",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~20 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "06.1",
                "title": "Foundation and Constitutional Genesis of Citizenship and Nationality Law",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 06.1",
                "scene_image": "polity/assets/img/scene-06-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "06.1",
                        "title": "Citizenship and Nationality Law : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Citizenship and Nationality Law",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Citizenship and Nationality Law : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Citizenship and Nationality Law, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "06.2",
                        "title": "Citizenship and Nationality Law : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Citizenship and Nationality Law",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Citizenship and Nationality Law : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Citizenship and Nationality Law, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "06.3",
                        "title": "Citizenship and Nationality Law : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Citizenship and Nationality Law",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Citizenship and Nationality Law : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Citizenship and Nationality Law, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "06.4",
                        "title": "Citizenship and Nationality Law : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Citizenship and Nationality Law",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Citizenship and Nationality Law : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Citizenship and Nationality Law, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "07": {
        "id": "07",
        "title": "Fundamental Rights I: Equality and Liberty",
        "part_id": "PART-03",
        "part_name": "Part III: Fundamental Rights and Duties",
        "thesis": "Articles 14-22, Reasonable Classification, Due Process, Personal Liberty",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~35 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "07.1",
                "title": "Foundation and Constitutional Genesis of Fundamental Rights I: Equality and Liberty",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 07.1",
                "scene_image": "polity/assets/img/scene-07-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "07.1",
                        "title": "Fundamental Rights I: Equality and Liberty : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Fundamental Rights I: Equality and Liberty",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Fundamental Rights I: Equality and Liberty : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Fundamental Rights I: Equality and Liberty, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "07.2",
                        "title": "Fundamental Rights I: Equality and Liberty : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Fundamental Rights I: Equality and Liberty",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Fundamental Rights I: Equality and Liberty : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Fundamental Rights I: Equality and Liberty, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "07.3",
                        "title": "Fundamental Rights I: Equality and Liberty : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Fundamental Rights I: Equality and Liberty",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Fundamental Rights I: Equality and Liberty : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Fundamental Rights I: Equality and Liberty, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "07.4",
                        "title": "Fundamental Rights I: Equality and Liberty : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Fundamental Rights I: Equality and Liberty",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Fundamental Rights I: Equality and Liberty : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Fundamental Rights I: Equality and Liberty, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "08": {
        "id": "08",
        "title": "Fundamental Rights II: Religion, Culture and Writs",
        "part_id": "PART-03",
        "part_name": "Part III: Fundamental Rights and Duties",
        "thesis": "Articles 23-35, Freedom of Religion, Minority Rights, Article 32 Writs",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~35 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "08.1",
                "title": "Foundation and Constitutional Genesis of Fundamental Rights II: Religion, Culture and Writs",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 08.1",
                "scene_image": "polity/assets/img/scene-08-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "08.1",
                        "title": "Fundamental Rights II: Religion, Culture and Writs : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Fundamental Rights II: Religion, Culture and Writs",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Fundamental Rights II: Religion, Culture and Writs : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Fundamental Rights II: Religion, Culture and Writs, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "08.2",
                        "title": "Fundamental Rights II: Religion, Culture and Writs : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Fundamental Rights II: Religion, Culture and Writs",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Fundamental Rights II: Religion, Culture and Writs : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Fundamental Rights II: Religion, Culture and Writs, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "08.3",
                        "title": "Fundamental Rights II: Religion, Culture and Writs : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Fundamental Rights II: Religion, Culture and Writs",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Fundamental Rights II: Religion, Culture and Writs : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Fundamental Rights II: Religion, Culture and Writs, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "08.4",
                        "title": "Fundamental Rights II: Religion, Culture and Writs : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Fundamental Rights II: Religion, Culture and Writs",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Fundamental Rights II: Religion, Culture and Writs : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Fundamental Rights II: Religion, Culture and Writs, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "09": {
        "id": "09",
        "title": "Directive Principles of State Policy",
        "part_id": "PART-03",
        "part_name": "Part III: Fundamental Rights and Duties",
        "thesis": "Articles 36-51, Socialistic, Gandhian, Liberal-Intellectual, FR vs DPSP",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "09.1",
                "title": "Foundation and Constitutional Genesis of Directive Principles of State Policy",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 09.1",
                "scene_image": "polity/assets/img/scene-09-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "09.1",
                        "title": "Directive Principles of State Policy : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Directive Principles of State Policy",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Directive Principles of State Policy : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Directive Principles of State Policy, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "09.2",
                        "title": "Directive Principles of State Policy : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Directive Principles of State Policy",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Directive Principles of State Policy : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Directive Principles of State Policy, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "09.3",
                        "title": "Directive Principles of State Policy : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Directive Principles of State Policy",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Directive Principles of State Policy : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Directive Principles of State Policy, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "09.4",
                        "title": "Directive Principles of State Policy : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Directive Principles of State Policy",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Directive Principles of State Policy : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Directive Principles of State Policy, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "10": {
        "id": "10",
        "title": "Fundamental Duties and Basic Structure Doctrine",
        "part_id": "PART-03",
        "part_name": "Part III: Fundamental Rights and Duties",
        "thesis": "Article 51A, Swaran Singh, Article 368, Kesavananda to Minerva Mills",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~30 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "10.1",
                "title": "Foundation and Constitutional Genesis of Fundamental Duties and Basic Structure Doctrine",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 10.1",
                "scene_image": "polity/assets/img/scene-10-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "10.1",
                        "title": "Fundamental Duties and Basic Structure Doctrine : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Fundamental Duties and Basic Structure Doctrine",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Fundamental Duties and Basic Structure Doctrine : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Fundamental Duties and Basic Structure Doctrine, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "10.2",
                        "title": "Fundamental Duties and Basic Structure Doctrine : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Fundamental Duties and Basic Structure Doctrine",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Fundamental Duties and Basic Structure Doctrine : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Fundamental Duties and Basic Structure Doctrine, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "10.3",
                        "title": "Fundamental Duties and Basic Structure Doctrine : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Fundamental Duties and Basic Structure Doctrine",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Fundamental Duties and Basic Structure Doctrine : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Fundamental Duties and Basic Structure Doctrine, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "10.4",
                        "title": "Fundamental Duties and Basic Structure Doctrine : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Fundamental Duties and Basic Structure Doctrine",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Fundamental Duties and Basic Structure Doctrine : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Fundamental Duties and Basic Structure Doctrine, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "11": {
        "id": "11",
        "title": "President and Vice-President of India",
        "part_id": "PART-04",
        "part_name": "Part IV: Union Executive and Legislature",
        "thesis": "Articles 52-73, Election Formula, Impeachment, Ordinance, Pardoning Power",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~30 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "11.1",
                "title": "Foundation and Constitutional Genesis of President and Vice-President of India",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 11.1",
                "scene_image": "polity/assets/img/scene-11-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "11.1",
                        "title": "President and Vice-President of India : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to President and Vice-President of India",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for President and Vice-President of India : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting President and Vice-President of India, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "11.2",
                        "title": "President and Vice-President of India : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to President and Vice-President of India",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for President and Vice-President of India : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting President and Vice-President of India, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "11.3",
                        "title": "President and Vice-President of India : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to President and Vice-President of India",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for President and Vice-President of India : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting President and Vice-President of India, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "11.4",
                        "title": "President and Vice-President of India : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to President and Vice-President of India",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for President and Vice-President of India : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting President and Vice-President of India, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "12": {
        "id": "12",
        "title": "Prime Minister, Union Cabinet and Committees",
        "part_id": "PART-04",
        "part_name": "Part IV: Union Executive and Legislature",
        "thesis": "Articles 74-78, Real Executive, Collective Responsibility, Cabinet Committees",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "12.1",
                "title": "Foundation and Constitutional Genesis of Prime Minister, Union Cabinet and Committees",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 12.1",
                "scene_image": "polity/assets/img/scene-12-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "12.1",
                        "title": "Prime Minister, Union Cabinet and Committees : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Prime Minister, Union Cabinet and Committees",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Prime Minister, Union Cabinet and Committees : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Prime Minister, Union Cabinet and Committees, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "12.2",
                        "title": "Prime Minister, Union Cabinet and Committees : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Prime Minister, Union Cabinet and Committees",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Prime Minister, Union Cabinet and Committees : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Prime Minister, Union Cabinet and Committees, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "12.3",
                        "title": "Prime Minister, Union Cabinet and Committees : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Prime Minister, Union Cabinet and Committees",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Prime Minister, Union Cabinet and Committees : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Prime Minister, Union Cabinet and Committees, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "12.4",
                        "title": "Prime Minister, Union Cabinet and Committees : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Prime Minister, Union Cabinet and Committees",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Prime Minister, Union Cabinet and Committees : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Prime Minister, Union Cabinet and Committees, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "13": {
        "id": "13",
        "title": "Parliament I: Rajya Sabha, Lok Sabha and Officers",
        "part_id": "PART-04",
        "part_name": "Part IV: Union Executive and Legislature",
        "thesis": "Articles 79-99, Bicameralism, Presiding Officers, Anti-Defection 10th Schedule",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~30 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "13.1",
                "title": "Foundation and Constitutional Genesis of Parliament I: Rajya Sabha, Lok Sabha and Officers",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 13.1",
                "scene_image": "polity/assets/img/scene-13-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "13.1",
                        "title": "Parliament I: Rajya Sabha, Lok Sabha and Officers : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Parliament I: Rajya Sabha, Lok Sabha and Officers",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Parliament I: Rajya Sabha, Lok Sabha and Officers : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Parliament I: Rajya Sabha, Lok Sabha and Officers, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "13.2",
                        "title": "Parliament I: Rajya Sabha, Lok Sabha and Officers : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Parliament I: Rajya Sabha, Lok Sabha and Officers",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Parliament I: Rajya Sabha, Lok Sabha and Officers : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Parliament I: Rajya Sabha, Lok Sabha and Officers, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "13.3",
                        "title": "Parliament I: Rajya Sabha, Lok Sabha and Officers : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Parliament I: Rajya Sabha, Lok Sabha and Officers",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Parliament I: Rajya Sabha, Lok Sabha and Officers : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Parliament I: Rajya Sabha, Lok Sabha and Officers, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "13.4",
                        "title": "Parliament I: Rajya Sabha, Lok Sabha and Officers : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Parliament I: Rajya Sabha, Lok Sabha and Officers",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Parliament I: Rajya Sabha, Lok Sabha and Officers : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Parliament I: Rajya Sabha, Lok Sabha and Officers, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "14": {
        "id": "14",
        "title": "Parliament II: Legislative Procedure and Budget",
        "part_id": "PART-04",
        "part_name": "Part IV: Union Executive and Legislature",
        "thesis": "Ordinary Bills, Money Bills Art 110, Annual Financial Statement Art 112",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~35 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "14.1",
                "title": "Foundation and Constitutional Genesis of Parliament II: Legislative Procedure and Budget",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 14.1",
                "scene_image": "polity/assets/img/scene-14-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "14.1",
                        "title": "Parliament II: Legislative Procedure and Budget : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Parliament II: Legislative Procedure and Budget",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Parliament II: Legislative Procedure and Budget : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Parliament II: Legislative Procedure and Budget, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "14.2",
                        "title": "Parliament II: Legislative Procedure and Budget : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Parliament II: Legislative Procedure and Budget",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Parliament II: Legislative Procedure and Budget : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Parliament II: Legislative Procedure and Budget, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "14.3",
                        "title": "Parliament II: Legislative Procedure and Budget : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Parliament II: Legislative Procedure and Budget",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Parliament II: Legislative Procedure and Budget : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Parliament II: Legislative Procedure and Budget, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "14.4",
                        "title": "Parliament II: Legislative Procedure and Budget : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Parliament II: Legislative Procedure and Budget",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Parliament II: Legislative Procedure and Budget : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Parliament II: Legislative Procedure and Budget, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "15": {
        "id": "15",
        "title": "Parliamentary Committees, Forums and CAG",
        "part_id": "PART-04",
        "part_name": "Part IV: Union Executive and Legislature",
        "thesis": "Public Accounts Committee, Estimates Committee, CAG Articles 148-151",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "15.1",
                "title": "Foundation and Constitutional Genesis of Parliamentary Committees, Forums and CAG",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 15.1",
                "scene_image": "polity/assets/img/scene-15-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "15.1",
                        "title": "Parliamentary Committees, Forums and CAG : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Parliamentary Committees, Forums and CAG",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Parliamentary Committees, Forums and CAG : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Parliamentary Committees, Forums and CAG, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "15.2",
                        "title": "Parliamentary Committees, Forums and CAG : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Parliamentary Committees, Forums and CAG",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Parliamentary Committees, Forums and CAG : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Parliamentary Committees, Forums and CAG, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "15.3",
                        "title": "Parliamentary Committees, Forums and CAG : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Parliamentary Committees, Forums and CAG",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Parliamentary Committees, Forums and CAG : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Parliamentary Committees, Forums and CAG, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "15.4",
                        "title": "Parliamentary Committees, Forums and CAG : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Parliamentary Committees, Forums and CAG",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Parliamentary Committees, Forums and CAG : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Parliamentary Committees, Forums and CAG, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "16": {
        "id": "16",
        "title": "System of Government: Parliamentary vs Presidential",
        "part_id": "PART-04",
        "part_name": "Part IV: Union Executive and Legislature",
        "thesis": "Westminster Model vs American Presidential, Unitary vs Federal Dynamics",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~20 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "16.1",
                "title": "Foundation and Constitutional Genesis of System of Government: Parliamentary vs Presidential",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 16.1",
                "scene_image": "polity/assets/img/scene-16-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "16.1",
                        "title": "System of Government: Parliamentary vs Presidential : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to System of Government: Parliamentary vs Presidential",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for System of Government: Parliamentary vs Presidential : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting System of Government: Parliamentary vs Presidential, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "16.2",
                        "title": "System of Government: Parliamentary vs Presidential : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to System of Government: Parliamentary vs Presidential",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for System of Government: Parliamentary vs Presidential : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting System of Government: Parliamentary vs Presidential, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "16.3",
                        "title": "System of Government: Parliamentary vs Presidential : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to System of Government: Parliamentary vs Presidential",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for System of Government: Parliamentary vs Presidential : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting System of Government: Parliamentary vs Presidential, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "16.4",
                        "title": "System of Government: Parliamentary vs Presidential : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to System of Government: Parliamentary vs Presidential",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for System of Government: Parliamentary vs Presidential : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting System of Government: Parliamentary vs Presidential, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "17": {
        "id": "17",
        "title": "Governor of the State",
        "part_id": "PART-05",
        "part_name": "Part V: State Government and MP Institutions",
        "thesis": "Articles 153-162, Appointment, Discretionary Powers, Article 213 Ordinance, MP Cases",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~30 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "17.1",
                "title": "Foundation and Constitutional Genesis of Governor of the State",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 17.1",
                "scene_image": "polity/assets/img/scene-17-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "17.1",
                        "title": "Governor of the State : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Governor of the State",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Governor of the State : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Governor of the State, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "17.2",
                        "title": "Governor of the State : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Governor of the State",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Governor of the State : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Governor of the State, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "17.3",
                        "title": "Governor of the State : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Governor of the State",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Governor of the State : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Governor of the State, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "17.4",
                        "title": "Governor of the State : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Governor of the State",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Governor of the State : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Governor of the State, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "18": {
        "id": "18",
        "title": "Chief Minister and State Council of Ministers",
        "part_id": "PART-05",
        "part_name": "Part V: State Government and MP Institutions",
        "thesis": "Articles 163-167, State Executive, Advocate General of MP Article 165",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "18.1",
                "title": "Foundation and Constitutional Genesis of Chief Minister and State Council of Ministers",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 18.1",
                "scene_image": "polity/assets/img/scene-18-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "18.1",
                        "title": "Chief Minister and State Council of Ministers : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Chief Minister and State Council of Ministers",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Chief Minister and State Council of Ministers : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Chief Minister and State Council of Ministers, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "18.2",
                        "title": "Chief Minister and State Council of Ministers : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Chief Minister and State Council of Ministers",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Chief Minister and State Council of Ministers : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Chief Minister and State Council of Ministers, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "18.3",
                        "title": "Chief Minister and State Council of Ministers : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Chief Minister and State Council of Ministers",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Chief Minister and State Council of Ministers : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Chief Minister and State Council of Ministers, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "18.4",
                        "title": "Chief Minister and State Council of Ministers : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Chief Minister and State Council of Ministers",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Chief Minister and State Council of Ministers : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Chief Minister and State Council of Ministers, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "19": {
        "id": "19",
        "title": "State Legislature: Vidhan Sabha and Procedure",
        "part_id": "PART-05",
        "part_name": "Part V: State Government and MP Institutions",
        "thesis": "Articles 168-212, Vidhan Parishad Abolition/Creation, State Lawmaking",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "19.1",
                "title": "Foundation and Constitutional Genesis of State Legislature: Vidhan Sabha and Procedure",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 19.1",
                "scene_image": "polity/assets/img/scene-19-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "19.1",
                        "title": "State Legislature: Vidhan Sabha and Procedure : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to State Legislature: Vidhan Sabha and Procedure",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for State Legislature: Vidhan Sabha and Procedure : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting State Legislature: Vidhan Sabha and Procedure, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "19.2",
                        "title": "State Legislature: Vidhan Sabha and Procedure : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to State Legislature: Vidhan Sabha and Procedure",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for State Legislature: Vidhan Sabha and Procedure : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting State Legislature: Vidhan Sabha and Procedure, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "19.3",
                        "title": "State Legislature: Vidhan Sabha and Procedure : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to State Legislature: Vidhan Sabha and Procedure",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for State Legislature: Vidhan Sabha and Procedure : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting State Legislature: Vidhan Sabha and Procedure, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "19.4",
                        "title": "State Legislature: Vidhan Sabha and Procedure : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to State Legislature: Vidhan Sabha and Procedure",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for State Legislature: Vidhan Sabha and Procedure : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting State Legislature: Vidhan Sabha and Procedure, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "20": {
        "id": "20",
        "title": "MP State Legislature and Vallabh Bhawan",
        "part_id": "PART-05",
        "part_name": "Part V: State Government and MP Institutions",
        "thesis": "Indira Gandhi Vidhan Bhawan, MP Legislative Rules, Secretariat Structure",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "20.1",
                "title": "Foundation and Constitutional Genesis of MP State Legislature and Vallabh Bhawan",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 20.1",
                "scene_image": "polity/assets/img/scene-20-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "20.1",
                        "title": "MP State Legislature and Vallabh Bhawan : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to MP State Legislature and Vallabh Bhawan",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for MP State Legislature and Vallabh Bhawan : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting MP State Legislature and Vallabh Bhawan, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "20.2",
                        "title": "MP State Legislature and Vallabh Bhawan : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to MP State Legislature and Vallabh Bhawan",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for MP State Legislature and Vallabh Bhawan : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting MP State Legislature and Vallabh Bhawan, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "20.3",
                        "title": "MP State Legislature and Vallabh Bhawan : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to MP State Legislature and Vallabh Bhawan",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for MP State Legislature and Vallabh Bhawan : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting MP State Legislature and Vallabh Bhawan, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "20.4",
                        "title": "MP State Legislature and Vallabh Bhawan : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to MP State Legislature and Vallabh Bhawan",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for MP State Legislature and Vallabh Bhawan : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting MP State Legislature and Vallabh Bhawan, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "21": {
        "id": "21",
        "title": "Supreme Court of India: Collegium and Powers",
        "part_id": "PART-06",
        "part_name": "Part VI: Integrated Judiciary",
        "thesis": "Articles 124-147, Appointment, Original, Appellate, Advisory, Curative",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~35 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "21.1",
                "title": "Foundation and Constitutional Genesis of Supreme Court of India: Collegium and Powers",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 21.1",
                "scene_image": "polity/assets/img/scene-21-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "21.1",
                        "title": "Supreme Court of India: Collegium and Powers : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Supreme Court of India: Collegium and Powers",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Supreme Court of India: Collegium and Powers : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Supreme Court of India: Collegium and Powers, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "21.2",
                        "title": "Supreme Court of India: Collegium and Powers : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Supreme Court of India: Collegium and Powers",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Supreme Court of India: Collegium and Powers : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Supreme Court of India: Collegium and Powers, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "21.3",
                        "title": "Supreme Court of India: Collegium and Powers : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Supreme Court of India: Collegium and Powers",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Supreme Court of India: Collegium and Powers : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Supreme Court of India: Collegium and Powers, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "21.4",
                        "title": "Supreme Court of India: Collegium and Powers : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Supreme Court of India: Collegium and Powers",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Supreme Court of India: Collegium and Powers : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Supreme Court of India: Collegium and Powers, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "22": {
        "id": "22",
        "title": "High Courts: Focus on MP High Court Jabalpur",
        "part_id": "PART-06",
        "part_name": "Part VI: Integrated Judiciary",
        "thesis": "Articles 214-232, Jabalpur Principal Seat, Gwalior and Indore Benches",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~30 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "22.1",
                "title": "Foundation and Constitutional Genesis of High Courts: Focus on MP High Court Jabalpur",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 22.1",
                "scene_image": "polity/assets/img/scene-22-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "22.1",
                        "title": "High Courts: Focus on MP High Court Jabalpur : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to High Courts: Focus on MP High Court Jabalpur",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for High Courts: Focus on MP High Court Jabalpur : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting High Courts: Focus on MP High Court Jabalpur, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "22.2",
                        "title": "High Courts: Focus on MP High Court Jabalpur : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to High Courts: Focus on MP High Court Jabalpur",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for High Courts: Focus on MP High Court Jabalpur : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting High Courts: Focus on MP High Court Jabalpur, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "22.3",
                        "title": "High Courts: Focus on MP High Court Jabalpur : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to High Courts: Focus on MP High Court Jabalpur",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for High Courts: Focus on MP High Court Jabalpur : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting High Courts: Focus on MP High Court Jabalpur, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "22.4",
                        "title": "High Courts: Focus on MP High Court Jabalpur : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to High Courts: Focus on MP High Court Jabalpur",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for High Courts: Focus on MP High Court Jabalpur : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting High Courts: Focus on MP High Court Jabalpur, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "23": {
        "id": "23",
        "title": "Subordinate Courts and Gram Nyayalayas",
        "part_id": "PART-06",
        "part_name": "Part VI: Integrated Judiciary",
        "thesis": "District Courts, Gram Nyayalayas Act 2008, Lok Adalat, Fast Track Courts",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~20 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "23.1",
                "title": "Foundation and Constitutional Genesis of Subordinate Courts and Gram Nyayalayas",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 23.1",
                "scene_image": "polity/assets/img/scene-23-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "23.1",
                        "title": "Subordinate Courts and Gram Nyayalayas : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Subordinate Courts and Gram Nyayalayas",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Subordinate Courts and Gram Nyayalayas : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Subordinate Courts and Gram Nyayalayas, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "23.2",
                        "title": "Subordinate Courts and Gram Nyayalayas : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Subordinate Courts and Gram Nyayalayas",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Subordinate Courts and Gram Nyayalayas : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Subordinate Courts and Gram Nyayalayas, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "23.3",
                        "title": "Subordinate Courts and Gram Nyayalayas : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Subordinate Courts and Gram Nyayalayas",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Subordinate Courts and Gram Nyayalayas : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Subordinate Courts and Gram Nyayalayas, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "23.4",
                        "title": "Subordinate Courts and Gram Nyayalayas : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Subordinate Courts and Gram Nyayalayas",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Subordinate Courts and Gram Nyayalayas : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Subordinate Courts and Gram Nyayalayas, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "24": {
        "id": "24",
        "title": "Judicial Review, Activism and PIL",
        "part_id": "PART-06",
        "part_name": "Part VI: Integrated Judiciary",
        "thesis": "Basic Structure Review, Epistolary Jurisdiction, PIL Locus Standi Evolution",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "24.1",
                "title": "Foundation and Constitutional Genesis of Judicial Review, Activism and PIL",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 24.1",
                "scene_image": "polity/assets/img/scene-24-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "24.1",
                        "title": "Judicial Review, Activism and PIL : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Judicial Review, Activism and PIL",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Judicial Review, Activism and PIL : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Judicial Review, Activism and PIL, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "24.2",
                        "title": "Judicial Review, Activism and PIL : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Judicial Review, Activism and PIL",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Judicial Review, Activism and PIL : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Judicial Review, Activism and PIL, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "24.3",
                        "title": "Judicial Review, Activism and PIL : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Judicial Review, Activism and PIL",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Judicial Review, Activism and PIL : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Judicial Review, Activism and PIL, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "24.4",
                        "title": "Judicial Review, Activism and PIL : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Judicial Review, Activism and PIL",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Judicial Review, Activism and PIL : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Judicial Review, Activism and PIL, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "25": {
        "id": "25",
        "title": "Centre-State Relations: Three-Tier Federalism",
        "part_id": "PART-07",
        "part_name": "Part VII: Federalism, Inter-State Relations and Emergency",
        "thesis": "Seventh Schedule Lists, Administrative Directions, Financial Devolution",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~30 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "25.1",
                "title": "Foundation and Constitutional Genesis of Centre-State Relations: Three-Tier Federalism",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 25.1",
                "scene_image": "polity/assets/img/scene-25-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "25.1",
                        "title": "Centre-State Relations: Three-Tier Federalism : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Centre-State Relations: Three-Tier Federalism",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Centre-State Relations: Three-Tier Federalism : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Centre-State Relations: Three-Tier Federalism, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "25.2",
                        "title": "Centre-State Relations: Three-Tier Federalism : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Centre-State Relations: Three-Tier Federalism",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Centre-State Relations: Three-Tier Federalism : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Centre-State Relations: Three-Tier Federalism, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "25.3",
                        "title": "Centre-State Relations: Three-Tier Federalism : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Centre-State Relations: Three-Tier Federalism",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Centre-State Relations: Three-Tier Federalism : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Centre-State Relations: Three-Tier Federalism, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "25.4",
                        "title": "Centre-State Relations: Three-Tier Federalism : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Centre-State Relations: Three-Tier Federalism",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Centre-State Relations: Three-Tier Federalism : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Centre-State Relations: Three-Tier Federalism, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "26": {
        "id": "26",
        "title": "Inter-State Relations and Zonal Councils",
        "part_id": "PART-07",
        "part_name": "Part VII: Federalism, Inter-State Relations and Emergency",
        "thesis": "Inter-State Water Disputes Art 262, Inter-State Council Art 263",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~20 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "26.1",
                "title": "Foundation and Constitutional Genesis of Inter-State Relations and Zonal Councils",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 26.1",
                "scene_image": "polity/assets/img/scene-26-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "26.1",
                        "title": "Inter-State Relations and Zonal Councils : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Inter-State Relations and Zonal Councils",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Inter-State Relations and Zonal Councils : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Inter-State Relations and Zonal Councils, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "26.2",
                        "title": "Inter-State Relations and Zonal Councils : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Inter-State Relations and Zonal Councils",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Inter-State Relations and Zonal Councils : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Inter-State Relations and Zonal Councils, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "26.3",
                        "title": "Inter-State Relations and Zonal Councils : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Inter-State Relations and Zonal Councils",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Inter-State Relations and Zonal Councils : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Inter-State Relations and Zonal Councils, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "26.4",
                        "title": "Inter-State Relations and Zonal Councils : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Inter-State Relations and Zonal Councils",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Inter-State Relations and Zonal Councils : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Inter-State Relations and Zonal Councils, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "27": {
        "id": "27",
        "title": "Emergency Provisions: Articles 352, 356 and 360",
        "part_id": "PART-07",
        "part_name": "Part VII: Federalism, Inter-State Relations and Emergency",
        "thesis": "National Emergency, President Rule (Bommai Case), Financial Emergency",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~30 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "27.1",
                "title": "Foundation and Constitutional Genesis of Emergency Provisions: Articles 352, 356 and 360",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 27.1",
                "scene_image": "polity/assets/img/scene-27-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "27.1",
                        "title": "Emergency Provisions: Articles 352, 356 and 360 : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Emergency Provisions: Articles 352, 356 and 360",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Emergency Provisions: Articles 352, 356 and 360 : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Emergency Provisions: Articles 352, 356 and 360, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "27.2",
                        "title": "Emergency Provisions: Articles 352, 356 and 360 : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Emergency Provisions: Articles 352, 356 and 360",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Emergency Provisions: Articles 352, 356 and 360 : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Emergency Provisions: Articles 352, 356 and 360, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "27.3",
                        "title": "Emergency Provisions: Articles 352, 356 and 360 : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Emergency Provisions: Articles 352, 356 and 360",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Emergency Provisions: Articles 352, 356 and 360 : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Emergency Provisions: Articles 352, 356 and 360, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "27.4",
                        "title": "Emergency Provisions: Articles 352, 356 and 360 : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Emergency Provisions: Articles 352, 356 and 360",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Emergency Provisions: Articles 352, 356 and 360 : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Emergency Provisions: Articles 352, 356 and 360, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "28": {
        "id": "28",
        "title": "Panchayati Raj: 73rd Amendment and PESA 1996",
        "part_id": "PART-08",
        "part_name": "Part VIII: Local Self-Government and MP Panchayats",
        "thesis": "Eleventh Schedule, Gram Sabha, Bhuria Committee, Tribal Self-Rule",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~35 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "28.1",
                "title": "Foundation and Constitutional Genesis of Panchayati Raj: 73rd Amendment and PESA 1996",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 28.1",
                "scene_image": "polity/assets/img/scene-28-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "28.1",
                        "title": "Panchayati Raj: 73rd Amendment and PESA 1996 : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Panchayati Raj: 73rd Amendment and PESA 1996",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Panchayati Raj: 73rd Amendment and PESA 1996 : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Panchayati Raj: 73rd Amendment and PESA 1996, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "28.2",
                        "title": "Panchayati Raj: 73rd Amendment and PESA 1996 : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Panchayati Raj: 73rd Amendment and PESA 1996",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Panchayati Raj: 73rd Amendment and PESA 1996 : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Panchayati Raj: 73rd Amendment and PESA 1996, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "28.3",
                        "title": "Panchayati Raj: 73rd Amendment and PESA 1996 : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Panchayati Raj: 73rd Amendment and PESA 1996",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Panchayati Raj: 73rd Amendment and PESA 1996 : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Panchayati Raj: 73rd Amendment and PESA 1996, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "28.4",
                        "title": "Panchayati Raj: 73rd Amendment and PESA 1996 : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Panchayati Raj: 73rd Amendment and PESA 1996",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Panchayati Raj: 73rd Amendment and PESA 1996 : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Panchayati Raj: 73rd Amendment and PESA 1996, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "29": {
        "id": "29",
        "title": "MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022",
        "part_id": "PART-08",
        "part_name": "Part VIII: Local Self-Government and MP Panchayats",
        "thesis": "MP First State 1994, 3-Tier Structure, MP PESA 2022 Gram Sabha Powers",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~35 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "29.1",
                "title": "Foundation and Constitutional Genesis of MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 29.1",
                "scene_image": "polity/assets/img/scene-29-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "29.1",
                        "title": "MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022 : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022 : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "29.2",
                        "title": "MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022 : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022 : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "29.3",
                        "title": "MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022 : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022 : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "29.4",
                        "title": "MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022 : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022 : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "30": {
        "id": "30",
        "title": "Municipalities: 74th Amendment and MP Urban Governance",
        "part_id": "PART-08",
        "part_name": "Part VIII: Local Self-Government and MP Panchayats",
        "thesis": "Twelfth Schedule, Mayor-in-Council System MP, Municipal Reforms",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "30.1",
                "title": "Foundation and Constitutional Genesis of Municipalities: 74th Amendment and MP Urban Governance",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 30.1",
                "scene_image": "polity/assets/img/scene-30-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "30.1",
                        "title": "Municipalities: 74th Amendment and MP Urban Governance : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Municipalities: 74th Amendment and MP Urban Governance",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Municipalities: 74th Amendment and MP Urban Governance : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Municipalities: 74th Amendment and MP Urban Governance, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "30.2",
                        "title": "Municipalities: 74th Amendment and MP Urban Governance : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Municipalities: 74th Amendment and MP Urban Governance",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Municipalities: 74th Amendment and MP Urban Governance : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Municipalities: 74th Amendment and MP Urban Governance, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "30.3",
                        "title": "Municipalities: 74th Amendment and MP Urban Governance : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Municipalities: 74th Amendment and MP Urban Governance",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Municipalities: 74th Amendment and MP Urban Governance : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Municipalities: 74th Amendment and MP Urban Governance, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "30.4",
                        "title": "Municipalities: 74th Amendment and MP Urban Governance : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Municipalities: 74th Amendment and MP Urban Governance",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Municipalities: 74th Amendment and MP Urban Governance : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Municipalities: 74th Amendment and MP Urban Governance, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "31": {
        "id": "31",
        "title": "Election Commission of India and MP SEC",
        "part_id": "PART-09",
        "part_name": "Part IX: Constitutional and Statutory Bodies",
        "thesis": "Article 324, Model Code of Conduct, MP State Election Commission Art 243K",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "31.1",
                "title": "Foundation and Constitutional Genesis of Election Commission of India and MP SEC",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 31.1",
                "scene_image": "polity/assets/img/scene-31-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "31.1",
                        "title": "Election Commission of India and MP SEC : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Election Commission of India and MP SEC",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Election Commission of India and MP SEC : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Election Commission of India and MP SEC, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "31.2",
                        "title": "Election Commission of India and MP SEC : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Election Commission of India and MP SEC",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Election Commission of India and MP SEC : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Election Commission of India and MP SEC, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "31.3",
                        "title": "Election Commission of India and MP SEC : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Election Commission of India and MP SEC",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Election Commission of India and MP SEC : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Election Commission of India and MP SEC, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "31.4",
                        "title": "Election Commission of India and MP SEC : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Election Commission of India and MP SEC",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Election Commission of India and MP SEC : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Election Commission of India and MP SEC, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "32": {
        "id": "32",
        "title": "UPSC and MPPSC: Structure and Functions",
        "part_id": "PART-09",
        "part_name": "Part IX: Constitutional and Statutory Bodies",
        "thesis": "Articles 315-323, Civil Services Examination, MPPSC Indore Organisation",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "32.1",
                "title": "Foundation and Constitutional Genesis of UPSC and MPPSC: Structure and Functions",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 32.1",
                "scene_image": "polity/assets/img/scene-32-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "32.1",
                        "title": "UPSC and MPPSC: Structure and Functions : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to UPSC and MPPSC: Structure and Functions",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for UPSC and MPPSC: Structure and Functions : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting UPSC and MPPSC: Structure and Functions, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "32.2",
                        "title": "UPSC and MPPSC: Structure and Functions : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to UPSC and MPPSC: Structure and Functions",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for UPSC and MPPSC: Structure and Functions : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting UPSC and MPPSC: Structure and Functions, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "32.3",
                        "title": "UPSC and MPPSC: Structure and Functions : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to UPSC and MPPSC: Structure and Functions",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for UPSC and MPPSC: Structure and Functions : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting UPSC and MPPSC: Structure and Functions, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "32.4",
                        "title": "UPSC and MPPSC: Structure and Functions : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to UPSC and MPPSC: Structure and Functions",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for UPSC and MPPSC: Structure and Functions : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting UPSC and MPPSC: Structure and Functions, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "33": {
        "id": "33",
        "title": "Finance Commission: Union and MP SFC",
        "part_id": "PART-09",
        "part_name": "Part IX: Constitutional and Statutory Bodies",
        "thesis": "Article 280, Horizontal Devolution, MP State Finance Commission Art 243I",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "33.1",
                "title": "Foundation and Constitutional Genesis of Finance Commission: Union and MP SFC",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 33.1",
                "scene_image": "polity/assets/img/scene-33-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "33.1",
                        "title": "Finance Commission: Union and MP SFC : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Finance Commission: Union and MP SFC",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Finance Commission: Union and MP SFC : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Finance Commission: Union and MP SFC, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "33.2",
                        "title": "Finance Commission: Union and MP SFC : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Finance Commission: Union and MP SFC",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Finance Commission: Union and MP SFC : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Finance Commission: Union and MP SFC, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "33.3",
                        "title": "Finance Commission: Union and MP SFC : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Finance Commission: Union and MP SFC",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Finance Commission: Union and MP SFC : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Finance Commission: Union and MP SFC, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "33.4",
                        "title": "Finance Commission: Union and MP SFC : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Finance Commission: Union and MP SFC",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Finance Commission: Union and MP SFC : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Finance Commission: Union and MP SFC, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "34": {
        "id": "34",
        "title": "National Commissions: SC, ST, OBC and Minorities",
        "part_id": "PART-09",
        "part_name": "Part IX: Constitutional and Statutory Bodies",
        "thesis": "Articles 338, 338A, 338B, 102nd Amendment, Special Officer Linguistic Minorities",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~25 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "34.1",
                "title": "Foundation and Constitutional Genesis of National Commissions: SC, ST, OBC and Minorities",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 34.1",
                "scene_image": "polity/assets/img/scene-34-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "34.1",
                        "title": "National Commissions: SC, ST, OBC and Minorities : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to National Commissions: SC, ST, OBC and Minorities",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for National Commissions: SC, ST, OBC and Minorities : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting National Commissions: SC, ST, OBC and Minorities, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "34.2",
                        "title": "National Commissions: SC, ST, OBC and Minorities : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to National Commissions: SC, ST, OBC and Minorities",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for National Commissions: SC, ST, OBC and Minorities : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting National Commissions: SC, ST, OBC and Minorities, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "34.3",
                        "title": "National Commissions: SC, ST, OBC and Minorities : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to National Commissions: SC, ST, OBC and Minorities",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for National Commissions: SC, ST, OBC and Minorities : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting National Commissions: SC, ST, OBC and Minorities, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "34.4",
                        "title": "National Commissions: SC, ST, OBC and Minorities : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to National Commissions: SC, ST, OBC and Minorities",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for National Commissions: SC, ST, OBC and Minorities : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting National Commissions: SC, ST, OBC and Minorities, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "35": {
        "id": "35",
        "title": "NITI Aayog and MP State Planning Commission",
        "part_id": "PART-09",
        "part_name": "Part IX: Constitutional and Statutory Bodies",
        "thesis": "Governing Council, Aspirational Districts, MP State NITI Aayog AIGGPA",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~20 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "35.1",
                "title": "Foundation and Constitutional Genesis of NITI Aayog and MP State Planning Commission",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 35.1",
                "scene_image": "polity/assets/img/scene-35-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "35.1",
                        "title": "NITI Aayog and MP State Planning Commission : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to NITI Aayog and MP State Planning Commission",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for NITI Aayog and MP State Planning Commission : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting NITI Aayog and MP State Planning Commission, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "35.2",
                        "title": "NITI Aayog and MP State Planning Commission : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to NITI Aayog and MP State Planning Commission",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for NITI Aayog and MP State Planning Commission : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting NITI Aayog and MP State Planning Commission, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "35.3",
                        "title": "NITI Aayog and MP State Planning Commission : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to NITI Aayog and MP State Planning Commission",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for NITI Aayog and MP State Planning Commission : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting NITI Aayog and MP State Planning Commission, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "35.4",
                        "title": "NITI Aayog and MP State Planning Commission : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to NITI Aayog and MP State Planning Commission",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for NITI Aayog and MP State Planning Commission : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting NITI Aayog and MP State Planning Commission, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "36": {
        "id": "36",
        "title": "Human Rights and Information Commissions",
        "part_id": "PART-09",
        "part_name": "Part IX: Constitutional and Statutory Bodies",
        "thesis": "Protection of Human Rights Act 1993, RTI Act 2005, MP State Commissions",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~20 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "36.1",
                "title": "Foundation and Constitutional Genesis of Human Rights and Information Commissions",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 36.1",
                "scene_image": "polity/assets/img/scene-36-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "36.1",
                        "title": "Human Rights and Information Commissions : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Human Rights and Information Commissions",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Human Rights and Information Commissions : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Human Rights and Information Commissions, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "36.2",
                        "title": "Human Rights and Information Commissions : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Human Rights and Information Commissions",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Human Rights and Information Commissions : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Human Rights and Information Commissions, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "36.3",
                        "title": "Human Rights and Information Commissions : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Human Rights and Information Commissions",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Human Rights and Information Commissions : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Human Rights and Information Commissions, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "36.4",
                        "title": "Human Rights and Information Commissions : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Human Rights and Information Commissions",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Human Rights and Information Commissions : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Human Rights and Information Commissions, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "37": {
        "id": "37",
        "title": "CVC, CBI, Lokpal and MP Lokayukta",
        "part_id": "PART-09",
        "part_name": "Part IX: Constitutional and Statutory Bodies",
        "thesis": "Lokpal and Lokayuktas Act 2013, MP Lokayukta Adhiniyam 1981, Anti-Corruption",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~20 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "37.1",
                "title": "Foundation and Constitutional Genesis of CVC, CBI, Lokpal and MP Lokayukta",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 37.1",
                "scene_image": "polity/assets/img/scene-37-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "37.1",
                        "title": "CVC, CBI, Lokpal and MP Lokayukta : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to CVC, CBI, Lokpal and MP Lokayukta",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for CVC, CBI, Lokpal and MP Lokayukta : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting CVC, CBI, Lokpal and MP Lokayukta, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "37.2",
                        "title": "CVC, CBI, Lokpal and MP Lokayukta : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to CVC, CBI, Lokpal and MP Lokayukta",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for CVC, CBI, Lokpal and MP Lokayukta : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting CVC, CBI, Lokpal and MP Lokayukta, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "37.3",
                        "title": "CVC, CBI, Lokpal and MP Lokayukta : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to CVC, CBI, Lokpal and MP Lokayukta",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for CVC, CBI, Lokpal and MP Lokayukta : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting CVC, CBI, Lokpal and MP Lokayukta, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "37.4",
                        "title": "CVC, CBI, Lokpal and MP Lokayukta : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to CVC, CBI, Lokpal and MP Lokayukta",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for CVC, CBI, Lokpal and MP Lokayukta : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting CVC, CBI, Lokpal and MP Lokayukta, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "38": {
        "id": "38",
        "title": "Scheduled and Tribal Areas: Schedules V and VI",
        "part_id": "PART-10",
        "part_name": "Part X: Special Provisions and MP State Administration",
        "thesis": "Fifth Schedule, Tribal Advisory Council, MP Scheduled Areas Governance",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~30 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "38.1",
                "title": "Foundation and Constitutional Genesis of Scheduled and Tribal Areas: Schedules V and VI",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 38.1",
                "scene_image": "polity/assets/img/scene-38-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "38.1",
                        "title": "Scheduled and Tribal Areas: Schedules V and VI : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Scheduled and Tribal Areas: Schedules V and VI",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Scheduled and Tribal Areas: Schedules V and VI : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Scheduled and Tribal Areas: Schedules V and VI, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "38.2",
                        "title": "Scheduled and Tribal Areas: Schedules V and VI : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Scheduled and Tribal Areas: Schedules V and VI",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Scheduled and Tribal Areas: Schedules V and VI : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Scheduled and Tribal Areas: Schedules V and VI, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "38.3",
                        "title": "Scheduled and Tribal Areas: Schedules V and VI : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Scheduled and Tribal Areas: Schedules V and VI",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Scheduled and Tribal Areas: Schedules V and VI : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Scheduled and Tribal Areas: Schedules V and VI, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "38.4",
                        "title": "Scheduled and Tribal Areas: Schedules V and VI : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Scheduled and Tribal Areas: Schedules V and VI",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Scheduled and Tribal Areas: Schedules V and VI : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Scheduled and Tribal Areas: Schedules V and VI, strictly zero raster text."
                    }
                ]
            }
        ]
    },
    "39": {
        "id": "39",
        "title": "Administrative Structure of Madhya Pradesh",
        "part_id": "PART-10",
        "part_name": "Part X: Special Provisions and MP State Administration",
        "thesis": "Chief Secretary, Secretariat Vallabh Bhawan, Commissioner, Collector, Patwari",
        "exam_scope": "MPPSC General Studies Paper 2, Part A. Weightage: ~30 marks.",
        "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
        "topics": [
            {
                "topic_id": "39.1",
                "title": "Foundation and Constitutional Genesis of Administrative Structure of Madhya Pradesh",
                "scope": "Origins, constitutional text, and institutional machinery",
                "stepper_svg": "SVG Stepper for 39.1",
                "scene_image": "polity/assets/img/scene-39-01.jpg",
                "subtopics": [
                    {
                        "subtopic_id": "39.1",
                        "title": "Administrative Structure of Madhya Pradesh : Module 1",
                        "trigger": "Historical catalyst and systemic friction leading to Administrative Structure of Madhya Pradesh",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Administrative Structure of Madhya Pradesh : Module 1 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Administrative Structure of Madhya Pradesh, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "39.2",
                        "title": "Administrative Structure of Madhya Pradesh : Module 2",
                        "trigger": "Historical catalyst and systemic friction leading to Administrative Structure of Madhya Pradesh",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Administrative Structure of Madhya Pradesh : Module 2 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Administrative Structure of Madhya Pradesh, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "39.3",
                        "title": "Administrative Structure of Madhya Pradesh : Module 3",
                        "trigger": "Historical catalyst and systemic friction leading to Administrative Structure of Madhya Pradesh",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Administrative Structure of Madhya Pradesh : Module 3 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Administrative Structure of Madhya Pradesh, strictly zero raster text."
                    },
                    {
                        "subtopic_id": "39.4",
                        "title": "Administrative Structure of Madhya Pradesh : Module 4",
                        "trigger": "Historical catalyst and systemic friction leading to Administrative Structure of Madhya Pradesh",
                        "mechanism": "Constitutional clauses, statutory procedures, and balance of power",
                        "outcome": "Established constitutional jurisprudence and administrative standard",
                        "exam_trap": "Common State PSC chronological or sub-clause distinction trap",
                        "svg_spec": "SVG Flowchart for Administrative Structure of Madhya Pradesh : Module 4 (viewBox 0 0 1000 680)",
                        "image_prompt": "Period accurate editorial engraving depicting Administrative Structure of Madhya Pradesh, strictly zero raster text."
                    }
                ]
            }
        ]
    }
}

def get_chapter(chapter_id: str):
    return CHAPTERS_CATALOG.get(chapter_id) or CHAPTERS_CATALOG.get(chapter_id.zfill(2)) or CHAPTERS_CATALOG.get(chapter_id.upper())

def get_all_chapters():
    return list(CHAPTERS_CATALOG.values())

def get_subtopic(chapter_id: str, subtopic_id: str):
    ch = get_chapter(chapter_id)
    if not ch:
        return None
    for t in ch.get("topics", []):
        for s in t.get("subtopics", []):
            if s.get("subtopic_id") == subtopic_id:
                return s
    return None





# TR-08 / F-18 fix: the "legacy alias" block that used to sit here assigned
# CHAPTERS_CATALOG["01A"|"01B"|"01C"] = CHAPTERS_CATALOG.get("01", {}).
# Key "01" never existed at top level, so the assignment silently replaced the
# authored 01A chapter (9 fields including visual_planning) with an empty dict
# and fabricated two empty phantom chapters. The aliases are removed; 01A now
# serves its real catalog content. 01B and 01C are genuinely absent from this
# catalog and are logged as F-19 for Kilo to author from the canonical dossiers
# at subjects/polity/01-blueprints/canonical/part-01/ch-01b and ch-01c.
# Arena must not invent chapter content, so no placeholder entries are added.

# Indexed dictionaries derived from CHAPTERS_CATALOG
TOPICS_CATALOG = {}
SUBTOPICS_CATALOG = {}
SUBATOMIC_ATOMS_ENRICHED = {}

# Map legacy station IDs to subtopics
STATION_MAP = {
    "STATION-p1-s1": "01.1.1",
    "STATION-p1-s2": "01.1.1",
    "STATION-p1-s3": "01.1.2",
    "STATION-p1-s4": "01.1.3",
    "STATION-p1-s5": "01.2.1",
    "STATION-p1-s6": "01.2.1",
    "STATION-p1-s7": "01.2.2",
    "STATION-p1-s8": "01.2.3",
    "STATION-p1-s9": "01.2.4",
    "STATION-p1-s10": "01.2.5",
    "STATION-p1-s11": "01.2.6",
    "STATION-p1-s12": "01.2.7",
    "STATION-p1-s13": "01.3.1",
    "STATION-p1-s14": "01.3.2",
    "STATION-p1-s15": "01.3.3",
    "STATION-p1-s16": "01.3.4",
    "STATION-p1-s17": "01.3.5",
    "STATION-p1-s18": "01.3.7"
}

for ch_id, ch_data in list(CHAPTERS_CATALOG.items()):
    # TR-08 / F-20 fix: this guard used to hard-skip the chapter ids
    # "01A", "01B" and "01C". Chapter 01A holds four authored topics whose
    # subtopic ids (01.1.1, 01.1.2, ...) are the targets of all 18 STATION_MAP
    # entries, so the skip left every Part 1 station unresolvable and
    # SUBATOMIC_ATOMS_ENRICHED permanently empty. Skipping only chapters that
    # genuinely carry no topics preserves the original defensive intent
    # without hiding authored content. 01B and 01C are absent from the catalog
    # literal and remain logged as F-19 for Kilo to author.
    if not ch_data.get('topics'):
        continue
    for topic in ch_data.get('topics', []):
        t_id = topic.get('topic_id', '')
        topic_copy = dict(topic)
        topic_copy['id'] = t_id
        topic_copy['chapter_id'] = ch_id
        topic_copy['chapter_title'] = ch_data.get('title', '')
        TOPICS_CATALOG[t_id] = topic_copy
        for sub in topic.get('subtopics', []):
            s_id = sub.get('subtopic_id', '')
            sub_copy = dict(sub)
            sub_copy['id'] = s_id
            sub_copy['chapter_id'] = ch_id
            sub_copy['topic_id'] = t_id
            SUBTOPICS_CATALOG[s_id] = sub_copy
            for atom in sub.get('subatomic_atoms', []):
                a_id = atom.get('atom_id', '')
                if a_id:
                    atom_copy = dict(atom)
                    atom_copy['id'] = a_id
                    atom_copy['chapter_id'] = ch_id
                    atom_copy['topic_id'] = t_id
                    atom_copy['subtopic_id'] = s_id
                    SUBATOMIC_ATOMS_ENRICHED[a_id] = atom_copy
                    SUBATOMIC_ATOMS_ENRICHED[s_id] = atom_copy
                    # Also map legacy station keys
                    for st_k, st_target in STATION_MAP.items():
                        if st_target == s_id:
                            SUBATOMIC_ATOMS_ENRICHED[st_k] = atom_copy


# ---------------------------------------------------------------------------
# Canonical atom layer (owner ruling QA-10, cycle 6; finding F-21)
#
# Ruling: standardize on hierarchical dot notation such as "01A.1" so frontend
# routes resolve without 404s.
#
# Evidence that decided the implementation: the canonical dossiers under
# 01-blueprints/canonical/part-01/ch-01a/subtopics/ are the authoritative
# authored content for ids 01A.1 to 01A.5, while the legacy entries above
# (01.1.1 to 01.4.3) decompose a much broader 1600 to 1950 arc. The two schemes
# are different granularities over different spans, so aliasing one onto the
# other would bind authored content to the wrong identifiers. Instead the
# canonical dossiers are loaded as the source of truth for the canonical ids and
# the legacy ids keep resolving, so neither scheme 404s.
#
# This derivation is additive and asserts that it never clobbers an existing
# entry, which is the rule recorded after the F-18 alias block destroyed
# chapter 01A. Content is parsed from the dossier files rather than duplicated
# into this literal, so there is exactly one source of truth and no drift.
# ---------------------------------------------------------------------------

CANONICAL_SUBTOPIC_DIRS = {
    "01A": os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "01-blueprints", "canonical", "part-01", "ch-01a", "subtopics"),
}

# Published crosswalk from canonical atom id to legacy catalog ids. None means
# the legacy catalog has no counterpart, which is itself a finding: the legacy
# chapter 01A never covered Surat, Swally, the Roe embassy, the Presidency
# triad, Mayor's Courts, the Farrukhsiyar farman, the Dastak fracture or
# Plassey. Recorded as F-22 rather than silently mapped.
CANONICAL_CROSSWALK = {
    "01A.1": {"legacy_ids": ["01.1.1"],
              "basis": "both cover the Royal Charter of 31 December 1600 and the mercantile monopoly"},
    "01A.2": {"legacy_ids": [],
              "basis": "no legacy counterpart: Surat factory, Swally and the Roe embassy are absent from the legacy catalog"},
    "01A.3": {"legacy_ids": [],
              "basis": "no legacy counterpart: Crown devolution, the Presidency triad and Mayor's Courts are absent"},
    "01A.4": {"legacy_ids": [],
              "basis": "no legacy counterpart: the Farrukhsiyar farman of 1717 and the Dastak fracture are absent"},
    "01A.5": {"legacy_ids": ["01.1.2"],
              "basis": "partial: legacy 01.1.2 covers the Treaty of Allahabad and the 1765 Diwani, which is the bridge half of this atom; the Plassey crisis half has no legacy counterpart"},
}

_PILLAR_KEYS = {"1": "trigger", "2": "mechanism", "3": "outcome", "4": "exam_trap"}
_SECTION_KEYS = {
    "3": "source_citations",
    "4": "svg_spec",
    "5": "image_prompt",
    "6": "sketch_45s",
    "7": "model_answers",
    "8": "contemporary",
}
CANONICAL_LOAD_REPORT = {"loaded": [], "missing_files": [], "missing_sections": {}, "dash_violations": []}


def _parse_canonical_dossier(path):
    """Parse one Subtopic Atom Blueprint into the catalog subtopic shape.

    Fields that the dossier does not contain are omitted rather than filled with
    placeholder text, so an absence stays visible to the caller.
    """
    text = open(path, encoding="utf-8").read()
    out = {}
    m = re.search(r"^# Subtopic Atom Blueprint: \[(?P<sid>[0-9A-Z.]+)\] (?P<title>.+)$", text, re.M)
    if not m:
        return None
    out["subtopic_id"] = m.group("sid")
    out["title"] = m.group("title").strip()
    for num, key in _PILLAR_KEYS.items():
        pm = re.search(r"^- \*\*" + num + r"\.[^*]*\*\*\s*(?P<body>.+)$", text, re.M)
        if pm:
            out[key] = pm.group("body").strip()
    parts = re.split(r"^## ", text, flags=re.M)
    for part in parts:
        hm = re.match(r"(?P<num>[0-9]+)\.\s", part)
        if not hm:
            continue
        key = _SECTION_KEYS.get(hm.group("num"))
        if not key:
            continue
        body = part.split("\n", 1)[1] if "\n" in part else ""
        body = re.split(r"^---\s*$", body, flags=re.M)[0].strip()
        if body:
            out[key] = body
    cw = CANONICAL_CROSSWALK.get(out["subtopic_id"], {})
    out["legacy_ids"] = cw.get("legacy_ids", [])
    out["crosswalk_basis"] = cw.get("basis", "not assessed")
    # repo-relative, so the value matches how every audit document cites paths
    repo_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    out["source_path"] = os.path.relpath(path, repo_root).replace(os.sep, "/")
    out["dossier_status"] = "VERIFIED SOURCED: parsed from the canonical Subtopic Atom Blueprint at import time"
    return out


def attach_canonical_atoms():
    """Additively attach canonical atoms to their chapters. Never clobbers."""
    for ch_id, d in CANONICAL_SUBTOPIC_DIRS.items():
        ch = CHAPTERS_CATALOG.get(ch_id)
        if ch is None:
            CANONICAL_LOAD_REPORT["missing_files"].append(f"chapter {ch_id} absent from catalog")
            continue
        atoms = []
        for f in sorted(glob.glob(os.path.join(d, f"subtopic-{ch_id}.*.md"))):
            parsed = _parse_canonical_dossier(f)
            if parsed is None:
                CANONICAL_LOAD_REPORT["missing_files"].append(os.path.basename(f))
                continue
            sid = parsed["subtopic_id"]
            for key, value in parsed.items():
                if isinstance(value, str) and ("\u2014" in value or "\u2013" in value):
                    CANONICAL_LOAD_REPORT["dash_violations"].append(f"{sid}:{key}")
            expected = {"trigger", "mechanism", "outcome", "exam_trap", "svg_spec",
                        "image_prompt", "model_answers", "sketch_45s", "contemporary",
                        "source_citations"}
            absent = sorted(expected - set(parsed))
            if absent:
                CANONICAL_LOAD_REPORT["missing_sections"][sid] = absent
            assert sid not in SUBTOPICS_CATALOG, f"canonical id {sid} would clobber an existing entry"
            atoms.append(parsed)
        if not atoms:
            CANONICAL_LOAD_REPORT["missing_files"].append(f"no dossiers found for {ch_id} in {d}")
            continue
        group_id = f"{ch_id}.canonical"
        existing = [t.get("topic_id") for t in ch.get("topics", [])]
        assert group_id not in existing, f"topic group {group_id} already exists"
        for t in ch.get("topics", []):
            for sub in t.get("subtopics", []):
                assert sub.get("subtopic_id") not in {a["subtopic_id"] for a in atoms}, \
                    "canonical atom id collides with a legacy subtopic id"
        ch.setdefault("topics", []).append({
            "topic_id": group_id,
            "title": f"Canonical Atom Decomposition of Chapter {ch_id} (authoritative, parsed from the blueprint dossiers)",
            "scope": "Canonical Subtopic Atom Blueprints under 01-blueprints/canonical, served under the standardized hierarchical dot notation per owner ruling QA-10",
            "chapter_id": ch_id,
            "subtopics": atoms,
        })
        TOPICS_CATALOG[group_id] = ch["topics"][-1]
        for a in atoms:
            entry = dict(a)
            entry["id"] = a["subtopic_id"]
            entry["chapter_id"] = ch_id
            entry["topic_id"] = group_id
            SUBTOPICS_CATALOG[a["subtopic_id"]] = entry
            CANONICAL_LOAD_REPORT["loaded"].append(a["subtopic_id"])


attach_canonical_atoms()
