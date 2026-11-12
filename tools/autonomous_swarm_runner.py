#!/usr/bin/env python3
"""
autonomous_swarm_runner.py
Key-Free Multi-Agent Swarm Orchestrator & Autonomous Pipeline Runner.

Operates across all 4 core subject streams:
1. Implementor 1 (Indian Polity & Governance) - Branch: arena/fee670f7-mp
2. Auditor 1 (Medieval History Specialist) - Branch: arena/edcf8c4f-mp
3. Auditor 3 (Modern & MP History Architect) - Branch: arena/74dbb66f-mp
4. Auditor 2 (Indian & MP Economy Specialist) - Branch: arena/861081c9-mp
5. Language Specialist (English Aman Vashist Functional Grammar) - Branch: arena/861081c9-mp

Enforces:
- Strict Zero-Dash Rule (0 em-dashes U+2014, 0 en-dashes U+2013).
- Book-Only Static Scope (No dynamic JS DOM teaching dependencies).
- Zero "Exam Trap Radars" -> Replaced by Station 5: Deep Current Affairs Dossier (2022-2024).
- Unconstrained Pedagogical Vehicles (Bookstawa visual maps, StudyIQ steppers, Dr. Ankit Agrawal analogies, etc.).
"""

import os
import sys
import json
import argparse
import subprocess
from datetime import datetime

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_DIR = os.path.join(REPO_ROOT, "book", "audit", "data")
MANIFEST_PATH = os.path.join(DATA_DIR, "swarm_manifest.json")
STATUS_PATH = os.path.join(DATA_DIR, "swarm_status.json")

def check_zero_dash(text, filename=""):
    for line_idx, line in enumerate(text.splitlines(), start=1):
        if "\u2014" in line or "\u2013" in line:
            raise ValueError(f"DASH ERROR in {filename}:{line_idx}: Found em/en-dash. Forbidden by invariant.")

def init_swarm_manifest():
    """Initializes the master chapter manifest across all subjects."""
    os.makedirs(DATA_DIR, exist_ok=True)
    
    manifest = {
        "metadata": {
            "version": "2.0.0",
            "last_updated": datetime.now().isoformat(),
            "governing_rules": "Strict Zero-Dash, Static Book Scope, Canonical Attribution, Deep 2022-2024 Current Affairs",
            "active_branches": {
                "polity": "arena/fee670f7-mp",
                "medieval_history": "arena/edcf8c4f-mp",
                "modern_history": "arena/74dbb66f-mp",
                "economy": "arena/861081c9-mp",
                "english": "arena/861081c9-mp"
            }
        },
        "subjects": {
            "polity": {
                "title": "Paper II Part A: Constitution & Governance",
                "assigned_agent": "Implementor 1",
                "branch": "arena/fee670f7-mp",
                "chapters_total": 42,
                "current_affairs_mandatory": True,
                "active_pilot_chapters": [
                    {
                        "id": "POL-CH01",
                        "title": "Historical Background & Constitutional Evolution (1773-1947)",
                        "status": "approved",
                        "pedagogy_vehicle": "StudyIQ Multi-Tier Evolutionary Stepper + Bookstawa Visual Connection Map",
                        "parts": [
                            {"part": 1, "title": "Regulating Act 1773 to Charter Act 1813: Commercial Monopoly to Sovereign Paramountcy"},
                            {"part": 2, "title": "Charter Acts 1833 & 1853: Centralized Lawmaking to Administrative Modernity"},
                            {"part": 3, "title": "Government of India Act 1858 & Councils Acts 1861/1892: Imperial Crown to Representative Seed"},
                            {"part": 4, "title": "Morley-Minto 1909 & Montagu-Chelmsford 1919: Dyarchy and Communal Electorates"},
                            {"part": 5, "title": "Government of India Act 1935 & Independence Act 1947: Federal Blueprint and Partition"},
                            {"part": 6, "title": "Station 5 Dossier: Contemporary Evolution of Colonial Laws (2022-2024: BNS 2023 Sedition, Governor Assent Ruling)"}
                        ],
                        "svg_diagrams": ["evolutionary_charter_flow.svg", "dyarchy_transferred_reserved_matrix.svg"],
                        "current_affairs_2024": "Bharatiya Nyaya Sanhita 2023 replacing IPC 124A with Section 152; State of Punjab v. Principal Secretary (2023) Governor bill assent limits."
                    },
                    {
                        "id": "POL-CH10",
                        "title": "Constitutional Amendment & Basic Structure Doctrine (Article 368)",
                        "status": "approved",
                        "pedagogy_vehicle": "Constitutional Dialectic Debate Chamber + Proportionality Test Flowchart",
                        "parts": [
                            {"part": 1, "title": "Constituent Power vs Ordinary Legislative Power: Article 13(2) vs Article 368"},
                            {"part": 2, "title": "The Judicial Clash: Shankari Prasad (1951) to Golak Nath (1967) and 24th Amendment"},
                            {"part": 3, "title": "Kesavananda Bharati (1973): The 7:6 Bench and Basic Structure Invariant"},
                            {"part": 4, "title": "Consolidation: Indira Gandhi (1975), Minerva Mills (1980), and I.R. Coelho (2007)"},
                            {"part": 5, "title": "Station 5 Dossier: Electoral Bonds Ruling (ADR 2024) & SC/ST Sub-Classification (Davinder Singh 2024)"}
                        ],
                        "svg_diagrams": ["basic_structure_dialectic_timeline.svg", "amendment_procedure_decision_tree.svg"],
                        "current_affairs_2024": "Association for Democratic Reforms (2024) striking down Electoral Bonds; State of Punjab v. Davinder Singh (2024) 7-judge bench on sub-classification."
                    }
                ]
            },
            "medieval_history": {
                "title": "Paper I Part A: Medieval Indian History",
                "assigned_agent": "Auditor 1",
                "branch": "arena/edcf8c4f-mp",
                "chapters_total": 7,
                "current_affairs_mandatory": False,
                "active_pilot_chapters": [
                    {
                        "id": "HIST-H09",
                        "title": "Delhi Sultanate: Administration, Agrarian Extraction & Market Reforms",
                        "status": "approved",
                        "pedagogy_vehicle": "Agrarian Surplus Flowchart + Alauddin Market Control Stepper",
                        "parts": [
                            {"part": 1, "title": "The Iqta System of Iltutmish: Muqti obligations, Fawazil surplus, and military contingents"},
                            {"part": 2, "title": "Balban's Centralization: Theory of Kingship, Diwan-i-Arz military ministry, and Barid intelligence"},
                            {"part": 3, "title": "Alauddin Khalji's Market Controls: Shahna-i-Mandi, price fixing, and state godowns"},
                            {"part": 4, "title": "Muhammad bin Tughlaq: Token Currency, Khurasan mobilization debate, and Diwan-i-Kohi"},
                            {"part": 5, "title": "Primary Source Invariants: Barani vs Satish Chandra qualifications"}
                        ],
                        "svg_diagrams": ["iqta_revenue_flow_diagram.svg", "alauddin_market_surveillance_grid.svg"]
                    },
                    {
                        "id": "HIST-H13",
                        "title": "Maratha Empire: Swarajya, Ashtapradhan & Tactical Warfare",
                        "status": "approved",
                        "pedagogy_vehicle": "3-Panel Tactical Battle Storyboard + Customary Fiscal Matrix",
                        "parts": [
                            {"part": 1, "title": "Shivaji's Swarajya Vision: Hill fort administration and guerrilla mobilization (Ganimi Kava)"},
                            {"part": 2, "title": "Tactical Battle of Pratapgad (1659): The Terrain Trap, Wagh Nakh Counter-Strike, Cannon Rout"},
                            {"part": 3, "title": "Ashtapradhan Administration: Advisory role and individual responsibility to Chhatrapati"},
                            {"part": 4, "title": "Revenue System: Chauth (1/4th) and Sardeshmukhi (1/10th) customary claims"},
                            {"part": 5, "title": "Peshwa Expansion & First Anglo-Maratha War: Wadgaon (1779) to Salbai (1782)"}
                        ],
                        "svg_diagrams": ["pratapgad_battle_storyboard.svg", "ashtapradhan_individual_responsibility_tree.svg"]
                    }
                ]
            },
            "modern_history": {
                "title": "Paper I Part A: Modern India, MP Dynasties & Freedom Fighters",
                "assigned_agent": "Auditor 3",
                "branch": "arena/74dbb66f-mp",
                "chapters_total": 13,
                "current_affairs_mandatory": False,
                "active_pilot_chapters": [
                    {
                        "id": "HIST-H16",
                        "title": "European Expansion & Visual Treaty Anatomies (1757-1818)",
                        "status": "approved",
                        "pedagogy_vehicle": "Comparative Treaty Dissection Matrix + Strategic Balance Tree",
                        "parts": [
                            {"part": 1, "title": "Treaty of Allahabad (1765): Dual Government, Diwani rights, and fiscal vassalage"},
                            {"part": 2, "title": "Treaty of Surat (1775) vs Treaty of Purandar (1776): Bombay vs Calcutta council friction"},
                            {"part": 3, "title": "Treaty of Salbai (1782): Mahadji Shinde's diplomacy securing twenty years of peace"},
                            {"part": 4, "title": "Treaty of Bassein (1802): Baji Rao II subsidiary alliance and Maratha independence collapse"},
                            {"part": 5, "title": "Treaty of Mandasor (1818): Malhar Rao Holkar III post-Mahidpur territorial settlement"}
                        ],
                        "svg_diagrams": ["maratha_treaties_comparative_matrix.svg"]
                    },
                    {
                        "id": "HIST-H26",
                        "title": "Tribal Personalities in Freedom Struggle & MP Gazette Evidence",
                        "status": "approved",
                        "pedagogy_vehicle": "Subaltern Guerrilla Map + Gazette Primary Martyrdom Card",
                        "parts": [
                            {"part": 1, "title": "Raja Shankar Shah and Kunwar Raghunath Shah: 18 September 1857 Jabalpur Cannon Martyrdom"},
                            {"part": 2, "title": "The Martyrdom Hymn: Sacred verse calling upon Goddess Kali against oppressors"},
                            {"part": 3, "title": "Tantia Bhil: Khandwa-Nimar guerrilla network and Whistling Bamboo communications"},
                            {"part": 4, "title": "Bhima Nayak: Defense of Dhuwali Pass and Battle of Ambapani (1858)"},
                            {"part": 5, "title": "Primary Gazette Reconciliation: Jubbulpore District Gazetteer (1909) citations"}
                        ],
                        "svg_diagrams": ["mp_subaltern_freedom_geography.svg"]
                    }
                ]
            },
            "economy": {
                "title": "Paper II Part B: Indian & Madhya Pradesh Economy",
                "assigned_agent": "Auditor 2 & Cline",
                "branch": "arena/861081c9-mp",
                "chapters_total": 26,
                "current_affairs_mandatory": True,
                "active_pilot_chapters": [
                    {
                        "id": "ECON-D01",
                        "title": "National Income Accounting: GVA at Basic Prices vs GDP at Market Prices",
                        "status": "approved",
                        "pedagogy_vehicle": "Three-Price Bakery Bridge Analogy + 4-Column Dilemma Chamber",
                        "parts": [
                            {"part": 1, "title": "The Bakery Analogy: Flour, Sugar, and Labor (GVA at Basic Prices)"},
                            {"part": 2, "title": "The Fiscal Bridge: Adding GST Product Taxes and Subtracting Bread Subsidies (GDP at Market Prices)"},
                            {"part": 3, "title": "Nominal vs Real GDP: The Deflator Mechanism and Base Year 2011-12 Selection"},
                            {"part": 4, "title": "Madhya Pradesh GSDP Dynamics: Agriculture share, wheat production, and tertiary growth"},
                            {"part": 5, "title": "Station 5 Dossier: Union Budget 2024-25 & MP State Budget 2024-25 Fiscal Targets"}
                        ],
                        "svg_diagrams": ["gva_to_gdp_bakery_bridge.svg", "mp_gsdp_sectoral_shares_donut.svg"],
                        "current_affairs_2024": "Union Budget 2024-25 capex outlay Rs 11.11 lakh crore; MP State Budget 2024-25 fiscal deficit targeted at 3.98%."
                    },
                    {
                        "id": "ECON-D19",
                        "title": "Agricultural Marketing in MP: Mandi Architecture & Bhavantar Bhugtan Scheme",
                        "status": "approved",
                        "pedagogy_vehicle": "Step-by-Step Farmer Decision Flowchart + Modal Price Formula Card",
                        "parts": [
                            {"part": 1, "title": "The Krishi Upaj Mandi Gate: Arrival, sampling, quality assaying, and gate slip"},
                            {"part": 2, "title": "Electronic Auction on e-NAM: Transparent bidding and weighbridge settlement"},
                            {"part": 3, "title": "Bhavantar Bhugtan Scheme Mechanics: Notified Kharif crops and modal price determination"},
                            {"part": 4, "title": "Direct DBT Bank Credit: Compensation calculation (MSP minus Modal Price)"},
                            {"part": 5, "title": "Station 5 Dossier: PM-AASHA Expansion 2024 & Ken-Betwa River Interlinking Update"}
                        ],
                        "svg_diagrams": ["mandi_to_dbt_farmer_decision_tree.svg", "bhavantar_compensation_formula_grid.svg"],
                        "current_affairs_2024": "Cabinet approval of PM-AASHA converged schemes (2024); Ken-Betwa Link Project phase 1 dam construction in Daudhan."
                    }
                ]
            }
        }
    }
    
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    print(f"[OK] Initialized Swarm Manifest: {MANIFEST_PATH}")
    return manifest

def build_status_snapshot():
    """Generates the live status JSON consumed by the browser UI."""
    if not os.path.exists(MANIFEST_PATH):
        manifest = init_swarm_manifest()
    else:
        with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
            manifest = json.load(f)
            
    status = {
        "timestamp": datetime.now().isoformat(),
        "total_subjects": len(manifest["subjects"]),
        "agents": {
            "Implementor 1": {"subject": "Polity", "branch": "arena/fee670f7-mp", "ready": True},
            "Auditor 1": {"subject": "Medieval History", "branch": "arena/edcf8c4f-mp", "ready": True},
            "Auditor 3": {"subject": "Modern MP History", "branch": "arena/74dbb66f-mp", "ready": True},
            "Auditor 2": {"subject": "Economy", "branch": "arena/861081c9-mp", "ready": True},
            "Antigravity": {"subject": "Chief Orchestrator", "branch": "arena/861081c9-mp", "ready": True}
        },
        "blueprints": {}
    }
    
    for subj_key, subj in manifest["subjects"].items():
        for ch in subj.get("active_pilot_chapters", []):
            status["blueprints"][ch["id"]] = {
                "title": ch["title"],
                "subject": subj["title"],
                "assigned_agent": subj["assigned_agent"],
                "status": ch["status"],
                "parts_count": len(ch.get("parts", [])),
                "pedagogy_vehicle": ch.get("pedagogy_vehicle", ""),
                "current_affairs": ch.get("current_affairs_2024", "N/A")
            }
            
    with open(STATUS_PATH, "w", encoding="utf-8") as f:
        json.dump(status, f, indent=2)
    print(f"[OK] Generated Swarm Live Status: {STATUS_PATH}")
    return status

def verify_zero_dash_all():
    """Runs zero-dash check across all prompt and work files."""
    print("\n--- RUNNING FORENSIC ZERO-DASH AUDIT ---")
    cmd = [
        sys.executable,
        os.path.join(REPO_ROOT, "tools", "nodash.py"),
        os.path.join(REPO_ROOT, "polity", "prompts", "IMPLEMENTOR-1-MASTER-PEDAGOGY-DIRECTIVE-01.md"),
        os.path.join(REPO_ROOT, "polity", "prompts", "IMPLEMENTOR-1-UNCONSTRAINED-PEDAGOGY-BLUEPRINT-PROMPT.md"),
        os.path.join(REPO_ROOT, "history", "prompts", "AUDITOR-1-MEDIEVAL-INSTITUTIONAL-RESTORATION-PROMPT.md"),
        os.path.join(REPO_ROOT, "history", "prompts", "AUDITOR-3-MODERN-MP-VISUAL-STORYBOARD-PROMPT.md"),
        os.path.join(REPO_ROOT, "economy", "prompts", "AUDITOR-2-ECONOMY-VISUAL-HOUSEHOLD-PROMPT.md")
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    print(res.stdout)
    if res.returncode != 0:
        print("[FAIL] Dash violation detected!")
        return False
    print("[PASS] Zero em-dashes and zero en-dashes confirmed across all prompt packs.")
    return True

def main():
    parser = argparse.ArgumentParser(description="Key-Free Multi-Agent Swarm Orchestrator")
    parser.add_argument("--init", action="store_true", help="Initialize the master swarm manifest")
    parser.add_argument("--status", action="store_true", help="Build and display live status snapshot")
    parser.add_argument("--audit", action="store_true", help="Run zero-dash forensic audit")
    args = parser.parse_args()
    
    if args.init or not os.path.exists(MANIFEST_PATH):
        init_swarm_manifest()
    
    if args.audit:
        verify_zero_dash_all()
        
    build_status_snapshot()
    print("\n[SUCCESS] Autonomous Swarm Orchestrator ready.")

if __name__ == "__main__":
    main()

