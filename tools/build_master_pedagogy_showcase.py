"""
build_master_pedagogy_showcase.py
Generates the Unified Master Pedagogical Atlas & Multi-Agent Swarm Intelligence Hub:
1. book/audit/MASTER-PEDAGOGY-AND-COVERAGE-SHOWCASE.html
2. book/audit/COMPREHENSIVE-ALL-SUBJECTS-PEDAGOGY-SHOWCASE.html
3. index.html (Root redirect for http://localhost:8092/)

Directly solves user feedback:
- "i cant see navigation for other ai reports" -> Sticky, prominent, 9-tab navigation bar
- "from the antigravity detials it seems very very tough book to understand anything not proper context nothing is there properly" -> Context-First / Story-First Pedagogical Overhaul

Strict Zero-Dash Rule enforced: 0 em-dashes and 0 en-dashes.
"""

import os
import re

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MPPSC Master Pedagogical Atlas: Context-First Teaching &amp; Swarm Intelligence Hub</title>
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
  padding: 16px;
}

.container {
  max-width: 1560px;
  margin: 0 auto;
  background: var(--surface);
  border-radius: 12px;
  box-shadow: 0 12px 35px rgba(0,0,0,0.08), 0 2px 6px rgba(0,0,0,0.04);
  overflow: hidden;
}

header {
  background: linear-gradient(135deg, #090d16 0%, #0f172a 40%, #1e293b 80%, #1e3a8a 100%);
  color: white;
  padding: 36px 40px;
  border-bottom: 5px solid var(--accent-light);
}

.header-badge {
  display: inline-block;
  background: rgba(245, 158, 11, 0.2);
  color: var(--accent-light);
  font-family: var(--font-mono);
  font-size: 0.8rem;
  font-weight: 700;
  padding: 4px 12px;
  border-radius: 20px;
  border: 1px solid rgba(245, 158, 11, 0.4);
  margin-bottom: 12px;
  text-transform: uppercase;
  letter-spacing: 1px;
}

h1 {
  font-family: var(--font-serif);
  font-size: 2.2rem;
  font-weight: 700;
  letter-spacing: -0.5px;
  margin-bottom: 10px;
  line-height: 1.25;
}

.subtitle {
  font-size: 1.05rem;
  opacity: 0.9;
  max-width: 1100px;
  margin-bottom: 20px;
  line-height: 1.5;
  color: #cbd5e1;
}

.meta-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  font-size: 0.85rem;
  border-top: 1px solid rgba(255,255,255,0.15);
  padding-top: 14px;
  color: #94a3b8;
}

.meta-item strong { color: #f8fafc; }

/* Sticky Prominent Navigation with Clean Multi-Row Wrap */
nav.tabs {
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

nav.tabs button {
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

nav.tabs button:hover {
  color: #ffffff;
  background: #334155;
  border-color: rgba(255,255,255,0.3);
}

nav.tabs button.active {
  color: #ffffff;
  background: var(--accent);
  border-color: var(--accent-light);
  box-shadow: 0 2px 8px rgba(245, 158, 11, 0.4);
}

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

.content-section {
  display: none;
  padding: 36px 40px;
}

.content-section.active {
  display: block;
}

h2 {
  font-family: var(--font-serif);
  font-size: 1.7rem;
  color: var(--primary-light);
  margin-bottom: 18px;
  padding-bottom: 8px;
  border-bottom: 2px solid var(--border);
}

h3 {
  font-size: 1.3rem;
  color: #1e3a8a;
  margin: 28px 0 14px 0;
  display: flex;
  align-items: center;
  gap: 10px;
}

h4 {
  font-size: 1.1rem;
  color: var(--secondary);
  margin: 18px 0 10px 0;
}

p { margin-bottom: 15px; }

/* Context Comparison Cards */
.context-comparison {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  margin: 24px 0;
}

.context-card {
  padding: 20px;
  border-radius: 8px;
  border: 2px solid var(--border);
}

.context-bad {
  background: #fff5f5;
  border-color: #fca5a5;
}

.context-good {
  background: #f0fdf4;
  border-color: #86efac;
}

.context-header-bad {
  color: #991b1b;
  font-weight: 800;
  font-size: 1rem;
  text-transform: uppercase;
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.context-header-good {
  color: #166534;
  font-weight: 800;
  font-size: 1rem;
  text-transform: uppercase;
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  gap: 8px;
}

/* Callout Banners */
.manifesto-banner {
  background: #fffbeb;
  border: 2px solid #f59e0b;
  border-radius: 8px;
  padding: 22px 26px;
  margin-bottom: 30px;
}

.manifesto-title {
  color: #92400e;
  font-weight: 800;
  font-size: 1.15rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  gap: 10px;
}

.agent-banner {
  background: #f0fdf4;
  border: 2px solid #16a34a;
  border-radius: 8px;
  padding: 20px 24px;
  margin-bottom: 26px;
}

.agent-banner-title {
  color: #166534;
  font-weight: 800;
  font-size: 1.15rem;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 8px;
  display: flex;
  align-items: center;
  gap: 10px;
}

/* Courtroom Drama Staging */
.courtroom-stage {
  background: #0f172a;
  color: #f8fafc;
  border-radius: 10px;
  padding: 28px;
  margin: 25px 0;
  box-shadow: 0 6px 20px rgba(0,0,0,0.18);
  border-left: 6px solid #f59e0b;
}

.courtroom-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid #334155;
  padding-bottom: 14px;
  margin-bottom: 18px;
}

.case-badge {
  background: #b45309;
  color: white;
  padding: 5px 12px;
  border-radius: 4px;
  font-weight: 700;
  font-size: 0.82rem;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.bench-diagram {
  background: #1e293b;
  border-radius: 8px;
  padding: 20px;
  margin: 20px 0;
  border: 1px dashed #475569;
}

.judge-grid {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 8px;
  margin: 15px 0;
}

.judge-seat {
  background: #334155;
  border: 1px solid #64748b;
  padding: 8px 4px;
  text-align: center;
  border-radius: 4px;
  font-size: 0.72rem;
}

.judge-seat.majority {
  border-color: #22c55e;
  background: rgba(34, 197, 94, 0.15);
  color: #86efac;
}

.judge-seat.dissent {
  border-color: #ef4444;
  background: rgba(239, 68, 68, 0.15);
  color: #fca5a5;
}

.judge-seat.swing {
  border-color: #f59e0b;
  background: rgba(245, 158, 11, 0.25);
  color: #fcd34d;
  font-weight: 700;
}

.advocate-split {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
  margin: 20px 0;
}

.advocate-card {
  padding: 20px;
  border-radius: 8px;
}

.advocate-petitioner {
  background: #172554;
  border: 1px solid #3b82f6;
}

.advocate-respondent {
  background: #2e1065;
  border: 1px solid #8b5cf6;
}

.advocate-name {
  font-size: 1.1rem;
  font-weight: 700;
  margin-bottom: 6px;
  color: #93c5fd;
}

.advocate-respondent .advocate-name { color: #c4b5fd; }

.dialogue-bubble {
  background: rgba(0,0,0,0.3);
  border-left: 3px solid #f59e0b;
  padding: 12px 14px;
  margin: 10px 0;
  font-style: italic;
  font-size: 0.92rem;
}

/* Graphic Storyboard */
.storyboard-container { margin: 25px 0; }

.storyboard-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 18px;
  margin-top: 15px;
}

.story-panel {
  background: #f8fafc;
  border: 2px solid #cbd5e1;
  border-radius: 8px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: 0 4px 10px rgba(0,0,0,0.05);
}

.story-panel-header {
  background: #1e293b;
  color: white;
  padding: 10px 14px;
  font-size: 0.85rem;
  font-weight: 700;
  letter-spacing: 0.5px;
  text-transform: uppercase;
}

.story-panel-caption {
  padding: 16px;
  font-size: 0.9rem;
  flex-grow: 1;
}

.story-tactical-tag {
  display: inline-block;
  background: #fef3c7;
  color: #92400e;
  font-size: 0.75rem;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 4px;
  margin-bottom: 8px;
}

/* Economic Analogy Box */
.analogy-box {
  background: #eff6ff;
  border: 2px solid #93c5fd;
  border-radius: 8px;
  padding: 24px;
  margin: 24px 0;
}

.analogy-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 14px;
}

.analogy-icon { font-size: 1.8rem; }

.analogy-title {
  font-size: 1.2rem;
  font-weight: 700;
  color: #1e40af;
}

.split-analogy-table {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  margin-top: 14px;
  background: white;
  padding: 16px;
  border-radius: 6px;
  border: 1px solid #bfdbfe;
}

/* Sentence Surgery Table */
.surgery-table-wrapper {
  overflow-x: auto;
  margin: 20px 0;
  border-radius: 8px;
  border: 1px solid #cbd5e1;
}

table.surgery-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.86rem;
  background: white;
}

table.surgery-table th {
  background: #0f172a;
  color: white;
  padding: 12px 14px;
  text-align: left;
  font-weight: 600;
}

table.surgery-table td {
  padding: 12px 14px;
  border-top: 1px solid #e2e8f0;
  vertical-align: top;
}

.tag-sub {
  background: #dbeafe;
  color: #1e40af;
  padding: 3px 8px;
  border-radius: 4px;
  font-weight: 700;
  font-family: var(--font-mono);
}

.tag-verb {
  background: #dcfce7;
  color: #166534;
  padding: 3px 8px;
  border-radius: 4px;
  font-weight: 700;
  font-family: var(--font-mono);
}

.tag-prep {
  background: #fef3c7;
  color: #92400e;
  padding: 3px 8px;
  border-radius: 4px;
  font-weight: 700;
  font-family: var(--font-mono);
}

.tag-obj {
  background: #fee2e2;
  color: #991b1b;
  padding: 3px 8px;
  border-radius: 4px;
  font-weight: 700;
  font-family: var(--font-mono);
}

.tag-part {
  background: #ede9fe;
  color: #5b21b6;
  padding: 3px 8px;
  border-radius: 4px;
  font-weight: 700;
  font-family: var(--font-mono);
}

/* Image Presentation Card */
.visual-plate-card {
  background: white;
  border: 1px solid var(--border);
  border-radius: 8px;
  overflow: hidden;
  margin: 22px 0;
  box-shadow: 0 4px 12px rgba(0,0,0,0.06);
}

.visual-plate-card img {
  width: 100%;
  max-height: 480px;
  object-fit: cover;
  display: block;
}

.visual-plate-caption {
  padding: 14px 18px;
  background: #f8fafc;
  border-top: 1px solid var(--border);
  font-size: 0.88rem;
  color: var(--text-muted);
}

.visual-plate-caption strong { color: var(--text); }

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
  font-size: 0.9rem;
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

/* Prompt Card & Copy Box */
.prompt-card {
  background: #f8fafc;
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 20px 24px;
  margin-bottom: 24px;
}

.prompt-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.prompt-target {
  font-weight: 800;
  font-size: 1.05rem;
  color: var(--primary-light);
}

.prompt-dest {
  font-family: var(--font-mono);
  font-size: 0.8rem;
  color: var(--text-muted);
}

.copy-btn {
  background: #1e3a8a;
  color: white;
  border: none;
  padding: 7px 16px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 6px;
}

.copy-btn:hover { background: #2563eb; }
.copy-btn.copied { background: #16a34a; }

.prompt-text-box {
  background: #0f172a;
  color: #f8fafc;
  font-family: var(--font-mono);
  font-size: 0.82rem;
  padding: 16px;
  border-radius: 6px;
  white-space: pre-wrap;
  word-break: break-word;
  line-height: 1.5;
  max-height: 380px;
  overflow-y: auto;
  border: 1px solid #334155;
}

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

@media (max-width: 1024px) {
  .storyboard-grid, .context-comparison, .advocate-split, .split-analogy-table { grid-template-columns: 1fr; }
  .judge-grid { grid-template-columns: repeat(4, 1fr); }
}

@media (max-width: 640px) {
  .content-section { padding: 20px 16px; }
  header { padding: 24px 16px; }
  nav.tabs button { padding: 12px 14px; font-size: 0.8rem; }
}

@media print {
  body { padding: 0; background: white; }
  .container { box-shadow: none; max-width: 100%; }
  nav.tabs { display: none; }
  .content-section { display: block !important; padding: 20px 0; page-break-after: always; }
}
</style>
</head>
<body>

<div class="container">
<header>
  <span class="header-badge">Unified Swarm Intelligence Hub &amp; Context-First Atlas</span>
  <h1>MPPSC Master Pedagogical Atlas: All-Agents Research &amp; Teaching Hub</h1>
  <p class="subtitle">Consolidating every AI return across the swarm: Chief Antigravity research across all subjects, Implementor 1 Polity reflection, Auditor 1 Medieval audit, Auditor 3 Modern History architecture, Central Researcher gazette locker, Auditor 2 Economy review, and English Aman Vashist surgery.</p>
  <div class="meta-bar">
    <div class="meta-item">Repository Hub: <strong>Antigravity (Chief Orchestrator)</strong></div>
    <div class="meta-item">Branch: <strong>arena/861081c9-mp</strong></div>
    <div class="meta-item">Punctuation Invariant: <strong>Strict Zero-Dash (0 En/Em Dashes)</strong></div>
    <div class="meta-item">Pedagogy Mandate: <strong>Context-First Storytelling Over Dense Jargon</strong></div>
  </div>
</header>

<!-- STICKY 9-TAB PROMINENT NAVIGATION (WRAPS CLEANLY, ZERO OVERFLOW CUTOFF) -->
<nav class="tabs" id="main-nav">
  <button class="active" onclick="switchTab('chief')">👑 1. Chief Antigravity</button>
  <button onclick="switchTab('context')">💡 2. Context-First Overhaul</button>
  <button onclick="switchTab('imp1')">🏛️ 3. Implementor 1 (Polity)</button>
  <button onclick="switchTab('aud1')">⚔️ 4. Auditor 1 (Medieval History)</button>
  <button onclick="switchTab('aud3')">📜 5. Auditor 3 (Modern History)</button>
  <button onclick="switchTab('res')">🔬 6. Central Researcher</button>
  <button onclick="switchTab('aud2')">📊 7. Auditor 2 (Economy)</button>
  <button onclick="switchTab('eng')">✍️ 8. English (Aman Vashist)</button>
  <button onclick="switchTab('prompts')">🚀 9. Swarm Action Directives</button>
</nav>

<!-- AGENT QUICK SELECTOR DOCK (DIRECT DROPDOWN & PREV/NEXT) -->
<div class="agent-selector-bar">
  <div style="display: flex; align-items: center; gap: 12px; flex-wrap: wrap;">
    <span style="color: #f59e0b; font-weight: 800; font-size: 0.88rem; text-transform: uppercase; letter-spacing: 0.5px; display: flex; align-items: center; gap: 6px;">
      🎯 Switch Agent Dossier:
    </span>
    <select id="agent-select-dropdown" onchange="switchTab(this.value)">
      <option value="chief">👑 1. Chief Antigravity (Multi-Subject Pedagogical Atlas)</option>
      <option value="context">💡 2. Context-First Overhaul (Story-Driven Teaching Law)</option>
      <option value="imp1">🏛️ 3. Implementor 1 (Indian Polity &amp; Governance - fee670f7)</option>
      <option value="aud1">⚔️ 4. Auditor 1 (Medieval History Chief Audit - edcf8c4f)</option>
      <option value="aud3">📜 5. Auditor 3 (Modern &amp; MP History Architect - 74dbb66f)</option>
      <option value="res">🔬 6. Central Researcher (Primary Gazette Evidence Locker - 457a4487)</option>
      <option value="aud2">📊 7. Auditor 2 &amp; Cline (Economy 4,000-Word Report - 861081c9)</option>
      <option value="eng">✍️ 8. English Specialist (Aman Vashist Functional Grammar Surgery)</option>
      <option value="prompts">🚀 9. Swarm Action Directives &amp; Execution Prompts</option>
    </select>
  </div>
  <div style="display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
    <button onclick="prevTab()" class="ctrl-btn">&larr; Previous View</button>
    <button onclick="nextTab()" class="ctrl-btn">Next View &rarr;</button>
    <a href="MASTER-STUDYFORGE-ORCHESTRATOR.html" style="background: #1e3a8a; color: #ffffff; text-decoration: none; padding: 8px 16px; border-radius: 6px; font-weight: 700; font-size: 0.85rem; display: inline-flex; align-items: center; gap: 6px; border: 1px solid #3b82f6;">
      Open StudyForge Orchestrator &rarr;
    </a>
  </div>
</div>

<!-- =================================================================== -->
<!-- TAB 1: CHIEF ANTIGRAVITY (ALL SUBJECTS ATLAS) -->
<!-- =================================================================== -->
<section id="chief" class="content-section active">
  <h2>1. Chief Antigravity: Multi-Subject Pedagogical Atlas</h2>
  <p>The orchestrator synthesizes the entire curriculum into immersive, visual-first teaching engines across all six subjects, eliminating mechanical checklist-clearing.</p>

  <div class="manifesto-banner">
    <div class="manifesto-title">🏛️ The Core Teaching Philosophy: High-Stakes Theatre &amp; Root Structural Logic</div>
    <p>Every concept is presented in its natural habitat: constitutional doctrines inside tense courtrooms with razor-thin bench splits, battles through 3-panel tactical storyboards, macro-economic crises through everyday relatable analogies, and English grammar through surgical word-by-word anatomical dissection.</p>
  </div>

  <h3>Polity: Constitutional Courtroom Staging</h3>
  <div class="visual-plate-card">
    <img src="../../image repo/01 chapter/Judge_glaring_at_Raja_Nandakumar_20261025192029.jpg" alt="Historical Judicial Bench" onerror="this.src='/image repo/01 chapter/Judge_glaring_at_Raja_Nandakumar_20261025192029.jpg'">
    <div class="visual-plate-caption">
      <strong>Supreme Court Bench Tension:</strong> Visualizing the high-stakes 68-day marathon of <em>Kesavananda Bharati v. State of Kerala (1973)</em>. 13 Judges, 7:6 razor-thin verdict, and Justice H.R. Khanna's decisive Basic Structure swing vote.
    </div>
  </div>

  <div class="courtroom-stage">
    <div class="courtroom-header">
      <div>
        <h4 style="color: white; margin: 0;">Supreme Court of India: Courtroom Number 1</h4>
        <span style="font-size: 0.85rem; color: #94a3b8;">Heard: 31 Oct 1972 to 23 Mar 1973 | Judgment: 24 April 1973</span>
      </div>
      <span class="case-badge">13-Judge Constitutional Bench</span>
    </div>

    <div class="bench-diagram">
      <div style="text-align: center; font-size: 0.82rem; font-weight: 700; color: #cbd5e1; text-transform: uppercase; margin-bottom: 8px;">
        The 13-Judge Bench Seating &amp; Razor-Thin 7:6 Verdict Split
      </div>
      <div class="judge-grid">
        <div class="judge-seat majority">S.M. Sikri (CJI)<br><strong>Majority</strong></div>
        <div class="judge-seat majority">J.M. Shelat<br><strong>Majority</strong></div>
        <div class="judge-seat majority">K.S. Hegde<br><strong>Majority</strong></div>
        <div class="judge-seat majority">A.N. Grover<br><strong>Majority</strong></div>
        <div class="judge-seat majority">P.J. Reddy<br><strong>Majority</strong></div>
        <div class="judge-seat majority">D.G. Palekar<br><strong>Dissent / Broader</strong></div>
        <div class="judge-seat swing">H.R. Khanna<br><strong>The Decisive Swing</strong></div>
        <div class="judge-seat dissent">A.N. Ray<br><strong>Dissent</strong></div>
        <div class="judge-seat dissent">K.K. Mathew<br><strong>Dissent</strong></div>
        <div class="judge-seat dissent">M.H. Beg<br><strong>Dissent</strong></div>
        <div class="judge-seat dissent">S.N. Dwivedi<br><strong>Dissent</strong></div>
        <div class="judge-seat dissent">Y.V. Chandrachud<br><strong>Dissent</strong></div>
        <div class="judge-seat majority">A.K. Mukherjea<br><strong>Majority</strong></div>
      </div>
      <div style="font-size: 0.78rem; color: #94a3b8; text-align: center; margin-top: 8px;">
        Green: Basic Structure Majority (7) | Red: Government Sovereignty Dissent (6) | Gold: Justice H.R. Khanna, whose solitary formulation became the law of the Republic.
      </div>
    </div>

    <div class="advocate-split">
      <div class="advocate-card advocate-petitioner">
        <div class="advocate-name">Nani Palkhivala (For the Citizen)</div>
        <p style="font-size: 0.88rem; color: #cbd5e1;">Briefed for His Holiness Kesavananda Bharati.</p>
        <div class="dialogue-bubble">
          "The power to amend is not the power to destroy. Parliament is the creature of the Constitution: it cannot make itself the master. If Article 368 gives unlimited power, then Parliament can abolish fundamental rights and repeal the Republic itself!"
        </div>
      </div>
      <div class="advocate-card advocate-respondent">
        <div class="advocate-name">H.M. Seervai &amp; Niren De (For the Union)</div>
        <p style="font-size: 0.88rem; color: #cbd5e1;">Defending parliamentary supremacy.</p>
        <div class="dialogue-bubble">
          "The word 'amendment' in Article 368 contains no implied or inherent limitations. The elected representatives of the people must possess the sovereign power to reorganize society without judicial veto!"
        </div>
      </div>
    </div>
  </div>

  <h3>History: 3-Panel Graphic Storyboard</h3>
  <div class="storyboard-container">
    <div class="storyboard-grid">
      <div class="story-panel">
        <div class="story-panel-header">Panel 1: The Tactical Lure</div>
        <div class="story-panel-caption">
          <span class="story-tactical-tag">Pratapgad (1659)</span>
          <p><strong>The Trap in Jawali:</strong> Shivaji lures Afzal Khan's 10,000 heavy cavalry into the roadless, dense forests of Jawali below Pratapgad where cavalry is paralyzed. Shivaji wears chainmail beneath his tunic, conceals a <em>Bichuwa</em> in his sleeve and <em>Wagh Nakh</em> in his palm.</p>
        </div>
      </div>
      <div class="story-panel">
        <div class="story-panel-header">Panel 2: The Lethal Embrace</div>
        <div class="story-panel-caption">
          <span class="story-tactical-tag">The Ambush</span>
          <p><strong>The Treacherous Strike:</strong> Afzal Khan locks Shivaji's neck in his arm and strikes with a concealed dagger. The blade deflects off Shivaji's chainmail. Shivaji disembowels Afzal with the steel Wagh Nakh; Jiva Mahala cuts down Afzal's swordsman Sayyid Banda.</p>
        </div>
      </div>
      <div class="story-panel">
        <div class="story-panel-header">Panel 3: The Complete Rout</div>
        <div class="story-panel-caption">
          <span class="story-tactical-tag">The Counter-Attack</span>
          <p><strong>The Cannon Signal:</strong> A single cannon blast from Pratapgad's ramparts signals Kanhoji Jedhe's hidden Mavali infantry. The entire Bijapur artillery, 65 elephants, 4,000 horses, and treasury captured; Adil Shahi myth of invincibility shattered.</p>
        </div>
      </div>
    </div>
  </div>

  <h3>Documentary Incident Reconstruction: 1857 Jabalpur Execution</h3>
  <div class="visual-plate-card">
    <img src="../../image repo/h17-revolt-1857-blowing-from-guns.jpg" alt="1857 Revolt Execution" onerror="this.src='/image repo/h17-revolt-1857-blowing-from-guns.jpg'">
    <div class="visual-plate-caption">
      <strong>Blowing from Guns (Archival 1857 Plate):</strong> On 18 September 1857, 70-year-old Gond Raja Shankar Shah and his son Kunwar Raghunath Shah were blown from cannon muzzles at Jabalpur, triggering the immediate revolt of the 52nd Native Infantry.
    </div>
  </div>

  <h3>Economy: Everyday Relatable Analogies</h3>
  <div class="analogy-box">
    <div class="analogy-header">
      <span class="analogy-icon">🏦</span>
      <div>
        <div class="analogy-title">The Sovereign Gold Pawn Shop: The 1991 BoP Meltdown</div>
        <span style="font-size: 0.85rem; color: #1e40af;">How macroeconomic bankruptcy feels exactly like a household pawning mother's jewelry to buy groceries</span>
      </div>
    </div>
    <div class="split-analogy-table">
      <div>
        <h5 style="color: #1e40af; margin-bottom: 8px;">Household Analogy</h5>
        <p style="font-size: 0.85rem; color: #334155;">Family spends Rs 50,000 on credit cards while earning Rs 30,000. Winter shock hits; savings account drops to Rs 500. Family carries mother's gold bangles to a pawn shop to secure a 30-day loan for groceries.</p>
      </div>
      <div>
        <h5 style="color: #1e40af; margin-bottom: 8px;">Macroeconomic Reality (India, July 1991)</h5>
        <p style="font-size: 0.85rem; color: #334155;">Twin deficits (fiscal 8.4%) + Gulf War oil spike + remittance drop. Forex crashed to $1.2B (3 weeks imports). RBI airlifts 47 tonnes of sovereign gold to Bank of England ($405M loan) to avoid international default.</p>
      </div>
    </div>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 2: CONTEXT-FIRST OVERHAUL (SOLVING "TOO TOUGH / NO CONTEXT") -->
<!-- =================================================================== -->
<section id="context" class="content-section">
  <h2>2. Context-First Pedagogical Overhaul</h2>
  <p>Addressing the critical user insight: <em>"From the antigravity details it seems very very tough book to understand anything, not proper context, nothing is there properly."</em></p>

  <div class="manifesto-banner" style="background: #fdf2f8; border-color: #ec4899;">
    <div class="manifesto-title" style="color: #9d174d;">💡 The Golden Rule: Human Dilemma First, Technical Statute Second</div>
    <p>A civil service aspirant should never be dropped into an icy sea of legal statutes, economic formulas, or king rosters without a lifejacket. Every single chapter must open with the real human crisis, tell the relatable story in plain English, and only then introduce the technical exam keywords.</p>
  </div>

  <h3>Side-by-Side: Why Typical Books Fail vs How We Teach With Context</h3>

  <div class="context-comparison">
    <div class="context-card context-bad">
      <div class="context-header-bad">❌ The Dense Jargon Wall (Typical Boring Book)</div>
      <p style="font-size: 0.88rem; color: #7f1d1d; font-style: italic;">
        "Under Article 368 of the Constitution, Parliament is invested with constituent amending power. In Kesavananda Bharati (1973), a 13-judge bench overruled Golak Nath and held that while Parliament possesses broad constituent authority, it is subject to implied limitations circumscribed by the uncodified Basic Structure Doctrine under judicial review."
      </p>
      <div style="background: white; border: 1px solid #fca5a5; padding: 10px; border-radius: 4px; margin-top: 10px; font-size: 0.8rem; color: #991b1b;">
        <strong>The Problem:</strong> A beginner reading this has zero idea what happened. Who is Kesavananda? Why did this go to 13 judges? What was the actual dispute? It feels like reading an alien language.
      </div>
    </div>

    <div class="context-card context-good">
      <div class="context-header-good">✅ The Context-First Method (Our Realigned Book)</div>
      <p style="font-size: 0.88rem; color: #14532d;">
        <strong>1. The Human Story:</strong> In 1970, a quiet 30-year-old Hindu monk named Kesavananda Bharati, head of the ancient Edneer Matha in Kerala, woke up to discover that state land reform laws had seized his monastery's ancestral lands, threatening the school and cultural feeding programs his matha had run for centuries.
      </p>
      <p style="font-size: 0.88rem; color: #14532d;">
        <strong>2. The Constitutional Clash:</strong> The monk approached the Supreme Court saying: <em>"My fundamental right to religious property (Art 26) was violated!"</em> The government replied: <em>"Parliament just amended the Constitution (24th &amp; 29th Amendments). We can amend any part of the Constitution, and no court can question us!"</em>
      </p>
      <p style="font-size: 0.88rem; color: #14532d;">
        <strong>3. The Core Question:</strong> Can an elected Parliament rewrite the Constitution to give itself absolute, permanent dictatorial power?
      </p>
      <p style="font-size: 0.88rem; color: #14532d;">
        <strong>4. The Resolution:</strong> By a razor-thin 7:6 vote, the Court said NO. Parliament can renovate the house, but it cannot demolish the foundation pillars. That unalterable foundation is called the <strong>Basic Structure</strong>.
      </p>
      <div style="background: white; border: 1px solid #86efac; padding: 10px; border-radius: 4px; margin-top: 10px; font-size: 0.8rem; color: #166534;">
        <strong>The Breakthrough:</strong> The student now completely understands the stakes, the story, and the legal mechanism before ever looking at the article text.
      </div>
    </div>
  </div>

  <h3>The 5-Step Context-First Scaffolding Protocol</h3>
  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Step</th><th>Name</th><th>What the Student Experiences</th><th>Pedagogical Purpose</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Step 1</strong></td>
          <td><strong>The Human Hook</strong></td>
          <td>A 2-minute real-world incident or crisis (a monk's land seized, a nation down to 3 weeks of cash, a king cornered in a forest).</td>
          <td>Generates emotional curiosity and removes intimidation.</td>
        </tr>
        <tr>
          <td><strong>Step 2</strong></td>
          <td><strong>The Common-Sense Analogy</strong></td>
          <td>An everyday comparison (The Sovereign Gold Pawn Shop, The 30-Day Credit Card on a 20-Year Bridge, The Wedding Groom vs Bride).</td>
          <td>Makes complex abstract mechanisms instantly intuitive.</td>
        </tr>
        <tr>
          <td><strong>Step 3</strong></td>
          <td><strong>The Visual Map or Storyboard</strong></td>
          <td>A 3-panel graphic storyboard, courtroom seating diagram, or syntax surgery table.</td>
          <td>Anchors the concept visually in spatial memory.</td>
        </tr>
        <tr>
          <td><strong>Step 4</strong></td>
          <td><strong>The Institutional Mechanism</strong></td>
          <td>The formal constitutional article, gazette notification number, economic formula, or treaty clause.</td>
          <td>Provides the legal and statutory rigor demanded by the syllabus.</td>
        </tr>
        <tr>
          <td><strong>Step 5</strong></td>
          <td><strong>The Exam Trap &amp; 45-Second Blueprint</strong></td>
          <td>Model 3-marker, 5-marker, and 11-marker answer templates with ballpoint diagram sketches.</td>
          <td>Translates deep understanding into top examination marks.</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 3: IMPLEMENTOR 1 (POLITY REFLECTION) -->
<!-- =================================================================== -->
<section id="imp1" class="content-section">
  <h2>3. Implementor 1: Indian Polity &amp; Governance Reflection</h2>
  <p>Implementor 1 reviewed its completed 42 chapters (43 files) in <code>polity/book/</code> and submitted an intellectually honest reflection distinguishing implemented teaching models from theoretical proposals.</p>

  <div class="agent-banner">
    <div class="agent-banner-title">⚖️ Return Artifact: IMPLEMENTOR-1-PEDAGOGY-REFLECTION-01.md</div>
    <p>Validated 12 clickable examples, resolved all local section anchors, verified zero em/en dashes, and confirmed that while high-stakes courtroom drama and institutional showdowns anchor key chapters, they are applied where historical evidence supports them rather than forced mechanically.</p>
  </div>

  <h3>Implementor 1 Standout Chapters &amp; Working Examples</h3>
  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Chapter</th><th>Target File</th><th>Implemented Pedagogical Feature</th><th>Verification Status</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Ch 01c</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/01c-crown-and-transfer.html">01c-crown-and-transfer.html</a></td>
          <td>1935 Act Provincial Autonomy vs Federal Dyarchy comparison</td>
          <td><span class="status-pill pass">Verified</span></td>
        </tr>
        <tr>
          <td><strong>Ch 02</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/02-making-of-constitution.html">02-making-of-constitution.html</a></td>
          <td>Constituent Assembly Drafting Committee debates &amp; consensus model</td>
          <td><span class="status-pill pass">Verified</span></td>
        </tr>
        <tr>
          <td><strong>Ch 08b</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/08b-equality-and-freedom.html">08b-equality-and-freedom.html</a></td>
          <td>Articles 15 &amp; 16 Reservation Jurisprudence (Champakam to Indra Sawhney)</td>
          <td><span class="status-pill pass">Verified</span></td>
        </tr>
        <tr>
          <td><strong>Ch 10</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/10-amendment-basic-structure.html">10-amendment-basic-structure.html</a></td>
          <td>Basic Structure 6-Pillar Doctrine (Shankari Prasad to Minerva Mills)</td>
          <td><span class="status-pill pass">Verified</span></td>
        </tr>
        <tr>
          <td><strong>Ch 12</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/12-union-executive.html">12-union-executive.html</a></td>
          <td>Pardoning power Article 72 vs 161 comparative matrix</td>
          <td><span class="status-pill pass">Verified</span></td>
        </tr>
        <tr>
          <td><strong>Ch 13</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/13-union-legislature.html">13-union-legislature.html</a></td>
          <td>Bicameral legislative journey of Money Bill Art 110 &amp; 106th Amendment</td>
          <td><span class="status-pill pass">Verified</span></td>
        </tr>
        <tr>
          <td><strong>Ch 16</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/16-supreme-court.html">16-supreme-court.html</a></td>
          <td>Judicial Review, Curative Petition &amp; Collegium evolution (First to Fourth Judges)</td>
          <td><span class="status-pill pass">Verified</span></td>
        </tr>
        <tr>
          <td><strong>Ch 18</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/18-emergency.html">18-emergency.html</a></td>
          <td>Emergency proclamation under Art 352 &amp; 44th Amendment safeguards</td>
          <td><span class="status-pill pass">Verified</span></td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 4: AUDITOR 1 (MEDIEVAL HISTORY AUDIT) -->
<!-- =================================================================== -->
<section id="aud1" class="content-section">
  <h2>4. Auditor 1: Medieval History Specialist &amp; Chief Auditor</h2>
  <p>Auditor 1 conducted an exhaustive forensic audit of modules H09 through H15 on commit <code>78e7e42</code>, elevating scores from 22-42 to 51-57/100 while defining the exact 10-step path to reach 95+/100.</p>

  <div class="agent-banner" style="background: #fefce8; border-color: #ca8a04;">
    <div class="agent-banner-title" style="color: #854d0e;">⚔️ Forensic Audit Verdict: Editorial Readiness Elevated, Primary Citations Required</div>
    <p>Structural tests pass all 28 modules, but historical veracity requires claim-level primary source citations (Satish Chandra, NCERT Theme 7, Ain-i-Akbari, Barani's Tarikh-i-Firuz Shahi).</p>
  </div>

  <h3>Crucial Historical Distinctions &amp; Nuances Identified</h3>
  <div class="grid two" style="display: grid; grid-template-columns: 1fr 1fr; gap: 18px;">
    <div style="background: white; border: 1px solid var(--border); border-radius: 8px; padding: 18px;">
      <h4 style="color: #b91c1c; margin-top: 0;">1. Mansabdari: Zabt vs Escheat Conflation</h4>
      <p style="font-size: 0.88rem; color: #334155;">
        <strong>The Trap:</strong> Calling the state takeover of a deceased mansabdar's estate the 'Zabti system'.<br>
        <strong>Correction:</strong> <em>Zabt</em> is Akbar's land revenue assessment based on systematic measurement (Jarib). The recovery of state advances from a deceased noble was the <em>Escheat (Zabti)</em> regulation. They must not be conflated!
      </p>
    </div>
    <div style="background: white; border: 1px solid var(--border); border-radius: 8px; padding: 18px;">
      <h4 style="color: #b91c1c; margin-top: 0;">2. Mughal Court Language: Persian vs Urdu</h4>
      <p style="font-size: 0.88rem; color: #334155;">
        <strong>The Trap:</strong> Asserting Urdu was the official Mughal court language.<br>
        <strong>Correction:</strong> Persian remained the sole official language of administration and courts throughout the Mughal Empire until British Act XXIX of 1837 replaced it with English and vernaculars!
      </p>
    </div>
    <div style="background: white; border: 1px solid var(--border); border-radius: 8px; padding: 18px;">
      <h4 style="color: #b91c1c; margin-top: 0;">3. Sikh Scripture vs 19th Century Sikh Empire</h4>
      <p style="font-size: 0.88rem; color: #334155;">
        <strong>The Trap:</strong> Treating the Guru Granth Sahib compilation as an achievement of the Sikh Empire.<br>
        <strong>Correction:</strong> The <em>Adi Granth</em> was compiled by Guru Arjan Dev in 1604, and the <em>Guru Granth Sahib</em> was consecrated by Guru Gobind Singh in 1708, a century before Maharaja Ranjit Singh established his empire (1799)!
      </p>
    </div>
    <div style="background: white; border: 1px solid var(--border); border-radius: 8px; padding: 18px;">
      <h4 style="color: #b91c1c; margin-top: 0;">4. Shivaji's Ashtapradhan Council</h4>
      <p style="font-size: 0.88rem; color: #334155;">
        <strong>The Trap:</strong> Presenting the Ashtapradhan as a modern collective cabinet.<br>
        <strong>Correction:</strong> Each of the eight ministers was individually appointed by and solely responsible to the Chhatrapati. There was no collective cabinet responsibility.
      </p>
    </div>
  </div>

  <h3>Auditor 1's 9 Visual &amp; Pedagogical Recommendations</h3>
  <ol style="font-size: 0.9rem; margin-left: 20px; color: #334155; margin-top: 14px; line-height: 1.7;">
    <li><strong>Dynasty and Institution Layered Timeline:</strong> Multi-lane timeline showing parallel institutional changes (Iqta $\rightarrow$ Mansab $\rightarrow$ Peshwa revenue).</li>
    <li><strong>Talikota Sourced Map Sequence:</strong> 3-panel map showing 1565 pre-battle Deccan sultanate coalition, battle site, and post-1565 Aravidu continuation.</li>
    <li><strong>Two Panipat Battle Tactical Comparison:</strong> Separate side-by-side maps for First Panipat (1526 Babur vs Ibrahim Lodhi) and Second Panipat (1556 Akbar/Bairam Khan vs Hemu).</li>
    <li><strong>Alauddin Khalji's Market Flow Diagram:</strong> Visual routing of grain from Doab cultivators and state granaries to Shahna-i-Mandi and Sarai-i-Adl.</li>
    <li><strong>Feudal-Agrarian Revenue Comparison Cards:</strong> Distinguishing Iqta, Amaram, Mughal Jagir, Dahsala, Chauth, and Sardeshmukhi on what was assigned, who collected it, and what military obligation followed.</li>
    <li><strong>Mughal Rank Worked Calculation:</strong> Two-frame graphic showing Zat personal status vs Sawar cavalry quota, followed by Jahangir's <em>Du-aspa Sih-aspa</em> rule.</li>
    <li><strong>Maratha Confederacy Swathe Map:</strong> Mapping Scindia (Gwalior), Holkar (Indore), Gaekwad (Baroda), and Bhonsle (Nagpur) bases.</li>
    <li><strong>Primary-Source Comparison Panels:</strong> Attributed excerpts from Barani, Abul Fazl, Babur, Paes, or Abdur Razzaq alongside modern historical inferences.</li>
    <li><strong>Audit-Aware Visual Captions:</strong> Explicitly labelling SVG diagrams with source editions and clarifying where illustrations simplify geography.</li>
  </ol>
</section>

<!-- =================================================================== -->
<!-- TAB 5: AUDITOR 3 (MODERN & MP HISTORY ARCHITECT) -->
<!-- =================================================================== -->
<section id="aud3" class="content-section">
  <h2>5. Auditor 3: Ancient, Modern &amp; MP History Architecture</h2>
  <p>Auditor 3 delivered the architectural design brief on branch <code>arena/74dbb66f-mp</code> (commit <code>c3dbce5</code>, merged in <code>799c3dd</code>), establishing the master blueprint for Modules H01-H08, H16-H24, and H25-H28.</p>

  <div class="agent-banner">
    <div class="agent-banner-title">📜 Delivered Artifacts: MODERN-HISTORY-BOOK-DESIGN-BRIEF-01.md &amp; Layout Concept</div>
    <p>Approved Option C (Chronological spine with thematic/regional modules), established clause-by-clause treaty tables in H16, the 1857 leadership matrix in H17, and resolved the Shankar Shah execution date.</p>
  </div>

  <h3>Key Findings &amp; Treaty Table Framework</h3>
  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Treaty &amp; Date</th><th>Signatories</th><th>Core Territorial &amp; Fiscal Clauses</th><th>Long-Term Strategic Impact</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Treaty of Allahabad (1765)</strong></td>
          <td>Robert Clive, Shah Alam II, Shuja-ud-Daula</td>
          <td>Company granted Diwani of Bengal, Bihar, Orissa; Shah Alam II given Kora and Allahabad + Rs 26 lakh tribute; Shuja pays Rs 50 lakh indemnity.</td>
          <td>Established British East India Company as supreme territorial sovereign and revenue collector in Eastern India.</td>
        </tr>
        <tr>
          <td><strong>Treaty of Surat (1775)</strong></td>
          <td>Bombay Council &amp; Raghunath Rao</td>
          <td>Company backs Raghunath Rao for Peshwaship in return for Salsette and Bassein.</td>
          <td>Disowned by Calcutta Council (Hastings); led to Treaty of Purandar (1776) and First Anglo-Maratha War.</td>
        </tr>
        <tr>
          <td><strong>Treaty of Bassein (1802)</strong></td>
          <td>Peshwa Baji Rao II &amp; Lord Wellesley</td>
          <td>Peshwa accepts Subsidiary Alliance, stationed 6,000 British infantry, cedes Rs 26 lakh territory, surrenders foreign relations.</td>
          <td>Surrendered Maratha sovereignty; triggered Second Anglo-Maratha War (Assaye and Laswari).</td>
        </tr>
        <tr>
          <td><strong>Treaty of Mandasor (1818)</strong></td>
          <td>Malhar Rao Holkar III &amp; British East India Company</td>
          <td>Holkar cedes territories south of Narmada, accepts British resident at Indore, surrenders claims on Rajput states.</td>
          <td>Broke Holkar military independence; integrated Malwa into British subsidiary network.</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 6: CENTRAL RESEARCHER (GAZETTES & DATA) -->
<!-- =================================================================== -->
<section id="res" class="content-section">
  <h2>6. Central Researcher: Primary Sources &amp; Fact Engine</h2>
  <p>The Central Researcher examined official government gazettes, RBI historical records, Vidhan Sabha proceedings, and constitutional amendment acts to anchor our chapters in unquestionable primary evidence.</p>

  <div class="agent-banner" style="background: #eff6ff; border-color: #3b82f6;">
    <div class="agent-banner-title" style="color: #1e40af;">🔬 Primary Gazette Evidence Locker</div>
    <p>All extracted datasets below have been verified directly against official notifications and incorporated into our production displays.</p>
  </div>

  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Instrument / Gazette</th><th>Notified Date</th><th>Subject &amp; Statutory Authority</th><th>Incorporated Module</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Presidential Order S.O. 5533(E)</strong><br>Gazette No. 5300</td>
          <td>31 December 2023</td>
          <td>Constitution of Sixteenth Finance Commission under Dr. Arvind Panagariya; Article 280(1) Terms of Reference (devolution, disaster financing under DMA 2005).</td>
          <td><code>06-deficits-debt-fiscal-federalism.html</code></td>
        </tr>
        <tr>
          <td><strong>WCD Department Order<br>2/19/WCD/8/24/0001/2025/50-2</strong></td>
          <td>January 2025</td>
          <td>Mukhyamantri Ladli Behna Yojana benefit revised to Rs 1,500/month; age 21 to &lt;60 on 1 Jan; &lt;5 acres land exclusion; Samagra DBT portal.</td>
          <td><code>22-mp-welfare-dbt-schemes.html</code></td>
        </tr>
        <tr>
          <td><strong>Agriculture Dept Memorandum<br>D-15/44/2017/14-3</strong></td>
          <td>6 September 2017</td>
          <td>Bhavantar Bhugtan Yojana launch; two-tier price deficiency calculation across 8 Kharif crops (Soybean, Maize, Urad, Moong, Arhar, Groundnut, Sesamum, Ramtil).</td>
          <td><code>19-mp-mandi-bhavantar-scheme.html</code></td>
        </tr>
        <tr>
          <td><strong>Reserve Bank of India Operations</strong></td>
          <td>April &amp; July 1991</td>
          <td>April 1991 UBS loan of $200M on 19.65 tonnes gold with repurchase; July 1991 Bank of England pledge of 47 tonnes ($405M loan) to resolve BoP crisis.</td>
          <td><code>16-external-sector-bop-forex.html</code></td>
        </tr>
        <tr>
          <td><strong>Constitution 106th Amendment Act</strong><br>(Act No. 40 of 2023)</td>
          <td>September 2023</td>
          <td>Nari Shakti Vandan Adhiniyam: Inserts Articles 330A, 332A, 334A for one-third women's reservation in Lok Sabha and Assemblies post-census delimitation.</td>
          <td><code>13-union-legislature.html</code></td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 7: AUDITOR 2 & CLINE (ECONOMY REVIEW) -->
<!-- =================================================================== -->
<section id="aud2" class="content-section">
  <h2>7. Auditor 2 &amp; Cline: Economy Pedagogical Review</h2>
  <p>Auditor 2 and Cline submitted a detailed pedagogical review of displays D01 through D26, identifying promising existing teaching components and laying out a strict display-by-display plan for expanding D13-D23.</p>

  <div class="agent-banner" style="background: #fdf2f8; border-color: #ec4899;">
    <div class="agent-banner-title" style="color: #9d174d;">📊 Return Artifact: AUDITOR2-CLINE-ECONOMY-PEDAGOGICAL-REVIEW-80E1DB8-01.md</div>
    <p>Distinguishes existing crisis timelines and circular flows in D01-D12 from proposed expansions in D13-D23, proposing 10 innovative visual devices for economic instruction.</p>
  </div>

  <h3>Auditor 2's 10 Innovative Economic Teaching Devices</h3>
  <div class="grid two" style="display: grid; grid-template-columns: 1fr 1fr; gap: 18px;">
    <div style="background: white; border: 1px solid var(--border); border-radius: 8px; padding: 18px;">
      <h4 style="color: #1e3a8a; margin-top: 0;">1. Rupee Journey Through the Budget</h4>
      <p style="font-size: 0.88rem; color: #334155;">Trace a single tax rupee from collection through Consolidated Fund of India (Art 266), Finance Commission devolution (Art 280), Centrally Sponsored Schemes, to the beneficiary's Jan Dhan account.</p>
    </div>
    <div style="background: white; border: 1px solid var(--border); border-radius: 8px; padding: 18px;">
      <h4 style="color: #1e3a8a; margin-top: 0;">2. Three-Price Valuation Bridge</h4>
      <p style="font-size: 0.88rem; color: #334155;">Step-by-step visual waterfall showing GVA at Factor Cost + Production Taxes - Production Subsidies = GVA at Basic Prices + Product Taxes - Product Subsidies = GDP at Market Prices.</p>
    </div>
    <div style="background: white; border: 1px solid var(--border); border-radius: 8px; padding: 18px;">
      <h4 style="color: #1e3a8a; margin-top: 0;">3. Mandi Payment Decision Path</h4>
      <p style="font-size: 0.88rem; color: #334155;">A logic tree showing exactly what happens if Market Price &gt; MSP (No payment), Market Price between MSP and Modal Rate (MSP - Sale Price), and Market Price &lt; Modal Rate (MSP - Modal Rate).</p>
    </div>
    <div style="background: white; border: 1px solid var(--border); border-radius: 8px; padding: 18px;">
      <h4 style="color: #1e3a8a; margin-top: 0;">4. MP Water &amp; Irrigation Budget</h4>
      <p style="font-size: 0.88rem; color: #334155;">A district-level capacity comparison showing how micro-irrigation and Narmada lift projects expanded state irrigated area from 7.5 lakh to 45+ lakh hectares.</p>
    </div>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 8: ENGLISH SPECIALIST (AMAN VASHIST) -->
<!-- =================================================================== -->
<section id="eng" class="content-section">
  <h2>8. General English Specialist: Aman Vashist Root Logic</h2>
  <p>General English is transformed from arbitrary rule-cramming into a transparent, mathematical system of syntactic surgery.</p>

  <div class="visual-plate-card">
    <img src="../../image repo/eng01-tree-of-english-grammar.jpg" alt="Tree of English Grammar" onerror="this.src='/image repo/eng01-tree-of-english-grammar.jpg'">
    <div class="visual-plate-caption">
      <strong>The Grammar Root Tree:</strong> Visualizing syntactic relationships. Every sentence has a single foundational Subject-Verb stem; everything else is a modifying branch.
    </div>
  </div>

  <h3>The Grammatical Sentence Surgery Table</h3>
  <div class="surgery-table-wrapper">
    <table class="surgery-table">
      <thead>
        <tr><th>Phrase</th><th>Identity</th><th>Syntactic Function</th><th>Agreement Authority</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>The delegation</strong></td>
          <td><span class="tag-sub">Main Subject</span></td>
          <td>Singular Collective Head Noun.</td>
          <td><strong>GROOM:</strong> Holds sole authority to agree with the finite verb.</td>
        </tr>
        <tr>
          <td><strong>of senior officers</strong></td>
          <td><span class="tag-obj">Prep Phrase</span></td>
          <td>Preposition 'of' + Plural Object.</td>
          <td><strong>PREPOSITIONAL TRAP:</strong> Trapped inside 'of'; cannot govern the verb.</td>
        </tr>
        <tr>
          <td><strong>accompanied by specialists</strong></td>
          <td><span class="tag-part">Participle Phrase</span></td>
          <td>Non-finite modifier ('Baraatis').</td>
          <td>Parenthetical descriptive branch; zero agreement power.</td>
        </tr>
        <tr>
          <td><strong>has submitted</strong></td>
          <td><span class="tag-verb">Finite Verb</span></td>
          <td>Singular Present Perfect.</td>
          <td><strong>MATCHES GROOM:</strong> Agrees with singular 'delegation', not plural 'officers'.</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 9: SWARM DIRECTIVES & PROMPTS -->
<!-- =================================================================== -->
<section id="prompts" class="content-section">
  <h2>9. Multi-Agent Swarm Directives &amp; Next Execution Prompts</h2>
  <p>Copy and dispatch these targeted prompts to each respective AI agent to execute the next phase of work.</p>

  <!-- PROMPT FOR AUDITOR 1 -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div>
        <div class="prompt-target">1. Prompt for Auditor 1 (Medieval History Specialist)</div>
        <div class="prompt-dest">Target Modules: history/book/src/09 through 15</div>
      </div>
      <button class="copy-btn" onclick="copyPrompt('p_aud1', this)">📋 Copy Prompt</button>
    </div>
    <div class="prompt-text-box" id="p_aud1">You are Auditor 1, Medieval History Specialist and Chief Auditor on branch `arena/861081c9-mp`.

TASK:
Implement the 6 critical historical patches you identified to elevate H09-H15 toward 95/100:
1. In `14-late-mughal.html`: Correct the court language from Urdu to Persian, explaining that Urdu developed as the military camp/literary medium while Persian remained official until British Act XXIX of 1837.
2. In `11-mughal-empire.html`: Clarify the Mansabdari section by distinguishing Zabt (Akbar's land revenue measurement system) from the Escheat regulation, avoiding the conflating term "Zabti system" for property recovery. Add Ibadat Khana and Sulh-i-Kul.
3. In `15-sikh-empire.html`: Correct the chronological attribution: clarify that the Adi Granth (1604 Guru Arjan Dev) and Guru Granth Sahib (1708 Guru Gobind Singh) predated Maharaja Ranjit Singh's Sikh Empire (founded 1799) by a century.
4. In `09-delhi-sultanate.html`: Add Barani's perspective on Muhammad bin Tughlaq's Khurasan expedition, noting that the Sultan's actual objective remains debated.
5. In `10-vijayanagara-bahmani.html`: Add full teaching stations for Mahmud Gawan's administrative reforms and the 1565 Battle of Talikota.
6. In `13-maratha-empire.html`: Clarify that Shivaji's Ashtapradhan ministers were individually appointed by and solely responsible to the ruler, not a collective modern cabinet.

INVARIANTS:
- Strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes (`\\u2014`, `\\u2013`).
- Static HTML5 only.</div>
  </div>

  <!-- PROMPT FOR AUDITOR 3 -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div>
        <div class="prompt-target">2. Prompt for Auditor 3 (Ancient &amp; Modern History Architect)</div>
        <div class="prompt-dest">Target Modules: history/book/src/16 through 28</div>
      </div>
      <button class="copy-btn" onclick="copyPrompt('p_aud3', this)">📋 Copy Prompt</button>
    </div>
    <div class="prompt-text-box" id="p_aud3">You are Auditor 3, Lead Architect for History on branch `arena/861081c9-mp`.

TASK:
1. Embed the visual prototypes from `layout-modern-history-concept.html` into the production chapter sources:
   - In `13-maratha-empire.html`: Embed the 3-Panel Graphic Storyboard for Shivaji vs Afzal Khan at Pratapgad (1659) with tactical conflict tags.
   - In `16-advent-europeans-expansion.html`: Add the Salbai (1782) clause-by-clause table alongside Allahabad, Surat, Bassein, and Mandasor.
   - In `17-great-revolt-1857.html` and `26-tribal-personalities-freedom.html`: Ensure the 18 September 1857 execution date for Shankar Shah and Raghunath Shah is firmly attributed to Jubbulpore District Gazetteer (1909).
2. Deepen H25 (Major Dynasties of MP) with detailed architectural and revenue profiles of Chandelas (Khajuraho Nagara temples) and Paramaras (Raja Bhoj of Dhar).

INVARIANTS:
- Strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes.
- Static HTML5 with print compatibility.</div>
  </div>

  <!-- PROMPT FOR AUDITOR 2 & CLINE -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div>
        <div class="prompt-target">3. Prompt for Auditor 2 &amp; Cline (Economy Depth Expansion)</div>
        <div class="prompt-dest">Target Displays: economy/book/src/13 through 23</div>
      </div>
      <button class="copy-btn" onclick="copyPrompt('p_aud2', this)">📋 Copy Prompt</button>
    </div>
    <div class="prompt-text-box" id="p_aud2">You are Auditor 2 &amp; Cline on branch `arena/861081c9-mp`.

TASK:
Execute the display-by-display depth expansion for Displays D13 through D23 using the 138 transferred Economy PDFs:
1. All expanded content MUST reside INSIDE valid `<section class="station">` tags within `<body>...</body>`. Never append comments outside `</html>`.
2. Expand each display to full 4,000+ word depth across the 4 stations:
   - Station 1: Theoretical &amp; Statutory Foundations (Trigger -> Mechanism -> Outcome -> Exam Trap)
   - Station 2: Institutional Mechanics (Scene Plate + SmartArt SVG)
   - Station 3: 4-Column Dilemma Chamber (Thesis vs Antithesis vs Evidence vs Synthesis)
   - Station 4: MPPSC Master Answer Lab (3-marker, 5-marker, 11-marker models)
3. Incorporate your innovative teaching devices: the "Rupee Journey Through the Budget", the "Three-Price Valuation Bridge", and the "Mandi Payment Decision Path".
4. Correct D01 price-basis table to eliminate ambiguity between GVA at basic prices and GDP at market prices.

INVARIANTS:
- Strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes.
- Valid HTML5 and SVG.</div>
  </div>

  <!-- PROMPT FOR CENTRAL RESEARCHER -->
  <div class="prompt-card">
    <div class="prompt-header">
      <div>
        <div class="prompt-target">4. Prompt for Central Researcher (Git Push &amp; MP Extraction)</div>
        <div class="prompt-dest">Target Branch: arena/457a4487-mp</div>
      </div>
      <button class="copy-btn" onclick="copyPrompt('p_res', this)">📋 Copy Prompt</button>
    </div>
    <div class="prompt-text-box" id="p_res">You are Central Researcher on branch `arena/457a4487-mp`.

ACTION REQUIRED:
1. Execute `git push origin arena/457a4487-mp` immediately so that your committed finding return `a74b46c` (`book/audit/CENTRAL-RESEARCHER-FINDINGS-RETURN-01.md`) is available for remote fetch and merge.
2. In your workspace, pull the latest `arena/861081c9-mp` branch to access the newly organized DocVault resource directories:
   - `history/resource/mp_gk/`
   - `geography/resource/`
   - `language/english/resource/docvault/`
3. Begin systematic extraction of MP tribal history (Tantia Bhil, Bhima Nayak gazetteer records) and MP physiographic datasets (irrigation, mineral reserves).

INVARIANTS:
- Strict Zero-Dash Rule: 0 em-dashes and 0 en-dashes.
- Canonical gazette citations only.</div>
  </div>
</section>

</div>

<script>
const tabOrder = ['chief', 'context', 'imp1', 'aud1', 'aud3', 'res', 'aud2', 'eng', 'prompts'];

function switchTab(tabId) {
  document.querySelectorAll('.content-section').forEach(sec => sec.classList.remove('active'));
  document.querySelectorAll('nav.tabs button').forEach(btn => btn.classList.remove('active'));
  
  const targetSection = document.getElementById(tabId);
  if (targetSection) {
    targetSection.classList.add('active');
  }
  
  // Find matching button
  const buttons = document.querySelectorAll('nav.tabs button');
  buttons.forEach(btn => {
    if (btn.getAttribute('onclick') && btn.getAttribute('onclick').includes(tabId)) {
      btn.classList.add('active');
    }
  });
  
  // Sync Dropdown
  const dd = document.getElementById('agent-select-dropdown');
  if (dd) {
    dd.value = tabId;
  }
  
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function prevTab() {
  const currentSec = document.querySelector('.content-section.active');
  const currentId = currentSec ? currentSec.id : tabOrder[0];
  const idx = tabOrder.indexOf(currentId);
  const prevIdx = (idx - 1 + tabOrder.length) % tabOrder.length;
  switchTab(tabOrder[prevIdx]);
}

function nextTab() {
  const currentSec = document.querySelector('.content-section.active');
  const currentId = currentSec ? currentSec.id : tabOrder[0];
  const idx = tabOrder.indexOf(currentId);
  const nextIdx = (idx + 1) % tabOrder.length;
  switchTab(tabOrder[nextIdx]);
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

paths_to_write = [
    os.path.join("book", "audit", "MASTER-PEDAGOGY-AND-COVERAGE-SHOWCASE.html"),
    os.path.join("book", "audit", "COMPREHENSIVE-ALL-SUBJECTS-PEDAGOGY-SHOWCASE.html")
]

for p in paths_to_write:
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Showcase successfully written to: {p}")

# Also create root index.html to redirect immediately
root_index = """<!DOCTYPE html>
<html>
<head>
<meta http-equiv="refresh" content="0; url=/book/audit/MASTER-PEDAGOGY-AND-COVERAGE-SHOWCASE.html">
<title>Redirecting to MPPSC Master Pedagogical Atlas</title>
</head>
<body>
<p>Redirecting to <a href="/book/audit/MASTER-PEDAGOGY-AND-COVERAGE-SHOWCASE.html">MPPSC Master Pedagogical Atlas</a>...</p>
</body>
</html>
"""
with open("index.html", "w", encoding="utf-8") as f:
    f.write(root_index)
print("Root index.html redirect written successfully.")
