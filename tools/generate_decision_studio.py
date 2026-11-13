import json

# Define the comprehensive questions with options, recommendations, and detailed real-world examples
QUESTIONS = [
    {
        "id": "q1_scope",
        "title": "Question 1: Blueprint Scope and Level of Granularity",
        "question": "At what level of granularity should our multi-agent team author, review, and approve blueprints?",
        "recommendation": "Option A (Atomic Sub-Topic Level) for core complex topics, grouped under Chapter containers.",
        "options": [
            {
                "key": "A",
                "label": "Option A: Atomic Sub-Topic Blueprints (Recommended)",
                "desc": "Each distinct statutory act, landmark right, or institutional mechanism gets its own dedicated, step-by-step blueprint before chapter compilation."
            },
            {
                "key": "B",
                "label": "Option B: Integrated Chapter-Level Blueprints",
                "desc": "One master blueprint per chapter covering all sections together in a single continuous document."
            },
            {
                "key": "C",
                "label": "Option C: Thematic Volume-Wide Module Blueprints",
                "desc": "Broad thematic blueprints grouping multiple chapters (e.g. all 1600-1947 Acts in one blueprint; all Fundamental Rights in another)."
            }
        ],
        "examples": {
            "Option A (Atomic Sub-Topic)": "In Chapter 01B (Company Rule), instead of one vague 17,000-word blueprint, we have dedicated blueprints: 'Blueprint 01B-1: The Regulating Act of 1773 & Crisis of 1774-1781', 'Blueprint 01B-2: Pitt's India Act of 1784 & Dual Control', 'Blueprint 01B-3: Charter Act of 1833 & Legislative Centralization'. Each has its own fact ledger, exact SVG layout, and 3/5/11-marker answers.",
            "Option B (Integrated Chapter)": "A single blueprint covering all 9 Acts from 1773 to 1853 in Chapter 01B. Risk: Becomes 15 pages long and hard to review individual diagram wireframes thoroughly.",
            "Option C (Thematic Volume)": "One macro blueprint for Constitutional History. Risk: Lacks atomic precision for individual statutory clauses and specific MPPSC exam questions."
        }
    },
    {
        "id": "q2_arrangement",
        "title": "Question 2: Step-by-Step Data and Research Arrangement Pattern",
        "question": "What standard cognitive progression should every blueprint enforce to make dense coaching and legal data easily explainable to students?",
        "recommendation": "Option A: The 4-Phase Diagnostic Stepper (Catalyst -> Legal Machinery -> Friction/Breakdown -> Modern Resolution).",
        "options": [
            {
                "key": "A",
                "label": "Option A: 4-Phase Diagnostic Stepper (Recommended)",
                "desc": "Every concept unfolds in 4 progressive stages: 1. The Trigger/Crisis, 2. The Statutory Rule, 3. The Practical Deadlock/Friction, 4. The Resolution and Modern Legacy."
            },
            {
                "key": "B",
                "label": "Option B: Chronological Narrative Flow",
                "desc": "Follow pure historical timeline and statutory text order as drafted in standard reference books (Laxmikanth / D.D. Basu style)."
            },
            {
                "key": "C",
                "label": "Option C: Problem-Solution Dilemma Chamber",
                "desc": "Structure every subtopic as an adversarial legal argument: Thesis (State Authority) vs Antithesis (Citizen/State Rights) vs Judicial Synthesis."
            }
        ],
        "examples": {
            "Option A (4-Phase Stepper)": "Teaching Regulating Act 1773: Phase 1 (Trigger): 1770 Bengal famine + Company debt crisis (£1.4M loan request). Phase 2 (Machinery): Governor-General + 4 councillors + Supreme Court establishment. Phase 3 (Friction): Hastings outvoted 3:2 by Francis/Clavering/Monson + Nandakumar judicial trial + Cossijurah armed clash. Phase 4 (Resolution): Act of Settlement 1781 exempting executive and recognizing native personal laws.",
            "Option B (Chronological Flow)": "Listing provisions clause by clause: Section 1, Section 2, Section 3 in order of parliamentary drafting. Can feel dry and fail to highlight why things broke down.",
            "Option C (Dilemma Chamber)": "Framing every clause as a debate between Crown sovereignty and corporate autonomy. Works well for constitutional rights, but can feel artificial for purely administrative machinery."
        }
    },
    {
        "id": "q3_visual_scaffolding",
        "title": "Question 3: Visual Scaffolding & SVG Creation Workflow",
        "question": "How should our multi-agent team sequence and divide the creation of inline static SVGs and accessible text twins?",
        "recommendation": "Option A: Visual Prompts & Wireframe Specs First in Blueprint -> Kilo/Cline Code SVG -> Auditor Validates with sr-only Twin.",
        "options": [
            {
                "key": "A",
                "label": "Option A: Visual Specs First, Direct Agent SVG Coding (Recommended)",
                "desc": "The blueprint specifies exact coordinates, nodes, and labels. Kilo and Cline code valid inline SVGs with adjacent <div class='sr-only visual-twin'> before writing final prose."
            },
            {
                "key": "B",
                "label": "Option B: Text First, Visuals Added Later",
                "desc": "Author complete chapter prose first, then identify where diagrams are needed and add SVGs in a secondary pass."
            },
            {
                "key": "C",
                "label": "Option C: Simplified Tables Only (No Complex SVGs)",
                "desc": "Rely primarily on structured HTML tables and ASCII charts, reserving SVGs only for major full-page diagrams."
            }
        ],
        "examples": {
            "Option A (Visual Specs First)": "For Pitt's India Act 1784, the blueprint specifies a dual-swimlane SVG: Left lane shows Court of Directors (Commercial Affairs), Right lane shows Board of 6 Commissioners (Political/Military/Revenue), converging on the Governor-General in Council. Kilo codes this SVG, adds the sr-only text twin, and the chapter prose is written around this visual anchor.",
            "Option B (Text First)": "Writing 4,000 words on 1784 first, then trying to figure out which paragraphs to replace with a diagram. Often results in visual starvation because prose repeats what diagrams could show faster.",
            "Option C (Tables Only)": "Using only 2-column tables for comparison. Clear for data, but lacks visual spatial memory for institutional hierarchies and flowcharts."
        }
    },
    {
        "id": "q4_omni_scenes",
        "title": "Question 4: Role of Omni Flow 16:9 Historical Scene Plates",
        "question": "How frequently should Omni Flow historical scene plates be embedded, and what rules should govern them?",
        "recommendation": "Option A: Exactly 1 High-Impact Master Scene Plate per major historical/constitutional transition (Strictly zero internal text, period accurate).",
        "options": [
            {
                "key": "A",
                "label": "Option A: 1 Master Scene per Major Transition (Recommended)",
                "desc": "Every major turning point receives one 16:9 vintage engraving scene plate to provide emotional and historical immersion, accompanied by a 4-point student observation guide."
            },
            {
                "key": "B",
                "label": "Option B: Multiple Scene Plates per Chapter",
                "desc": "Insert 3 to 4 historical scene plates across every subtopic (e.g. portraits of every viceroy, courtroom views, committee meetings)."
            },
            {
                "key": "C",
                "label": "Option C: Diagrams Only, No Illustrative Scene Plates",
                "desc": "Exclude all artistic historical plates; restrict visuals exclusively to technical flowcharts and data SVGs."
            }
        ],
        "examples": {
            "Option A (1 Master Scene per Transition)": "For the Making of the Constitution: One master scene plate showing Dr. B.R. Ambedkar presenting the final Draft Constitution to Dr. Rajendra Prasad in the Central Hall on 26 November 1949, with a caption asking students to observe the circular hall architecture, period attire, and absence of colonial symbols.",
            "Option B (Multiple Scenes)": "Generating separate images for Cabinet Mission arrival, Objectives Resolution speech, drafting committee meeting, and final signing. Can overwhelm page layout and increase visual noise.",
            "Option C (Diagrams Only)": "Only flowcharts and tables. Highly functional, but loses the relatable, immersive storytelling quality found in top visual educational books."
        }
    },
    {
        "id": "q5_current_affairs",
        "title": "Question 5: Station 5 Current Affairs Depth & Integration Threshold",
        "question": "What qualifies as verified contemporary evolution for Station 5 in each blueprint, and how deep should the coverage be?",
        "recommendation": "Option A: Rigorous Primary Gazette and Supreme Court Law Report Evidence (2022 to 2024 enactments only with exact section/ratio).",
        "options": [
            {
                "key": "A",
                "label": "Option A: Strict Primary Gazette and Case Analysis (Recommended)",
                "desc": "Include only verified 2022-2024 statutory acts, gazette notifications, or Constitution Bench judgments that directly alter or illuminate the historical clause, with exact paragraph pins."
            },
            {
                "key": "B",
                "label": "Option B: Broad News and Editorial Summaries",
                "desc": "Include general newspaper commentary, policy think-tank reports, and contemporary political debates even without a formal gazetted statute or ruling."
            },
            {
                "key": "C",
                "label": "Option C: No Current Affairs for Historical Chapters",
                "desc": "Restrict Current Affairs exclusively to modern governance chapters (Executive, Judiciary, Local Bodies) and keep pre-1947 chapters purely historical."
            }
        ],
        "examples": {
            "Option A (Strict Primary Gazette)": "In Union Legislature (Chapter 13): Citing the 106th Constitutional Amendment Act 2023 (Nari Shakti Vandan Adhiniyam) with newly inserted Articles 330A, 332A, 334A, the delimitation conditionality, and the 15-year sunset clause. In Criminal Law: Citing Bharatiya Nyaya Sanhita (BNS 2023) replacing IPC 1860.",
            "Option B (Broad News Summaries)": "Discussing opinion pieces and parliamentary speeches. Less reliable for MPPSC Mains answer writing because it lacks statutory authority.",
            "Option C (No Current Affairs in History)": "Leaving 1773 or 1935 as dead history without showing how Section 9 of 1773 connects to Article 245/246 or how 1935 emergency clauses connect to Article 356."
        }
    },
    {
        "id": "q6_mppsc_gk",
        "title": "Question 6: Madhya Pradesh State GK and Syllabus Integration Pattern",
        "question": "How should state-specific MP facts, institutions, and past 15-year MPPSC question patterns be woven into the blueprints?",
        "recommendation": "Option A: Dedicated MP Institutional Callout & Past Question Matrix in every relevant topic.",
        "options": [
            {
                "key": "A",
                "label": "Option A: Integrated MP Callouts & Question Matrices (Recommended)",
                "desc": "Every topic blueprint embeds state-specific administrative lineage (e.g. MP High Court, MP PESA 2022, MP Lok Seva Guarantee 2010, MP Governors list) and past MPPSC 3/5/11-marker questions."
            },
            {
                "key": "B",
                "label": "Option B: Separate Standalone MP Chapters at the End",
                "desc": "Keep all central polity chapters purely national/UPSC-oriented, and dump all MP state facts into 2 or 3 standalone chapters at the end of the volume."
            },
            {
                "key": "C",
                "label": "Option C: Footnotes Only",
                "desc": "Add brief one-line footnotes for MP connections without expanding on state institutional mechanisms."
            }
        ],
        "examples": {
            "Option A (Integrated Callouts)": "In Local Governance (Chapter 21): Explaining the 73rd CAA, immediately followed by the MP Panchayati Raj Adhiniyam 1993, MP's pioneer status in granting 50% reservation for women in PRIs, and the May 2022 MP Backward Classes Commission triple-test report.",
            "Option B (Standalone Chapters)": "Teaching 73rd CAA in Chapter 21 with zero mention of MP, and then creating a separate Chapter 30 for MP Panchayats. Leads to fragmentation and forces students to cross-reference two books.",
            "Option C (Footnotes Only)": "A single footnote saying 'MP also implemented this in 1993'. Fails to prepare students for MPPSC 5-marker and 11-marker state-specific questions."
        }
    },
    {
        "id": "q7_pilot",
        "title": "Question 7: Selection of the First Pilot Blueprint for Approval",
        "question": "Which specific topic should our multi-agent team build first as the complete end-to-end exemplar blueprint for your review and sign-off?",
        "recommendation": "Option A: The Regulating Act of 1773 & The Crisis of 1774-1781 (Chapter 01B).",
        "options": [
            {
                "key": "A",
                "label": "Option A: The Regulating Act of 1773 & The Crisis of 1774-1781 (Recommended)",
                "desc": "Tests the complete historical-statutory engine: financial collapse, 4-member council deadlock, Supreme Court clash, Nandakumar trial, and Act of Settlement 1781."
            },
            {
                "key": "B",
                "label": "Option B: Article 21: Expanding Horizons of Life & Liberty (Chapter 08B)",
                "desc": "Tests the judicial evolution engine: Gopalan (1950) -> Maneka Gandhi (1978) -> Puttaswamy (2017) -> Ranjitsinh Climate Change (2024) with 4-prong proportionality."
            },
            {
                "key": "C",
                "label": "Option C: Tribal Self-Governance: Fifth Schedule vs PESA 1996 vs MP PESA 2022 (Chapter 22)",
                "desc": "Tests the deep MP-specific GK engine: 89 tribal blocks, 5,212 panchayats, Shanti Samitis, and Gram Sabha natural resource sovereignty."
            }
        ],
        "examples": {
            "Option A (Regulating Act 1773)": "Proves how we handle complex pre-independence acts with monetary loans, council voting splits, and visual deadlock flowcharts. Immediately sets the benchmark for the largest volume unit.",
            "Option B (Article 21)": "Proves how we handle constitution bench splits, fundamental rights expansion, and living constitutionalism.",
            "Option C (Tribal PESA 2022)": "Proves how we handle grassroots MP governance, tribal customary rights, and state-level gazette notifications."
        }
    }
]

# Generate clean, high-contrast, modern interactive HTML studio
html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Polity Blueprint Decision Studio: Multi-Agent Architecture Review</title>
<style>
:root {
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --bg-subtle: #f1f5f9;
  --bg-header: #0f172a;
  --text-main: #0f172a;
  --text-body: #334155;
  --text-muted: #64748b;
  --border-card: #cbd5e1;
  --border-subtle: #e2e8f0;
  
  --primary-blue: #1d4ed8;
  --primary-blue-bg: #eff6ff;
  --primary-blue-border: #bfdbfe;
  
  --accent-amber: #b45309;
  --accent-amber-bg: #fffbeb;
  --accent-amber-border: #fde68a;
  
  --success-emerald: #047857;
  --success-emerald-bg: #ecfdf5;
  --success-emerald-border: #a7f3d0;
  
  --purple-regal: #6d28d9;
  --purple-regal-bg: #f5f3ff;
  --purple-regal-border: #ddd6fe;

  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  --font-mono: SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

body.dark-theme {
  --bg-page: #0b0f19;
  --bg-card: #131c2e;
  --bg-subtle: #1e293b;
  --bg-header: #070a12;
  --text-main: #f8fafc;
  --text-body: #cbd5e1;
  --text-muted: #94a3b8;
  --border-card: #334155;
  --border-subtle: #1e293b;
  
  --primary-blue-bg: rgba(29, 78, 216, 0.15);
  --primary-blue-border: rgba(59, 130, 246, 0.35);
  
  --accent-amber-bg: rgba(180, 83, 9, 0.15);
  --accent-amber-border: rgba(245, 158, 11, 0.35);
  
  --success-emerald-bg: rgba(4, 120, 87, 0.15);
  --success-emerald-border: rgba(16, 185, 129, 0.35);
  
  --purple-regal-bg: rgba(109, 40, 217, 0.15);
  --purple-regal-border: rgba(139, 92, 246, 0.35);
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: var(--font-sans);
  background-color: var(--bg-page);
  color: var(--text-body);
  line-height: 1.6;
  padding-bottom: 90px;
  transition: background-color 0.2s ease, color 0.2s ease;
}

/* Master Header */
.top-header {
  background: var(--bg-header);
  color: #ffffff;
  padding: 28px 36px;
  border-bottom: 3px solid #f59e0b;
}

.top-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(245, 158, 11, 0.15);
  color: #fbbf24;
  font-family: var(--font-mono);
  font-size: 0.74rem;
  font-weight: 700;
  padding: 4px 12px;
  border-radius: 20px;
  border: 1px solid rgba(245, 158, 11, 0.35);
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 0.8px;
}

.top-header h1 {
  font-size: 1.9rem;
  font-weight: 800;
  color: #ffffff;
  margin-bottom: 6px;
  letter-spacing: -0.3px;
}

.top-header p {
  font-size: 0.94rem;
  color: #cbd5e1;
  max-width: 1200px;
  line-height: 1.5;
}

/* Sticky Action Bar */
.sticky-bar {
  position: sticky;
  top: 0;
  z-index: 9999;
  background: #ffffff;
  border-bottom: 2px solid var(--border-card);
  padding: 12px 36px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
  box-shadow: 0 4px 16px rgba(0,0,0,0.06);
  transition: background-color 0.2s ease, border-color 0.2s ease;
}

body.dark-theme .sticky-bar {
  background: #0d1322;
  border-bottom-color: #243048;
  box-shadow: 0 4px 20px rgba(0,0,0,0.4);
}

.status-counter {
  font-size: 0.88rem;
  font-weight: 700;
  color: var(--text-main);
  display: flex;
  align-items: center;
  gap: 8px;
}

.status-counter strong { color: var(--success-emerald); }

.action-buttons {
  display: flex;
  align-items: center;
  gap: 10px;
}

.btn {
  padding: 8px 16px;
  border-radius: 6px;
  font-size: 0.84rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s ease;
  display: inline-flex;
  align-items: center;
  gap: 6px;
}

.btn-theme {
  background: var(--bg-subtle);
  color: var(--text-main);
  border: 1px solid var(--border-card);
}
.btn-theme:hover { background: var(--border-subtle); }

.btn-save {
  background: #059669;
  color: #ffffff;
  border: 1px solid #047857;
}
.btn-save:hover { background: #047857; }

.btn-export {
  background: #b45309;
  color: #ffffff;
  border: 1px solid #92400e;
}
.btn-export:hover { background: #92400e; }

/* Main Container */
.container {
  max-width: 1280px;
  margin: 28px auto;
  padding: 0 24px;
}

.cards-list {
  display: flex;
  flex-direction: column;
  gap: 28px;
}

/* Question Card */
.q-card {
  background: var(--bg-card);
  border: 1.5px solid var(--border-card);
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 2px 10px rgba(0,0,0,0.04);
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}
.q-card:hover {
  border-color: #94a3b8;
  box-shadow: 0 6px 20px rgba(0,0,0,0.07);
}
.q-card.answered {
  border-left: 6px solid #10b981;
}

.q-header {
  background: var(--bg-subtle);
  border-bottom: 1px solid var(--border-subtle);
  padding: 16px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
}

.q-title-group {
  display: flex;
  align-items: center;
  gap: 12px;
}

.q-number-badge {
  background: #0f172a;
  color: #ffffff;
  font-family: var(--font-mono);
  font-weight: 800;
  font-size: 0.84rem;
  padding: 4px 10px;
  border-radius: 6px;
}
body.dark-theme .q-number-badge {
  background: #1e293b;
  color: #f8fafc;
  border: 1px solid #475569;
}

.q-title {
  font-size: 1.15rem;
  font-weight: 800;
  color: var(--text-main);
}

.q-status-tag {
  font-size: 0.78rem;
  font-family: var(--font-mono);
  font-weight: 700;
  padding: 3px 9px;
  border-radius: 4px;
  background: var(--bg-card);
  border: 1px solid var(--border-card);
  color: var(--text-muted);
}
.q-status-tag.active {
  background: var(--success-emerald-bg);
  color: var(--success-emerald);
  border-color: var(--success-emerald-border);
}

/* Card Body */
.q-body {
  padding: 24px;
}

.q-text {
  font-size: 1.02rem;
  font-weight: 700;
  color: var(--text-main);
  margin-bottom: 16px;
}

/* Recommendation Banner */
.recommendation-banner {
  background: var(--accent-amber-bg);
  border: 1.5px solid var(--accent-amber-border);
  border-left: 5px solid var(--accent-amber);
  border-radius: 8px;
  padding: 12px 18px;
  margin-bottom: 20px;
  font-size: 0.9rem;
  color: var(--text-main);
}
.recommendation-banner strong { color: var(--accent-amber); font-weight: 800; }

/* Options Container */
.options-group {
  display: flex;
  flex-direction: column;
  gap: 12px;
  margin-bottom: 22px;
}

.option-item {
  background: var(--bg-subtle);
  border: 1.5px solid var(--border-subtle);
  border-radius: 8px;
  padding: 14px 18px;
  cursor: pointer;
  transition: all 0.2s ease;
  display: flex;
  align-items: flex-start;
  gap: 14px;
}
.option-item:hover {
  border-color: var(--primary-blue);
  background: var(--primary-blue-bg);
}
.option-item.selected {
  border-color: var(--primary-blue);
  background: var(--primary-blue-bg);
  box-shadow: 0 0 0 2px var(--primary-blue);
}

.option-radio {
  margin-top: 4px;
  cursor: pointer;
  accent-color: var(--primary-blue);
  transform: scale(1.2);
}

.option-content {
  flex: 1;
}

.option-label {
  font-size: 0.95rem;
  font-weight: 800;
  color: var(--text-main);
  margin-bottom: 4px;
}

.option-desc {
  font-size: 0.86rem;
  color: var(--text-body);
}

/* Examples Section */
.examples-section {
  background: var(--bg-subtle);
  border: 1px solid var(--border-card);
  border-radius: 8px;
  padding: 16px 20px;
  margin-bottom: 20px;
}

.examples-title {
  font-size: 0.78rem;
  text-transform: uppercase;
  font-weight: 800;
  letter-spacing: 0.6px;
  color: var(--text-muted);
  margin-bottom: 12px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.example-entry {
  margin-bottom: 10px;
  font-size: 0.88rem;
  line-height: 1.5;
}
.example-entry:last-child { margin-bottom: 0; }
.example-entry strong { color: var(--primary-blue); font-weight: 700; }

/* User Notes / Directives Box */
.user-notes-area {
  margin-top: 14px;
}

.notes-label {
  font-size: 0.82rem;
  font-weight: 800;
  color: var(--text-main);
  margin-bottom: 6px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.notes-textarea {
  width: 100%;
  height: 70px;
  background: var(--bg-card);
  border: 1.5px solid var(--border-card);
  border-radius: 6px;
  color: var(--text-main);
  padding: 10px 14px;
  font-size: 0.86rem;
  font-family: var(--font-sans);
  resize: vertical;
  outline: none;
}
.notes-textarea:focus {
  border-color: var(--primary-blue);
  box-shadow: 0 0 0 3px rgba(37,99,235,0.12);
}

/* Toast */
#toast {
  position: fixed;
  bottom: 24px;
  right: 24px;
  background: #0f172a;
  color: #ffffff;
  border-left: 4px solid #10b981;
  padding: 12px 24px;
  border-radius: 6px;
  font-weight: 700;
  font-size: 0.9rem;
  box-shadow: 0 8px 24px rgba(0,0,0,0.25);
  transform: translateY(100px);
  opacity: 0;
  transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
  z-index: 99999;
}
#toast.show {
  transform: translateY(0);
  opacity: 1;
}
</style>
</head>
<body>

<header class="top-header">
  <span class="top-badge">👑 Swarm Blueprint Decision &amp; Alignment Studio</span>
  <h1>Polity Architecture &amp; Topic Blueprint Decision Deck</h1>
  <p>Review and vote on the 7 architectural decisions governing how our multi-agent swarm (Kilo, Cline, Implementor 1, Researcher 1, and Omni Flow) will decompose topics, engineer static inline SVGs, generate historical scene plates, and author deep, fact-rich chapter content. Every question includes explicit options, Chief Antigravity recommendations, and concrete real-world examples.</p>
</header>

<div class="sticky-bar">
  <div class="status-counter">
    <span>Architectural Decisions:</span>
    <strong id="progressText">0 of 7 Decided</strong>
  </div>
  <div class="action-buttons">
    <button class="btn btn-theme" onclick="toggleTheme()" id="themeBtn">🌓 Dark / Light</button>
    <button class="btn btn-save" onclick="saveAllDecisions()">💾 Save All Decisions</button>
    <button class="btn btn-export" onclick="exportDecisions()">📤 Export JSON Answers</button>
  </div>
</div>

<main class="container">
  <div class="cards-list">
"""

# Render question cards
for q in QUESTIONS:
    qid = q["id"]
    title = q["title"]
    qtext = q["question"]
    recom = q["recommendation"]
    options = q["options"]
    examples = q["examples"]

    card_html = f"""
    <div class="q-card" id="card-{qid}">
      <div class="q-header">
        <div class="q-title-group">
          <span class="q-number-badge">{qid.replace('q', 'Decision ')}</span>
          <span class="q-title">{title}</span>
        </div>
        <span class="q-status-tag" id="status-{qid}">Pending Choice</span>
      </div>

      <div class="q-body">
        <div class="q-text">{qtext}</div>

        <div class="recommendation-banner">
          💡 <strong>Chief Antigravity Recommendation:</strong> {recom}
        </div>

        <div class="options-group">
    """
    for opt in options:
        opt_key = opt["key"]
        opt_label = opt["label"]
        opt_desc = opt["desc"]
        card_html += f"""
          <label class="option-item" id="opt-label-{qid}-{opt_key}" onclick="selectOption('{qid}', '{opt_key}')">
            <input type="radio" name="radio-{qid}" value="{opt_key}" class="option-radio" id="opt-input-{qid}-{opt_key}">
            <div class="option-content">
              <div class="option-label">{opt_label}</div>
              <div class="option-desc">{opt_desc}</div>
            </div>
          </label>
        """

    card_html += f"""
        </div>

        <div class="examples-section">
          <div class="examples-title">📖 Concrete Real-World Examples for Each Option</div>
    """
    for opt_title, ex_text in examples.items():
        card_html += f"""
          <div class="example-entry">
            <strong>• {opt_title}:</strong> {ex_text}
          </div>
        """

    card_html += f"""
        </div>

        <div class="user-notes-area">
          <div class="notes-label">✍️ Your Custom Modification or Specific Directive for this Decision (Optional):</div>
          <textarea id="notes-{qid}" class="notes-textarea" placeholder="Add any specific tweak, extra constraint, or override for this decision..."></textarea>
        </div>
      </div>
    </div>
    """
    html += card_html

html += """
  </div>
</main>

<div id="toast">Decisions saved successfully!</div>

<script>
const questionIds = """ + json.dumps([q["id"] for q in QUESTIONS]) + """;

function toggleTheme() {
  document.body.classList.toggle('dark-theme');
  const isDark = document.body.classList.contains('dark-theme');
  localStorage.setItem('polity_decision_theme', isDark ? 'dark' : 'light');
  document.getElementById('themeBtn').innerText = isDark ? '☀️ Light Mode' : '🌙 Dark Mode';
}

window.addEventListener('DOMContentLoaded', () => {
  const savedTheme = localStorage.getItem('polity_decision_theme');
  if (savedTheme === 'dark') {
    document.body.classList.add('dark-theme');
    document.getElementById('themeBtn').innerText = '☀️ Light Mode';
  } else {
    document.getElementById('themeBtn').innerText = '🌙 Dark Mode';
  }

  // Load saved choices from localStorage
  questionIds.forEach(qid => {
    const savedChoice = localStorage.getItem('polity_decision_' + qid);
    const savedNotes = localStorage.getItem('polity_notes_' + qid);
    if (savedChoice) {
      const radio = document.getElementById('opt-input-' + qid + '-' + savedChoice);
      if (radio) {
        radio.checked = true;
        updateCardVisuals(qid, savedChoice);
      }
    }
    if (savedNotes) {
      const textarea = document.getElementById('notes-' + qid);
      if (textarea) textarea.value = savedNotes;
    }
  });
  updateProgress();
});

function selectOption(qid, optKey) {
  const radio = document.getElementById('opt-input-' + qid + '-' + optKey);
  if (radio) radio.checked = true;
  updateCardVisuals(qid, optKey);
  localStorage.setItem('polity_decision_' + qid, optKey);
  updateProgress();
}

function updateCardVisuals(qid, selectedKey) {
  const card = document.getElementById('card-' + qid);
  const status = document.getElementById('status-' + qid);
  if (card) card.classList.add('answered');
  if (status) {
    status.innerText = 'Selected: Option ' + selectedKey;
    status.classList.add('active');
  }

  ['A', 'B', 'C'].forEach(k => {
    const label = document.getElementById('opt-label-' + qid + '-' + k);
    if (label) {
      if (k === selectedKey) label.classList.add('selected');
      else label.classList.remove('selected');
    }
  });
}

function updateProgress() {
  let count = 0;
  questionIds.forEach(qid => {
    if (localStorage.getItem('polity_decision_' + qid)) count++;
  });
  const el = document.getElementById('progressText');
  if (el) el.innerText = count + ' of ' + questionIds.length + ' Decided';
}

function saveAllDecisions() {
  questionIds.forEach(qid => {
    const radios = document.getElementsByName('radio-' + qid);
    for (let r of radios) {
      if (r.checked) {
        localStorage.setItem('polity_decision_' + qid, r.value);
        break;
      }
    }
    const notes = document.getElementById('notes-' + qid);
    if (notes && notes.value.trim()) {
      localStorage.setItem('polity_notes_' + qid, notes.value.trim());
    }
  });
  showToast('All 7 architectural decisions saved!');
  updateProgress();
}

function showToast(msg) {
  const t = document.getElementById('toast');
  t.innerText = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 2500);
}

function exportDecisions() {
  const data = {};
  let answered = 0;
  questionIds.forEach(qid => {
    const choice = localStorage.getItem('polity_decision_' + qid);
    const notes = localStorage.getItem('polity_notes_' + qid) || '';
    if (choice) {
      data[qid] = {
        choice: choice,
        custom_notes: notes
      };
      answered++;
    }
  });

  if (answered === 0) {
    alert('Please select at least one decision option before exporting.');
    return;
  }

  const jsonStr = JSON.stringify(data, null, 2);
  const blob = new Blob([jsonStr], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'polity_swarm_architectural_decisions.json';
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
  showToast('Exported ' + answered + ' decisions to JSON!');
}
</script>
</body>
</html>
"""

output_path = 'polity/work/POLITY-BLUEPRINT-DECISION-STUDIO.html'
with open(output_path, 'w', encoding='utf-8') as out:
    out.write(html)

print(f"Successfully generated {output_path} with 7 questions, recommendations, and examples.")

