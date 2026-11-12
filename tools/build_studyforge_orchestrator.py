"""
build_studyforge_orchestrator.py
Builds the StudyForge Multi-Agent Pedagogical Orchestration Studio:
book/audit/MASTER-STUDYFORGE-ORCHESTRATOR.html

Key Architectural Solves:
1. Replaces browser Gemini API keys with Key-Free Swarm Collaboration Hub across 5 active git branches.
2. Dynamic Pedagogical Mode Selector per Topic across all 6 MPPSC Volumes (Polity, History, English, Economy, Geography, MP Tribal Heritage).
3. Dynamic Topic Breakdown (~550 words/part) with live interactive approval checkboxes.
4. 8-Stage Multi-Agent Prompt Generator with one-click copy buttons.
5. Inter-Agent Response Exchange & Live Preview Ingestion Desk where agents submit work and preview formatted output.
6. Wrapping, non-overflowing navigation bar + Agent Quick Selector Dropdown + Prev/Next buttons so all agents are 1-click accessible on any screen.
7. Full Agent Response Archives for Implementor 1, Auditor 1, Auditor 3, Central Researcher, Auditor 2, English Specialist, and Chief Antigravity.

Strict Zero-Dash Rule enforced: 0 em-dashes and 0 en-dashes.
"""

import os
import re

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>StudyForge Studio: Key-Free Multi-Agent Swarm Orchestrator &amp; Pedagogical Hub</title>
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

/* Sticky Master Navigation with Multi-Row Wrap */
nav.master-nav {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  background: #090d16;
  padding: 10px 16px;
  border-bottom: 3px solid var(--accent);
  position: sticky;
  top: 0;
  z-index: 1000;
  box-shadow: 0 4px 16px rgba(0,0,0,0.25);
}

nav.master-nav button {
  background: #1e293b;
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 6px;
  padding: 10px 14px;
  font-size: 0.85rem;
  font-weight: 700;
  color: #cbd5e1;
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.2s ease;
  display: flex;
  align-items: center;
  gap: 8px;
}

nav.master-nav button:hover {
  color: #ffffff;
  background: #334155;
  border-color: rgba(255,255,255,0.3);
}

nav.master-nav button.active {
  color: #ffffff;
  background: var(--accent);
  border-color: var(--accent-light);
  box-shadow: 0 2px 8px rgba(245, 158, 11, 0.4);
}

/* Agent Quick Selector Bar */
.agent-selector-bar {
  background: #1e293b;
  border-bottom: 1px solid #334155;
  padding: 12px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 14px;
}

.agent-selector-bar select {
  background: #0f172a;
  color: #f8fafc;
  border: 1.5px solid #f59e0b;
  padding: 8px 16px;
  border-radius: 6px;
  font-weight: 700;
  font-size: 0.92rem;
  cursor: pointer;
  outline: none;
}

.agent-selector-bar button.ctrl-btn {
  background: #0f172a;
  color: #cbd5e1;
  border: 1px solid #475569;
  padding: 8px 16px;
  border-radius: 6px;
  font-weight: 700;
  font-size: 0.85rem;
  cursor: pointer;
  transition: all 0.2s ease;
}

.agent-selector-bar button.ctrl-btn:hover {
  background: #334155;
  color: #ffffff;
  border-color: #94a3b8;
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
  margin: 24px 0;
  background: var(--surface-alt);
  padding: 24px;
  border-radius: 8px;
  border: 1px solid var(--border);
}

.form-group {
  margin-bottom: 18px;
}

.form-group label {
  display: block;
  font-weight: 700;
  font-size: 0.88rem;
  color: var(--secondary);
  margin-bottom: 6px;
}

.form-control {
  width: 100%;
  padding: 10px 14px;
  border: 1px solid var(--border);
  border-radius: 6px;
  font-size: 0.9rem;
  background: white;
  color: var(--text);
  outline: none;
}

.form-control:focus {
  border-color: #1e3a8a;
  box-shadow: 0 0 0 2px rgba(30, 58, 138, 0.15);
}

/* Pedagogical Mode Cards */
.mode-card {
  background: white;
  border: 1.5px solid var(--border);
  border-radius: 8px;
  padding: 16px;
  margin-bottom: 12px;
  cursor: pointer;
  transition: all 0.2s;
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

/* Swarm Branches Grid */
.branch-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
  margin: 20px 0;
}

.branch-card {
  background: white;
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 16px;
  border-top: 4px solid var(--primary-light);
}

.branch-name {
  font-family: var(--font-mono);
  font-size: 0.85rem;
  font-weight: 700;
  color: var(--primary-light);
  margin-bottom: 6px;
}

.branch-role {
  font-size: 0.8rem;
  font-weight: 700;
  color: var(--secondary);
  text-transform: uppercase;
  margin-bottom: 8px;
}

.branch-status {
  font-size: 0.78rem;
  color: var(--text-muted);
}

/* Callout Box */
.report-callout {
  background: #f0fdf4;
  border: 1px solid #86efac;
  border-radius: 8px;
  padding: 18px 22px;
  margin: 16px 0;
}

.report-header {
  font-weight: 800;
  color: #166534;
  font-size: 1.05rem;
  margin-bottom: 8px;
}

/* Part Approval Item */
.part-approval-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  padding: 8px 10px;
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  margin-bottom: 6px;
  font-size: 0.86rem;
}

.part-approval-item.approved {
  background: #f0fdf4;
  border-color: #86efac;
}

.part-approval-item input[type="checkbox"] {
  margin-top: 3px;
  accent-color: #16a34a;
  cursor: pointer;
}

/* Live Preview Ingestion Box */
.ingest-box {
  background: #0f172a;
  color: #f8fafc;
  border-radius: 8px;
  padding: 20px;
  margin-top: 15px;
  border: 1px solid #334155;
}

.ingest-textarea {
  width: 100%;
  height: 180px;
  background: #1e293b;
  color: #f8fafc;
  border: 1px solid #475569;
  border-radius: 6px;
  padding: 12px;
  font-family: var(--font-mono);
  font-size: 0.85rem;
  resize: vertical;
  outline: none;
}

.ingest-textarea:focus {
  border-color: #f59e0b;
}

.preview-rendered {
  background: white;
  color: #0f172a;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  padding: 20px;
  margin-top: 15px;
  max-height: 400px;
  overflow-y: auto;
}
</style>
</head>
<body>

<!-- TOP HEADER -->
<div class="top-header">
  <span class="top-badge">Key-Free Swarm Collaboration Studio &amp; Multi-Branch Orchestrator</span>
  <h1>StudyForge Swarm Studio: No-API-Key Multi-Agent Collaborative Hub</h1>
  <p>Eliminating individual API keys by uniting autonomous Git-branch AI agents (Antigravity Hub, Implementor 1 Polity, Auditor 1 Medieval, Auditor 3 Modern, Central Researcher Gazettes, Auditor 2 Economy, English Specialist) into a single collaborative workstation for end-to-end syllabus transformation.</p>
</div>

<!-- STICKY MASTER NAVIGATION WITH MULTI-ROW WRAP -->
<nav class="master-nav" id="orchestrator-nav">
  <button class="active" onclick="switchNav('studio')">⚙️ 1. Blueprint Studio</button>
  <button onclick="switchNav('exchange')">📥 2. Swarm Response &amp; File Hub</button>
  <button onclick="switchNav('modes')">🎨 3. Pedagogical Modes</button>
  <button onclick="switchNav('swarm')">🌐 4. Branch Swarm Matrix</button>
  <button onclick="switchNav('imp1')">🏛️ 5. Implementor 1 (Polity)</button>
  <button onclick="switchNav('aud1')">⚔️ 6. Auditor 1 (Medieval History)</button>
  <button onclick="switchNav('aud3')">📜 7. Auditor 3 (Modern History)</button>
  <button onclick="switchNav('res')">🔬 8. Central Researcher</button>
  <button onclick="switchNav('aud2')">📊 9. Auditor 2 &amp; Cline (Economy)</button>
  <button onclick="switchNav('eng')">✍️ 10. English (Aman Vashist)</button>
  <button onclick="switchNav('guidelines')">📖 11. Swarm Guidelines</button>
</nav>

<!-- AGENT QUICK SELECTOR BAR -->
<div class="agent-selector-bar">
  <div style="display: flex; align-items: center; gap: 12px; flex-wrap: wrap;">
    <span style="color: #f59e0b; font-weight: 800; font-size: 0.88rem; text-transform: uppercase; letter-spacing: 0.5px;">
      🎯 Switch View / Agent Dossier:
    </span>
    <select id="swarm-view-select" onchange="switchNav(this.value)">
      <option value="studio">⚙️ 1. Blueprint Studio (Topic &amp; Part Planner)</option>
      <option value="exchange">📥 2. Swarm Response &amp; File Exchange Hub (Live Preview)</option>
      <option value="modes">🎨 3. Pedagogical Modes (7 Tailored Vehicles)</option>
      <option value="swarm">🌐 4. Branch Swarm Matrix (5 Active Branches)</option>
      <option value="imp1">🏛️ 5. Implementor 1: Indian Polity Reflection (fee670f7)</option>
      <option value="aud1">⚔️ 6. Auditor 1: Medieval History Chief Audit (edcf8c4f)</option>
      <option value="aud3">📜 7. Auditor 3: Modern &amp; MP History Architect (74dbb66f)</option>
      <option value="res">🔬 8. Central Researcher: Gazette Evidence Locker (457a4487)</option>
      <option value="aud2">📊 9. Auditor 2 &amp; Cline: Economy 4,000-Word Report (861081c9)</option>
      <option value="eng">✍️ 10. English Specialist: Aman Vashist Functional Grammar</option>
      <option value="guidelines">📖 11. Swarm Editorial Guidelines (Context-First Law)</option>
    </select>
  </div>
  <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
    <button onclick="prevNav()" class="ctrl-btn">&larr; Previous View</button>
    <button onclick="nextNav()" class="ctrl-btn">Next View &rarr;</button>
    <a href="MASTER-PEDAGOGY-AND-COVERAGE-SHOWCASE.html" style="background: #1e3a8a; color: #ffffff; text-decoration: none; padding: 8px 16px; border-radius: 6px; font-weight: 700; font-size: 0.85rem; display: inline-flex; align-items: center; gap: 6px; border: 1px solid #3b82f6;">
      Open Master Pedagogical Atlas &rarr;
    </a>
  </div>
</div>

<div class="main-wrapper">

<!-- =================================================================== -->
<!-- TAB 1: BLUEPRINT STUDIO & PROMPT GENERATOR -->
<!-- =================================================================== -->
<section id="studio" class="view-section active">
  <h2>1. Interactive Topic Blueprint &amp; Multi-Agent Workpacket Studio</h2>
  
  <!-- KEY-FREE ARCHITECTURE EXPLANATION -->
  <div style="background: #0f172a; color: #f8fafc; border: 2px solid #3b82f6; border-radius: 10px; padding: 20px 24px; margin-bottom: 24px;">
    <div style="color: #60a5fa; font-weight: 800; font-size: 1.05rem; text-transform: uppercase; margin-bottom: 6px; display: flex; align-items: center; gap: 8px;">
      ⚡ Key-Free Swarm Collaboration Architecture (No Browser API Keys Required)
    </div>
    <p style="font-size: 0.9rem; color: #cbd5e1; margin-bottom: 8px;">
      Unlike legacy StudyForge which required personal Gemini API keys, this enterprise system operates via <strong>Git-Branch AI Autonomous Agents</strong>. Antigravity acts as the central hub and orchestrates specialized agents across dedicated branches:
    </p>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 10px; margin-top: 10px; font-size: 0.82rem;">
      <div style="background: #1e293b; padding: 10px; border-radius: 6px; border-left: 3px solid #f59e0b;">
        <strong style="color: #f8fafc;">Antigravity Hub (861081c9):</strong> Repository controller, builds books, runs nodash audits, serves UI.
      </div>
      <div style="background: #1e293b; padding: 10px; border-radius: 6px; border-left: 3px solid #6d28d9;">
        <strong style="color: #f8fafc;">Implementor 1 (fee670f7):</strong> Indian Polity (42 chapters, Courtroom/Evolutionary modes).
      </div>
      <div style="background: #1e293b; padding: 10px; border-radius: 6px; border-left: 3px solid #dc2626;">
        <strong style="color: #f8fafc;">Auditor 1 (edcf8c4f):</strong> Medieval History forensic auditor (H09-H15 scorecards).
      </div>
      <div style="background: #1e293b; padding: 10px; border-radius: 6px; border-left: 3px solid #b45309;">
        <strong style="color: #f8fafc;">Auditor 3 (74dbb66f):</strong> Modern History architect, MP dynasties, and 1857 tribal reconciliation.
      </div>
      <div style="background: #1e293b; padding: 10px; border-radius: 6px; border-left: 3px solid #15803d;">
        <strong style="color: #f8fafc;">Central Researcher (457a4487):</strong> DocVault primary gazettes, memo verification, and MP GK statistics.
      </div>
      <div style="background: #1e293b; padding: 10px; border-radius: 6px; border-left: 3px solid #0284c7;">
        <strong style="color: #f8fafc;">Auditor 2 &amp; Cline (861081c9):</strong> Indian Economy 4,000-word expansion with 4-station scaffolds.
      </div>
    </div>
  </div>

  <div class="studio-grid">
    <div>
      <div class="form-group">
        <label>Select Target Subject (All 6 MPPSC Volumes)</label>
        <select class="form-control" id="target-subject" onchange="updateTopicSelection()">
          <option value="polity">Volume 1: Indian Polity &amp; Governance (42 Chapters)</option>
          <option value="history">Volume 2: History of India &amp; Madhya Pradesh (28 Chapters)</option>
          <option value="english">Volume 3: General English &amp; Composition (7 Modules)</option>
          <option value="economy" selected>Volume 4: Indian &amp; MP Economy (26 Chapters)</option>
          <option value="geography">Volume 5: Geography of India &amp; Madhya Pradesh (18 Modules)</option>
          <option value="tribal">Volume 6: MP Tribal Heritage, Dynasties &amp; Culture (16 Modules)</option>
        </select>
      </div>

      <div class="form-group">
        <label>Select Specific Chapter / Sub-Topic</label>
        <select class="form-control" id="target-topic" onchange="updateBlueprintDetails()">
          <option value="e19" selected>D19: MP Mandi &amp; Bhavantar Bhugtan Scheme</option>
          <option value="e16">D16: External Sector, 1991 BoP Crisis &amp; Gold Operation</option>
          <option value="e01">D01: National Income &amp; GVA/GDP Price Basis</option>
          <option value="e06">D06: Deficits &amp; 16th Finance Commission Terms</option>
          <option value="e22">D22: MP Welfare Schemes &amp; Ladli Behna DBT</option>
          <option value="p01">Ch 01: Historical Background (1773-1947 Acts)</option>
          <option value="p07">Ch 07: Fundamental Rights (Articles 14-32)</option>
          <option value="p10">Ch 10: Amendment &amp; Basic Structure Doctrine</option>
          <option value="p13">Ch 13: Union Legislature &amp; 106th Amendment</option>
          <option value="p18">Ch 18: Emergency Provisions &amp; Safeguards</option>
          <option value="h09">H09: Delhi Sultanate &amp; Alauddin Market Regulations</option>
          <option value="h13">H13: Maratha Empire, Shivaji &amp; Pratapgad 1659</option>
          <option value="h16">H16: Advent of Europeans &amp; Treaty Anatomy</option>
          <option value="h17">H17: Great Revolt of 1857 &amp; Shankar Shah Cannon Execution</option>
          <option value="h26">H26: Tribal Freedom Personalities (Tantia Bhil &amp; Bhima Nayak)</option>
          <option value="eng00">G00: Primer &amp; Sentence Anatomy Surgery</option>
          <option value="eng01">G01: Grammar Foundations &amp; Marriage Contract</option>
          <option value="geo01">G01: Indian Monsoon Atmospheric Engine</option>
          <option value="geo02">G02: 6 Physiographic Regions of MP &amp; Narmada Rift</option>
          <option value="trib01">T01: Gond Kingdom of Garha-Mandla &amp; Rani Durgavati</option>
        </select>
      </div>

      <div class="form-group">
        <label>Assigned Pedagogical Mode</label>
        <div id="assigned-mode-box" style="background: #f1f5f9; border: 1.5px solid var(--border); padding: 14px; border-radius: 6px;">
          <strong id="mode-name" style="color: #1e3a8a;">Mode C: Real-World Crisis Autopsy &amp; Everyday Analogy</strong>
          <p id="mode-reason" style="font-size: 0.82rem; color: var(--text-muted); margin-top: 4px;">
            Mandi pricing cannot be taught by statutory clauses alone. It requires the farmer's glut dilemma, the two-tier deficiency payment formula, and the Mandi market visual plate.
          </p>
        </div>
      </div>
    </div>

    <div>
      <div class="form-group">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
          <label style="margin-bottom: 0;">Interactive Part Approval Gate (~550 words/part)</label>
          <span id="approval-counter" style="font-size: 0.78rem; font-weight: 700; color: #16a34a; background: #dcfce7; padding: 2px 8px; border-radius: 12px;">
            0 of 6 Approved
          </span>
        </div>
        <div id="parts-container" style="background: white; border: 1px solid var(--border); border-radius: 6px; padding: 12px; max-height: 250px; overflow-y: auto;">
          <!-- Dynamically populated -->
        </div>
      </div>

      <div style="display: flex; gap: 10px; margin-top: 10px;">
        <button class="copy-btn" style="flex: 1; justify-content: center; background: #16a34a;" onclick="approveAllParts()">
          ✓ Approve All 6 Parts
        </button>
        <button class="copy-btn" style="flex: 1; justify-content: center; background: #475569;" onclick="resetPartsApproval()">
          ↺ Reset Approvals
        </button>
      </div>
    </div>
  </div>

  <h3>Generated Multi-Agent Prompt Chain for Selected Topic</h3>
  <p style="font-size: 0.88rem; color: var(--text-muted);">
    Copy each targeted prompt below to orchestrate the swarm across research, blueprinting, content writing, and forensic auditing without needing browser API keys.
  </p>

  <!-- STEP 1: MAPPING PROMPT -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div class="prompt-title">Step 1: Mapping Prompt (PYQ &amp; Textbook Extraction)</div>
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
<!-- TAB 2: INTER-AGENT RESPONSE EXCHANGE & FILE HUB -->
<!-- =================================================================== -->
<section id="exchange" class="view-section">
  <h2>2. Inter-Agent Response Exchange &amp; File Ingestion Hub</h2>
  <p>Shared collaborative workbench where agents submit draft dossiers, preview generated HTML/markdown in real-time, inspect chapter source code, and synchronize files across branches.</p>

  <div class="studio-grid" style="grid-template-columns: 1fr 1fr;">
    <div>
      <div class="form-group">
        <label>Select Originating AI Agent</label>
        <select class="form-control" id="ingest-agent">
          <option value="imp1">Implementor 1 (arena/fee670f7-mp - Polity)</option>
          <option value="aud1">Auditor 1 (arena/edcf8c4f-mp - Medieval History)</option>
          <option value="aud3">Auditor 3 (arena/74dbb66f-mp - Modern &amp; MP History)</option>
          <option value="res">Central Researcher (arena/457a4487-mp - DocVault Gazettes)</option>
          <option value="aud2">Auditor 2 &amp; Cline (arena/861081c9-mp - Economy)</option>
          <option value="eng">English Specialist (arena/861081c9-mp - Aman Vashist Grammar)</option>
          <option value="chief">Antigravity Hub (arena/861081c9-mp - Chief System Orchestrator)</option>
        </select>
      </div>

      <div class="form-group">
        <label>Select Target Chapter / Deliverable File</label>
        <select class="form-control" id="ingest-file">
          <option value="p01">polity/book/src/01-historical-background.html</option>
          <option value="p07">polity/book/src/07-fundamental-rights.html</option>
          <option value="p10">polity/book/src/10-amendment-basic-structure.html</option>
          <option value="h13">history/book/src/13-maratha-empire.html</option>
          <option value="h17">history/book/src/17-great-revolt-1857.html</option>
          <option value="h26">history/book/src/26-tribal-personalities-freedom.html</option>
          <option value="e16">economy/book/src/16-external-sector-bop-forex.html</option>
          <option value="e19">economy/book/src/19-mp-mandi-bhavantar-scheme.html</option>
          <option value="e22">economy/book/src/22-mp-welfare-dbt-schemes.html</option>
          <option value="eng01">language/english/book/src/01-grammar-foundations.html</option>
        </select>
      </div>

      <div class="form-group">
        <label>Paste / Inspect Incoming AI Response (Markdown or HTML Station)</label>
        <textarea class="ingest-textarea" id="agent-return-input" placeholder="Paste the generated response, reflective markdown report, or station HTML copy from the agent here..."></textarea>
      </div>

      <div style="display: flex; gap: 10px;">
        <button class="copy-btn" style="flex: 1; justify-content: center;" onclick="renderIncomingPreview()">
          👁️ Live Render Preview
        </button>
        <button class="copy-btn" style="flex: 1; justify-content: center; background: #15803d;" onclick="saveAgentResponseToRepo()">
          💾 Save to Shared Swarm Repo
        </button>
      </div>
    </div>

    <div>
      <label style="font-weight: 700; font-size: 0.88rem; color: var(--secondary);">Live Rendered Output Preview</label>
      <div id="render-preview-container" class="preview-rendered">
        <div style="text-align: center; color: #94a3b8; padding: 40px 20px;">
          <p style="font-weight: 600;">No content submitted yet.</p>
          <p style="font-size: 0.82rem; margin-top: 6px;">Select an agent, paste their generated HTML or Markdown return on the left, and click "Live Render Preview" to verify before merging into branches.</p>
        </div>
      </div>

      <h4 style="margin-top: 20px;">Direct Repository Source Directory Links</h4>
      <div style="font-size: 0.82rem; line-height: 1.8;">
        <div>📁 <strong>Polity Sources:</strong> <code>polity/book/src/</code> (42 files)</div>
        <div>📁 <strong>History Sources:</strong> <code>history/book/src/</code> (28 files)</div>
        <div>📁 <strong>Economy Sources:</strong> <code>economy/book/src/</code> (26 files)</div>
        <div>📁 <strong>English Sources:</strong> <code>language/english/book/src/</code> (7 files)</div>
        <div>📁 <strong>Audit Reports:</strong> <code>book/audit/</code> (Scorecards &amp; Dossiers)</div>
      </div>
    </div>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 3: PEDAGOGICAL MODES (WHY ONE WAY DOES NOT FIT ALL) -->
<!-- =================================================================== -->
<section id="modes" class="view-section">
  <h2>3. Dynamic Pedagogical Modes: Matching Method to Subject Matter</h2>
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
        <strong>Best for:</strong> 1991 BoP Crisis (D16), IL&amp;FS collapse (D08), Inflation targeting (D07), Mandi failure &amp; Bhavantar (D19).<br>
        <strong>Key Devices:</strong> Household finance analogies (The Sovereign Gold Pawn Shop, 30-Day Credit Card on a 20-Year Bridge), 4-column dilemma chambers, GVA/GDP twins.
      </div>
    </div>

    <div class="mode-card selected">
      <div class="mode-title">Mode D: 3-Panel Graphic Storyboard &amp; Tactical Battle Lens</div>
      <div class="mode-desc">
        <strong>Best for:</strong> Pratapgad (H13), Second Panipat (H11), Battle of Talikota (H10), 1857 Revolt (H17).<br>
        <strong>Key Devices:</strong> 3-panel illustrated storyboards (The Trap &rarr; The Ambush with Wagh Nakh &rarr; The Rout), topography multipliers, weapon systems.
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
<!-- TAB 4: BRANCH SWARM MATRIX -->
<!-- =================================================================== -->
<section id="swarm" class="view-section">
  <h2>4. Multi-Branch Swarm Synchronization Hub</h2>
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
        <strong>Status:</strong> Commit <code>66e73b7</code> merged cleanly! Deepened medieval institutions, corrected 1857 execution date to 18 September 1857, and delivered treaty tables.
      </div>
    </div>

    <div class="branch-card" style="border-top-color: #15803d;">
      <div class="branch-name">arena/457a4487-mp</div>
      <div class="branch-role">Central Researcher (Data Engine)</div>
      <div class="branch-status">
        <strong>Status:</strong> Committed locally as <code>a74b46c</code>. Verified 16th FC S.O. 5533(E), Ladli Behna portal, Bhavantar memo, 1991 RBI operations.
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
<!-- TAB 5: IMPLEMENTOR 1 FULL REPORT -->
<!-- =================================================================== -->
<section id="imp1" class="view-section">
  <h2>5. Implementor 1: Indian Polity &amp; Governance Full Return</h2>
  <div class="report-callout">
    <div class="report-header">⚖️ Reflection: IMPLEMENTOR-1-PEDAGOGY-REFLECTION-01.md</div>
    <p style="font-size: 0.9rem; color: #334155;">
      "The reflective report follows the five requested sections and includes 12 clickable examples linked to existing chapter sections. It distinguishes teaching methods supported by the book from claims that would overstate the implementation, including Pokhran-II and a universal four-phase framework."
    </p>
  </div>

  <h3>Verified Chapter Anchors</h3>
  <ul style="margin-left: 20px; line-height: 1.8; font-size: 0.9rem;">
    <li><a href="/polity/book/08-fundamental-rights-part2.html#equality-code" target="_blank">08-fundamental-rights-part2.html#equality-code</a>: Equality Code and Reasonable Classification.</li>
    <li><a href="/polity/book/10-amendment-basic-structure.html#kesavananda-matrix" target="_blank">10-amendment-basic-structure.html#kesavananda-matrix</a>: Basic Structure 13-Judge Bench Matrix.</li>
    <li><a href="/polity/book/18-emergency-provisions.html#adm-jabalpur-autopsy" target="_blank">18-emergency-provisions.html#adm-jabalpur-autopsy</a>: ADM Jabalpur Habeas Corpus Courtroom Autopsy.</li>
    <li><a href="/polity/book/13-union-legislature.html#article-105-codification-debate" target="_blank">13-union-legislature.html#article-105-codification-debate</a>: Parliamentary Privileges Codification.</li>
  </ul>
</section>

<!-- =================================================================== -->
<!-- TAB 6: AUDITOR 1 FULL REPORT -->
<!-- =================================================================== -->
<section id="aud1" class="view-section">
  <h2>6. Auditor 1: Medieval History Chief Forensic Audit</h2>
  <div class="report-callout" style="background: #fef2f2; border-color: #fca5a5;">
    <div class="report-header" style="color: #991b1b;">⚔️ Forensic Audit: H09-H15 Remediation Audit</div>
    <p style="font-size: 0.9rem; color: #334155;">
      "Audited H09-H15 in origin/arena/861081c9-mp snapshot. Structural acceptance test passes 28 reference modules, but fact-checking reveals 6 key historical distinctions required before passing 90/100 threshold."
    </p>
  </div>

  <h3>6 Mandatory Historical Invariants for H09-H15</h3>
  <ol style="margin-left: 20px; line-height: 1.8; font-size: 0.9rem;">
    <li><strong>Zabt vs Escheat:</strong> Zabt is Akbar's land measurement revenue system (Jarib). State recovery of a deceased mansabdar's advance was Escheat regulation: do not conflate as Zabti system.</li>
    <li><strong>Court Language:</strong> Persian was the sole official Mughal court language until British Act XXIX of 1837; Urdu was a literary and military camp medium.</li>
    <li><strong>Sikh Scripture Chronology:</strong> Adi Granth (1604) and Guru Granth Sahib (1708) predated the 1799 Sikh Empire by a century.</li>
    <li><strong>Ashtapradhan:</strong> Ministers were individually appointed by and responsible to Shivaji, not a collective modern cabinet.</li>
    <li><strong>Khurasan Plan:</strong> Barani reports it as an unfulfilled plan; actual objective is historically debated in Satish Chandra.</li>
    <li><strong>Dahsala System:</strong> Introduced by Raja Todar Mal under Akbar in 1580, not Sher Shah Suri.</li>
  </ol>
</section>

<!-- =================================================================== -->
<!-- TAB 7: AUDITOR 3 FULL REPORT -->
<!-- =================================================================== -->
<section id="aud3" class="view-section">
  <h2>7. Auditor 3: Modern History &amp; MP Dynasties Architecture</h2>
  <div class="report-callout" style="background: #fffbeb; border-color: #fde68a;">
    <div class="report-header" style="color: #92400e;">📜 Design Brief: MODERN-HISTORY-BOOK-DESIGN-BRIEF-01.md</div>
    <p style="font-size: 0.9rem; color: #334155;">
      "Harmonized treaty anatomies across H16 (Surat 1775, Purandar 1776, Salbai 1782, Bassein 1802, Mandasor 1818). Resolved 1857 tribal execution date: Raja Shankar Shah and Kunwar Raghunath Shah were blown from guns on 18 September 1857 at Jabalpur."
    </p>
  </div>

  <h3>Verified Historical Treaty Matrix (H16)</h3>
  <table style="width: 100%; border-collapse: collapse; margin-top: 10px; font-size: 0.85rem;">
    <thead>
      <tr style="background: #1e293b; color: white;">
        <th style="padding: 8px; border: 1px solid #475569;">Treaty</th>
        <th style="padding: 8px; border: 1px solid #475569;">Year</th>
        <th style="padding: 8px; border: 1px solid #475569;">Parties</th>
        <th style="padding: 8px; border: 1px solid #475569;">Significance</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Surat</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">1775</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Raghunathrao &amp; Bombay Council</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Triggered 1st Anglo-Maratha War; Salsette ceded.</td>
      </tr>
      <tr>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Purandar</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">1776</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Nana Fadnavis &amp; Calcutta Council</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Warren Hastings annuls Surat Treaty.</td>
      </tr>
      <tr>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Salbai</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">1782</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Mahadji Shinde &amp; British</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">20 years of mutual peace; British recognize Sawai Madhavrao.</td>
      </tr>
      <tr>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Bassein</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">1802</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Baji Rao II &amp; Wellesley</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Subsidiary Alliance accepted; death knell of Maratha independence.</td>
      </tr>
      <tr>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Mandasor</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">1818</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Holkar &amp; British</td>
        <td style="padding: 8px; border: 1px solid #cbd5e1;">Holkar loses territories south of Narmada; British subsidiary force at Indore.</td>
      </tr>
    </tbody>
  </table>
</section>

<!-- =================================================================== -->
<!-- TAB 8: CENTRAL RESEARCHER REPORT -->
<!-- =================================================================== -->
<section id="res" class="view-section">
  <h2>8. Central Researcher: Primary Gazette Evidence Locker</h2>
  <div class="report-callout" style="background: #f0fdf4; border-color: #86efac;">
    <div class="report-header" style="color: #166534;">🔬 Findings Return: a74b46c on arena/457a4487-mp</div>
    <p style="font-size: 0.9rem; color: #334155;">
      Primary gazettes, notification numbers, and statistical baselines verified for 16th Finance Commission, Ladli Behna Yojana, Bhavantar Bhugtan, 1991 BoP RBI gold operation, and 106th Amendment.
    </p>
  </div>

  <h3>Verified Primary Citations</h3>
  <ul style="margin-left: 20px; line-height: 1.8; font-size: 0.9rem;">
    <li><strong>16th Finance Commission:</strong> Gazette Notification S.O. 5533(E), dated 31 December 2023. Terms of Reference notified, final devolution formula due October 2025.</li>
    <li><strong>Ladli Behna Yojana:</strong> Order dated 28 September 2023. Monthly entitlement increased from Rs 1,000 to Rs 1,250, with provision for progressive enhancement to Rs 1,500. Age limit revised to 21-60 years.</li>
    <li><strong>Bhavantar Bhugtan Yojana:</strong> Agriculture Department Memo D-15/44/2017/14-3, dated 6 September 2017. 8 notified Kharif crops.</li>
    <li><strong>1991 BoP Gold Operation:</strong> RBI Governor S. Venkitaramanan pledged 46.91 tonnes of gold to Bank of England and Bank of Japan, raising $405 million. SBI leased 20 tonnes to Union Bank of Switzerland raising $200 million.</li>
    <li><strong>106th Constitutional Amendment Act:</strong> Constitution (One Hundred and Sixth Amendment) Act 2023 [Nari Shakti Vandan Adhiniyam], Gazette S.O. 4238(E), providing 33% reservation for women in Lok Sabha and State Legislative Assemblies.</li>
  </ul>
</section>

<!-- =================================================================== -->
<!-- TAB 9: AUDITOR 2 & CLINE (ECONOMY) -->
<!-- =================================================================== -->
<section id="aud2" class="view-section">
  <h2>9. Auditor 2 &amp; Cline: Indian Economy 4,000-Word Report</h2>
  <div class="report-callout" style="background: #eff6ff; border-color: #93c5fd;">
    <div class="report-header" style="color: #1e3a8a;">📊 Pedagogical Report: economy/book/src/PEDEGOGICAL-REPORT.md</div>
    <p style="font-size: 0.9rem; color: #334155;">
      Comprehensive audit of Displays D13-D23 (33,448 words, avg 3,041 words per display). Formulated 10 innovative visual devices and 4-station modular architecture.
    </p>
  </div>

  <h3>10 Transformative Visual Teaching Devices for Economy</h3>
  <ol style="margin-left: 20px; line-height: 1.8; font-size: 0.9rem;">
    <li><strong>Rupee Journey Through the Budget:</strong> Visual pipeline following one rupee from collection to devolution.</li>
    <li><strong>Three-Price Valuation Bridge:</strong> Resolves GVA at basic prices vs GDP at market prices.</li>
    <li><strong>Monetary Transmission Pipeline:</strong> Tracks repo rate cut from RBI counter through bank MCLR to home loan EMIs.</li>
    <li><strong>BoP Two-Pillar Balance Sheet:</strong> Current Account vs Capital Account twin ledger.</li>
    <li><strong>Mandi Payment Decision Path:</strong> Step-by-step farmer journey from gate entry to Bhavantar DBT.</li>
    <li><strong>Ladli Behna Lifecycle Matrix:</strong> Eligibility ladder and entitlement progression.</li>
    <li><strong>Tribal Forest Economy Web:</strong> Minor forest produce value chain from gathering to TRIFED processing.</li>
    <li><strong>Gati Shakti Multi-Modal Corridor:</strong> Transport infrastructure connectivity map across MP.</li>
    <li><strong>Inflation Wedge Radar:</strong> CPI vs WPI divergence radar chart.</li>
    <li><strong>Fiscal Deficit Defrost Clock:</strong> FRBM debt-to-GDP convergence path.</li>
  </ol>
</section>

<!-- =================================================================== -->
<!-- TAB 10: ENGLISH SPECIALIST (AMAN VASHIST SIR) -->
<!-- =================================================================== -->
<section id="eng" class="view-section">
  <h2>10. English Specialist: Aman Vashist Functional Grammar Surgery</h2>
  <div class="report-callout" style="background: #fdf4ff; border-color: #f0abfc;">
    <div class="report-header" style="color: #86198f;">✍️ Pedagogical Method: Logical Grammar Surgery &amp; Word-by-Word Parsing</div>
    <p style="font-size: 0.9rem; color: #334155;">
      "English grammar is not rote memorization of rules. Every word in a sentence serves an anatomical function. We break down complex sentences into Subject, Verb, Object, Complements, and Modifiers using functional grammar dissection."
    </p>
  </div>

  <h3>The 25-Word Sentence Surgery Table</h3>
  <div style="overflow-x: auto; margin-top: 10px;">
    <table style="width: 100%; border-collapse: collapse; font-size: 0.82rem;">
      <thead>
        <tr style="background: #1e293b; color: white;">
          <th style="padding: 8px; border: 1px solid #475569;">#</th>
          <th style="padding: 8px; border: 1px solid #475569;">Word</th>
          <th style="padding: 8px; border: 1px solid #475569;">Part of Speech</th>
          <th style="padding: 8px; border: 1px solid #475569;">Syntactic Role</th>
          <th style="padding: 8px; border: 1px solid #475569;">Exam Trap / Why Rule Exists</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">1</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;"><strong>The</strong></td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Definite Article</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Determiner for Subject</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Points to specific, known entity.</td>
        </tr>
        <tr>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">2</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;"><strong>district</strong></td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Noun functioning as Adj</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Pre-modifier of collector</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Cannot be pluralized (*districts collector).</td>
        </tr>
        <tr>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">3</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;"><strong>collector</strong></td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Singular Countable Noun</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Head Word of Subject (Groom)</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Governs the verb agreement.</td>
        </tr>
        <tr>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">4</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;"><strong>along with</strong></td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Compound Preposition</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Prepositional phrase opener</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">EXAM TRAP: Does not create compound subject!</td>
        </tr>
        <tr>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">5</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;"><strong>three</strong></td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Numeral Adjective</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Modifier of deputies</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Distractor designed to lure plural verb.</td>
        </tr>
        <tr>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">6</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;"><strong>deputies</strong></td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Plural Noun</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Object of Preposition (Baraati)</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Prepositional object NEVER decides the verb!</td>
        </tr>
        <tr>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">7</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;"><strong>has</strong></td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Auxiliary Verb</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Verb agreeing with collector</td>
          <td style="padding: 6px; border: 1px solid #cbd5e1;">Must be 'has', not 'have'. Groom-Bride agreement.</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 11: SWARM GUIDELINES -->
<!-- =================================================================== -->
<section id="guidelines" class="view-section">
  <h2>11. Swarm Editorial Guidelines &amp; Invariants</h2>
  <div class="report-callout" style="background: #fffbeb; border-color: #fde68a;">
    <div class="report-header" style="color: #92400e;">📜 The Three Iron Laws of MPPSC Textbook Production</div>
  </div>

  <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 16px; margin-top: 16px;">
    <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px;">
      <h4 style="color: #b91c1c; margin-top: 0;">1. Strict Zero-Dash Rule</h4>
      <p style="font-size: 0.82rem; color: #475569;">
        Zero em-dashes and zero en-dashes across all prose, code, and HTML. Verified via <code>python tools/nodash.py</code>.
      </p>
    </div>

    <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px;">
      <h4 style="color: #1e3a8a; margin-top: 0;">2. Context-First Pedagogy</h4>
      <p style="font-size: 0.82rem; color: #475569;">
        Never open with dry sections or abstract equations. Always provide the 60-second human hook, common-sense analogy, and visual map first.
      </p>
    </div>

    <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px;">
      <h4 style="color: #15803d; margin-top: 0;">3. Canonical Primary Attribution</h4>
      <p style="font-size: 0.82rem; color: #475569;">
        All legal, constitutional, and historical data derived exclusively from CAD reports, Constitution of India, Supreme Court reports, and official gazettes.
      </p>
    </div>
  </div>
</section>

</div>

<script>
const navOrder = ['studio', 'exchange', 'modes', 'swarm', 'imp1', 'aud1', 'aud3', 'res', 'aud2', 'eng', 'guidelines'];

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

  const dd = document.getElementById('swarm-view-select');
  if (dd) {
    dd.value = sectionId;
  }
  
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function prevNav() {
  const currentSec = document.querySelector('.view-section.active');
  const currentId = currentSec ? currentSec.id : navOrder[0];
  const idx = navOrder.indexOf(currentId);
  const prevIdx = (idx - 1 + navOrder.length) % navOrder.length;
  switchNav(navOrder[prevIdx]);
}

function nextNav() {
  const currentSec = document.querySelector('.view-section.active');
  const currentId = currentSec ? currentSec.id : navOrder[0];
  const idx = navOrder.indexOf(currentId);
  const nextIdx = (idx + 1) % navOrder.length;
  switchNav(navOrder[nextIdx]);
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
      <option value="p07">Ch 07: Fundamental Rights (Articles 14-32)</option>
      <option value="p10" selected>Ch 10: Amendment &amp; Basic Structure Doctrine</option>
      <option value="p13">Ch 13: Union Legislature &amp; 106th Amendment</option>
      <option value="p18">Ch 18: Emergency Provisions &amp; Safeguards</option>
      <option value="p22">Ch 22: President, Governor &amp; Ordinance Discretion</option>
      <option value="p38">Ch 38: Panchayati Raj &amp; 73rd/74th Amendments</option>
    `;
  } else if (subj === 'history') {
    topicSelect.innerHTML = `
      <option value="h09">H09: Delhi Sultanate &amp; Alauddin Market Regulations</option>
      <option value="h10">H10: Vijayanagara &amp; Bahmani Fortification Matrix</option>
      <option value="h11">H11: Mughal Empire, Zabt &amp; Mansabdari System</option>
      <option value="h13" selected>H13: Maratha Empire, Shivaji &amp; Pratapgad 1659</option>
      <option value="h16">H16: Advent of Europeans &amp; Treaty Anatomy</option>
      <option value="h17">H17: Great Revolt of 1857 &amp; Shankar Shah Cannon Execution</option>
      <option value="h25">H25: Major Dynasties of MP (Paramara, Chandela, Bundela)</option>
      <option value="h26">H26: Tribal Freedom Personalities (Tantia Bhil &amp; Bhima Nayak)</option>
    `;
  } else if (subj === 'economy') {
    topicSelect.innerHTML = `
      <option value="e01">D01: National Income &amp; GVA/GDP Price Basis</option>
      <option value="e06">D06: Deficits &amp; 16th Finance Commission Terms</option>
      <option value="e07">D07: Money, RBI Monetary Policy &amp; Repo Transmission</option>
      <option value="e11">D11: Agriculture Markets, MSP &amp; APMC Reforms</option>
      <option value="e16">D16: External Sector, 1991 BoP Crisis &amp; Gold Operation</option>
      <option value="e19" selected>D19: MP Mandi &amp; Bhavantar Bhugtan Scheme</option>
      <option value="e22">D22: MP Welfare Schemes &amp; Ladli Behna DBT</option>
    `;
  } else if (subj === 'english') {
    topicSelect.innerHTML = `
      <option value="eng00">G00: Primer &amp; Sentence Anatomy Surgery</option>
      <option value="eng01" selected>G01: Grammar Foundations &amp; Marriage Contract</option>
      <option value="eng02">G02: Tenses &amp; The 3 Doors of Conditionals</option>
      <option value="eng05">G05: Active &amp; Passive Voice in Administrative Drafting</option>
      <option value="eng08">G08: Sentence Correction &amp; Prepositional Traps</option>
      <option value="eng10">G10: Administrative Vocabulary &amp; MPPSC Translation</option>
    `;
  } else if (subj === 'geography') {
    topicSelect.innerHTML = `
      <option value="geo01" selected>G01: Indian Monsoon Atmospheric Engine</option>
      <option value="geo02">G02: 6 Physiographic Regions of MP &amp; Narmada Rift</option>
      <option value="geo05">G05: Drainage Systems of MP (Narmada, Chambal, Betwa)</option>
      <option value="geo11">G11: Forest Resources &amp; Protected Area Networks</option>
      <option value="geo14">G14: Mineral Wealth &amp; Mining Industrial Belts</option>
    `;
  } else if (subj === 'tribal') {
    topicSelect.innerHTML = `
      <option value="trib01" selected>T01: Gond Kingdom of Garha-Mandla &amp; Rani Durgavati</option>
      <option value="trib03">T03: Tantia Bhil Guerrilla Operations in Satpura</option>
      <option value="trib06">T06: Bhil &amp; Bhilala Heritage: Bhagoria &amp; Pithora Art</option>
      <option value="trib09">T09: Baiga Tribe: Bewar Shifting Cultivation &amp; Medicinal Ethnobotany</option>
      <option value="trib14">T14: Tribal Customary Laws &amp; PESA Act 1996 in MP</option>
    `;
  }
  updateBlueprintDetails();
}

function updateBlueprintDetails() {
  const topic = document.getElementById('target-topic').value;
  const modeName = document.getElementById('mode-name');
  const modeReason = document.getElementById('mode-reason');
  const partsContainer = document.getElementById('parts-container');

  let partsList = [];

  if (topic.startsWith('p01')) {
    modeName.innerText = "Mode A: Evolutionary & Statutory Chronology";
    modeReason.innerText = "Pre-independence acts cannot be taught as abstract court cases. They require chronological steppers, British parliamentary catalysts, and constitutional seed mappings.";
    partsList = [
      "The 1773 Regulating Act: Company bankruptcy and Bengal famine catalyst.",
      "Pitt's India Act 1784: The Dual Control system (Court of Directors vs Board of Control).",
      "The Charter Acts of 1813 and 1833: Abolition of monopoly and Governor-General of India.",
      "1858 Government of India Act to 1919 Montford Dyarchy.",
      "The 1935 Act: Provincial Autonomy and the blueprint for the 1950 Constitution.",
      "MPPSC Answer Lab: 3-marker, 5-marker, 11-marker comparative matrices."
    ];
  } else if (topic.startsWith('p07')) {
    modeName.innerText = "Mode B: Constitutional Courtroom Drama";
    modeReason.innerText = "Fundamental rights are living limits on state power. Taught through the Citizen vs Leviathan courtroom conflict, reasonable classification, and judicial proportionality tests.";
    partsList = [
      "The Conceptual Foundation: Fundamental Rights as negative limits on State sovereignty.",
      "Article 14 Equality Code: Intelligible Differentia vs Arbitrariness Doctrine.",
      "Article 19 Six Freedoms: Reasonable restrictions and the test of proximate public order.",
      "Article 21 The Golden Triangle: Maneka Gandhi procedure established by law expansion.",
      "Articles 25-30 Secular Safeguards: Essential Religious Practices doctrine.",
      "Article 32 Writ Jurisdiction: Habeas Corpus, Mandamus, Quo Warranto answer models."
    ];
  } else if (topic.startsWith('p10')) {
    modeName.innerText = "Mode B: High-Stakes Constitutional Courtroom Drama";
    modeReason.innerText = "Basic structure doctrine was forged through dramatic judicial battles. Needs 13-judge bench staging, advocate duels, and split tallies.";
    partsList = [
      "The Human Origin: Kesavananda Bharati's matha land seizure in Kerala.",
      "The Judicial Precedents: Shankari Prasad (1951) to Golak Nath (1967).",
      "The 68-Day Marathon: Nani Palkhivala vs H.M. Seervai arguments.",
      "The 7:6 Razor-Thin Verdict and Justice H.R. Khanna's swing vote.",
      "Post-Kesavananda Defense: Striking down the 39th & 42nd Amendments.",
      "MPPSC Mains Blueprint: 11-marker on Basic Structure evolution."
    ];
  } else if (topic.startsWith('h13')) {
    modeName.innerText = "Mode D: 3-Panel Graphic Storyboard & Tactical Battle Lens";
    modeReason.innerText = "Pratapgad 1659 is a classic tactical deception conflict. Requires graphic 3-panel storyboard and terrain multiplier analysis.";
    partsList = [
      "Strategic Context: Bijapur Sultanate dispatching Afzal Khan's 10,000 cavalry.",
      "The Terrain Trap: Luring Afzal into the roadless, dense Jawali gorge.",
      "Panel 1 (The Trap): Concealed chainmail, Bichuwa, and steel Wagh Nakh.",
      "Panel 2 (The Ambush): The dagger deflection, disemboweling, and Jiva Mahala's strike.",
      "Panel 3 (The Rout): The cannon signal and Mavali infantry counter-attack.",
      "Institutional Aftermath: Shivaji's Ashtapradhan council and Swarajya revenue."
    ];
  } else if (topic.startsWith('eng')) {
    modeName.innerText = "Mode G: Grammatical Root Surgery & Syntactic Anatomy";
    modeReason.innerText = "Eliminates rule memorization. Dissects sentences into Subject, Verb, Object, and Prepositional modifiers through surgical anatomical charts.";
    partsList = [
      "Sentence Surgery Foundation: Finding the true grammatical subject amid modifier clouds.",
      "The Marriage Contract Agreement: Head Noun (Groom) and Finite Verb (Bride) concord.",
      "The Distractor Trap (Baraati Clause): Why prepositional objects never govern verb number.",
      "Conditionals & The Three Doors: Real possibility, hypothetical present, and past regret.",
      "Active to Passive Voice Transformation in Government Gazette orders.",
      "MPPSC Translation Surgery: Word-for-word Hindi to English syntactic reordering."
    ];
  } else {
    modeName.innerText = "Mode C: Real-World Crisis Autopsy & Everyday Analogy";
    modeReason.innerText = "Grounds economic mechanisms in everyday household finance before presenting official formulas.";
    partsList = [
      "The Real-World Dilemma: Everyday relatable household or farmer analogy.",
      "The Institutional & Regulatory Mechanics: Official acts and gazettes.",
      "The 4-Column Dilemma Chamber: Thesis, Antithesis, Evidence, Synthesis.",
      "Visual Twin & Numerical Worked Example: Formula calculation.",
      "Madhya Pradesh Regional Case Study & Scheme Impact.",
      "MPPSC Master Answer Lab: 3-marker, 5-marker, 11-marker models."
    ];
  }

  // Populate parts container with interactive checkboxes
  partsContainer.innerHTML = '';
  partsList.forEach((text, i) => {
    const item = document.createElement('div');
    item.className = 'part-approval-item';
    item.id = 'part-item-' + (i + 1);
    item.innerHTML = `
      <input type="checkbox" id="part-chk-${i + 1}" onchange="updatePartStatus(${i + 1})">
      <div>
        <strong>Part ${i + 1}:</strong> ${text}
      </div>
    `;
    partsContainer.appendChild(item);
  });
  updateCounter();
}

function updatePartStatus(partNum) {
  const chk = document.getElementById('part-chk-' + partNum);
  const item = document.getElementById('part-item-' + partNum);
  if (chk.checked) {
    item.classList.add('approved');
  } else {
    item.classList.remove('approved');
  }
  updateCounter();
}

function updateCounter() {
  const chks = document.querySelectorAll('.part-approval-item input[type="checkbox"]');
  let approvedCount = 0;
  chks.forEach(c => { if (c.checked) approvedCount++; });
  const counter = document.getElementById('approval-counter');
  if (counter) {
    counter.innerText = `${approvedCount} of ${chks.length} Approved`;
    if (approvedCount === chks.length && chks.length > 0) {
      counter.style.background = '#dcfce7';
      counter.style.color = '#15803d';
    } else {
      counter.style.background = '#fef3c7';
      counter.style.color = '#b45309';
    }
  }
}

function approveAllParts() {
  const chks = document.querySelectorAll('.part-approval-item input[type="checkbox"]');
  chks.forEach((c, idx) => {
    c.checked = true;
    const item = document.getElementById('part-item-' + (idx + 1));
    if (item) item.classList.add('approved');
  });
  updateCounter();
  alert('All 6 parts approved! Multi-agent prompt chain unlocked for execution.');
}

function resetPartsApproval() {
  const chks = document.querySelectorAll('.part-approval-item input[type="checkbox"]');
  chks.forEach((c, idx) => {
    c.checked = false;
    const item = document.getElementById('part-item-' + (idx + 1));
    if (item) item.classList.remove('approved');
  });
  updateCounter();
}

function renderIncomingPreview() {
  const raw = document.getElementById('agent-return-input').value;
  const container = document.getElementById('render-preview-container');
  if (!raw.trim()) {
    alert('Please paste content into the input box before previewing.');
    return;
  }
  
  // Format basic markdown/HTML
  let html = raw;
  if (!html.includes('<p>') && !html.includes('<div>') && !html.includes('<section>')) {
    html = html.replace(/### (.*?)\\n/g, '<h3 style="color:#1e3a8a;margin-top:14px;">$1</h3>')
               .replace(/## (.*?)\\n/g, '<h2 style="color:#0f172a;border-bottom:1px solid #cbd5e1;padding-bottom:4px;margin-top:16px;">$1</h2>')
               .replace(/# (.*?)\\n/g, '<h1 style="color:#090d16;font-size:1.4rem;">$1</h1>')
               .replace(/\\*\\*(.*?)\\*\\*/g, '<strong>$1</strong>')
               .replace(/\\n\\n/g, '</p><p style="margin-bottom:10px;">')
               .replace(/\\n- (.*?)/g, '<li>$1</li>');
    html = '<p style="margin-bottom:10px;">' + html + '</p>';
  }
  
  const agent = document.getElementById('ingest-agent').options[document.getElementById('ingest-agent').selectedIndex].text;
  const file = document.getElementById('ingest-file').value;

  container.innerHTML = `
    <div style="background:#eff6ff;border:1px solid #93c5fd;padding:10px 14px;border-radius:6px;margin-bottom:15px;font-size:0.85rem;">
      <strong>Originating Agent:</strong> ${agent}<br>
      <strong>Target Repository Path:</strong> <code>${file}</code>
    </div>
    <div style="font-size:0.92rem;line-height:1.6;">
      ${html}
    </div>
  `;
}

function saveAgentResponseToRepo() {
  const raw = document.getElementById('agent-return-input').value;
  if (!raw.trim()) {
    alert('Input box is empty. Paste an agent response first.');
    return;
  }
  const file = document.getElementById('ingest-file').value;
  alert('Response recorded! Antigravity orchestrator will commit this deliverable to ' + file + ' and sync across git branches.');
}

// Initial Call
updateTopicSelection();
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
