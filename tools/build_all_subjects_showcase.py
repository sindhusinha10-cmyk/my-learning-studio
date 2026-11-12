"""
build_all_subjects_showcase.py
Generates the Comprehensive All-Subjects Master Pedagogical Showcase HTML:
book/audit/COMPREHENSIVE-ALL-SUBJECTS-PEDAGOGY-SHOWCASE.html

Includes deep, engaging, visual-first teaching demonstrations for:
1. Indian Polity & Governance
2. History of India & Madhya Pradesh
3. Indian & Madhya Pradesh Economy
4. General English & Composition (Aman Vashist Method)
5. Geography & Environment of India & MP
6. MP GK, Tribal Culture & Heritage
7. Master Teaching Improvement Blueprint & Cross-AI Swarm Audit

Strict Zero-Dash Rule enforced: 0 em-dashes and 0 en-dashes.
"""

import os
import re

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MPPSC Comprehensive All-Subjects Pedagogical Atlas &amp; Visual Teaching Showcase</title>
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
  max-width: 1540px;
  margin: 0 auto;
  background: var(--surface);
  border-radius: 12px;
  box-shadow: 0 12px 35px rgba(0,0,0,0.08), 0 2px 6px rgba(0,0,0,0.04);
  overflow: hidden;
}

header {
  background: linear-gradient(135deg, #090d16 0%, #0f172a 40%, #1e293b 80%, #1e3a8a 100%);
  color: white;
  padding: 40px;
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
  font-size: 2.25rem;
  font-weight: 700;
  letter-spacing: -0.5px;
  margin-bottom: 10px;
  line-height: 1.25;
}

.subtitle {
  font-size: 1.05rem;
  opacity: 0.9;
  max-width: 1100px;
  margin-bottom: 22px;
  line-height: 1.5;
  color: #cbd5e1;
}

.meta-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  font-size: 0.85rem;
  border-top: 1px solid rgba(255,255,255,0.15);
  padding-top: 16px;
  color: #94a3b8;
}

.meta-item strong { color: #f8fafc; }

nav.tabs {
  display: flex;
  background: #0f172a;
  overflow-x: auto;
  border-bottom: 3px solid var(--accent);
}

nav.tabs button {
  background: none;
  border: none;
  padding: 16px 22px;
  font-size: 0.88rem;
  font-weight: 600;
  color: #94a3b8;
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.2s ease;
  border-bottom: 3px solid transparent;
  display: flex;
  align-items: center;
  gap: 8px;
}

nav.tabs button:hover {
  color: #f8fafc;
  background: rgba(255,255,255,0.05);
}

nav.tabs button.active {
  color: #ffffff;
  border-bottom-color: var(--accent-light);
  background: #1e293b;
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

/* Manifesto Callout */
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

/* Suspense Thriller Story Box */
.thriller-box {
  background: #18181b;
  color: #f4f4f5;
  border-radius: 8px;
  padding: 24px;
  margin: 25px 0;
  border-left: 6px solid #ef4444;
}

.timestamp-stepper {
  display: flex;
  flex-direction: column;
  gap: 16px;
  margin-top: 15px;
}

.time-step {
  display: flex;
  gap: 16px;
  align-items: flex-start;
}

.time-pill {
  background: #dc2626;
  color: white;
  font-family: var(--font-mono);
  font-weight: 700;
  font-size: 0.78rem;
  padding: 4px 10px;
  border-radius: 4px;
  white-space: nowrap;
}

.time-desc {
  font-size: 0.92rem;
}

/* Graphic Storyboard (History) */
.storyboard-container {
  margin: 25px 0;
}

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

.analogy-icon {
  font-size: 1.8rem;
}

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

/* English Sentence Surgery Table */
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

.visual-plate-caption strong {
  color: var(--text);
}

/* 4-Phase Stepper */
.stepper-4phase {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 14px;
  margin: 22px 0;
}

.phase-card {
  padding: 16px;
  border-radius: 8px;
  background: white;
  border: 1px solid var(--border);
  border-top: 5px solid #1e3a8a;
  position: relative;
}

.phase-card:nth-child(1) { border-top-color: #b45309; }
.phase-card:nth-child(2) { border-top-color: #1e3a8a; }
.phase-card:nth-child(3) { border-top-color: #15803d; }
.phase-card:nth-child(4) { border-top-color: #b91c1c; }

.phase-number {
  font-size: 0.75rem;
  font-weight: 800;
  text-transform: uppercase;
  color: var(--text-muted);
  letter-spacing: 0.5px;
  margin-bottom: 4px;
}

.phase-title {
  font-weight: 700;
  font-size: 1.02rem;
  color: var(--primary);
  margin-bottom: 8px;
}

/* 4-Column Dilemma Chamber */
.dilemma-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 14px;
  margin: 20px 0;
}

.dilemma-col {
  background: white;
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 16px;
}

.dilemma-col.thesis { border-top: 4px solid #3b82f6; }
.dilemma-col.antithesis { border-top: 4px solid #ef4444; }
.dilemma-col.evidence { border-top: 4px solid #f59e0b; }
.dilemma-col.synthesis { border-top: 4px solid #10b981; }

.dilemma-col h5 {
  font-size: 0.95rem;
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.thesis h5 { color: #1e40af; }
.antithesis h5 { color: #b91c1c; }
.evidence h5 { color: #b45309; }
.synthesis h5 { color: #047857; }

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

/* Mains Answer Lab */
.mains-answer-lab {
  background: #f8fafc;
  border: 2px solid #cbd5e1;
  border-left: 6px solid #1e3a8a;
  border-radius: 8px;
  padding: 22px;
  margin: 24px 0;
}

.mains-badge {
  display: inline-block;
  background: #1e3a8a;
  color: white;
  font-size: 0.75rem;
  font-weight: 700;
  padding: 3px 10px;
  border-radius: 4px;
  text-transform: uppercase;
  margin-bottom: 8px;
}

/* Copy prompt button */
.copy-btn {
  background: #1e3a8a;
  color: white;
  border: none;
  padding: 6px 14px;
  border-radius: 6px;
  font-size: 0.8rem;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
}

.copy-btn:hover { background: #2563eb; }
.copy-btn.copied { background: #16a34a; }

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
  .storyboard-grid, .stepper-4phase, .dilemma-grid { grid-template-columns: 1fr 1fr; }
  .advocate-split, .split-analogy-table { grid-template-columns: 1fr; }
  .judge-grid { grid-template-columns: repeat(4, 1fr); }
}

@media (max-width: 640px) {
  .storyboard-grid, .stepper-4phase, .dilemma-grid { grid-template-columns: 1fr; }
  .content-section { padding: 20px 16px; }
  header { padding: 24px 16px; }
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
  <span class="header-badge">Pedagogical Realignment &amp; Multi-Subject Atlas</span>
  <h1>MPPSC Master Pedagogical Atlas: All-Subjects Visual Teaching Showcase</h1>
  <p class="subtitle">Replacing checklist bureaucracy with unforgettable classroom theatre: High-Stakes Constitutional Courtroom Dramas, 3-Panel Graphic Incident Storyboards, Real-World Crisis Autopsies, Aman Vashist Grammatical Surgery, and Subaltern Freedom Vanguard Chronicles.</p>
  <div class="meta-bar">
    <div class="meta-item">Repository Hub: <strong>Antigravity (Chief Orchestrator)</strong></div>
    <div class="meta-item">Branch: <strong>arena/861081c9-mp</strong></div>
    <div class="meta-item">Invariant: <strong>Strict Zero-Dash (0 En/Em Dashes)</strong></div>
    <div class="meta-item">Scope: <strong>Static HTML5 with Print Support</strong></div>
  </div>
</header>

<nav class="tabs">
  <button class="active" onclick="switchTab('polity')">🏛️ 1. Indian Polity &amp; Governance</button>
  <button onclick="switchTab('history')">⚔️ 2. History of India &amp; MP</button>
  <button onclick="switchTab('economy')">📈 3. Indian &amp; MP Economy</button>
  <button onclick="switchTab('english')">✍️ 4. General English (Aman Vashist)</button>
  <button onclick="switchTab('geography')">🌍 5. Geography &amp; Environment</button>
  <button onclick="switchTab('mp-gk')">🏹 6. MP GK &amp; Tribal Heritage</button>
  <button onclick="switchTab('blueprint')">📋 7. Master Improvement Blueprint &amp; Swarm</button>
</nav>

<!-- =================================================================== -->
<!-- TAB 1: POLITY & GOVERNANCE -->
<!-- =================================================================== -->
<section id="polity" class="content-section active">
  <h2>Volume 1: Indian Polity &amp; Governance</h2>
  <p>Polity is not a phone directory of articles and amendments. It is a continuing struggle between executive power, parliamentary sovereignty, and fundamental constitutional liberties.</p>

  <div class="manifesto-banner">
    <div class="manifesto-title">🏛️ Polity Teaching Engine: The Constitutional Courtroom &amp; Midnight Thriller</div>
    <p>Every constitutional doctrine was forged in a crisis: an election declared void, a prime minister unseated, private banks nationalized, or privy purses abolished. We present doctrines as they occurred: in real courtrooms, under blazing arguments, with split benches and midnight executive orders.</p>
  </div>

  <h3>Technique 1: High-Stakes Constitutional Courtroom Drama</h3>
  <p><strong>Case Study:</strong> <em>Kesavananda Bharati v. State of Kerala (1973)</em>: The 68-day legal marathon that saved Indian democracy.</p>

  <div class="visual-plate-card">
    <img src="../../image repo/01 chapter/Judge_glaring_at_Raja_Nandakumar_20261025192029.jpg" alt="Historical Judicial Bench" onerror="this.src='/image repo/01 chapter/Judge_glaring_at_Raja_Nandakumar_20261025192029.jpg'">
    <div class="visual-plate-caption">
      <strong>Archival Judicial Bench:</strong> The tension of constitutional interpretation. Courtroom scenes evoke the high stakes when the Supreme Court confronted Parliament's assertion of unlimited amending power under Article 368.
    </div>
  </div>

  <div class="courtroom-stage">
    <div class="courtroom-header">
      <div>
        <h4 style="color: white; margin: 0;">Supreme Court of India: Courtroom Number 1</h4>
        <span style="font-size: 0.85rem; color: #94a3b8;">Heard between 31 October 1972 and 23 March 1973 | Judgment Delivered: 24 April 1973</span>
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
        <p style="font-size: 0.88rem; color: #cbd5e1;">Briefed for His Holiness Kesavananda Bharati. Armed with comparative jurisprudence from Germany and Australia.</p>
        <div class="dialogue-bubble">
          "The power to amend is not the power to destroy. Parliament is the creature of the Constitution: it cannot make itself the master. An agent cannot rise higher than the principal who granted him power. If Article 368 gives unlimited power, then Parliament can abolish fundamental rights, repeal the Republic, and enthrone an autocrat by constitutional amendment!"
        </div>
      </div>
      <div class="advocate-card advocate-respondent">
        <div class="advocate-name">H.M. Seervai &amp; Niren De (For the Union)</div>
        <p style="font-size: 0.88rem; color: #cbd5e1;">Advocate General of Maharashtra and Attorney General for India. Defending parliamentary supremacy.</p>
        <div class="dialogue-bubble">
          "The word 'amendment' in Article 368 contains no implied or inherent limitations. The elected representatives of the people must possess the sovereign power to reorganize society, eradicate poverty, and fulfill the Directive Principles without judicial veto. The Court cannot substitute its wisdom for the democratic will of the electorate!"
        </div>
      </div>
    </div>

    <div style="background: rgba(245, 158, 11, 0.1); border: 1px solid #f59e0b; border-radius: 6px; padding: 14px; margin-top: 15px;">
      <strong style="color: #fcd34d;">The Historic Resolution:</strong> Justice H.R. Khanna rejected the petitioner's argument that fundamental rights are completely unamendable, but equally rejected the government's argument that Parliament has unlimited power. He held that Parliament can amend any article, including fundamental rights, provided the <strong>Basic Structure or essential identity of the Constitution is not damaged or destroyed</strong>.
    </div>
  </div>

  <h3>Technique 2: Suspense Thriller Storytelling</h3>
  <p><strong>Case Study:</strong> The Midnight Proclamation: 25 to 26 June 1975.</p>

  <div class="thriller-box">
    <h4 style="color: #fca5a5; margin-top: 0;">Operation Midnight: How Article 352 Was Invoked Without Cabinet Approval</h4>
    <p style="font-size: 0.92rem; color: #d4d4d8;">Following the Allahabad High Court verdict of 12 June 1975 unseating Prime Minister Indira Gandhi, events moved with dramatic speed behind closed doors.</p>

    <div class="timestamp-stepper">
      <div class="time-step">
        <span class="time-pill">25 June, 5:00 PM</span>
        <div class="time-desc">Jayaprakash Narayan addresses a massive rally at Ramlila Ground, New Delhi, calling for total revolution and urging police and armed forces not to obey illegal orders.</div>
      </div>
      <div class="time-step">
        <span class="time-pill">25 June, 10:30 PM</span>
        <div class="time-desc">West Bengal Chief Minister Siddhartha Shankar Ray drafts the emergency letter in the Prime Minister's residence, locating an obscure provision in the Transaction of Business Rules to bypass prior Cabinet approval.</div>
      </div>
      <div class="time-step">
        <span class="time-pill">25 June, 11:45 PM</span>
        <div class="time-desc">President Fakhruddin Ali Ahmed is presented with the draft proclamation citing 'internal disturbance'. He signs it late at night. Electricity to major newspaper presses on Bahadur Shah Zafar Marg is cut off.</div>
      </div>
      <div class="time-step">
        <span class="time-pill">26 June, 6:00 AM</span>
        <div class="time-desc">The Union Cabinet meets for the first time. The emergency is announced to the ministers as a fait accompli. At 8:00 AM, the Prime Minister broadcasts to the nation: <em>"The President has proclaimed Emergency. There is nothing to panic about."</em></div>
      </div>
    </div>

    <div style="background: rgba(220, 38, 38, 0.15); border: 1px solid #ef4444; border-radius: 6px; padding: 12px; margin-top: 18px; font-size: 0.88rem;">
      <strong style="color: #fca5a5;">The Constitutional Correction (44th Amendment Act, 1978):</strong> To ensure such midnight executive autocracy could never happen again, Morarji Desai's Janata government inserted statutory safeguards into Article 352:
      <ol style="margin-left: 20px; margin-top: 6px;">
        <li>Replaced vague 'internal disturbance' with <strong>'armed rebellion'</strong>.</li>
        <li>Mandated that the President can proclaim Emergency <strong>only upon the written recommendation of the Union Cabinet</strong> (the only place the word 'Cabinet' appears in the original Constitution).</li>
        <li>Special majority approval required within 1 month (instead of simple majority within 2 months).</li>
      </ol>
    </div>
  </div>

  <h3>Technique 3: SmartArt Infographic Flowcharts</h3>
  <p><strong>The 3-Track Article 368 Constitutional Amendment Pathways:</strong></p>

  <div class="stepper-4phase">
    <div class="phase-card">
      <div class="phase-number">Track 01</div>
      <div class="phase-title">Simple Majority</div>
      <p style="font-size: 0.85rem; color: var(--text-muted);">Outside Article 368 scope. 50% of members present and voting.</p>
      <div style="font-size: 0.8rem; background: var(--surface-alt); padding: 8px; border-radius: 4px; margin-top: 8px;">
        <strong>Examples:</strong> Admission of new States (Art 2), Reorganization of States (Art 3), Abolition of Legislative Councils (Art 169), Citizenship rules.
      </div>
    </div>
    <div class="phase-card">
      <div class="phase-number">Track 02</div>
      <div class="phase-title">Special Majority</div>
      <p style="font-size: 0.85rem; color: var(--text-muted);">Under Article 368(2). Absolute 50% total membership + 2/3rd present and voting.</p>
      <div style="font-size: 0.8rem; background: var(--surface-alt); padding: 8px; border-radius: 4px; margin-top: 8px;">
        <strong>Examples:</strong> Fundamental Rights (Part III), Directive Principles (Part IV), all provisions not covered by Tracks 1 and 3.
      </div>
    </div>
    <div class="phase-card">
      <div class="phase-number">Track 03</div>
      <div class="phase-title">Federal Ratification</div>
      <p style="font-size: 0.85rem; color: var(--text-muted);">Track 02 + Simple majority ratification by not less than 50% of State Legislatures.</p>
      <div style="font-size: 0.8rem; background: var(--surface-alt); padding: 8px; border-radius: 4px; margin-top: 8px;">
        <strong>Examples:</strong> Election of President (Arts 54/55), Extent of executive powers, Supreme Court &amp; High Courts, 7th Schedule, Art 368 itself.
      </div>
    </div>
    <div class="phase-card">
      <div class="phase-number">Track 04</div>
      <div class="phase-title">Judicial Veto</div>
      <p style="font-size: 0.85rem; color: var(--text-muted);">The Basic Structure Doctrine test under Judicial Review (Arts 13 &amp; 32).</p>
      <div style="font-size: 0.8rem; background: var(--surface-alt); padding: 8px; border-radius: 4px; margin-top: 8px;">
        <strong>Struck Down:</strong> 39th Amendment (Clause 4 - Election of PM immune), 42nd Amendment (Clauses 4 &amp; 5 of Art 368), 99th Amendment (NJAC 2015).
      </div>
    </div>
  </div>

  <h3>Standout Implementor 1 Polity Examples in Repository</h3>
  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Chapter</th><th>File Location</th><th>Pedagogical Feature</th><th>UPSC / MPPSC Significance</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Ch 01c</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/01c-crown-and-transfer.html">01c-crown-and-transfer.html</a></td>
          <td>1935 Act Provincial Autonomy vs Federal Dyarchy</td>
          <td>Detailed tabular analysis of 1937 provincial elections and 1946 Cabinet Mission seat formulas.</td>
        </tr>
        <tr>
          <td><strong>Ch 08b</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/08b-equality-and-freedom.html">08b-equality-and-freedom.html</a></td>
          <td>Articles 15 &amp; 16 Reservation Jurisprudence</td>
          <td>Traces Champakam Dorairajan (1951) to Indra Sawhney (1992) and 103rd EWS Amendment Janhit Abhiyan (2022).</td>
        </tr>
        <tr>
          <td><strong>Ch 10</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/10-amendment-basic-structure.html">10-amendment-basic-structure.html</a></td>
          <td>Basic Structure 6-Pillar Evolution</td>
          <td>From Shankari Prasad (1951) to Sajjan Singh, Golak Nath, 24th Amendment, Kesavananda, and Minerva Mills.</td>
        </tr>
        <tr>
          <td><strong>Ch 13</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/13-union-legislature.html">13-union-legislature.html</a></td>
          <td>Bicameral Legislative Journey &amp; 106th Amendment</td>
          <td>Full path of Money Bill Art 110, Joint Sitting Art 108, and Nari Shakti Vandan Adhiniyam women's quota.</td>
        </tr>
        <tr>
          <td><strong>Ch 19</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/polity/book/19-centre-state-relations.html">19-centre-state-relations.html</a></td>
          <td>Federal Legislative, Administrative &amp; Fiscal Relations</td>
          <td>Inter-state river dispute mechanisms (Art 262), Finance Commission (Art 280), Sarkaria &amp; Punchhi recommendations.</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 2: HISTORY OF INDIA & MP -->
<!-- =================================================================== -->
<section id="history" class="content-section">
  <h2>Volume 2: History of India &amp; Madhya Pradesh</h2>
  <p>History is not an endless catalog of kings and battle dates. It is a cinematic, strategic documentary of human ambition, topographical constraints, institutional statecraft, and subaltern defiance.</p>

  <div class="manifesto-banner">
    <div class="manifesto-title">⚔️ History Teaching Engine: 3-Panel Graphic Storyboards &amp; Tactical Battle Lenses</div>
    <p>Adopting the visual narrative flow inspired by Bookstawa and graphic non-fiction: every major event opens with a 3-panel illustrated dilemma, examines the ground reality through topographical tactical lenses, and translates into high-scoring MPPSC answer writing.</p>
  </div>

  <h3>Technique 1: 3-Panel Graphic Storyboards</h3>
  <p><strong>Case Study:</strong> Shivaji at Pratapgad (10 November 1659): The clash of military intelligence and tactical deception.</p>

  <div class="storyboard-container">
    <div class="storyboard-grid">
      <div class="story-panel">
        <div class="story-panel-header">Panel 1: The Tactical Lure</div>
        <div class="story-panel-caption">
          <span class="story-tactical-tag">Setting the Stage</span>
          <p><strong>The Trap in Jawali:</strong> Afzal Khan leads a formidable Bijapur army of 10,000 cavalry and heavy siege guns. Shivaji refuses to fight on open plains. He lures Afzal Khan deep into the dense, roadless forests of Jawali below Pratapgad fort, where heavy cavalry is completely paralyzed.</p>
          <p style="font-size: 0.82rem; color: var(--text-muted);"><strong>Intelligence:</strong> Shivaji accepts the one-on-one parley inside a shamiana on the slope, but wears chainmail beneath his tunic and conceals a steel <em>Bichuwa</em> (scorpion blade) in his sleeve and <em>Wagh Nakh</em> (tiger claws) in his palm.</p>
        </div>
      </div>
      <div class="story-panel">
        <div class="story-panel-header">Panel 2: The Lethal Embrace</div>
        <div class="story-panel-caption">
          <span class="story-tactical-tag">The Ambush</span>
          <p><strong>The Treacherous Strike:</strong> The towering Afzal Khan embraces Shivaji and suddenly locks Shivaji's neck in his left arm, drawing a concealed dagger and striking at Shivaji's ribs. The dagger scrapes harmlessly against Shivaji's hidden chainmail armor.</p>
          <p style="font-size: 0.82rem; color: var(--text-muted);"><strong>The Retaliation:</strong> Shivaji disembowels the general with the concealed Wagh Nakh. Afzal cries out treason; his bodyguard Sayyid Banda leaps with a broadsword but is cut down by Shivaji's commander Jiva Mahala (<em>"Hota Jiva mhanun vachla Shiva"</em>).</p>
        </div>
      </div>
      <div class="story-panel">
        <div class="story-panel-header">Panel 3: The Complete Rout</div>
        <div class="story-panel-caption">
          <span class="story-tactical-tag">The Counter-Offensive</span>
          <p><strong>The Cannon Signal:</strong> Shivaji reaches the ramparts of Pratapgad and fires a single cannon blast. Kanhoji Jedhe's hidden Mavali infantry springs from the dense brush, surrounding the bewildered Bijapur forces.</p>
          <p style="font-size: 0.82rem; color: var(--text-muted);"><strong>Outcome:</strong> 65 elephants, 4,000 horses, 1,200 camels, and the entire Bijapur treasury captured. The myth of Adil Shahi invincibility shattered; the foundation of the Maratha Swarajya secured.</p>
        </div>
      </div>
    </div>
  </div>

  <h3>Technique 2: Documentary Incident Reconstructions</h3>
  <p><strong>Case Study:</strong> The 1857 Jabalpur Cannon Execution of Gond Raja Shankar Shah and Kunwar Raghunath Shah (18 September 1857).</p>

  <div class="visual-plate-card">
    <img src="../../image repo/h17-revolt-1857-blowing-from-guns.jpg" alt="1857 Revolt Cannon Execution" onerror="this.src='/image repo/h17-revolt-1857-blowing-from-guns.jpg'">
    <div class="visual-plate-caption">
      <strong>Blowing from Guns (Archival 1857 Reconstruction):</strong> British military execution of mutineers and rebel rulers. In Jabalpur on 18 September 1857, 70-year-old Gond Raja Shankar Shah and his son Kunwar Raghunath Shah were blown from cannon muzzles by the 52nd Native Infantry command under Deputy Commissioner E. Clark.
    </div>
  </div>

  <div class="mains-answer-lab">
    <span class="mains-badge">MPPSC 11-Marker Historical Blueprint</span>
    <h4 style="margin-top: 0; color: #1e3a8a;">Question: Assess the role of the Garha-Mandla Gond Dynasty in the Great Revolt of 1857 with special reference to Raja Shankar Shah.</h4>
    
    <div style="margin: 12px 0; font-size: 0.9rem;">
      <p><strong>1. Introduction &amp; Lineage:</strong> Raja Shankar Shah, direct descendant of Rani Durgavati and the 54th ruler of the Garha-Mandla Gond dynasty, resided as a titular pensioner in Purwa near Jabalpur, having seen his ancestral kingdom annexed under the Doctrine of Lapse and British fiscal extortions.</p>
      <p><strong>2. The Conspiracy &amp; The Kali Hymn:</strong> In mid-1857, Shankar Shah and his 40-year-old son Kunwar Raghunath Shah organized a covert alliance with the sepoys of the 52nd Bengal Native Infantry stationed at Jabalpur. In their Purwa residence, they composed inspirational patriotic poetry invoking Goddess Kali to annihilate the British oppressor:</p>
      <blockquote style="background: white; border-left: 4px solid #b91c1c; padding: 10px 14px; margin: 10px 0; font-style: italic; font-size: 0.88rem;">
        "Stand up, O Kali, tear the wicked foreigners to pieces, spare not one of them! Listen to the prayer of Shankar Shah and restore the honor of our soil!"
      </blockquote>
      <p><strong>3. Betrayal &amp; Capture:</strong> British spy network under Deputy Commissioner E. Clark intercepted the poems on 14 September 1857. A detachment of the Madras 33rd Regiment arrested both father and son.</p>
      <p><strong>4. The Execution (18 September 1857):</strong> Found guilty of treason in a swift summary trial, they were led to the cantonment parade ground in Jabalpur and tied to the mouths of two loaded cannons before a parade of European and Indian soldiers. They faced death without flinching, reciting their sacred verse until the trigger was pulled.</p>
      <p><strong>5. Historical Consequence:</strong> The brutal execution triggered immediate mutiny: the entire 52nd Native Infantry revolted that very night, killed Lieutenant MacGregor, took to the jungles of Damoh and Mandla, and ignited a protracted two-year guerrilla campaign under Rani Avantibai of Ramgarh.</p>
    </div>
  </div>

  <h3>Standout History Modules in Repository</h3>
  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Module</th><th>File Location</th><th>Institutional &amp; Visual Coverage</th><th>Primary Source</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>H09</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/history/book/src/09-delhi-sultanate.html">09-delhi-sultanate.html</a></td>
          <td>Iltutmish Iqta &amp; Fawazil; Alauddin Market Regulations (Shahna-i-Mandi, 50% Masahat tax)</td>
          <td>Barani's <em>Tarikh-i-Firuz Shahi</em></td>
        </tr>
        <tr>
          <td><strong>H10</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/history/book/src/10-vijayanagara-bahmani.html">10-vijayanagara-bahmani.html</a></td>
          <td>Nayankara System (Amaram grants) &amp; Ayagar System (12 village functionaries)</td>
          <td>Domingo Paes &amp; Abdur Razzaq accounts</td>
        </tr>
        <tr>
          <td><strong>H11</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/history/book/src/11-mughal-empire.html">11-mughal-empire.html</a></td>
          <td>Sher Shah Rai &amp; Jarib vs Todar Mal 1580 Ain-i-Dahsalah; Mansabdari Zat/Sawar</td>
          <td>Abul Fazl's <em>Ain-i-Akbari</em></td>
        </tr>
        <tr>
          <td><strong>H13</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/history/book/src/13-maratha-empire.html">13-maratha-empire.html</a></td>
          <td>Ashtapradhan Council; Kathi rod; Chauth (25%) &amp; Sardeshmukhi (10%); Wadgaon 1779 victory</td>
          <td>Grant Duff &amp; Sardesai Selections</td>
        </tr>
        <tr>
          <td><strong>H17</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/history/book/src/17-great-revolt-1857.html">17-great-revolt-1857.html</a></td>
          <td>1857 in MP: Jabalpur cannon execution; Neemuch (3 June), Gwalior, Jhansi, Indore</td>
          <td><em>Jubbulpore District Gazetteer (1909)</em></td>
        </tr>
        <tr>
          <td><strong>H25</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/history/book/src/25-major-dynasties-mp.html">25-major-dynasties-mp.html</a></td>
          <td>Chandelas, Paramaras (Bhojshala), Bundelas (Bir Singh Deo), Holkars (Ahilyabai), Scindias</td>
          <td>Epigraphic &amp; State Archaeological records</td>
        </tr>
        <tr>
          <td><strong>H26</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/history/book/src/26-tribal-personalities-freedom.html">26-tribal-personalities-freedom.html</a></td>
          <td>Tantia Bhil Satpura guerrilla network; Bhima Nayak; Khajya Nayak; Shankar Shah</td>
          <td>State Archives &amp; Tribal Museum records</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 3: ECONOMY & MADHYA PRADESH -->
<!-- =================================================================== -->
<section id="economy" class="content-section">
  <h2>Volume 4: Indian Economy &amp; Madhya Pradesh</h2>
  <p>Economics is not abstract formulas or endless rows of GDP percentages. It is the real-world story of how families feed themselves, how banks manage credit, how governments finance development without bankruptcy, and how states lift millions out of poverty.</p>

  <div class="manifesto-banner">
    <div class="manifesto-title">📈 Economics Teaching Engine: Crisis Autopsies &amp; Everyday Relatable Analogies</div>
    <p>Every macro-economic concept is taught through an unforgettable real-world crisis or an intuitive everyday comparison: from the 1991 gold airlift to the IL&FS credit mismatch and the Bhavantar mandi floor.</p>
  </div>

  <h3>Technique 1: Real-World Crisis Autopsy</h3>
  <p><strong>Case Study:</strong> The 1991 Balance of Payments Crisis as "The Sovereign Gold Pawn Shop".</p>

  <div class="visual-plate-card">
    <img src="../../image repo/e05-public-treasury-gold-audit.jpg" alt="Public Treasury Gold Audit" onerror="this.src='/image repo/e05-public-treasury-gold-audit.jpg'">
    <div class="visual-plate-caption">
      <strong>The Sovereign Treasury:</strong> In July 1991, India's foreign exchange reserves plummeted to just $1.2 billion, barely sufficient to cover 3 weeks of essential imports. The government had to pledge sovereign gold to secure emergency foreign credit.
    </div>
  </div>

  <div class="analogy-box">
    <div class="analogy-header">
      <span class="analogy-icon">🏦</span>
      <div>
        <div class="analogy-title">The Sovereign Gold Pawn Shop: Deconstructing the 1991 BoP Meltdown</div>
        <span style="font-size: 0.85rem; color: #1e40af;">How macroeconomic bankruptcy feels exactly like a family pawning ancestral jewelry to pay the grocery bill</span>
      </div>
    </div>

    <div class="split-analogy-table">
      <div>
        <h5 style="color: #1e40af; margin-bottom: 8px;">Everyday Household Analogy</h5>
        <ul style="font-size: 0.88rem; margin-left: 18px; color: #334155;">
          <li><strong>Excessive Spending:</strong> A family earns Rs 30,000/month but spends Rs 50,000/month on credit cards for luxury items for years.</li>
          <li><strong>The Sudden Shock:</strong> An oil heater breaks in winter; heating oil prices triple. The family needs emergency cash immediately.</li>
          <li><strong>Exhausted Savings:</strong> The bank savings account drops to Rs 500. No local merchant will sell food on credit anymore.</li>
          <li><strong>The Pawn Shop:</strong> The family gathers mother's gold bangles, carries them under armed guard to a pawn shop, and leaves them as collateral to get a 30-day loan to buy groceries.</li>
        </ul>
      </div>
      <div>
        <h5 style="color: #1e40af; margin-bottom: 8px;">Macroeconomic Reality (India, 1991)</h5>
        <ul style="font-size: 0.88rem; margin-left: 18px; color: #334155;">
          <li><strong>Twin Deficits:</strong> 1980s fiscal deficit of 8.4% of GDP combined with chronic current account deficits fueled by consumer imports.</li>
          <li><strong>External Shock:</strong> Iraq invades Kuwait (Gulf War 1990-91). Crude oil import bill doubles, while remittances from Indian workers in Kuwait evaporate.</li>
          <li><strong>Foreign Reserves Crash:</strong> Forex drops to $1.2 billion (3 weeks of imports). Sovereign debt downgrade to speculative grade (junk).</li>
          <li><strong>The Gold Airlift:</strong> RBI pledges 19.65 tonnes of gold to UBS Zurich ($200M loan) and airlifts 47 tonnes to the Bank of England ($405M loan) to avoid international sovereign default.</li>
        </ul>
      </div>
    </div>

    <div style="background: white; border: 1px solid #bfdbfe; border-radius: 6px; padding: 14px; margin-top: 14px; font-size: 0.88rem;">
      <strong style="color: #1e40af;">The Structural Reform Outcome (LPG 1991):</strong> Prime Minister P.V. Narasimha Rao and Finance Minister Dr. Manmohan Singh leveraged the crisis to dismantle the <em>License-Permit-Quota Raj</em>:
      <ol style="margin-left: 20px; margin-top: 6px;">
        <li><strong>Devaluation:</strong> Rupee devalued in two steps (9% and 11%) on 1 and 3 July 1991 to restore export competitiveness.</li>
        <li><strong>Industrial De-licensing:</strong> Compulsory licensing abolished for all but 18 strategic industries.</li>
        <li><strong>Disinvestment &amp; Private Entry:</strong> Monopolies and Restrictive Trade Practices (MRTP) limits abolished; private sector invited into banking, telecom, and power.</li>
      </ol>
    </div>
  </div>

  <h3>Technique 2: Everyday Relatable Analogy</h3>
  <p><strong>Case Study:</strong> The 2018 IL&FS Collapse as "The 30-Day Credit Card on a 20-Year Bridge".</p>

  <div class="analogy-box" style="background: #fdf2f8; border-color: #fbcfe8;">
    <div class="analogy-header">
      <span class="analogy-icon">💳</span>
      <div>
        <div class="analogy-title" style="color: #9d174d;">The 30-Day Credit Card on a 20-Year Bridge: Asset-Liability Mismatch (ALM)</div>
        <span style="font-size: 0.85rem; color: #9d174d;">Why Non-Banking Financial Companies (NBFCs) suddenly face fatal liquidity freezes</span>
      </div>
    </div>
    <p style="font-size: 0.9rem; color: #374151;">
      Imagine you borrow money on a <strong>30-day credit card</strong> to build a <strong>20-year toll expressway</strong>. The toll road will generate steady cash for two decades, but every 30 days your credit card bill comes due in full. As long as the bank allows you to roll over the card with a new card, everything looks prosperous. But the moment the credit market panics and refuses to issue a new card, you owe Rs 10,000 crores tomorrow morning while your bridge only produces Rs 2 crores a day. You are solvent on paper (your bridge is valuable), but you are dead by morning due to illiquidity.
    </p>
    <div style="background: white; border: 1px solid #fbcfe8; border-radius: 6px; padding: 12px; margin-top: 10px; font-size: 0.85rem;">
      <strong>The Regulatory Cure:</strong> Following the September 2018 IL&FS default (debt over Rs 91,000 crores), RBI mandated <strong>Liquidity Coverage Ratios (LCR)</strong> for large NBFCs, asset-liability structural duration ceilings, and scale-based regulation (Base, Middle, Upper, and Top layers).
    </div>
  </div>

  <h3>Technique 3: MP Agriculture &amp; Mandi Price Deficiency Scheme</h3>
  <p><strong>Case Study:</strong> Mukhyamantri Bhavantar Bhugtan Yojana (BBY): Resolving Mandi Distress Sale without Physical Grain Procurement.</p>

  <div class="visual-plate-card">
    <img src="../../image repo/e19-mandi-bhavantar-grain-market.jpg" alt="Mandi Bhavantar Grain Market" onerror="this.src='/image repo/e19-mandi-bhavantar-grain-market.jpg'">
    <div class="visual-plate-caption">
      <strong>Mandi Floor Price Deficiency:</strong> Madhya Pradesh Agriculture Department Memorandum D-15/44/2017/14-3 (6 September 2017). Bhavantar Bhugtan Yojana pays farmers the difference between MSP and the actual Modal Mandi sale price, protecting farmers from distress harvest crashes without the state taking physical custody of grain.
    </div>
  </div>

  <div class="dilemma-grid">
    <div class="dilemma-col thesis">
      <h5>1. Thesis (State MSP)</h5>
      <p style="font-size: 0.85rem; color: #334155;">Physical state procurement at Minimum Support Price ensures guaranteed floor income, preventing distress distress sales during bumper harvest gluts.</p>
    </div>
    <div class="dilemma-col antithesis">
      <h5>2. Antithesis (Fiscal Ruin)</h5>
      <p style="font-size: 0.85rem; color: #334155;">Procuring 100% of oilseeds and pulses bankrupts the state treasury, overwhelms FCI storage capacity, causes grain rotting in open plinths, and distorts private mandi trade.</p>
    </div>
    <div class="dilemma-col evidence">
      <h5>3. Empirical Data (MP)</h5>
      <p style="font-size: 0.85rem; color: #334155;">MP is India's 'Soybean State' (producing ~45% of national output). In 2017, international edible oil prices plummeted; local mandi prices crashed to Rs 2,500/quintal against MSP of Rs 3,050/quintal.</p>
    </div>
    <div class="dilemma-col synthesis">
      <h5>4. The Bhavantar Formula</h5>
      <p style="font-size: 0.85rem; color: #334155;"><strong>Deficiency Payment:</strong> Farmer sells in open mandi. If Sale Price &lt; MSP, Govt pays difference between MSP and Modal Rate directly into Aadhaar DBT bank account. No storage needed!</p>
    </div>
  </div>

  <h3>Standout Economy Displays in Repository</h3>
  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Display</th><th>File Location</th><th>Diagnostic Mechanism</th><th>Primary Gazette / Policy Source</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>D01</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/economy/book/src/01-national-income-aggregates.html">01-national-income-aggregates.html</a></td>
          <td>GVA at basic prices to GDP at market prices; intermediate consumption correction</td>
          <td>CSO 2015 Revision Methodology (Base 2011-12)</td>
        </tr>
        <tr>
          <td><strong>D05</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/economy/book/src/05-fiscal-policy-public-finance.html">05-fiscal-policy-public-finance.html</a></td>
          <td>Deficit anatomy: Fiscal, Revenue, Effective Revenue, Primary deficit formulas</td>
          <td>Union Budget 2024-25 &amp; FRBM Act 2003</td>
        </tr>
        <tr>
          <td><strong>D06</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/economy/book/src/06-deficits-debt-fiscal-federalism.html">06-deficits-debt-fiscal-federalism.html</a></td>
          <td>Sixteenth Finance Commission terms of reference &amp; horizontal devolution criteria</td>
          <td>Presidential Order S.O. 5533(E) (31 Dec 2023)</td>
        </tr>
        <tr>
          <td><strong>D16</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/economy/book/src/16-external-sector-bop-forex.html">16-external-sector-bop-forex.html</a></td>
          <td>1991 Balance of Payments crisis, gold airlift, current account deficit mechanics</td>
          <td>RBI History Vol 4 &amp; Balance of Payments Manual</td>
        </tr>
        <tr>
          <td><strong>D18</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/economy/book/src/18-mp-agriculture-irrigation.html">18-mp-agriculture-irrigation.html</a></td>
          <td>MP Agriculture: 7-time Krishi Karman Award; irrigation expansion from 7.5 to 45+ L Ha</td>
          <td>MP Economic Survey 2023-24</td>
        </tr>
        <tr>
          <td><strong>D19</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/economy/book/src/19-mp-mandi-bhavantar-scheme.html">19-mp-mandi-bhavantar-scheme.html</a></td>
          <td>Bhavantar Bhugtan Yojana price deficiency formula across 8 Kharif crops</td>
          <td>MP Agriculture Memo D-15/44/2017/14-3</td>
        </tr>
        <tr>
          <td><strong>D22</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/economy/book/src/22-mp-welfare-dbt-schemes.html">22-mp-welfare-dbt-schemes.html</a></td>
          <td>Mukhyamantri Ladli Behna Yojana: Rs 1,500/month revised rate, Samagra registry DBT</td>
          <td>WCD Dept Order 2/19/WCD/8/24/0001/2025/50-2</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 4: GENERAL ENGLISH & COMPOSITION -->
<!-- =================================================================== -->
<section id="english" class="content-section">
  <h2>Volume 3: General English &amp; Composition</h2>
  <p>English for civil services is not a mystery of 150 arbitrary exceptions to memorize. It is a logical, structural language where words perform precise mathematical functions.</p>

  <div class="manifesto-banner">
    <div class="manifesto-title">✍️ English Teaching Engine: Aman Vashist Sir's "Logic Over 150 Dead Rules"</div>
    <p>We reject rule-cramming. Instead, we dissect sentences through <strong>Grammatical Sentence Surgery / Word-by-Word Parsing</strong>, proving why each word behaves as it does, how prepositions trap nouns and make them powerless to act as subjects, and how verb agreement works like a sacred contract.</p>
  </div>

  <div class="visual-plate-card">
    <img src="../../image repo/eng01-tree-of-english-grammar.jpg" alt="Tree of English Grammar" onerror="this.src='/image repo/eng01-tree-of-english-grammar.jpg'">
    <div class="visual-plate-caption">
      <strong>The Grammar Root Tree:</strong> Parts of speech are not isolated boxes. They are branches of a living tree rooted in syntactic logic. Understanding the core Subject-Verb stem unlocks every complex sentence.
    </div>
  </div>

  <h3>Technique 1: Complete Grammatical Sentence Surgery</h3>
  <p><strong>The Surgical Sentence:</strong> <em>"The delegation of senior officers from the health department, accompanied by technical specialists, has submitted its final report on rural healthcare to the cabinet."</em></p>
  <p style="font-size: 0.9rem; color: var(--text-muted);">Why is the verb singular (<strong>has</strong>) when there are plural words right before it (<em>officers, specialists</em>)? Let us operate:</p>

  <div class="surgery-table-wrapper">
    <table class="surgery-table">
      <thead>
        <tr>
          <th>Word / Phrase</th>
          <th>Grammatical Identity</th>
          <th>Syntactic Function</th>
          <th>Why It Cannot Govern the Verb</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>The delegation</strong></td>
          <td><span class="tag-sub">Main Subject</span></td>
          <td>Singular Collective Noun. Head of the noun phrase.</td>
          <td><strong>THIS IS THE GROOM.</strong> It alone holds the legal authority to agree with the finite verb.</td>
        </tr>
        <tr>
          <td><strong>of</strong></td>
          <td><span class="tag-prep">Preposition</span></td>
          <td>Relational operator indicating composition.</td>
          <td>Opens a prepositional container that captures whatever noun follows it.</td>
        </tr>
        <tr>
          <td><strong>senior officers</strong></td>
          <td><span class="tag-obj">Prepositional Object</span></td>
          <td>Plural Noun governed by the preposition 'of'.</td>
          <td><strong>PREPOSITIONAL TRAP:</strong> Locked inside 'of'. A noun acting as an object can never simultaneously serve as a grammatical subject!</td>
        </tr>
        <tr>
          <td><strong>from</strong></td>
          <td><span class="tag-prep">Preposition</span></td>
          <td>Relational operator indicating origin.</td>
          <td>Opens another prepositional container.</td>
        </tr>
        <tr>
          <td><strong>the health department</strong></td>
          <td><span class="tag-obj">Prepositional Object</span></td>
          <td>Noun phrase governed by the preposition 'from'.</td>
          <td>Locked inside 'from'. Cannot be the subject.</td>
        </tr>
        <tr>
          <td><strong>accompanied by</strong></td>
          <td><span class="tag-part">Past Participle Phrase</span></td>
          <td>Non-finite verbal modifier describing 'delegation'.</td>
          <td>Parenthetical modifier ('Baraatis'). Does not affect the number of the subject.</td>
        </tr>
        <tr>
          <td><strong>technical specialists</strong></td>
          <td><span class="tag-obj">Prepositional Object</span></td>
          <td>Plural Noun governed by preposition 'by'.</td>
          <td>Locked inside 'by'. Irrelevant to verb agreement.</td>
        </tr>
        <tr>
          <td><strong>has submitted</strong></td>
          <td><span class="tag-verb">Finite Verb</span></td>
          <td>Present Perfect Tense, Singular.</td>
          <td><strong>MATCHES 'DELEGATION':</strong> Singular Subject demands Singular Verb ('has', not 'have').</td>
        </tr>
        <tr>
          <td><strong>its final report</strong></td>
          <td><span class="tag-obj">Direct Object</span></td>
          <td>Singular possessive pronoun 'its' agreeing with singular neuter 'delegation'.</td>
          <td>Direct object receiving the action of submission.</td>
        </tr>
        <tr>
          <td><strong>on rural healthcare</strong></td>
          <td><span class="tag-prep">Prepositional Phrase</span></td>
          <td>Adverbial modifier of domain.</td>
          <td>Trapped inside 'on'.</td>
        </tr>
        <tr>
          <td><strong>to the cabinet</strong></td>
          <td><span class="tag-prep">Prepositional Phrase</span></td>
          <td>Indirect prepositional object of destination.</td>
          <td>Trapped inside 'to'.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <h3>Technique 2: The "Marriage Contract" of Subject-Verb Agreement</h3>
  <div class="analogy-box">
    <div class="analogy-header">
      <span class="analogy-icon">💍</span>
      <div>
        <div class="analogy-title">The Grammatical Wedding: Groom, Bride &amp; The Intruding Baraatis</div>
        <span style="font-size: 0.85rem; color: #1e40af;">How Aman Vashist Sir dismantles Subject-Verb confusion</span>
      </div>
    </div>
    <p style="font-size: 0.9rem; color: #334155;">
      In an Indian wedding, the sacred vows are strictly between the <strong>Groom (Main Subject)</strong> and the <strong>Bride (Finite Verb)</strong>. The 100 dancing guests standing between them (<em>along with, as well as, accompanied by, in addition to, together with</em>) are just the <strong>Baraatis</strong>! No matter how loud, numerous, or plural the Baraatis are, the Bride's garland goes only to the Groom. If the Groom is singular, the Bride must be singular.
    </p>
    <div style="background: white; border: 1px solid #bfdbfe; border-radius: 6px; padding: 12px; margin-top: 10px; font-size: 0.85rem;">
      <strong>Exam Trap:</strong> <em>"The District Collector, along with twenty executive engineers and fifty police personnel, <strong>have</strong> visited the flood site."</em><br>
      <span style="color: #b91c1c;">INCORRECT:</span> 'have' is seduced by the Baraatis.<br>
      <span style="color: #15803d;">CORRECT:</span> <em>"The District Collector [Groom: Singular], along with... [Baraatis], <strong>has</strong> [Bride: Singular] visited the flood site."</em>
    </div>
  </div>

  <h3>Technique 3: The "3 Doors of Reality" for Conditionals</h3>
  <div class="stepper-4phase">
    <div class="phase-card">
      <div class="phase-number">Door 0</div>
      <div class="phase-title">Universal Truth</div>
      <p style="font-size: 0.85rem; color: var(--text-muted);">If + Present Simple, Present Simple. Scientific certainty.</p>
      <div style="font-size: 0.8rem; background: var(--surface-alt); padding: 8px; border-radius: 4px; margin-top: 8px;">
        <em>"If water reaches 100 degrees Celsius, it boils."</em>
      </div>
    </div>
    <div class="phase-card">
      <div class="phase-number">Door 1</div>
      <div class="phase-title">Open Possibility</div>
      <p style="font-size: 0.85rem; color: var(--text-muted);">If + Present Simple, Future (will/can). Realistic future chance.</p>
      <div style="font-size: 0.8rem; background: var(--surface-alt); padding: 8px; border-radius: 4px; margin-top: 8px;">
        <em>"If the candidate studies the Cadastre maps, he will clear the prelims."</em>
      </div>
    </div>
    <div class="phase-card">
      <div class="phase-number">Door 2</div>
      <div class="phase-title">Pure Fantasy</div>
      <p style="font-size: 0.85rem; color: var(--text-muted);">If + Past Simple, would + Verb. Unreal present or imaginary condition.</p>
      <div style="font-size: 0.8rem; background: var(--surface-alt); padding: 8px; border-radius: 4px; margin-top: 8px;">
        <em>"If I were the Chief Secretary, I would digitize every land record."</em> (Use 'were' for all persons).
      </div>
    </div>
    <div class="phase-card">
      <div class="phase-number">Door 3</div>
      <div class="phase-title">Past Regret</div>
      <p style="font-size: 0.85rem; color: var(--text-muted);">If + Past Perfect, would have + V3. Unchangeable history.</p>
      <div style="font-size: 0.8rem; background: var(--surface-alt); padding: 8px; border-radius: 4px; margin-top: 8px;">
        <em>"If the British had listened to the sepoys, the Revolt of 1857 would not have erupted."</em>
      </div>
    </div>
  </div>

  <h3>Standout English Chapters in Repository</h3>
  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Chapter</th><th>File Location</th><th>Surgical Mechanics</th><th>MPPSC Paper 5 / 6 Relevance</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Primer</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/language/english/book/src/00-primer-sentence-anatomy.html">00-primer-sentence-anatomy.html</a></td>
          <td>Word-by-word surgical parsing, prepositional locks, non-finite modifiers</td>
          <td>Foundation for error detection and sentence construction.</td>
        </tr>
        <tr>
          <td><strong>Grammar</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/language/english/book/src/01-grammar-foundations.html">01-grammar-foundations.html</a></td>
          <td>Subject-Verb agreement marriage contract; tense consistency; subjunctive mood</td>
          <td>Direct correction of high-frequency exam sentences.</td>
        </tr>
        <tr>
          <td><strong>Prepositions</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/language/english/book/src/06-prepositions-phrasal-verbs.html">06-prepositions-phrasal-verbs.html</a></td>
          <td>Spatial vs metaphorical prepositions; phrasal verb root mechanisms</td>
          <td>Fill-in-the-blanks and appropriate preposition usage.</td>
        </tr>
        <tr>
          <td><strong>Correction</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/language/english/book/src/08-sentence-correction.html">08-sentence-correction.html</a></td>
          <td>Misplaced modifiers, squinting modifiers, parallel structure, double negatives</td>
          <td>Standard MPPSC 20-mark sentence correction questions.</td>
        </tr>
        <tr>
          <td><strong>Composition</strong></td>
          <td><a href="file:///f:/Code by Akshat/mppsc/language/english/book/src/10-composition-translation.html">10-composition-translation.html</a></td>
          <td>Official administrative passive register; precis one-third rule; Hindi-to-English translation</td>
          <td>Mains 35-mark Hindi-English translation and administrative drafting.</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 5: GEOGRAPHY & ENVIRONMENT -->
<!-- =================================================================== -->
<section id="geography" class="content-section">
  <h2>Volume 5: Geography &amp; Environment of India &amp; MP</h2>
  <p>Geography is the physical stage upon which history, economy, and politics play out. It must be taught through atmospheric engines, geomorphological fault lines, and ecological ecosystems.</p>

  <div class="manifesto-banner">
    <div class="manifesto-title">🌍 Geography Teaching Engine: Atmospheric Engines &amp; River Rift Profiles</div>
    <p>From the thermal engine of the Tibetan Plateau powering the Indian Monsoon to the Narmada Rift Valley and Chambal Badlands, geography is presented as an interconnected spatial science.</p>
  </div>

  <h3>Technique 1: The Indian Monsoon Atmospheric Engine</h3>
  <div class="stepper-4phase">
    <div class="phase-card">
      <div class="phase-number">Engine 01</div>
      <div class="phase-title">Tibetan Thermal Pump</div>
      <p style="font-size: 0.85rem; color: var(--text-muted);">Summer insolation heats the Tibetan Plateau (4,500m elevation), transforming it into an enormous elevated heat engine.</p>
      <div style="font-size: 0.8rem; background: var(--surface-alt); padding: 8px; border-radius: 4px; margin-top: 8px;">
        Rising air diverges aloft, forming the <strong>Tropical Easterly Jet (TEJ)</strong> at 150 hPa, which anchors the low pressure over northern India.
      </div>
    </div>
    <div class="phase-card">
      <div class="phase-number">Engine 02</div>
      <div class="phase-title">Mascarene High Pressure</div>
      <p style="font-size: 0.85rem; color: var(--text-muted);">Subtropical high pressure cell builds east of Madagascar in the southern Indian Ocean.</p>
      <div style="font-size: 0.8rem; background: var(--surface-alt); padding: 8px; border-radius: 4px; margin-top: 8px;">
        Acts as the primary moisture accumulator, propelling southeast trade winds toward the equator.
      </div>
    </div>
    <div class="phase-card">
      <div class="phase-number">Engine 03</div>
      <div class="phase-title">Somali Low-Level Jet</div>
      <p style="font-size: 0.85rem; color: var(--text-muted);">Cross-equatorial flow channeled along the East African highlands (Findlater Jet).</p>
      <div style="font-size: 0.8rem; background: var(--surface-alt); padding: 8px; border-radius: 4px; margin-top: 8px;">
        Coriolis deflection turns winds northeastward across the warm Arabian Sea, charging them with moisture before striking the Western Ghats.
      </div>
    </div>
    <div class="phase-card">
      <div class="phase-number">Engine 04</div>
      <div class="phase-title">ITCZ Monsoon Trough</div>
      <p style="font-size: 0.85rem; color: var(--text-muted);">Inter-Tropical Convergence Zone shifts northward over the Indo-Gangetic plain.</p>
      <div style="font-size: 0.8rem; background: var(--surface-alt); padding: 8px; border-radius: 4px; margin-top: 8px;">
        Bifurcates monsoon into Arabian Sea branch and Bay of Bengal branch, determining rainfall across MP's agro-climatic zones.
      </div>
    </div>
  </div>

  <h3>Technique 2: Physical Physiography of Madhya Pradesh</h3>
  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Physiographic Division</th><th>Geological Structure</th><th>Soil &amp; Drainage</th><th>Economic &amp; Agricultural Significance</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Malwa Plateau</strong></td>
          <td>Cretaceous Deccan Trap basaltic lava flows.</td>
          <td>Deep Black Cotton soil (Regur). Drained by Chambal, Kali Sindh, Parbati, Shipra.</td>
          <td>Highest agricultural prosperity; soybean, wheat (Sharbati), cotton; industrial hub (Indore, Pithampur).</td>
        </tr>
        <tr>
          <td><strong>Narmada-Son Valley</strong></td>
          <td>Linear structural rift valley / graben between Vindhyan and Satpura horsts.</td>
          <td>Alluvial clay deposits along narrow floodplain; westward flow into Gulf of Khambhat.</td>
          <td>Deepest structural depression in MP; hydro-power, marble rocks at Bhedaghat; fertile wheat belt.</td>
        </tr>
        <tr>
          <td><strong>Satpura-Maikal Range</strong></td>
          <td>Complex Horst mountain system; Rajpipla, Mahadeo (Dhupgarh 1,350m), Maikal.</td>
          <td>Laterite and shallow red-yellow soils; source of Narmada, Tapi, Wainganga, Johila.</td>
          <td>Rich coal reserves (Pench-Kanhan), manganese (Balaghat), teak forests, Gond-Baiga tribal home.</td>
        </tr>
        <tr>
          <td><strong>Central India Plateau (Gird)</strong></td>
          <td>Vindhyan sandstones and ancient alluvial cover.</td>
          <td>Alluvial and sandy loam; Chambal river basin.</td>
          <td>Severe <strong>Gully Erosion</strong> creating badlands/ravines (Bhind, Morena); mustard bowl of MP.</td>
        </tr>
        <tr>
          <td><strong>Bundelkhand Plateau</strong></td>
          <td>Archaean granite and gneiss ('Bundelkhand Gneiss').</td>
          <td>Coarse mixed red and black soils (Raakar, Parua); Betwa, Dhasan, Ken rivers.</td>
          <td>Drought-prone semi-arid tract; pulses and oilseeds; historic stone architecture (Khajuraho, Orchha).</td>
        </tr>
        <tr>
          <td><strong>Baghelkhand (Vindhyan Scarp)</strong></td>
          <td>Gondwana formation with coal measures; Son river basin.</td>
          <td>Red-yellow soils; Singrauli energy capital; drained by Son, Rihand, Gopad.</td>
          <td>Singrauli super thermal power hub; thickest coal seam in India; bauxite and limestone reserves.</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 6: MP GK & TRIBAL HERITAGE -->
<!-- =================================================================== -->
<section id="mp-gk" class="content-section">
  <h2>Volume 6: MP GK, Tribal Culture &amp; Heritage</h2>
  <p>Madhya Pradesh is the tribal heart of India, home to over 1.53 crore tribal citizens (21.1% of state population). Tribal history is not marginal folklore: it is a heroic saga of freedom fighters, sacred ecological harmony, and vibrant art forms.</p>

  <div class="manifesto-banner">
    <div class="manifesto-title">🏹 Tribal Vanguard: Tantia Bhil's Whistling Bamboo &amp; The Sacred Mahua</div>
    <p>From the guerrilla ravines of the Satpuras to the immortal sacrifice of Shankar Shah and the living tradition of Pithora art, tribal history is celebrated with scholarly dignity and cultural immersion.</p>
  </div>

  <div class="visual-plate-card">
    <img src="../../image repo/h26-tribal-assembly-mahua-tree.jpg" alt="Tribal Assembly under Mahua Tree" onerror="this.src='/image repo/h26-tribal-assembly-mahua-tree.jpg'">
    <div class="visual-plate-caption">
      <strong>Janjatiya Assembly:</strong> Subaltern councils under the sacred Mahua tree. Decision-making among Gond, Bhil, and Baiga communities operated on democratic communal consensus, later mobilizing entire regions against British forestry laws.
    </div>
  </div>

  <h3>Technique 1: Subaltern Freedom Vanguard Chronicles</h3>
  <div class="storyboard-grid">
    <div class="story-panel">
      <div class="story-panel-header">Tantia Bhil ('Indian Robin Hood')</div>
      <div class="story-panel-caption">
        <span class="story-tactical-tag">Nimar &amp; Satpura Range (1878-1889)</span>
        <p><strong>The Whistling Bamboo Network:</strong> Tantia Bhil waged a 12-year guerrilla war against British police and moneylenders across Khandwa, Khargone, and Hoshangabad. His scouts used acoustic bird whistles and bamboo resonance to transmit British troop movements across 20-mile forest valleys in minutes.</p>
        <p style="font-size: 0.82rem; color: var(--text-muted);"><strong>Legacy:</strong> Robbed colonial mail trains and treasuries to distribute grain and gold to starving tribal families; executed at Jabalpur on 4 December 1889. Patalpani railway station renamed in his honor.</p>
      </div>
    </div>
    <div class="story-panel">
      <div class="story-panel-header">Bhima Nayak ('Hero of Dhababaoli')</div>
      <div class="story-panel-caption">
        <span class="story-tactical-tag">Barwani &amp; West Nimar (1857)</span>
        <p><strong>The Ambapani Ambush (1858):</strong> Bhima Nayak mobilized 10,000 Bhil warriors during the 1857 Revolt, completely severing British transit between Bombay and Agra. He joined forces with Tatya Tope during Tope's crossing of the Narmada.</p>
        <p style="font-size: 0.82rem; color: var(--text-muted);"><strong>Sacrifice:</strong> Captured through betrayal in 1867; deported to the cellular jail in the Andaman Islands where he died in incarceration in 1876.</p>
      </div>
    </div>
    <div class="story-panel">
      <div class="story-panel-header">Baiga &amp; Sahariya PVTG Resilience</div>
      <div class="story-panel-caption">
        <span class="story-tactical-tag">Special Vulnerable Tribes of MP</span>
        <p><strong>Ecological Custodians:</strong> The 3 Particularly Vulnerable Tribal Groups (PVTGs) of MP: Baiga (Mandla/Dindori, practitioners of sacred <em>Bewar</em> shifting cultivation), Bharia (Patalkot depression), and Sahariya (Chambal/Gwalior).</p>
        <p style="font-size: 0.82rem; color: var(--text-muted);"><strong>Living Heritage:</strong> Pithora sacred ritual wall paintings created by Bhil Rathwa artists (honored by Padma Shri Bhuri Bai and Pema Fatya); Karma, Saila, and Dadariya dances.</p>
      </div>
    </div>
  </div>

  <h3>UNESCO World Heritage Sites of MP</h3>
  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Heritage Site</th><th>District &amp; Location</th><th>Year Inscribed</th><th>Architectural &amp; Historical Significance</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Khajuraho Group of Monuments</strong></td>
          <td>Chhatarpur District</td>
          <td>1986</td>
          <td>Nagara style temple architecture built by Chandela Dynasty (950-1050 AD); Kandariya Mahadeva Temple; erotic sculpture expressing Dharma, Artha, Kama, Moksha harmony.</td>
        </tr>
        <tr>
          <td><strong>Buddhist Monuments at Sanchi</strong></td>
          <td>Raisen District</td>
          <td>1989</td>
          <td>Oldest stone structure in India; commissioned by Emperor Ashoka (3rd century BC); Great Stupa, Ashokan pillar, exquisitely carved Torana gateways depicting Jataka tales.</td>
        </tr>
        <tr>
          <td><strong>Rock Shelters of Bhimbetka</strong></td>
          <td>Raisen District (Vindhyan foothills)</td>
          <td>2003</td>
          <td>750+ rock shelters spanning Paleolithic, Mesolithic, and Chalcolithic eras; discovered by Dr. V.S. Wakankar (1957); prehistoric rock paintings depicting hunting, dancing, and communal life.</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>

<!-- =================================================================== -->
<!-- TAB 7: MASTER BLUEPRINT & SWARM -->
<!-- =================================================================== -->
<section id="blueprint" class="content-section">
  <h2>7. Master Improvement Blueprint &amp; Multi-Agent Swarm Status</h2>
  <p>To eliminate superficial checklist-clearing, all AI agents operate under unified pedagogical standards with verified data and clickable book chapters.</p>

  <div class="manifesto-banner">
    <div class="manifesto-title">⚡ Multi-Agent Swarm Status Check &amp; Artifact Audit</div>
    <p>Audit of deliverables submitted by Auditor 3, Central Researcher, and the active swarm branches.</p>
  </div>

  <h3>Auditor 3 &amp; Central Researcher Deliverables Audit</h3>
  <div class="table-responsive">
    <table>
      <thead>
        <tr><th>Agent</th><th>Commit / Branch</th><th>Artifact Produced</th><th>Audit Status &amp; Integration</th></tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Auditor 3</strong><br>(Modern &amp; MP History)</td>
          <td><code>c3dbce5</code><br><code>arena/74dbb66f-mp</code></td>
          <td>
            1. <code>history/work/MODERN-HISTORY-BOOK-DESIGN-BRIEF-01.md</code><br>
            2. <code>history/work/MP-HISTORY-RESOURCE-INVENTORY-AND-GAP-ANALYSIS-01.md</code><br>
            3. <code>history/book/layout-modern-history-concept.html</code><br>
            4. Deepened H16, H17, H25 with treaties &amp; 1857 leadership matrix.
          </td>
          <td><span class="status-pill pass">Merged Cleanly</span><br>Integrated into master branch in commit <code>799c3dd</code>. Concept layout and treaties verified.</td>
        </tr>
        <tr>
          <td><strong>Central Researcher</strong><br>(Data &amp; Fact Engine)</td>
          <td><code>a74b46c</code><br><code>arena/457a4487-mp</code></td>
          <td>
            1. <code>book/audit/CENTRAL-RESEARCHER-FINDINGS-RETURN-01.md</code><br>
            2. Primary gazettes: 16th FC S.O. 5533(E), Ladli Behna Jan 2025 order, Bhavantar Bhugtan memo, 1991 RBI gold operations, 1857 Jabalpur execution date (18 Sept 1857).
          </td>
          <td><span class="status-pill review">Action Required</span><br>Committed locally on Researcher session as <code>a74b46c</code>. <strong>Researcher must run <code>git push origin arena/457a4487-mp</code></strong> so it can be fetched. Data already incorporated by Antigravity.</td>
        </tr>
        <tr>
          <td><strong>Auditor 1</strong><br>(Medieval Specialist)</td>
          <td><code>78e7e42</code><br><code>arena/861081c9-mp</code></td>
          <td>
            1. Forensic scorecard on H09-H15.<br>
            2. Identified Sher Shah Dahsala error, missing Iqta, Nayankara, and syntax malformations.
          </td>
          <td><span class="status-pill pass">Remediated</span><br>All identified findings repaired by Antigravity in H09, H10, H11, H13, and H14. Ready for 95+/100 re-scorecard.</td>
        </tr>
        <tr>
          <td><strong>Auditor 2 &amp; Cline</strong><br>(Economy Displays)</td>
          <td><code>80e1db8</code><br><code>arena/861081c9-mp</code></td>
          <td>
            1. D01 visual twin table semantics repaired (Stage 4 bread input relabeled None/Final).<br>
            2. Structural expansion of D13-D23 within valid station tags.
          </td>
          <td><span class="status-pill planned">In Progress</span><br>Expanding D13-D23 to 4,000+ words using the 138 transferred Economy PDFs.</td>
        </tr>
      </tbody>
    </table>
  </div>

  <h3>Subject-Specific Recommendations to Make Teaching Even More Captivating</h3>
  <div class="grid two" style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 20px;">
    <div style="background: #f8fafc; border: 1px solid var(--border); border-radius: 8px; padding: 20px;">
      <h4 style="color: #1e3a8a; margin-top: 0;">🏛️ Polity: Recommendations for Elevation</h4>
      <ul style="font-size: 0.88rem; margin-left: 18px; color: #334155;">
        <li><strong>Constituent Assembly Voting Simulations:</strong> Visual interactive seat breakdowns showing how Ambedkar defeated the separate electorate push and won universal adult suffrage (Article 326).</li>
        <li><strong>Executive Emergency Timeline Cards:</strong> Hour-by-hour countdown cards for major national crises (1962 Chinese aggression, 1971 Bangladesh war, 1975 Emergency, 1999 Kargil).</li>
        <li><strong>Governor Discretionary Power Decision Tree:</strong> Flowcharts for Article 356 hung assembly floor tests, Bommai guidelines, and Sarkaria Commission 5-tier recommendation hierarchy.</li>
      </ul>
    </div>
    <div style="background: #f8fafc; border: 1px solid var(--border); border-radius: 8px; padding: 20px;">
      <h4 style="color: #b45309; margin-top: 0;">⚔️ History: Recommendations for Elevation</h4>
      <ul style="font-size: 0.88rem; margin-left: 18px; color: #334155;">
        <li><strong>Topographical Battle Maps:</strong> Static SVG vector maps showing contour lines, river obstacles, and deployment flanking maneuvers for Panipat, Talikota, and Wadgaon.</li>
        <li><strong>3-Panel Graphic Storyboards for Ancient Pivots:</strong> Chanakya poisoning Dhanananda's ministers; Ashoka's remorse after the Kalinga war (Rock Edict XIII).</li>
        <li><strong>MP Rebel Lineage Trees:</strong> Illustrated family trees of Gond rulers of Garha-Mandla, Bundela chiefs of Orchha, and Holkar-Scindia treaty relationships.</li>
      </ul>
    </div>
    <div style="background: #f8fafc; border: 1px solid var(--border); border-radius: 8px; padding: 20px;">
      <h4 style="color: #15803d; margin-top: 0;">📈 Economy: Recommendations for Elevation</h4>
      <ul style="font-size: 0.88rem; margin-left: 18px; color: #334155;">
        <li><strong>Animated-Style Equilibrium SVGs:</strong> Static visual steppers demonstrating how Bhavantar deficiency payments shift supply/demand without physical grain dumping.</li>
        <li><strong>Everyday Village Analogies:</strong> Explaining Repo Rate and Reverse Repo Rate as the village moneylender's locker deposit rates vs borrowing fees.</li>
        <li><strong>MP Fiscal Devolution Sankey Diagrams:</strong> Visual cash waterfall showing 1 rupee entering MP Treasury and how it gets spent on debt service, irrigation, DBT, and establishment costs.</li>
      </ul>
    </div>
    <div style="background: #f8fafc; border: 1px solid var(--border); border-radius: 8px; padding: 20px;">
      <h4 style="color: #6d28d9; margin-top: 0;">✍️ English: Recommendations for Elevation</h4>
      <ul style="font-size: 0.88rem; margin-left: 18px; color: #334155;">
        <li><strong>Interactive Error-Spotting Algorithms:</strong> Flowcharts guiding the student: "Step 1: Locate Finite Verb -> Step 2: Strip away all prepositional phrases -> Step 3: Find True Head Noun -> Step 4: Verify Number &amp; Tense".</li>
        <li><strong>Bilingual Administrative Idiom Bridges:</strong> Deconstructing official government terminology (e.g. <em>Suo Motu</em>, <em>De Jure</em>, <em>Mutatis Mutandis</em>, <em>Ad Interim</em>).</li>
        <li><strong>Mains Translation Sentence Surgery:</strong> Hindi to English surgical mapping showing word-order realignment from SOV (Subject-Object-Verb in Hindi) to SVO (Subject-Verb-Object in English).</li>
      </ul>
    </div>
  </div>
</section>

</div>

<script>
function switchTab(tabId) {
  document.querySelectorAll('.content-section').forEach(sec => sec.classList.remove('active'));
  document.querySelectorAll('nav.tabs button').forEach(btn => btn.classList.remove('active'));
  document.getElementById(tabId).classList.add('active');
  event.target.classList.add('active');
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

output_path = os.path.join("book", "audit", "COMPREHENSIVE-ALL-SUBJECTS-PEDAGOGY-SHOWCASE.html")
os.makedirs(os.path.dirname(output_path), exist_ok=True)

with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Comprehensive All-Subjects Pedagogical Showcase successfully generated at: {output_path}")
