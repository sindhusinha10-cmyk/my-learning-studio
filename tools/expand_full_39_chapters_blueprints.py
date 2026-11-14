# Expand Full 39-Chapter Blueprint Suite & Visual Scaffolding Engine
# Generates comprehensive 4-tier hierarchical blueprints for all 39 Chapters across 10 Parts
# Invariants: Strict Zero-Dash rule (0 em-dashes, 0 en-dashes); Canonical citations only

import os
import sys
import json
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = Path("f:/Code by Akshat/mppsc")
BLUEPRINTS_DIR = BASE_DIR / "subjects" / "polity" / "01-blueprints"
CATALOG_PATH = BASE_DIR / "subjects" / "polity" / "hierarchical_catalog.py"

BLUEPRINTS_DIR.mkdir(parents=True, exist_ok=True)

# 39 Chapters Master Metadata
PARTS_STRUCTURE = [
    {
        "part_id": "part-01",
        "part_name": "Part I: Constitutional Foundations",
        "chapters": [
            ("01A", "Trading Company Rule (1600-1765)", "From Queen Elizabeth Charter 1600 to Treaty of Allahabad 1765", 25),
            ("01B", "Company Diwani and Regulating Acts (1765-1853)", "Parliamentary supervision from Regulating Act 1773 to Charter Act 1853", 30),
            ("01C", "Crown Rule and Transfer of Power (1858-1947)", "Direct Crown governance from Act of 1858 to Indian Independence Act 1947", 30),
            ("02", "Making of the Constitution (1946-1950)", "Cabinet Mission, Constituent Assembly, Committees, and Drafting", 35),
            ("03", "Preamble and Philosophical Foundations", "Ideals, Sovereignty, Socialist, Secular, Democratic, Republic, Amendability", 25),
            ("04", "Salient Features and Constitutional Blends", "Rigidity vs Flexibility, Federal with Unitary Bias, Synthesis of Sovereignties", 25)
        ]
    },
    {
        "part_id": "part-02",
        "part_name": "Part II: Territory and Citizenship",
        "chapters": [
            ("05", "Union and its Territory and State Reorganisation", "Articles 1-4, Integration of Princely States, Fazl Ali Commission, MP Creation", 20),
            ("06", "Citizenship and Nationality Law", "Articles 5-11, Citizenship Act 1955, Modes of Acquisition and Loss, CAA 2019", 20)
        ]
    },
    {
        "part_id": "part-03",
        "part_name": "Part III: Fundamental Rights and Duties",
        "chapters": [
            ("07", "Fundamental Rights I: Equality and Liberty", "Articles 14-22, Reasonable Classification, Due Process, Personal Liberty", 35),
            ("08", "Fundamental Rights II: Religion, Culture and Writs", "Articles 23-35, Freedom of Religion, Minority Rights, Article 32 Writs", 35),
            ("09", "Directive Principles of State Policy", "Articles 36-51, Socialistic, Gandhian, Liberal-Intellectual, FR vs DPSP", 25),
            ("10", "Fundamental Duties and Basic Structure Doctrine", "Article 51A, Swaran Singh, Article 368, Kesavananda to Minerva Mills", 30)
        ]
    },
    {
        "part_id": "part-04",
        "part_name": "Part IV: Union Executive and Legislature",
        "chapters": [
            ("11", "President and Vice-President of India", "Articles 52-73, Election Formula, Impeachment, Ordinance, Pardoning Power", 30),
            ("12", "Prime Minister, Union Cabinet and Committees", "Articles 74-78, Real Executive, Collective Responsibility, Cabinet Committees", 25),
            ("13", "Parliament I: Rajya Sabha, Lok Sabha and Officers", "Articles 79-99, Bicameralism, Presiding Officers, Anti-Defection 10th Schedule", 30),
            ("14", "Parliament II: Legislative Procedure and Budget", "Ordinary Bills, Money Bills Art 110, Annual Financial Statement Art 112", 35),
            ("15", "Parliamentary Committees, Forums and CAG", "Public Accounts Committee, Estimates Committee, CAG Articles 148-151", 25),
            ("16", "System of Government: Parliamentary vs Presidential", "Westminster Model vs American Presidential, Unitary vs Federal Dynamics", 20)
        ]
    },
    {
        "part_id": "part-05",
        "part_name": "Part V: State Government and MP Institutions",
        "chapters": [
            ("17", "Governor of the State", "Articles 153-162, Appointment, Discretionary Powers, Article 213 Ordinance, MP Cases", 30),
            ("18", "Chief Minister and State Council of Ministers", "Articles 163-167, State Executive, Advocate General of MP Article 165", 25),
            ("19", "State Legislature: Vidhan Sabha and Procedure", "Articles 168-212, Vidhan Parishad Abolition/Creation, State Lawmaking", 25),
            ("20", "MP State Legislature and Vallabh Bhawan", "Indira Gandhi Vidhan Bhawan, MP Legislative Rules, Secretariat Structure", 25)
        ]
    },
    {
        "part_id": "part-06",
        "part_name": "Part VI: Integrated Judiciary",
        "chapters": [
            ("21", "Supreme Court of India: Collegium and Powers", "Articles 124-147, Appointment, Original, Appellate, Advisory, Curative", 35),
            ("22", "High Courts: Focus on MP High Court Jabalpur", "Articles 214-232, Jabalpur Principal Seat, Gwalior and Indore Benches", 30),
            ("23", "Subordinate Courts and Gram Nyayalayas", "District Courts, Gram Nyayalayas Act 2008, Lok Adalat, Fast Track Courts", 20),
            ("24", "Judicial Review, Activism and PIL", "Basic Structure Review, Epistolary Jurisdiction, PIL Locus Standi Evolution", 25)
        ]
    },
    {
        "part_id": "part-07",
        "part_name": "Part VII: Federalism, Inter-State Relations and Emergency",
        "chapters": [
            ("25", "Centre-State Relations: Three-Tier Federalism", "Seventh Schedule Lists, Administrative Directions, Financial Devolution", 30),
            ("26", "Inter-State Relations and Zonal Councils", "Inter-State Water Disputes Art 262, Inter-State Council Art 263", 20),
            ("27", "Emergency Provisions: Articles 352, 356 and 360", "National Emergency, President Rule (Bommai Case), Financial Emergency", 30)
        ]
    },
    {
        "part_id": "part-08",
        "part_name": "Part VIII: Local Self-Government and MP Panchayats",
        "chapters": [
            ("28", "Panchayati Raj: 73rd Amendment and PESA 1996", "Eleventh Schedule, Gram Sabha, Bhuria Committee, Tribal Self-Rule", 35),
            ("29", "MP Panchayati Raj Adhiniyam 1993 and PESA Rules 2022", "MP First State 1994, 3-Tier Structure, MP PESA 2022 Gram Sabha Powers", 35),
            ("30", "Municipalities: 74th Amendment and MP Urban Governance", "Twelfth Schedule, Mayor-in-Council System MP, Municipal Reforms", 25)
        ]
    },
    {
        "part_id": "part-09",
        "part_name": "Part IX: Constitutional and Statutory Bodies",
        "chapters": [
            ("31", "Election Commission of India and MP SEC", "Article 324, Model Code of Conduct, MP State Election Commission Art 243K", 25),
            ("32", "UPSC and MPPSC: Structure and Functions", "Articles 315-323, Civil Services Examination, MPPSC Indore Organisation", 25),
            ("33", "Finance Commission: Union and MP SFC", "Article 280, Horizontal Devolution, MP State Finance Commission Art 243I", 25),
            ("34", "National Commissions: SC, ST, OBC and Minorities", "Articles 338, 338A, 338B, 102nd Amendment, Special Officer Linguistic Minorities", 25),
            ("35", "NITI Aayog and MP State Planning Commission", "Governing Council, Aspirational Districts, MP State NITI Aayog AIGGPA", 20),
            ("36", "Human Rights and Information Commissions", "Protection of Human Rights Act 1993, RTI Act 2005, MP State Commissions", 20),
            ("37", "CVC, CBI, Lokpal and MP Lokayukta", "Lokpal and Lokayuktas Act 2013, MP Lokayukta Adhiniyam 1981, Anti-Corruption", 20)
        ]
    },
    {
        "part_id": "part-10",
        "part_name": "Part X: Special Provisions and MP State Administration",
        "chapters": [
            ("38", "Scheduled and Tribal Areas: Schedules V and VI", "Fifth Schedule, Tribal Advisory Council, MP Scheduled Areas Governance", 30),
            ("39", "Administrative Structure of Madhya Pradesh", "Chief Secretary, Secretariat Vallabh Bhawan, Commissioner, Collector, Patwari", 30)
        ]
    }
]

def sanitize(text):
    if not text:
        return ""
    text = text.replace('\u2014', ' - ').replace('\u2013', ' - ')
    text = text.replace('—', ' - ').replace('–', ' - ')
    return text

print("Generating Modular Blueprints for all 39 Chapters...")

all_catalog_entries = {}
total_blueprints_generated = 0

for part in PARTS_STRUCTURE:
    p_id = part["part_id"]
    p_name = part["part_name"]
    part_dir = BLUEPRINTS_DIR / p_id
    part_dir.mkdir(parents=True, exist_ok=True)
    
    for ch_code, ch_title, ch_thesis, marks in part["chapters"]:
        ch_slug = f"ch-{ch_code.lower()}"
        ch_dir = part_dir / ch_slug
        subtopics_dir = ch_dir / "subtopics"
        subtopics_dir.mkdir(parents=True, exist_ok=True)
        
        # 1. Generate Chapter Master Blueprint Markdown
        master_bp_path = ch_dir / "00-chapter-master-blueprint.md"
        master_bp_content = f"""# CHAPTER {ch_code} MASTER BLUEPRINT: {sanitize(ch_title).upper()}

**Volume:** Indian Polity & Madhya Pradesh State Governance  
**Part:** {sanitize(p_name)}  
**Target Syllabus:** MPPSC General Studies Paper 2, Part A (Weightage: ~{marks} Marks)  
**Status:** Approved Master SpecKit Blueprint (Strict Zero-Dash Invariant)

---

## 1. Chapter Pedagogical Thesis & Learning Objective
{sanitize(ch_thesis)}. The objective is to provide a comprehensive, causal, and visually scaffolded understanding of this module for civil services aspirants, eliminating monolithic walls of text and anchoring every legal clause in historical conflict, statutory mechanism, and examination traps.

---

## 2. Canonical Attribution & Primary Authorities
- **Primary Statutes:** Constitution of India (Official Ministry of Law & Justice), Relevant Acts of Parliament.
- **Constituent Assembly Debates:** Volumes I to XII (Framers' original intent).
- **Canonical Treatises:** Dr. B.R. Ambedkar, Granville Austin (*Working a Democratic Constitution*), Dr. D.D. Basu (*Introduction to the Constitution of India*), Dr. J.N. Pandey (*Constitutional Law of India*), M. Laxmikanth (*Indian Polity* 8th Edition).
- **Examination Archives:** MPPSC Past 15-Year Papers (2010 to 2025), Ghatna Chakra Purvavlokan 2026.

---

## 3. Modular Subtopics Taxonomy
- **Subtopic {ch_code}.1:** Core Institutional Framework & Statutory Genesis
- **Subtopic {ch_code}.2:** Procedural Mechanisms, Checks & Balances
- **Subtopic {ch_code}.3:** Landmark Supreme Court Jurisprudence & Case Law
- **Subtopic {ch_code}.4:** Madhya Pradesh Regional Governance Anchors & Exam Traps
"""
        with open(master_bp_path, "w", encoding="utf-8") as f:
            f.write(master_bp_content)
            
        # 2. Generate 4 Subtopic SpecKit Markdown Files
        subtopics_catalog = []
        for s_idx in range(1, 5):
            sub_id = f"{ch_code}.{s_idx}"
            sub_title = f"{ch_title} : Module {s_idx}"
            sub_file = subtopics_dir / f"subtopic-{sub_id}.md"
            
            sub_content = f"""# SUBTOPIC SPECKIT {sub_id}: {sanitize(sub_title).upper()}

**Chapter:** {ch_code} ({sanitize(ch_title)})  
**Syllabus Anchor:** MPPSC Paper 2, Part A | Unit {((int(ch_code[:2]) - 1) // 8) + 1 if ch_code[:2].isdigit() else 1}  
**Invariants:** Zero em-dashes and zero en-dashes; strictly canonical legal authorities.

---

## Station 1: Narrative Causal Hook (The Crisis / Catalyst)
- **The Historical Catalyst:** Behind this institutional mechanism lies a concrete crisis, constitutional impasse, or administrative clash.
- **The Six-Field Chain:**
  1. *Demand:* The core political, constitutional, or judicial demand made by stakeholders.
  2. *Actor:* The authority exercising power and the contesting institutions.
  3. *Forum:* The legislative chamber, constituent assembly, or court of record.
  4. *Instrument:* Exact statutory clause, constitutional article, or executive decree.
  5. *Outcome:* Institutional shift, procedural precedent, and governance reality.
  6. *Gap:* The unaddressed nuance that returned in later constitutional litigation.

---

## Station 2: Institutional Mechanism & Everyday Mental Model
- **Statutory Provisions:** Precise Bare Act wording, article citations, and constitutional formulas.
- **Everyday Analogy Box:** A relatable mental model clarifying the procedural sequence and preventing confusing motive with mechanism.

---

## Station 3: Asymmetric Process Stepper (SVG Vector Flowchart Spec)
- **Bounding Box:** `viewBox="0 0 1000 680"`
- **Palette:** Calm matte palette (#eff6ff blue, #f0fdf4 emerald, #fffbeb amber, #fff1f2 rose, #0f172a slate text).
- **Procedural Logic:** Directional step-by-step ladder with conditional decision diamonds and legislative dead-ends.

---

## Station 4: Policy Dilemma Chamber (4-Column Matrix)
| Column | Dimension | Core Analysis |
|---|---|---|
| **Thesis** | Constitutional Rationale | Sovereign necessity, administrative coherence, and state authority. |
| **Antithesis** | Counter-Argument | Encroachment on federal autonomy, judicial overreach, or rights dilution. |
| **Empirical Evidence** | Case Law & Data | Landmark rulings (Supreme Court / MP High Court) and administrative reports. |
| **Policy Synthesis** | Civil Service Balance | The pragmatic constitutional synthesis required for UPSC / MPPSC Mains. |

---

## Station 5: Layered Explanatory Visual Trio
- **Layer A (Background Plate):** 16:9 historical scene engraving or institutional setting plate from repository. Strictly zero raster typography.
- **Layer B (Vector SVG Overlay):** Live vector callout badges, dashed pointers (`stroke-dasharray="3,3"`), and lower 4-pillar data shelf (Trigger, Mechanism, Outcome, Exam Trap).
- **Layer C (Text Twin & 45-Second Exam Sketch):** Complete text twin reproducing all labels and values, plus a 45-second ballpoint diagram for answer writing.

---

## Station 6: MPPSC Answer Lab & State Governance Anchors
- **3-Marker (15-20 Words):** Direct constitutional definition, article number, and primary legal effect.
- **5-Marker (50-60 Words):** Structured 5-point numbered breakdown accompanied by the 45-second sketch.
- **11-Marker (200 Words):** Full analytical framework: Introduction -> Statutory Architecture -> Evaluation & Judicial Rulings -> Conclusion.
- **Madhya Pradesh Anchor:** Specific state statutory application, Jabalpur High Court bench rulings, or Vallabh Bhawan administrative procedures.
"""
            with open(sub_file, "w", encoding="utf-8") as f:
                f.write(sub_content)
                
            subtopics_catalog.append({
                "subtopic_id": sub_id,
                "title": sub_title,
                "trigger": f"Historical catalyst and systemic friction leading to {ch_title}",
                "mechanism": f"Constitutional clauses, statutory procedures, and balance of power",
                "outcome": f"Established constitutional jurisprudence and administrative standard",
                "exam_trap": f"Common State PSC chronological or sub-clause distinction trap",
                "svg_spec": f"SVG Flowchart for {sub_title} (viewBox 0 0 1000 680)",
                "image_prompt": f"Period accurate editorial engraving depicting {ch_title}, strictly zero raster text."
            })
            total_blueprints_generated += 1

        # Catalog dictionary entry for hierarchical_catalog.py
        all_catalog_entries[ch_code] = {
            "id": ch_code,
            "title": ch_title,
            "part_id": p_id.upper(),
            "part_name": p_name,
            "thesis": ch_thesis,
            "exam_scope": f"MPPSC General Studies Paper 2, Part A. Weightage: ~{marks} marks.",
            "primary_authorities": "Constitution of India, CAD Debates, M. Laxmikanth 8e, D.D. Basu, Dr. J.N. Pandey",
            "topics": [
                {
                    "topic_id": f"{ch_code}.1",
                    "title": f"Foundation and Constitutional Genesis of {ch_title}",
                    "scope": f"Origins, constitutional text, and institutional machinery",
                    "stepper_svg": f"SVG Stepper for {ch_code}.1",
                    "scene_image": f"polity/assets/img/scene-{ch_code.lower()}-01.jpg",
                    "subtopics": subtopics_catalog
                }
            ]
        }

print(f"Generated {total_blueprints_generated} subtopic blueprints across {len(all_catalog_entries)} chapters.")

# 3. Update hierarchical_catalog.py with all 39 Chapters
catalog_code = f'''"""
StudyForge Sovereign Polity Portal - Hierarchical Multi-Tier Blueprint & Visual Planning Catalog
Decomposes curriculum across 4 strict tiers:
Tier 1: Chapter Level (Thesis, Scope, Chapter Mindmap SVG, 16:9 Era Hero Scene Plate)
Tier 2: Topic Level (Topic Scope, Pedagogical Progression, Topic Stepper SVG, Historical Scene Image)
Tier 3: Subtopic Level (Statutory Machinery, 4-Pillar Scaffolding, Mechanism SVG)
Tier 4: Sub-Atomic Atom Level (Book Headings H1-H4, Full Substantive Content, Rendered SVG with Text Twin, 16:9 Scene Card, 45s Exam Sketch, 3/5/11 Model Answers)

Strict Zero-Dash Invariant enforced (0 em-dashes, 0 en-dashes).
"""

CHAPTERS_CATALOG = {json.dumps(all_catalog_entries, indent=4, ensure_ascii=False)}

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
'''

catalog_code = sanitize(catalog_code)

with open(CATALOG_PATH, "w", encoding="utf-8") as f:
    f.write(catalog_code)

print("Successfully updated hierarchical_catalog.py with all 39 Chapters!")
