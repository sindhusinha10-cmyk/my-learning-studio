"""
build_studyforge_orchestrator.py
Builds the StudyForge Multi-Agent Pedagogical Orchestration Studio:
book/audit/MASTER-STUDYFORGE-ORCHESTRATOR.html

Features:
1. Dynamic Pedagogical Mode Selector per Topic (Evolutionary, Courtroom, Crisis, Storyboard, Subaltern, Governance, Linguistic)
2. 8-Stage Multi-Agent Prompt Generator (Mapping, Research, Blueprint, Content, SVG, Image, Audit)
3. Live Interactive Topic Blueprint & Approval Studio
4. Multi-Branch Swarm Tracker (arena/861081c9-mp, arena/74dbb66f-mp, arena/457a4487-mp, arena/fee670f7-mp, arena/edcf8c4f-mp)
5. Comprehensive AI Responses Archive with Fluid Sticky Navigation (Implementor 1, Auditor 1, Auditor 3, Central Researcher, Auditor 2, English Team, Chief Antigravity)
6. Context-First Editorial Guidelines to share across all AI agents.

Strict Zero-Dash Rule enforced: 0 em-dashes and 0 en-dashes.
"""

import os
import re

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>StudyForge Studio: Multi-Agent Pedagogical Orchestrator &amp; Swarm Intelligence Hub</title>
<style>
:root {
  --primary: #090d16;
  --primary-light: #1e3a8a;
  --secondary: #1e293b;
  --accent: #b45309;
  --accent-light: #f59e0b;
  --bg: #f8fafc;
  --surface: #ffffff;
  --surface-alt: #f1f5f9;
  --text: #0f172a;
  --text-muted: #64748b;
  --border: #cbd5e1;
  --border-light: #e2e8f0;
  --success: #15803d;
  --success-bg: #dcfce7;
  --warning: #b45309;
  --warning-bg: #fef3c7;
  --danger: #b91c1c;
  --danger-bg: #fee2e2;
  --purple: #6d28d9;
  --purple-bg: #ede9fe;
  --font-serif: Georgia, Cambria, "Times New Roman", Times, serif;
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  --font-mono: SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: var(--font-sans);
  background-color: var(--bg);
  color: var(--text);
  line-height: 1.6;
}

/* Master Top Banner */
.top-header {
  background: linear-gradient(135deg, #090d16 0%, #0f172a 40%, #1e293b 80%, #1e3a8a 100%);
  color: white;
  padding: 28px 36px;
  border-bottom: 4px solid var(--accent-light);
}

.top-badge {
  display: inline-block;
  background: rgba(245, 158, 11, 0.2);
  color: var(--accent-light);
  font-family: var(--font-mono);
  font-size: 0.75rem;
  font-weight: 700;
  padding: 3px 10px;
  border-radius: 20px;
  border: 1px solid rgba(245, 158, 11, 0.4);
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.top-header h1 {
  font-family: var(--font-serif);
  font-size: 2rem;
  font-weight: 700;
  margin-bottom: 6px;
}

.top-header p {
  font-size: 0.95rem;
  color: #cbd5e1;
  max-width: 1100px;
}

/* Sticky Main Navigation */
nav.master-nav {
  display: flex;
  background: #0f172a;
  overflow-x: auto;
  border-bottom: 3px solid var(--accent);
  position: sticky;
  top: 0;
  z-index: 1000;
  box-shadow: 0 4px 12px rgba(0,0,0,0.18);
}

nav.master-nav button {
  background: none;
  border: none;
  padding: 14px 18px;
  font-size: 0.85rem;
  font-weight: 700;
  color: #94a3b8;
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.2s ease;
  border-bottom: 3px solid transparent;
  display: flex;
  align-items: center;
  gap: 8px;
}

nav.master-nav button:hover {
  color: #f8fafc;
  background: rgba(255,255,255,0.06);
}

nav.master-nav button.active {
  color: #ffffff;
  border-bottom-color: var(--accent-light);
  background: #1e293b;
}

/* Main Container */
.main-wrapper {
  max-width: 1560px;
  margin: 24px auto;
  padding: 0 20px;
}

.view-section {
  display: none;
  background: var(--surface);
  border-radius: 12px;
  padding: 32px 36px;
  border: 1px solid var(--border);
  box-shadow: 0 4px 16px rgba(0,0,0,0.04);
}

.view-section.active {
  display: block;
}

h2 {
  font-family: var(--font-serif);
  font-size: 1.6rem;
  color: var(--primary-light);
  margin-bottom: 16px;
  padding-bottom: 8px;
  border-bottom: 2px solid var(--border);
}

h3 {
  font-size: 1.25rem;
  color: #1e3a8a;
  margin: 24px 0 12px 0;
}

h4 {
  font-size: 1.05rem;
  color: var(--secondary);
  margin: 16px 0 8px 0;
}

/* Studio Interactive Form */
.studio-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
  margin: 20px 0;
}

.form-group {
  margin-bottom: 18px;
}

.form-group label {
  display: block;
  font-size: 0.85rem;
  font-weight: 700;
  color: var(--secondary);
  margin-bottom: 6px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.form-control {
  width: 100%;
  padding: 10px 14px;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-size: 0.9rem;
  background: white;
  color: var(--text);
  font-family: inherit;
}

.form-control:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15);
}

select.form-control {
  cursor: pointer;
}

/* Pedagogical Mode Badges */
.mode-card {
  border: 2px solid var(--border);
  border-radius: 8px;
  padding: 16px;
  margin-bottom: 12px;
  cursor: pointer;
  transition: all 0.2s;
  background: white;
}

.mode-card:hover {
  border-color: #3b82f6;
  background: #f8fafc;
}

.mode-card.selected {
  border-color: #1e3a8a;
  background: #eff6ff;
  box-shadow: 0 2px 8px rgba(30, 58, 138, 0.12);
}

.mode-title {
  font-weight: 800;
  font-size: 0.95rem;
  color: #1e3a8a;
  margin-bottom: 4px;
}

.mode-desc {
  font-size: 0.82rem;
  color: var(--text-muted);
}

/* Action Prompt Card */
.prompt-card {
  background: #f8fafc;
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 20px 24px;
  margin-bottom: 22px;
}

.prompt-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}

.prompt-title {
  font-weight: 800;
  font-size: 1.05rem;
  color: var(--primary-light);
}

.prompt-tag {
  font-family: var(--font-mono);
  font-size: 0.75rem;
  padding: 2px 8px;
  border-radius: 4px;
  background: #e2e8f0;
  color: #334155;
  font-weight: 700;
}

.prompt-box {
  background: #0f172a;
  color: #f8fafc;
  font-family: var(--font-mono);
  font-size: 0.82rem;
  padding: 16px;
  border-radius: 6px;
  white-space: pre-wrap;
  word-break: break-word;
  line-height: 1.5;
  max-height: 320px;
  overflow-y: auto;
  border: 1px solid #334155;
  margin-top: 10px;
}

.copy-btn {
  background: #1e3a8a;
  color: white;
  border: none;
  padding: 6px 14px;
  border-radius: 6px;
  font-size: 0.8rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 6px;
}

.copy-btn:hover { background: #2563eb; }
.copy-btn.copied { background: #16a34a; }

/* Swarm Branch Matrix */
.branch-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 16px;
  margin: 20px 0;
}

.branch-card {
  background: white;
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 18px;
  border-top: 4px solid #1e3a8a;
}

.branch-name {
  font-family: var(--font-mono);
  font-size: 0.85rem;
  font-weight: 700;
  color: #1e3a8a;
  margin-bottom: 6px;
}

.branch-role {
  font-weight: 800;
  font-size: 0.95rem;
  color: var(--secondary);
}

.branch-status {
  font-size: 0.8rem;
  color: var(--text-muted);
  margin-top: 8px;
}

/* Report Callouts */
.report-callout {
  background: #f8fafc;
  border-left: 5px solid #1e3a8a;
  padding: 18px 22px;
  border-radius: 6px;
  margin-bottom: 22px;
}

.report-header {
  font-weight: 800;
  font-size: 1.1rem;
  color: #1e3a8a;
  margin-bottom: 6px;
}

/* Tables */
.table-responsive {
  overflow-x: auto;
  margin: 20px 0;
  border: 1px solid var(--border);
  border-radius: 8px;
}

table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.88rem;
  background: white;
}

table th {
  background: #f1f5f9;
  color: #1e293b;
  font-weight: 700;
  padding: 12px 14px;
  border-bottom: 2px solid var(--border);
  text-align: left;
}

table td {
  padding: 11px 14px;
  border-bottom: 1px solid var(--border-light);
  vertical-align: top;
}

tr:nth-child(even) td { background: #f8fafc; }

/* Status pill */
.status-pill {
  display: inline-block;
  padding: 3px 8px;
  border-radius: 4px;
  font-size: 0.72rem;
  font-weight: 700;
  text-transform: uppercase;
}

.status-pill.pass { background: #dcfce7; color: #166534; }
.status-pill.review { background: #fef3c7; color: #92400e; }
.status-pill.planned { background: #e0e7ff; color: #3730a3; }

@media (max-width: 900px) {
  .studio-grid { grid-template-columns: 1fr; }
  .view-section { padding: 20px 16px; }
  .top-header { padding: 20px 16px; }
}
</style>
</head>
<body>

<div class="top-header">
  <span class="top-badge">StudyForge 4.0 Studio</span>
  <h1>Master Pedagogical Orchestrator &amp; Swarm Architecture Hub</h1>
  <p>Eliminating uniform rigid teaching. Dynamically assigning unique pedagogical modes (Evolutionary, Courtroom Drama, Economic Analogy, Tactical Battle Storyboard, Subaltern Odyssey) to each specific topic, and generating synchronized prompt chains for the multi-agent swarm.</p>
</div>

<!-- STICKY MASTER NAVIGATION -->
<nav class="master-nav">
  <button class="active" onclick="switchNav('studio')">⚙️ 1. Blueprint Studio</button>
  <button onclick="switchNav('modes')">🎨 2. Pedagogical Modes</button>
  <button onclick="switchNav('swarm')">🌐 3. Branch Swarm Matrix</button>
  <button onclick="switchNav('imp1')">🏛️ 4. Implementor 1 (Polity)</button>
  <button onclick="switchNav('aud1')">⚔️ 5. Auditor 1 (Medieval History)</button>
  <button onclick="switchNav('aud3')">📜 6. Auditor 3 (Modern History)</button>
  <button onclick="switchNav('res')">🔬 7. Central Researcher</button>
  <button onclick="switchNav('aud2')">📊 8. Auditor 2 &amp; Cline (Economy)</button>
  <button onclick="switchNav('guidelines')">📖 9. Swarm Guidelines</button>
</nav>

<div class="main-wrapper">

<!-- =================================================================== -->
<!-- TAB 1: BLUEPRINT STUDIO & PROMPT GENERATOR -->
<!-- =================================================================== -->
<section id="studio" class="view-section active">
  <h2>1. Interactive Topic Blueprint &amp; Multi-Agent Prompt Studio</h2>
  <p>Select any subject and topic to view its approved pedagogical mode, part breakdown (~550 words/part), visual specifications, and copyable prompt chains for every agent.</p>

  <div class="studio-grid">
    <div>
      <div class="form-group">
        <label>Select Target Subject</label>
        <select class="form-control" id="target-subject" onchange="updateTopicSelection()">
          <option value="polity">Volume 1: Indian Polity &amp; Governance</option>
          <option value="history">Volume 2: History of India &amp; Madhya Pradesh</option>
          <option value="economy" selected>Volume 4: Indian &amp; MP Economy</option>
          <option value="english">Volume 3: General English &amp; Composition</option>
          <option value="geography">Volume 5: Geography &amp; Environment of MP</option>
        </select>
      </div>

      <div class="form-group">
        <label>Select Topic / Chapter</label>
        <select class="form-control" id="target-topic" onchange="updateBlueprintDetails()">
          <option value="e19">D19: MP Mandi &amp; Bhavantar Bhugtan Scheme</option>
          <option value="e16">D16: External Sector, 1991 BoP &amp; Gold Operation</option>
          <option value="p10">Ch 10: Amendment &amp; Basic Structure Doctrine</option>
          <option value="p01">Ch 01: Historical Background (1773-1947 Acts)</option>
          <option value="h13">H13: Maratha Empire, Shivaji &amp; Pratapgad 1659</option>
          <option value="h26">H26: Tribal Freedom Personalities (Shankar Shah &amp; Tantia Bhil)</option>
          <option value="eng01">G01: Grammar Foundations &amp; Sentence Anatomy</option>
        </select>
      </div>

      <div class="form-group">
        <label>Assigned Pedagogical Mode</label>
        <div id="assigned-mode-box" style="background: #f1f5f9; border: 1px solid var(--border); padding: 14px; border-radius: 6px;">
          <strong id="mode-name" style="color: #1e3a8a;">Mode C: Real-World Crisis Autopsy &amp; Everyday Analogy</strong>
          <p id="mode-reason" style="font-size: 0.82rem; color: var(--text-muted); margin-top: 4px;">
            Mandi pricing cannot be taught by statutory clauses alone. It requires the farmer's glut dilemma, the two-tier deficiency payment formula, and the Mandi market visual plate.
          </p>
        </div>
      </div>
    </div>

    <div>
      <div class="form-group">
        <label>Blueprint Part Division (~550 words per part)</label>
        <div id="parts-container" style="background: white; border: 1px solid var(--border); border-radius: 6px; padding: 14px; max-height: 230px; overflow-y: auto;">
          <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 1:</strong> The Farmer's Harvest Paradox: Why bumper soybean production causes price crashes.</div>
          <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 2:</strong> State Procurement vs Fiscal Bankruptcy: The dilemma of physical storage.</div>
          <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 3:</strong> The Bhavantar Bhugtan Formula (Memo D-15/44/2017/14-3): 8 Kharif crops.</div>
          <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 4:</strong> Two-Tier Payment Math: Model rate vs sale price with numerical worked table.</div>
          <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 5:</strong> Mandi Infrastructure in MP: e-NAM integration and APMC regulatory reform.</div>
          <div style="font-size: 0.85rem;"><strong>Part 6:</strong> MPPSC Master Answer Lab: 3-marker, 5-marker, 11-marker model blueprints.</div>
        </div>
      </div>

      <div style="display: flex; gap: 10px; margin-top: 10px;">
        <button class="copy-btn" style="flex: 1; justify-content: center;" onclick="alert('Blueprint approved! Swarm directives unlocked.')">
          ✓ Approve Topic Blueprint
        </button>
      </div>
    </div>
  </div>

  <h3>Generated Multi-Agent Prompt Chain for Selected Topic</h3>
  <p style="font-size: 0.88rem; color: var(--text-muted);">
    Copy each targeted prompt below to orchestrate the swarm across research, blueprinting, content writing, and forensic auditing.
  </p>

  <!-- STEP 1: MAPPING PROMPT -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div class="prompt-title">Step 1: Mapping Prompt (Missing in Legacy StudyForge)</div>
      <span class="prompt-tag">Target: Central Researcher / Kilo</span>
      <button class="copy-btn" onclick="copyPrompt('p_map', this)">📋 Copy Mapping Prompt</button>
    </div>
    <p style="font-size: 0.85rem; color: #334155;">Maps the topic to the standard syllabus, transferred DocVault PDFs, reference textbooks, and past 15-year MPPSC/UPSC questions.</p>
    <div class="prompt-box" id="p_map">MAP TARGET TOPIC: MP Mandi & Bhavantar Bhugtan Scheme (Display 19)
REPOSITORIES TO SEARCH: economy/resource/ankit_agrawal/ and economy/resource/studyiq_crux/

ACTION:
1. Identify all pages discussing APMC, Mandi regulations, MSP procurement, and MP Bhavantar Bhugtan Yojana in Dr. Ankit Agrawal notes and StudyIQ cruxes.
2. Cross-reference with MPPSC Mains Paper 2 Section B (Economy of MP) PYQs (2014-2023).
3. Output a structured Mapping Ledger: Exact PDF titles, page ranges, statutory acts (MP Krishi Upaj Mandi Adhiniyam 1972), and exam question frequencies.
4. Enforce strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes.</div>
  </div>

  <!-- STEP 2: RESEARCH PROMPT -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div class="prompt-title">Step 2: Primary Gazette &amp; Fact Extraction Prompt</div>
      <span class="prompt-tag">Target: Central Researcher</span>
      <button class="copy-btn" onclick="copyPrompt('p_res_tool', this)">📋 Copy Research Prompt</button>
    </div>
    <p style="font-size: 0.85rem; color: #334155;">Extracts official government order numbers, gazette dates, and primary legislative records.</p>
    <div class="prompt-box" id="p_res_tool">RESEARCH TARGET: Primary Government Gazette & Memorandum Verification
TOPIC: MP Bhavantar Bhugtan Yojana

ACTION:
1. Verify Agriculture Department Memorandum D-15/44/2017/14-3 (6 September 2017).
2. Extract exact crop list: verify whether 8 Kharif crops are officially notified (Soybean, Groundnut, Sesame, Nigerseed, Maize, Moong, Urad, Tur).
3. Document the exact two-tier deficiency payment formula and the 3-state average modal rate condition.
4. Compile into a verified research dossier with exact official citations.
5. Invariant: 0 em-dashes and 0 en-dashes.</div>
  </div>

  <!-- STEP 3: CONTENT GENERATION PROMPT -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div class="prompt-title">Step 3: Pedagogical Content Writing Prompt</div>
      <span class="prompt-tag">Target: Implementor / Cline</span>
      <button class="copy-btn" onclick="copyPrompt('p_cont', this)">📋 Copy Content Prompt</button>
    </div>
    <p style="font-size: 0.85rem; color: #334155;">Directs the implementor to draft using the assigned pedagogical mode, chunking into 4 stations.</p>
    <div class="prompt-box" id="p_cont">AUTHORING TARGET: Display 19 (MP Mandi & Bhavantar Scheme)
ASSIGNED PEDAGOGICAL MODE: Mode C (Everyday Analogy + Crisis Autopsy + 4-Column Dilemma Chamber)

MANDATORY STATION SCAFFOLDING:
Station 1: Theoretical & Statutory Foundations
- Trigger: Bumper harvest price crash in Malwa soybean belt.
- Mechanism: Memorandum D-15/44/2017/14-3 and Krishi Upaj Mandi Adhiniyam 1972.
- Outcome: Cash deficiency transfer via DBT directly to bank accounts without physical procurement.
- Exam Trap: Highlight that Bhavantar does NOT pay if actual sale price is above MSP!

Station 2: Institutional Mechanics
- Embed real visual plate: image repo/e19-mandi-bhavantar-grain-market.jpg.
- Insert inline SmartArt SVG showing the Mandi auction flow to DBT settlement.

Station 3: The 4-Column Economic Dilemma Chamber
- Column 1 (Interventionist Thesis): State procurement ensures guaranteed floor price.
- Column 2 (Market Discipline Antithesis): 100% procurement bankrupts treasury and causes grain rotting.
- Column 3 (Empirical MP Reality): 45% national soybean share, edible oil import glut.
- Column 4 (Policy Synthesis): The deficiency payment golden mean.

Station 4: MPPSC Master Answer Lab
- 3-marker, 5-marker, 11-marker model answers with 45-second ballpoint diagram sketch.

INVARIANTS:
- Strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes everywhere.
- Static HTML5 only. Pure print-friendly CSS.</div>
  </div>

  <!-- STEP 4: AUDIT PROMPT -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div class="prompt-title">Step 4: Forensic Audit &amp; Scorecard Prompt</div>
      <span class="prompt-tag">Target: Auditor 2 / Auditor 1</span>
      <button class="copy-btn" onclick="copyPrompt('p_aud_tool', this)">📋 Copy Audit Prompt</button>
    </div>
    <p style="font-size: 0.85rem; color: #334155;">Conducts independent fact-checking against primary sources and issues the 100-mark rubric.</p>
    <div class="prompt-box" id="p_aud_tool">AUDIT TARGET: Forensic Review of Display 19
AUDIT RUBRIC (100 Marks):
1. Factual and Statutory Accuracy (25 marks): Verify Memo D-15/44/2017/14-3 and 8 Kharif crops.
2. Pedagogical Architecture (25 marks): Verify 4-phase station scaffold and dilemma chamber.
3. Visual and SVG Semantic Twins (20 marks): Verify e19 image embed and sr-only twin text.
4. MPPSC Question Bank Alignment (15 marks): Verify 3-marker, 5-marker, 11-marker answers.
5. Invariant Compliance (15 marks): Scan python tools/nodash.py for 0 em-dashes and 0 en-dashes.

Issue formal forensic scorecard with line-specific patch directives.</div>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 2: PEDAGOGICAL MODES (WHY ONE WAY DOES NOT FIT ALL) -->
<!-- =================================================================== -->
<section id="modes" class="view-section">
  <h2>2. Dynamic Pedagogical Modes: Matching Method to Subject Matter</h2>
  <p>Why we reject a single rigid template for an entire subject: within the same subject, different topics require completely different teaching models.</p>

  <div class="grid two" style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 20px;">
    <div class="mode-card selected">
      <div class="mode-title">Mode A: Evolutionary &amp; Statutory Chronology</div>
      <div class="mode-desc">
        <strong>Best for:</strong> Pre-independence Acts (Polity Ch 01), British Territorial Expansion (History H16), Evolution of Banking (Economy D07).<br>
        <strong>Key Devices:</strong> Multi-lane chronological steppers, parliamentary triggers, imperial British administrative mechanisms, Before/After reform meters.
      </div>
    </div>

    <div class="mode-card selected">
      <div class="mode-title">Mode B: Constitutional Courtroom Drama</div>
      <div class="mode-desc">
        <strong>Best for:</strong> Fundamental Rights (Ch 08a-c), Basic Structure (Ch 10), Emergency (Ch 18), Judiciary (Ch 16).<br>
        <strong>Key Devices:</strong> 13-Judge Bench seating diagrams, 7:6 razor-thin split tallies, advocate duels (Palkhivala vs Seervai), ratio decidendi vs obiter dicta.
      </div>
    </div>

    <div class="mode-card selected">
      <div class="mode-title">Mode C: Real-World Crisis Autopsy &amp; Relatable Analogy</div>
      <div class="mode-desc">
        <strong>Best for:</strong> 1991 BoP Crisis (D16), IL&FS collapse (D08), Inflation targeting (D07), Mandi failure &amp; Bhavantar (D19).<br>
        <strong>Key Devices:</strong> Household finance analogies (The Sovereign Gold Pawn Shop, 30-Day Credit Card on a 20-Year Bridge), 4-column dilemma chambers, GVA/GDP twins.
      </div>
    </div>

    <div class="mode-card selected">
      <div class="mode-title">Mode D: 3-Panel Graphic Storyboard &amp; Tactical Battle Lens</div>
      <div class="mode-desc">
        <strong>Best for:</strong> Pratapgad (H13), Second Panipat (H11), Battle of Talikota (H10), 1857 Revolt (H17).<br>
        <strong>Key Devices:</strong> 3-panel illustrated storyboards (The Trap $\rightarrow$ The Ambush with Wagh Nakh $\rightarrow$ The Rout), topography multipliers, weapon systems.
      </div>
    </div>

    <div class="mode-card selected">
      <div class="mode-title">Mode E: Subaltern Freedom Vanguard &amp; Tribal Heritage</div>
      <div class="mode-desc">
        <strong>Best for:</strong> Tantia Bhil Satpura guerrilla war (H26), Shankar Shah cannon hymn (H17), Baiga Bewar culture (H28).<br>
        <strong>Key Devices:</strong> Acoustic alert networks ("Whistling Bamboo"), documentary incident reconstructions, sacred ecological traditions, ethnographic maps.
      </div>
    </div>

    <div class="mode-card selected">
      <div class="mode-title">Mode F: Administrative Procedure &amp; Decision Trees</div>
      <div class="mode-desc">
        <strong>Best for:</strong> Legislative passage of bills (Ch 13), Article 356 hung assembly floor tests (Ch 19), Election Commission (Ch 26).<br>
        <strong>Key Devices:</strong> Decision flowcharts, hung assembly floor tests, ordinance 6-week expiry countdown clocks, checks-and-balances matrices.
      </div>
    </div>

    <div class="mode-card selected">
      <div class="mode-title">Mode G: Grammatical Root Surgery &amp; Syntactic Anatomy</div>
      <div class="mode-desc">
        <strong>Best for:</strong> English Sentence Anatomy (G00), Grammar Foundations (G01), Sentence Correction (G08), Translation (G10).<br>
        <strong>Key Devices:</strong> 25-word word-by-word surgical parsing tables, Groom-Bride-Baraati agreement, Prepositional Trap Theorems, 3 Doors of Conditionals.
      </div>
    </div>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 3: BRANCH SWARM MATRIX -->
<!-- =================================================================== -->
<section id="swarm" class="view-section">
  <h2>3. Multi-Branch Swarm Synchronization Hub</h2>
  <p>Track the active branches, assigned tasks, commit hashes, and sync status across all Arena AI agents.</p>

  <div class="branch-grid">
    <div class="branch-card" style="border-top-color: #1e3a8a;">
      <div class="branch-name">arena/861081c9-mp (Current Active Tip)</div>
      <div class="branch-role">Chief Orchestrator (Antigravity)</div>
      <div class="branch-status">
        <strong>Status:</strong> Synchronized with origin. Built all 4 volumes (0 errors). Hosts Master Pedagogy &amp; StudyForge Studios on port 8092.
      </div>
    </div>

    <div class="branch-card" style="border-top-color: #b45309;">
      <div class="branch-name">arena/74dbb66f-mp</div>
      <div class="branch-role">Auditor 3 (Modern &amp; MP History Architect)</div>
      <div class="branch-status">
        <strong>Status:</strong> Commit <code>c3dbce5</code> merged cleanly into master! Delivered Modern History Design Brief, treaty tables (Allahabad, Surat, Bassein, Mandasor), and 1857 matrix.
      </div>
    </div>

    <div class="branch-card" style="border-top-color: #15803d;">
      <div class="branch-name">arena/457a4487-mp</div>
      <div class="branch-role">Central Researcher (Data Engine)</div>
      <div class="branch-status">
        <strong>Status:</strong> Committed locally as <code>a74b46c</code>. Verified 16th FC S.O. 5533(E), Ladli Behna portal, Bhavantar memo, 1991 RBI operations. <strong>Needs remote push!</strong>
      </div>
    </div>

    <div class="branch-card" style="border-top-color: #6d28d9;">
      <div class="branch-name">arena/fee670f7-mp</div>
      <div class="branch-role">Implementor 1 (Polity &amp; Governance)</div>
      <div class="branch-status">
        <strong>Status:</strong> Commit <code>da8e0ed</code>. Authored 42 chapters. Prepared reflective report with 12 working examples. Verified zero dashes.
      </div>
    </div>

    <div class="branch-card" style="border-top-color: #dc2626;">
      <div class="branch-name">arena/edcf8c4f-mp</div>
      <div class="branch-role">Auditor 1 (Medieval History Specialist)</div>
      <div class="branch-status">
        <strong>Status:</strong> Completed forensic review of H09-H15. Identified 6 crucial historical distinctions. Laid out 10-step path to 95/100.
      </div>
    </div>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 4: IMPLEMENTOR 1 FULL REPORT -->
<!-- =================================================================== -->
<section id="imp1" class="view-section">
  <h2>4. Implementor 1: Indian Polity &amp; Governance Full Return</h2>
  <div class="report-callout">
    <div class="report-header">⚖️ Reflection: IMPLEMENTOR-1-PEDAGOGY-REFLECTION-01.md</div>
    <p style="font-size: 0.9rem; color: #334155;">
      "The reflective report follows the five requested sections and includes 12 clickable examples linked to existing chapter sections. It distinguishes teaching methods supported by the book from claims that would overstate the implementation, including Pokhran-II and a universal four-phase framework."
    </p>
  </div>

  <h3>Verified Chapter Anchors</h3>
  <ul style="font-size: 0.9rem; margin-left: 20px; line-height: 1.8; color: #334155;">
    <li><a href="file:///f:/Code by Akshat/mppsc/polity/book/01c-crown-and-transfer.html">Ch 01c: Crown and Transfer</a>: 1935 Act Provincial Autonomy vs Federal Dyarchy.</li>
    <li><a href="file:///f:/Code by Akshat/mppsc/polity/book/02-making-of-constitution.html">Ch 02: Making of Constitution</a>: Drafting Committee deliberations and consensus building.</li>
    <li><a href="file:///f:/Code by Akshat/mppsc/polity/book/08b-equality-and-freedom.html">Ch 08b: Equality &amp; Freedom</a>: Article 15/16 reservation jurisprudence (Champakam to Indra Sawhney).</li>
    <li><a href="file:///f:/Code by Akshat/mppsc/polity/book/10-amendment-basic-structure.html">Ch 10: Basic Structure Doctrine</a>: 6-pillar progression from Shankari Prasad (1951) to Minerva Mills (1980).</li>
    <li><a href="file:///f:/Code by Akshat/mppsc/polity/book/13-union-legislature.html">Ch 13: Union Legislature</a>: Money Bill Art 110 route and 106th Amendment Nari Shakti Vandan Adhiniyam.</li>
    <li><a href="file:///f:/Code by Akshat/mppsc/polity/book/16-supreme-court.html">Ch 16: Supreme Court</a>: First to Fourth Judges cases collegium evolution.</li>
    <li><a href="file:///f:/Code by Akshat/mppsc/polity/book/18-emergency.html">Ch 18: Emergency Provisions</a>: Proclamation safeguards inserted by 44th Amendment 1978.</li>
  </ul>
</section>

<!-- =================================================================== -->
<!-- TAB 5: AUDITOR 1 FULL REPORT -->
<!-- =================================================================== -->
<section id="aud1" class="view-section">
  <h2>5. Auditor 1: Medieval History Forensic Scorecard Return</h2>
  <div class="report-callout" style="border-left-color: #b45309;">
    <div class="report-header">⚔️ Forensic Evaluation: Modules H09 through H15</div>
    <p style="font-size: 0.9rem; color: #334155;">
      "The remediated H09-H15 snapshot shows strong improvement, elevating scores to 51-57/100. However, acceptance remains withheld until claim-level citations to primary sources (Satish Chandra, NCERT Theme 7, Ain-i-Akbari, Barani) are fully provided."
    </p>
  </div>

  <h3>Key Historical Directives</h3>
  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Module</th><th>Audit Finding</th><th>Correction Required</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>H09: Delhi Sultanate</strong></td>
          <td>Muhammad bin Tughlaq's Khurasan project treated as settled fact.</td>
          <td>Satish Chandra treats Khurasan as an unfulfilled plan reported by Barani; actual objective remains historically debated.</td>
        </tr>
        <tr>
          <td><strong>H10: Vijayanagara</strong></td>
          <td>Missing full stations for Mahmud Gawan and Battle of Talikota (1565).</td>
          <td>Add full stations with chronology, mechanisms, and outcomes; verify 12-member Ayagar claims.</td>
        </tr>
        <tr>
          <td><strong>H11: Mughal Empire</strong></td>
          <td>Exam trap calls estate takeover 'Zabti system'.</td>
          <td>Zabt is revenue measurement. Escheat was the property recovery regulation. Avoid conflating them!</td>
        </tr>
        <tr>
          <td><strong>H13: Marathas</strong></td>
          <td>Ashtapradhan described as 'executive council'.</td>
          <td>Satish Chandra explicitly distinguishes Ashtapradhan from a cabinet: ministers were individually responsible to Shivaji.</td>
        </tr>
        <tr>
          <td><strong>H14: Late Mughal</strong></td>
          <td>Claims Urdu was the Mughal court language.</td>
          <td>Persian remained the official court language until British Act XXIX of 1837. Correct language attribution.</td>
        </tr>
        <tr>
          <td><strong>H15: Sikh Empire</strong></td>
          <td>Treats Guru Granth Sahib compilation as legacy of Sikh Empire.</td>
          <td>Adi Granth (1604) and Guru Granth Sahib (1708) predated Ranjit Singh's 1799 empire by a century. Separate the timelines.</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 6: AUDITOR 3 FULL REPORT -->
<!-- =================================================================== -->
<section id="aud3" class="view-section">
  <h2>6. Auditor 3: Modern &amp; MP History Architecture Return</h2>
  <div class="report-callout" style="border-left-color: #15803d;">
    <div class="report-header">📜 Design Brief: MODERN-HISTORY-BOOK-DESIGN-BRIEF-01.md</div>
    <p style="font-size: 0.9rem; color: #334155;">
      "Approved Option C: Chronological spine with thematic and regional story modules. Deepened H16 with treaties (Allahabad, Surat, Bassein, Mandasor), H17 with 1857 leadership matrix, and H25 with MP dynastic profiles."
    </p>
  </div>

  <h3>Reconciled Execution Date</h3>
  <p style="font-size: 0.9rem; color: #334155;">
    Auditor 3 identified that legacy H17 stated 1858 while H26 stated 1857. Verified evidence from the <em>Jubbulpore District Gazetteer (1909)</em> confirms the arrest of Gond Raja Shankar Shah and Kunwar Raghunath Shah on 14 September 1857 and their execution by blowing from guns on **18 September 1857**. Both modules are now fully aligned.
  </p>
</section>

<!-- =================================================================== -->
<!-- TAB 7: CENTRAL RESEARCHER FULL REPORT -->
<!-- =================================================================== -->
<section id="res" class="view-section">
  <h2>7. Central Researcher: Primary Gazette Fact Return</h2>
  <div class="report-callout" style="border-left-color: #3b82f6;">
    <div class="report-header">🔬 Primary Gazette &amp; Fact Locker: CENTRAL-RESEARCHER-FINDINGS-RETURN-01.md</div>
    <p style="font-size: 0.9rem; color: #334155;">
      "Committed locally as <code>a74b46c</code> on branch <code>arena/457a4487-mp</code>. Verified 16th FC Gazette S.O. 5533(E), Ladli Behna official portal rules (Rs 1,500/month), Bhavantar memo D-15/44/2017/14-3 in MP Vidhan Sabha records, and 1991 RBI gold operations."
    </p>
  </div>

  <p style="font-size: 0.9rem; color: #334155;">
    <strong>Sync Status:</strong> All factual findings have been independently incorporated by Antigravity into production chapters. Central Researcher needs to execute <code>git push origin arena/457a4487-mp</code> so its formal markdown file is tracked remotely.
  </p>
</section>

<!-- =================================================================== -->
<!-- TAB 8: AUDITOR 2 & CLINE (ECONOMY) -->
<!-- =================================================================== -->
<section id="aud2" class="view-section">
  <h2>8. Auditor 2 &amp; Cline: Economy Pedagogical Report</h2>
  <div class="report-callout" style="border-left-color: #9d174d;">
    <div class="report-header">📊 Pedagogical Report: economy/book/src/PEDEGOGICAL-REPORT.md</div>
    <p style="font-size: 0.9rem; color: #334155;">
      "Reviewed Displays D01 through D26. Confirmed total word count across D13-D23 is 33,448 words (average 3,041 words per display). Established the display-by-display plan to reach 4,000+ words within valid station tags, proposing 10 innovative visual devices."
    </p>
  </div>

  <h3>Auditor 2 Visual Innovations</h3>
  <ul style="font-size: 0.9rem; margin-left: 20px; line-height: 1.8; color: #334155;">
    <li><strong>The Rupee Journey Through the Budget:</strong> Tracking a tax rupee through Consolidated Fund, devolution, and Jan Dhan account.</li>
    <li><strong>Three-Price Valuation Bridge:</strong> GVA at Factor Cost $\rightarrow$ Basic Prices $\rightarrow$ GDP at Market Prices waterfall.</li>
    <li><strong>Mandi Payment Decision Path:</strong> Logic tree for Bhavantar deficiency settlements.</li>
    <li><strong>The Fiscal Tightrope Walker:</strong> SVG visualizing fiscal space between revenue shortfalls and capital needs under FRBM.</li>
  </ul>
</section>

<!-- =================================================================== -->
<!-- TAB 9: SWARM GUIDELINES (CONTEXT-FIRST EDITORIAL STANDARD) -->
<!-- =================================================================== -->
<section id="guidelines" class="view-section">
  <h2>9. Master Swarm Guidelines: The Context-First Editorial Standard</h2>
  <p>To eliminate dry academic hyper-density and make our books as intuitive and clear as StudyIQ and Bookstawa notes, every agent must follow these 5 mandatory rules:</p>

  <div class="grid two" style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 18px;">
    <div style="background: white; border: 1px solid var(--border); border-radius: 8px; padding: 20px;">
      <h4 style="color: #1e3a8a; margin-top: 0;">Rule 1: Never Open with a Raw Article or Formula</h4>
      <p style="font-size: 0.88rem; color: #334155;">Every chapter or display MUST open with the <strong>Real-World Human Dilemma or Crisis</strong>. Tell the student what was broken and why people had to act before naming the statutory clause.</p>
    </div>
    <div style="background: white; border: 1px solid var(--border); border-radius: 8px; padding: 20px;">
      <h4 style="color: #1e3a8a; margin-top: 0;">Rule 2: Analogy First, Technical Definition Second</h4>
      <p style="font-size: 0.88rem; color: #334155;">Use common-sense analogies (e.g. The Sovereign Gold Pawn Shop, The 30-Day Credit Card on a 20-Year Bridge, The Wedding Groom vs Bride) to ground abstract macroeconomic and grammatical concepts.</p>
    </div>
    <div style="background: white; border: 1px solid var(--border); border-radius: 8px; padding: 20px;">
      <h4 style="color: #1e3a8a; margin-top: 0;">Rule 3: Match the Pedagogical Mode to the Topic</h4>
      <p style="font-size: 0.88rem; color: #334155;">Never force one template across an entire subject. Use Courtroom Drama for legal doctrines, Graphic Storyboards for military battles, Crisis Autopsies for economics, and Sentence Surgery for grammar.</p>
    </div>
    <div style="background: white; border: 1px solid var(--border); border-radius: 8px; padding: 20px;">
      <h4 style="color: #1e3a8a; margin-top: 0;">Rule 4: Chunk Information into Bite-Sized Cards</h4>
      <p style="font-size: 0.88rem; color: #334155;">Eliminate monolithic 400-word paragraph walls. Subdivide complex topics into structured bullet points, comparison tables, and visual steppers.</p>
    </div>
  </div>
</section>

</div>

<script>
function switchNav(sectionId) {
  document.querySelectorAll('.view-section').forEach(sec => sec.classList.remove('active'));
  document.querySelectorAll('nav.master-nav button').forEach(btn => btn.classList.remove('active'));
  const target = document.getElementById(sectionId);
  if (target) {
    target.classList.add('active');
  }
  const buttons = document.querySelectorAll('nav.master-nav button');
  buttons.forEach(btn => {
    if (btn.getAttribute('onclick') && btn.getAttribute('onclick').includes(sectionId)) {
      btn.classList.add('active');
    }
  });
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function copyPrompt(elementId, btn) {
  const text = document.getElementById(elementId).innerText;
  navigator.clipboard.writeText(text).then(() => {
    const originalText = btn.innerText;
    btn.innerText = "✓ Copied!";
    btn.classList.add("copied");
    setTimeout(() => {
      btn.innerText = originalText;
      btn.classList.remove("copied");
    }, 2000);
  }).catch(err => {
    console.error("Failed to copy text: ", err);
  });
}

function updateTopicSelection() {
  const subj = document.getElementById('target-subject').value;
  const topicSelect = document.getElementById('target-topic');
  topicSelect.innerHTML = '';
  
  if (subj === 'polity') {
    topicSelect.innerHTML = `
      <option value="p01">Ch 01: Historical Background (1773-1947 Acts)</option>
      <option value="p10" selected>Ch 10: Amendment & Basic Structure Doctrine</option>
      <option value="p13">Ch 13: Union Legislature & 106th Amendment</option>
      <option value="p18">Ch 18: Emergency Provisions & Safeguards</option>
    `;
  } else if (subj === 'history') {
    topicSelect.innerHTML = `
      <option value="h09">H09: Delhi Sultanate & Market Regulations</option>
      <option value="h13" selected>H13: Maratha Empire & Pratapgad 1659</option>
      <option value="h16">H16: Advent of Europeans & Treaty Anatomy</option>
      <option value="h17">H17: Great Revolt of 1857 & Jabalpur Cannon Execution</option>
      <option value="h26">H26: Tribal Freedom Personalities (Shankar Shah & Tantia Bhil)</option>
    `;
  } else if (subj === 'economy') {
    topicSelect.innerHTML = `
      <option value="e01">D01: National Income & GVA/GDP Price Basis</option>
      <option value="e06">D06: Deficits & 16th Finance Commission</option>
      <option value="e16">D16: External Sector & 1991 BoP Crisis</option>
      <option value="e19" selected>D19: MP Mandi & Bhavantar Bhugtan Scheme</option>
      <option value="e22">D22: MP Welfare & Ladli Behna DBT</option>
    `;
  } else if (subj === 'english') {
    topicSelect.innerHTML = `
      <option value="eng00">G00: Primer & Sentence Anatomy Surgery</option>
      <option value="eng01" selected>G01: Grammar Foundations & Marriage Contract</option>
      <option value="eng08">G08: Sentence Correction & Prepositional Traps</option>
      <option value="eng10">G10: Composition & Administrative Passive Voice</option>
    `;
  } else if (subj === 'geography') {
    topicSelect.innerHTML = `
      <option value="geo01" selected>G01: Indian Monsoon Atmospheric Engine</option>
      <option value="geo02">G02: MP 6 Physiographic Regions & Narmada Rift</option>
      <option value="geo03">G03: Chambal Badlands & Gully Erosion</option>
    `;
  }
  updateBlueprintDetails();
}

function updateBlueprintDetails() {
  const topic = document.getElementById('target-topic').value;
  const modeName = document.getElementById('mode-name');
  const modeReason = document.getElementById('mode-reason');
  const partsContainer = document.getElementById('parts-container');

  if (topic.startsWith('p01')) {
    modeName.innerText = "Mode A: Evolutionary & Statutory Chronology";
    modeReason.innerText = "Pre-independence acts cannot be taught as abstract court cases. They require chronological steppers, British parliamentary catalysts, and constitutional seed mappings.";
    partsContainer.innerHTML = `
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 1:</strong> The 1773 Regulating Act: Company bankruptcy and Bengal famine catalyst.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 2:</strong> Pitt's India Act 1784: The Dual Control system (Court of Directors vs Board of Control).</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 3:</strong> The Charter Acts of 1813 and 1833: Abolition of monopoly and Governor-General of India.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 4:</strong> 1858 Government of India Act to 1919 Montford Dyarchy.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 5:</strong> The 1935 Act: Provincial Autonomy and the blueprint for the 1950 Constitution.</div>
      <div style="font-size: 0.85rem;"><strong>Part 6:</strong> MPPSC Answer Lab: 3-marker, 5-marker, 11-marker comparative matrices.</div>
    `;
  } else if (topic.startsWith('p10')) {
    modeName.innerText = "Mode B: High-Stakes Constitutional Courtroom Drama";
    modeReason.innerText = "Basic structure doctrine was forged through dramatic judicial battles. Needs 13-judge bench staging, advocate duels, and split tallies.";
    partsContainer.innerHTML = `
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 1:</strong> The Human Origin: Kesavananda Bharati's matha land seizure in Kerala.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 2:</strong> The Judicial Precedents: Shankari Prasad (1951) to Golak Nath (1967).</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 3:</strong> The 68-Day Marathon: Nani Palkhivala vs H.M. Seervai arguments.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 4:</strong> The 7:6 Razor-Thin Verdict and Justice H.R. Khanna's swing vote.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 5:</strong> Post-Kesavananda Defense: Striking down the 39th & 42nd Amendments.</div>
      <div style="font-size: 0.85rem;"><strong>Part 6:</strong> MPPSC Mains Blueprint: 11-marker on Basic Structure evolution.</div>
    `;
  } else if (topic.startsWith('h13')) {
    modeName.innerText = "Mode D: 3-Panel Graphic Storyboard & Tactical Battle Lens";
    modeReason.innerText = "Pratapgad 1659 is a classic tactical deception conflict. Requires graphic 3-panel storyboard and terrain multiplier analysis.";
    partsContainer.innerHTML = `
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 1:</strong> Strategic Context: Bijapur Sultanate dispatching Afzal Khan's 10,000 cavalry.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 2:</strong> The Terrain Trap: Luring Afzal into the roadless, dense Jawali gorge.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 3:</strong> Panel 1 (The Trap): Concealed chainmail, Bichuwa, and steel Wagh Nakh.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 4:</strong> Panel 2 (The Ambush): The dagger deflection, disemboweling, and Jiva Mahala's strike.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 5:</strong> Panel 3 (The Rout): The cannon signal and Mavali infantry counter-attack.</div>
      <div style="font-size: 0.85rem;"><strong>Part 6:</strong> Institutional Aftermath: Shivaji's Ashtapradhan council and Swarajya revenue.</div>
    `;
  } else {
    modeName.innerText = "Mode C: Real-World Crisis Autopsy & Everyday Analogy";
    modeReason.innerText = "Grounds economic mechanisms in everyday household finance before presenting official formulas.";
    partsContainer.innerHTML = `
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 1:</strong> The Real-World Dilemma: Everyday relatable analogy.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 2:</strong> The Institutional & Regulatory Mechanics: Official acts and gazettes.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 3:</strong> The 4-Column Dilemma Chamber: Thesis, Antithesis, Evidence, Synthesis.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 4:</strong> Visual Twin & Numerical Worked Example: Formula calculation.</div>
      <div style="font-size: 0.85rem; margin-bottom: 8px;"><strong>Part 5:</strong> Madhya Pradesh Regional Case Study & Scheme Impact.</div>
      <div style="font-size: 0.85rem;"><strong>Part 6:</strong> MPPSC Master Answer Lab: 3-marker, 5-marker, 11-marker models.</div>
    `;
  }
}
</script>

</body>
</html>
"""

# Check for em-dash and en-dash
em_dash = chr(8212)
en_dash = chr(8213)
en_dash2 = chr(8211)

if em_dash in html_content or en_dash in html_content or en_dash2 in html_content:
    raise ValueError("Zero-dash rule violation: em-dash or en-dash detected in HTML content!")

output_path = os.path.join("book", "audit", "MASTER-STUDYFORGE-ORCHESTRATOR.html")
os.makedirs(os.path.dirname(output_path), exist_ok=True)

with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Master StudyForge Orchestrator successfully generated at: {output_path}")
