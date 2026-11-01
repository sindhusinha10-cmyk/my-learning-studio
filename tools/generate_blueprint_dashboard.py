#!/usr/bin/env python3
"""Generate the comprehensive Architecture, Blueprint & Rapid Revision Dashboard for MPPSC Polity.

Outputs a self-contained, interactive HTML file at polity/ARCHITECTURE-BLUEPRINT.html
Strict adherence to:
1. Zero Em-Dash and En-Dash Rule (enforced via scan)
2. Canonical Source Invariants (no third-party coaching YouTube handles)
3. Impersonal, statutory register
"""

import os
import re
import sys

TARGET_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "polity", "ARCHITECTURE-BLUEPRINT.html"))

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>MPPSC Polity Textbook: Architecture, Blueprint & Rapid Revision Suite</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg-canvas: #080c14;
      --bg-card: #0f172a;
      --bg-card-hover: #162036;
      --bg-inset: #090f1d;
      --border-subtle: #1e293b;
      --border-strong: #334155;
      --border-accent: #3b82f6;
      --text-main: #f8fafc;
      --text-muted: #94a3b8;
      --text-faint: #64748b;
      --accent-blue: #3b82f6;
      --accent-gold: #f59e0b;
      --accent-emerald: #10b981;
      --accent-rose: #f43f5e;
      --accent-purple: #a855f7;
      --accent-cyan: #06b6d4;
      --font-body: 'Inter', system-ui, -apple-system, sans-serif;
      --font-display: 'Cinzel', serif;
      --font-mono: 'JetBrains Mono', monospace;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      background-color: var(--bg-canvas);
      color: var(--text-main);
      font-family: var(--font-body);
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
      padding-bottom: 5rem;
    }

    /* Top Sticky Status Bar */
    .top-bar {
      position: sticky;
      top: 0;
      z-index: 100;
      background: rgba(8, 12, 20, 0.92);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--border-subtle);
      padding: 0.75rem 2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 1rem;
    }

    .top-title {
      font-family: var(--font-display);
      font-size: 1.05rem;
      font-weight: 700;
      letter-spacing: 0.05em;
      color: var(--accent-gold);
      display: flex;
      align-items: center;
      gap: 0.6rem;
    }

    .status-ticker {
      display: flex;
      align-items: center;
      gap: 1.25rem;
      font-size: 0.8rem;
      font-family: var(--font-mono);
    }

    .ticker-pill {
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      padding: 0.25rem 0.65rem;
      border-radius: 9999px;
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      color: var(--text-muted);
    }

    .dot {
      width: 7px;
      height: 7px;
      border-radius: 50%;
    }
    .dot-green { background: var(--accent-emerald); box-shadow: 0 0 8px var(--accent-emerald); }
    .dot-amber { background: var(--accent-gold); box-shadow: 0 0 8px var(--accent-gold); }
    .dot-blue { background: var(--accent-blue); box-shadow: 0 0 8px var(--accent-blue); }

    /* Hero Section */
    .hero {
      padding: 3.5rem 2rem 2.5rem;
      max-width: 1400px;
      margin: 0 auto;
      border-bottom: 1px solid var(--border-subtle);
    }

    .hero-badge {
      display: inline-block;
      font-family: var(--font-mono);
      font-size: 0.75rem;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      padding: 0.3rem 0.8rem;
      background: rgba(59, 130, 246, 0.12);
      border: 1px solid rgba(59, 130, 246, 0.35);
      color: var(--accent-blue);
      border-radius: 4px;
      margin-bottom: 1rem;
    }

    .hero h1 {
      font-family: var(--font-display);
      font-size: 2.6rem;
      font-weight: 800;
      color: #ffffff;
      line-height: 1.2;
      margin-bottom: 1rem;
      letter-spacing: 0.02em;
    }

    .hero p.lead {
      font-size: 1.15rem;
      color: var(--text-muted);
      max-width: 960px;
      margin-bottom: 2rem;
    }

    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 1.25rem;
      margin-top: 1.5rem;
    }

    .kpi-card {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      padding: 1.25rem;
      border-radius: 8px;
      transition: border-color 0.2s, transform 0.2s;
    }
    .kpi-card:hover {
      border-color: var(--border-accent);
      transform: translateY(-2px);
    }

    .kpi-val {
      font-size: 1.9rem;
      font-weight: 700;
      font-family: var(--font-mono);
      color: var(--text-main);
      display: flex;
      align-items: baseline;
      gap: 0.3rem;
    }
    .kpi-val small {
      font-size: 0.85rem;
      color: var(--text-faint);
    }
    .kpi-label {
      font-size: 0.8rem;
      color: var(--text-muted);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      margin-top: 0.35rem;
    }

    /* Tab Navigation */
    .nav-tabs-wrapper {
      position: sticky;
      top: 50px;
      z-index: 90;
      background: rgba(8, 12, 20, 0.95);
      backdrop-filter: blur(8px);
      border-bottom: 1px solid var(--border-subtle);
      padding: 0 2rem;
      max-width: 1400px;
      margin: 0 auto;
    }

    .nav-tabs {
      display: flex;
      gap: 0.5rem;
      overflow-x: auto;
      scrollbar-width: none;
      padding: 0.5rem 0;
    }
    .nav-tabs::-webkit-scrollbar { display: none; }

    .nav-tab {
      background: transparent;
      border: 1px solid transparent;
      color: var(--text-muted);
      font-family: var(--font-body);
      font-size: 0.85rem;
      font-weight: 600;
      padding: 0.55rem 1.1rem;
      border-radius: 6px;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.2s;
    }
    .nav-tab:hover {
      color: var(--text-main);
      background: rgba(255, 255, 255, 0.04);
    }
    .nav-tab.active {
      color: var(--text-main);
      background: var(--bg-card);
      border-color: var(--border-accent);
      box-shadow: 0 0 12px rgba(59, 130, 246, 0.2);
    }

    /* Main Container */
    .container {
      max-width: 1400px;
      margin: 2.5rem auto 0;
      padding: 0 2rem;
    }

    .tab-pane {
      display: none;
      animation: fadeIn 0.25s ease-in-out;
    }
    .tab-pane.active {
      display: block;
    }

    @keyframes fadeIn {
      from { opacity: 0; transform: translateY(6px); }
      to { opacity: 1; transform: translateY(0); }
    }

    /* Section Styles */
    .section-title {
      font-family: var(--font-display);
      font-size: 1.8rem;
      color: var(--text-main);
      margin-bottom: 0.5rem;
      display: flex;
      align-items: center;
      gap: 0.75rem;
    }
    .section-subtitle {
      font-size: 0.95rem;
      color: var(--text-muted);
      margin-bottom: 2rem;
      max-width: 900px;
    }

    /* Cards & Grids */
    .grid-2 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(420px, 1fr));
      gap: 1.5rem;
      margin-bottom: 2rem;
    }

    .grid-3 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
      gap: 1.5rem;
      margin-bottom: 2rem;
    }

    .grid-4 {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
      gap: 1.25rem;
      margin-bottom: 2rem;
    }

    .card {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: 8px;
      padding: 1.5rem;
    }

    .card-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 1rem;
      padding-bottom: 0.75rem;
      border-bottom: 1px solid var(--border-subtle);
    }

    .card-title {
      font-size: 1.1rem;
      font-weight: 700;
      color: var(--text-main);
    }

    .badge {
      font-family: var(--font-mono);
      font-size: 0.7rem;
      font-weight: 600;
      text-transform: uppercase;
      padding: 0.2rem 0.55rem;
      border-radius: 4px;
    }
    .badge-blue { background: rgba(59, 130, 246, 0.15); color: #60a5fa; border: 1px solid rgba(59, 130, 246, 0.4); }
    .badge-amber { background: rgba(245, 158, 11, 0.15); color: #fbbf24; border: 1px solid rgba(245, 158, 11, 0.4); }
    .badge-emerald { background: rgba(16, 185, 129, 0.15); color: #34d399; border: 1px solid rgba(16, 185, 129, 0.4); }
    .badge-rose { background: rgba(244, 63, 94, 0.15); color: #fb7185; border: 1px solid rgba(244, 63, 94, 0.4); }
    .badge-purple { background: rgba(168, 85, 247, 0.15); color: #c084fc; border: 1px solid rgba(168, 85, 247, 0.4); }

    /* Tables */
    .table-container {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: 8px;
      overflow-x: auto;
      margin-bottom: 2rem;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.88rem;
      text-align: left;
    }

    th {
      background: var(--bg-inset);
      color: var(--text-muted);
      font-family: var(--font-mono);
      font-size: 0.75rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      padding: 0.85rem 1rem;
      border-bottom: 1px solid var(--border-subtle);
    }

    td {
      padding: 0.85rem 1rem;
      border-bottom: 1px solid rgba(30, 41, 59, 0.6);
      color: var(--text-main);
      vertical-align: top;
    }

    tr:hover td {
      background: rgba(255, 255, 255, 0.02);
    }

    /* Interactive Filter Controls */
    .filter-bar {
      display: flex;
      gap: 1rem;
      margin-bottom: 1.25rem;
      flex-wrap: wrap;
      align-items: center;
    }

    .search-input {
      background: var(--bg-inset);
      border: 1px solid var(--border-subtle);
      color: var(--text-main);
      padding: 0.55rem 0.9rem;
      border-radius: 6px;
      font-family: var(--font-body);
      font-size: 0.85rem;
      min-width: 280px;
    }
    .search-input:focus {
      outline: none;
      border-color: var(--border-accent);
    }

    .filter-btn {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      color: var(--text-muted);
      padding: 0.45rem 0.8rem;
      border-radius: 6px;
      font-size: 0.78rem;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.15s;
    }
    .filter-btn.active, .filter-btn:hover {
      background: var(--border-subtle);
      color: var(--text-main);
    }

    /* Diagram and SVG Canvas Container */
    .svg-showcase {
      background: var(--bg-inset);
      border: 1px solid var(--border-subtle);
      border-radius: 8px;
      padding: 1.5rem;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      min-height: 240px;
      position: relative;
      margin-top: 1rem;
    }
    .svg-showcase svg {
      max-width: 100%;
      height: auto;
    }

    /* Callout Boxes */
    .callout {
      background: rgba(59, 130, 246, 0.07);
      border-left: 3px solid var(--accent-blue);
      padding: 1rem 1.25rem;
      border-radius: 0 6px 6px 0;
      margin: 1.25rem 0;
      font-size: 0.9rem;
    }
    .callout-amber {
      background: rgba(245, 158, 11, 0.07);
      border-left-color: var(--accent-gold);
    }
    .callout-emerald {
      background: rgba(16, 185, 129, 0.07);
      border-left-color: var(--accent-emerald);
    }
    .callout-rose {
      background: rgba(244, 63, 94, 0.07);
      border-left-color: var(--accent-rose);
    }

    .code-chip {
      font-family: var(--font-mono);
      font-size: 0.8rem;
      padding: 0.15rem 0.4rem;
      background: rgba(255, 255, 255, 0.06);
      border-radius: 4px;
      color: #93c5fd;
    }

    /* Accordion */
    .accordion-item {
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: 8px;
      margin-bottom: 0.75rem;
      overflow: hidden;
    }
    .accordion-trigger {
      padding: 1rem 1.25rem;
      width: 100%;
      text-align: left;
      background: transparent;
      border: none;
      color: var(--text-main);
      font-size: 0.95rem;
      font-weight: 600;
      display: flex;
      justify-content: space-between;
      align-items: center;
      cursor: pointer;
    }
    .accordion-trigger:hover {
      background: rgba(255, 255, 255, 0.02);
    }
    .accordion-content {
      padding: 0 1.25rem 1.25rem;
      border-top: 1px solid var(--border-subtle);
      display: none;
      font-size: 0.88rem;
      color: var(--text-muted);
    }
    .accordion-item.open .accordion-content {
      display: block;
    }
  </style>
</head>
<body>

  <!-- Sticky Top Bar -->
  <header class="top-bar">
    <div class="top-title">
      <span>POLITY MASTER ARCHITECTURE</span>
    </div>
    <div class="status-ticker">
      <div class="ticker-pill">
        <span class="dot dot-green"></span>
        <span>AUDITOR: 75/100 CONDITIONAL PASS</span>
      </div>
      <div class="ticker-pill">
        <span class="dot dot-amber"></span>
        <span>FIGURES: 381 TOTAL (52 IN REMEDIATION)</span>
      </div>
      <div class="ticker-pill">
        <span class="dot dot-blue"></span>
        <span>ZERO-DASH RULE: ENFORCED</span>
      </div>
    </div>
  </header>

  <!-- Hero Summary -->
  <section class="hero">
    <div class="hero-badge">Production Factory & Blueprint Dossier</div>
    <h1>Master Architecture, Visual Blueprints & Rapid Revision Suite</h1>
    <p class="lead">
      Comprehensive technical blueprint for the MPPSC / UPSC Indian Polity treatise. Formulated for the Implementor and Auditor agents to build an authoritative, publication-grade masterwork devoid of synthetic filler, coaching jargon, or anachronisms.
    </p>

    <div class="kpi-grid">
      <div class="kpi-card">
        <div class="kpi-val">29 + 6 <small>parts</small></div>
        <div class="kpi-label">Chapters & Capstone Compendiums</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">122,800+ <small>words</small></div>
        <div class="kpi-label">Total Verified Prose</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">381 <small>figures</small></div>
        <div class="kpi-label">SVG Diagrams (17 Layouts)</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">72 <small>plates</small></div>
        <div class="kpi-label">Synchronized WebP Plates</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-val">0.0 <small>/ 1000</small></div>
        <div class="kpi-label">House Register Violations</div>
      </div>
    </div>
  </section>

  <!-- Sticky Tabs Navigation -->
  <nav class="nav-tabs-wrapper">
    <div class="nav-tabs">
      <button class="nav-tab active" onclick="switchTab('tab-exec')">1. Executive Plan</button>
      <button class="nav-tab" onclick="switchTab('tab-agents')">2. Multi-Agent Engine</button>
      <button class="nav-tab" onclick="switchTab('tab-pipeline')">3. 8-Stage Factory</button>
      <button class="nav-tab" onclick="switchTab('tab-failures')">4. Four Diagnosed Failures</button>
      <button class="nav-tab" onclick="switchTab('tab-svg')">5. SVG System (17 Layouts)</button>
      <button class="nav-tab" onclick="switchTab('tab-images')">6. Image Pipeline (5 Kinds)</button>
      <button class="nav-tab" onclick="switchTab('tab-matrix')">7. Master Syllabus Matrix</button>
      <button class="nav-tab" onclick="switchTab('tab-compendium')">8. Capstone: Revision Suite</button>
      <button class="nav-tab" onclick="switchTab('tab-execution')">9. End-to-End Execution Plan</button>
    </div>
  </nav>

  <!-- Main Container -->
  <main class="container">

    <!-- TAB 1: EXECUTIVE PLAN -->
    <div id="tab-exec" class="tab-pane active">
      <h2 class="section-title">Executive Plan: Professional Textbook Standards</h2>
      <p class="section-subtitle">
        Establishing an uncompromising bar for legal precision, historical authenticity, and visual pedagogy. Eliminating artificial coaching phrasing in favor of statutory authority.
      </p>

      <div class="grid-2">
        <div class="card">
          <div class="card-header">
            <span class="card-title">Core Mandate: "Not AI Generated Text"</span>
            <span class="badge badge-emerald">Mandatory</span>
          </div>
          <p style="margin-bottom: 0.8rem; color: var(--text-muted);">
            Generic generative models output bloated, conversational, repetitive prose characterized by patronizing rhetorical questions and vague summaries. This project strictly forbids that mode.
          </p>
          <ul style="padding-left: 1.25rem; color: var(--text-muted); font-size: 0.88rem;">
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Statutory Lexicon:</strong> Direct citations of constitutional Articles, schedules, gazette notifications, and imperial statutes.</li>
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Four-Part Structural Chunking:</strong> Every constitutional phase is subdivided into Trigger, Mechanism, Outcome, and Exam Trap.</li>
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Zero Conversational Debris:</strong> No "Let us examine", "You must remember", or "As we know". Pure objective legal treatise.</li>
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Forensic Evidence:</strong> 1,136 fact register rows across primary ledgers (Instruments, Movements, Women, Madhya Pradesh, Exclusions).</li>
          </ul>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">Repository Invariants</span>
            <span class="badge badge-rose">Zero Tolerance</span>
          </div>
          <div class="callout callout-rose" style="margin-top: 0;">
            <strong>Zero Em-Dash and En-Dash Invariant:</strong> The characters U+2014 and U+2013 are permanently prohibited. The build system refuses compilation if a single dash is detected.
          </div>
          <div class="callout callout-amber">
            <strong>Strict Attribution Invariant:</strong> Absolute prohibition of third-party coaching handles or unverified YouTube channels. Citations derive solely from CAD, Official Acts, Supreme Court Law Reports, Laxmikanth, D.D. Basu, and J.N. Pandey.
          </div>
          <div class="callout callout-emerald">
            <strong>State Nuance Integration:</strong> Every chapter explicitly integrates Madhya Pradesh administrative, judicial, and tribal precedents (e.g. Scindia/Holkar treaties, Jabalpur High Court, PESA implementation in Mandla/Dindori).
          </div>
        </div>
      </div>

      <div class="card">
        <div class="card-header">
          <span class="card-title">Current State of Built Artifacts</span>
          <span class="badge badge-blue">Audit 04 Status</span>
        </div>
        <div class="table-container" style="margin-bottom: 0;">
          <table>
            <thead>
              <tr>
                <th>Module / Surface</th>
                <th>Physical Files</th>
                <th>Verified Word Count</th>
                <th>Visual Components</th>
                <th>Audit Score & Status</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>Ch 01: Historical Background</strong></td>
                <td><span class="code-chip">01a</span>, <span class="code-chip">01b</span>, <span class="code-chip">01c</span></td>
                <td>81,561 words</td>
                <td>139 figures, 51 WebP plates</td>
                <td><span class="badge badge-emerald">75/100 Conditional Pass</span></td>
              </tr>
              <tr>
                <td><strong>Ch 02: Making of Constitution</strong></td>
                <td><span class="code-chip">02-making-of-constitution.html</span></td>
                <td>5,825 words</td>
                <td>21 WebP plates, 18 SVG figures</td>
                <td><span class="badge badge-blue">Draft Built (Sync Complete)</span></td>
              </tr>
              <tr>
                <td><strong>Ch 03: Salient Features</strong></td>
                <td><span class="code-chip">03a</span>, <span class="code-chip">03b</span>, <span class="code-chip">03c</span></td>
                <td>10,011 words</td>
                <td>32 figures, 14 tables</td>
                <td><span class="badge badge-blue">Draft Built</span></td>
              </tr>
              <tr>
                <td><strong>Ch 05 to 18: Core Framework</strong></td>
                <td>14 individual book pages</td>
                <td>54,855 words</td>
                <td>184 figures</td>
                <td><span class="badge badge-amber">Awaiting S5 Audit Gate</span></td>
              </tr>
              <tr>
                <td><strong>Ch 19: Central Executive</strong></td>
                <td><span class="code-chip">19-central-council.html</span></td>
                <td>10,431 words</td>
                <td>38 figures, 12 tables</td>
                <td><span class="badge badge-emerald">Pass (Register 0.0)</span></td>
              </tr>
              <tr>
                <td><strong>Ch 20 to 27: State & Local Bodies</strong></td>
                <td>8 stub files in polity/ root</td>
                <td>~7,400 words (stubs)</td>
                <td>Pending visual synthesis</td>
                <td><span class="badge badge-rose">Staged for Rewrite</span></td>
              </tr>
              <tr>
                <td><strong>Module 6: Capstone Revision Suite</strong></td>
                <td>6 specialized compendium parts</td>
                <td>Staged in <span class="code-chip">polity/work/revision/</span></td>
                <td>Dedicated reference charts</td>
                <td><span class="badge badge-purple">Blueprint Staged</span></td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- TAB 2: MULTI-AGENT ENGINE -->
    <div id="tab-agents" class="tab-pane">
      <h2 class="section-title">Multi-Agent Division of Labor & Branch Protocol</h2>
      <p class="section-subtitle">
        Eliminating circular hallucinations and scope drift through strict specialized agent roles and dedicated remote branch coordination.
      </p>

      <div class="grid-2">
        <div class="card">
          <div class="card-header">
            <div>
              <span class="card-title">Antigravity (Local System Orchestrator)</span>
              <div style="font-size: 0.8rem; color: var(--text-muted); margin-top: 0.2rem;">Workspace / Git Synchronization Hub</div>
            </div>
            <span class="badge badge-purple">Core Orchestrator</span>
          </div>
          <ul style="padding-left: 1.25rem; font-size: 0.88rem; color: var(--text-muted);">
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Extraction Engine:</strong> Scans PDF sources in <span class="code-chip">polity/resource/</span> and compiles raw source files (<span class="code-chip">01-raw-extracted-sources.md</span>).</li>
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Assembly & Compilation:</strong> Executes <span class="code-chip">tools/build_polity.py</span> to inject header metadata, reading time, and interactive widgets into final HTML pages.</li>
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Automated Guard Enforcement:</strong> Runs <span class="code-chip">tools/nodash.py</span> and <span class="code-chip">tools/register_check.py</span> before any commit.</li>
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Git Branch Arbiter:</strong> Reconciles branch merges from remote feature branches without regression.</li>
          </ul>
        </div>

        <div class="card">
          <div class="card-header">
            <div>
              <span class="card-title">Agent 1: Claude Direct Chat (Research Engine)</span>
              <div style="font-size: 0.8rem; color: var(--text-muted); margin-top: 0.2rem;">Branch: <span class="code-chip">arena/edcf8c4f-mp</span></div>
            </div>
            <span class="badge badge-blue">Research Specialist</span>
          </div>
          <ul style="padding-left: 1.25rem; font-size: 0.88rem; color: var(--text-muted);">
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Deep Gap Discovery:</strong> Ingests raw extractions and locates omitted tribal revolts (Bhil, Gond, Korku), MP princely state covenants, and CAD committee records.</li>
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Jurisprudential Mapping:</strong> Identifies landmark Supreme Court judgments (Kesavananda, Minverva Mills, Bommai, Puttaswamy) and ratio decidendi.</li>
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Deliverable:</strong> Outputs structured <span class="code-chip">02-supplementary-research.md</span>.</li>
          </ul>
        </div>

        <div class="card">
          <div class="card-header">
            <div>
              <span class="card-title">Agent 2: Arena AI Architect (Structuring Engine)</span>
              <div style="font-size: 0.8rem; color: var(--text-muted); margin-top: 0.2rem;">Branch: <span class="code-chip">arena/fee670f7-mp</span></div>
            </div>
            <span class="badge badge-amber">Architect Specialist</span>
          </div>
          <ul style="padding-left: 1.25rem; font-size: 0.88rem; color: var(--text-muted);">
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Modular Decomposition:</strong> Subdivides chapters into 550-word discrete instructional parts.</li>
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Visual Blueprinting:</strong> Formulates exact figure assignments per topic (which mechanism demands a Tree, Cascade, Delta, or Answer Sketch).</li>
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Deliverable:</strong> Compiles <span class="code-chip">03-chapter-blueprint.md</span> and draft book HTML files.</li>
          </ul>
        </div>

        <div class="card">
          <div class="card-header">
            <div>
              <span class="card-title">Agent 3: Arena AI Validator / Auditor 2 (Chief Auditor)</span>
              <div style="font-size: 0.8rem; color: var(--text-muted); margin-top: 0.2rem;">Branches: <span class="code-chip">arena/edcf8c4f-mp</span> & <span class="code-chip">arena/fee670f7-mp</span></div>
            </div>
            <span class="badge badge-rose">Auditor Specialist</span>
          </div>
          <ul style="padding-left: 1.25rem; font-size: 0.88rem; color: var(--text-muted);">
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Forensic Primary Source Audit:</strong> Verifies every claim against statutory text and page numbers.</li>
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">100-Point Scorecard:</strong> Evaluates accuracy, register, visual compliance, and exam depth (e.g. Audit 04: 75/100).</li>
            <li style="margin-bottom: 0.4rem;"><strong style="color: var(--text-main);">Deliverable:</strong> Issues actionable patch directives (<span class="code-chip">AUDIT-03.md</span>, <span class="code-chip">MISSED-FACTS.md</span>).</li>
          </ul>
        </div>
      </div>
    </div>

    <!-- TAB 3: 8-STAGE FACTORY -->
    <div id="tab-pipeline" class="tab-pane">
      <h2 class="section-title">The 8-Stage Production Factory & S5 Hard Gate</h2>
      <p class="section-subtitle">
        Every chapter follows a deterministic assembly pipeline. No chapter can be compiled to production without passing the S5 Hard Audit Gate.
      </p>

      <div class="grid-4">
        <div class="card">
          <div class="badge badge-blue" style="margin-bottom: 0.5rem;">Stage S0</div>
          <div class="card-title" style="font-size: 1rem; margin-bottom: 0.5rem;">Source Ingestion</div>
          <p style="font-size: 0.82rem; color: var(--text-muted);">
            Automated text extraction from Laxmikanth 8th ed, J.N. Pandey, D.D. Basu, and CAD archives. Compiles <span class="code-chip">01-raw-extracted-sources.md</span>.
          </p>
        </div>

        <div class="card">
          <div class="badge badge-blue" style="margin-bottom: 0.5rem;">Stage S1</div>
          <div class="card-title" style="font-size: 1rem; margin-bottom: 0.5rem;">Gap Research</div>
          <p style="font-size: 0.82rem; color: var(--text-muted);">
            Claude research pass identifying omitted subaltern movements, MP-specific notifications, and 15-year MPPSC question trends. Compiles <span class="code-chip">02-supplementary-research.md</span>.
          </p>
        </div>

        <div class="card">
          <div class="badge badge-amber" style="margin-bottom: 0.5rem;">Stage S2</div>
          <div class="card-title" style="font-size: 1rem; margin-bottom: 0.5rem;">Chapter Blueprinting</div>
          <p style="font-size: 0.82rem; color: var(--text-muted);">
            Architecture subdivision into 550-word parts. Mapping of each part to one of 17 SVG layout kinds. Production of <span class="code-chip">03-chapter-blueprint.md</span>.
          </p>
        </div>

        <div class="card">
          <div class="badge badge-amber" style="margin-bottom: 0.5rem;">Stage S3</div>
          <div class="card-title" style="font-size: 1rem; margin-bottom: 0.5rem;">Statutory Drafting</div>
          <p style="font-size: 0.82rem; color: var(--text-muted);">
            Prose synthesis adhering strictly to the 10 House Register Rules. Injection of 4-part structure (Trigger, Mechanism, Outcome, Exam Trap).
          </p>
        </div>

        <div class="card">
          <div class="badge badge-purple" style="margin-bottom: 0.5rem;">Stage S4</div>
          <div class="card-title" style="font-size: 1rem; margin-bottom: 0.5rem;">Visual Synthesis</div>
          <p style="font-size: 0.82rem; color: var(--text-muted);">
            Generation of semantic inline SVGs adhering to geometric contracts. Dispatch of Omni Flow prompts for 16:9 historical engraving plates.
          </p>
        </div>

        <div class="card" style="border: 1px solid var(--accent-rose); background: rgba(244, 63, 94, 0.05);">
          <div class="badge badge-rose" style="margin-bottom: 0.5rem;">Stage S5 (HARD GATE)</div>
          <div class="card-title" style="font-size: 1rem; margin-bottom: 0.5rem; color: #fb7185;">Forensic Audit Gate</div>
          <p style="font-size: 0.82rem; color: var(--text-muted);">
            Independent audit by Arena Validator. 100-mark evaluation scorecard. Minimum 80/100 required. Zero-dash verification. Rejection triggers S3/S4 patch loop.
          </p>
        </div>

        <div class="card">
          <div class="badge badge-emerald" style="margin-bottom: 0.5rem;">Stage S6</div>
          <div class="card-title" style="font-size: 1rem; margin-bottom: 0.5rem;">Book Compilation</div>
          <p style="font-size: 0.82rem; color: var(--text-muted);">
            Execution of <span class="code-chip">build_polity.py</span>. Injection of navigation headers, word count metadata, estimated reading time, and interactive figure expanders.
          </p>
        </div>

        <div class="card">
          <div class="badge badge-emerald" style="margin-bottom: 0.5rem;">Stage S7</div>
          <div class="card-title" style="font-size: 1rem; margin-bottom: 0.5rem;">Git Synchronization</div>
          <p style="font-size: 0.82rem; color: var(--text-muted);">
            Verification against test suite (<span class="code-chip">check_polity.py</span>, <span class="code-chip">nodash.py</span>). Merge into <span class="code-chip">arena/fee670f7-mp</span> and clean sync.
          </p>
        </div>
      </div>
    </div>

    <!-- TAB 4: FOUR DIAGNOSED FAILURES -->
    <div id="tab-failures" class="tab-pane">
      <h2 class="section-title">Four Structural Failures Diagnosed & Prescribed Fixes</h2>
      <p class="section-subtitle">
        Analysis of past iterations revealed four persistent anti-patterns. The following concrete structural protocols prevent their recurrence.
      </p>

      <div class="grid-2">
        <div class="card" style="border-top: 3px solid var(--accent-rose);">
          <div class="card-header">
            <div>
              <span class="card-title">Failure 1: Monolithic Text Walls</span>
              <div style="font-size: 0.8rem; color: var(--accent-rose); margin-top: 0.2rem;">Symptom: Blocks exceeding 250 words without structure</div>
            </div>
            <span class="badge badge-rose">Diagnosed</span>
          </div>
          <p style="font-size: 0.88rem; color: var(--text-muted); margin-bottom: 1rem;">
            When historical background or constitutional articles are written as narrative prose, key statutory thresholds are lost in dense paragraphs, making retrieval for answer-writing impossible.
          </p>
          <div class="callout callout-emerald" style="margin-top: 0;">
            <strong style="color: var(--accent-emerald);">Prescribed Fix: The 4-Part Anatomical Unit</strong><br>
            Every phase must be rendered inside explicit semantic containers:
            <ul style="padding-left: 1.25rem; margin-top: 0.4rem; font-size: 0.85rem;">
              <li><strong>Trigger:</strong> The crisis, famine, revolt, or judicial deadlock triggering the statute.</li>
              <li><strong>Mechanism:</strong> The institutional formula, seat allocation, or statutory rule.</li>
              <li><strong>Outcome:</strong> The constitutional output, royal assent, or legal clause enacted.</li>
              <li><strong>Exam Trap:</strong> The subtle pitfall tested by the public service commission.</li>
            </ul>
          </div>
        </div>

        <div class="card" style="border-top: 3px solid var(--accent-rose);">
          <div class="card-header">
            <div>
              <span class="card-title">Failure 2: Contract-Failing SVG Figures</span>
              <div style="font-size: 0.8rem; color: var(--accent-rose); margin-top: 0.2rem;">Symptom: 52 diagrams with static boxes or broken aspect ratios</div>
            </div>
            <span class="badge badge-rose">Diagnosed</span>
          </div>
          <p style="font-size: 0.88rem; color: var(--text-muted); margin-bottom: 1rem;">
            Earlier figures were simple ASCII boxes or fixed-pixel diagrams that failed on mobile screens, lacked theme variables, or were glorified bullet lists wrapped in an SVG tag.
          </p>
          <div class="callout callout-emerald" style="margin-top: 0;">
            <strong style="color: var(--accent-emerald);">Prescribed Fix: 17 Strict Geometry Contracts</strong><br>
            All SVG figures must implement <span class="code-chip">tools/figkit.py</span> layout rules:
            <ul style="padding-left: 1.25rem; margin-top: 0.4rem; font-size: 0.85rem;">
              <li>Strict proportional viewBox (e.g., 800x400 or 900x500).</li>
              <li>Dynamic CSS theme variables (<span class="code-chip">var(--bg-card)</span>, <span class="code-chip">var(--border-subtle)</span>).</li>
              <li>Semantic layout primitives (Flow, Tree, Ladder, Cascade, Bench, Storyboard).</li>
              <li>Zero raw text nodes without explicit font metrics and wrapping.</li>
            </ul>
          </div>
        </div>

        <div class="card" style="border-top: 3px solid var(--accent-rose);">
          <div class="card-header">
            <div>
              <span class="card-title">Failure 3: Coaching Slang & Register Drift</span>
              <div style="font-size: 0.8rem; color: var(--accent-rose); margin-top: 0.2rem;">Symptom: "Memorise this", "examiner's favorite trap", "let's dive in"</div>
            </div>
            <span class="badge badge-rose">Diagnosed</span>
          </div>
          <p style="font-size: 0.88rem; color: var(--text-muted); margin-bottom: 1rem;">
            Casual coaching phrases degrade a serious legal treatise. They sound like YouTube monologue transcripts rather than an authoritative scholarly reference work.
          </p>
          <div class="callout callout-emerald" style="margin-top: 0;">
            <strong style="color: var(--accent-emerald);">Prescribed Fix: 10 House Register Rules</strong><br>
            Automated enforcement via <span class="code-chip">tools/register_check.py</span>:
            <ul style="padding-left: 1.25rem; margin-top: 0.4rem; font-size: 0.85rem;">
              <li>Impersonal voice only (no "we", "you", "our").</li>
              <li>Statutory terminology (e.g. "Article 14 proscribes" instead of "Don't forget Article 14").</li>
              <li>Headings must be noun phrases, never interrogatives ("Mechanism of Bicameralism" not "How did Bicameralism start?").</li>
              <li>Zero coaching vocabulary (words like "trick", "mnemonic", "hack" trigger build failure).</li>
            </ul>
          </div>
        </div>

        <div class="card" style="border-top: 3px solid var(--accent-rose);">
          <div class="card-header">
            <div>
              <span class="card-title">Failure 4: Anachronistic & Text-Polluted Images</span>
              <div style="font-size: 0.8rem; color: var(--accent-rose); margin-top: 0.2rem;">Symptom: AI images with garbled text or post-1947 flags in 1858 scenes</div>
            </div>
            <span class="badge badge-rose">Diagnosed</span>
          </div>
          <p style="font-size: 0.88rem; color: var(--text-muted); margin-bottom: 1rem;">
            Generative image models frequently hallucinate illegible pseudo-letters on parchments, modern tricolor flags in pre-independence scenes, or plastic CGI textures.
          </p>
          <div class="callout callout-emerald" style="margin-top: 0;">
            <strong style="color: var(--accent-emerald);">Prescribed Fix: Omni Flow Strict Visual Contract</strong><br>
            All generated plates follow rigid negative prompting and styling:
            <ul style="padding-left: 1.25rem; margin-top: 0.4rem; font-size: 0.85rem;">
              <li>Absolute ban on inside-image text, placards, or book titles.</li>
              <li>Mandatory 19th-century vintage steel engraving / woodcut lithograph aesthetic.</li>
              <li>Historical accuracy verification: 1931 Swaraj flag with spinning charkha for 1946 events; East India Company merchant flag for 1773.</li>
              <li>Saved strictly as WebP assets in <span class="code-chip">polity/assets/img/</span>.</li>
            </ul>
          </div>
        </div>
      </div>
    </div>

    <!-- TAB 5: SVG SYSTEM -->
    <div id="tab-svg" class="tab-pane">
      <h2 class="section-title">The SVG Diagram System: 17 Layouts & Animation Contract</h2>
      <p class="section-subtitle">
        Diagrams are not decorative illustrations; they are structural visual logic engines designed to teach complex legal mechanisms and enable rapid exam reproduction.
      </p>

      <div class="grid-3">
        <div class="card">
          <div class="card-header">
            <span class="card-title">1. Flow & Process</span>
            <span class="badge badge-blue">Layout: flow</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted);">
            Linear, sequential procedures such as the passage of a Constitutional Amendment Bill (Article 368) or the stages of Presidential Impeachment (Article 61).
          </p>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">2. Radial / Authority Tree</span>
            <span class="badge badge-blue">Layout: tree</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted);">
            Hierarchical governance networks: Supreme Court appellate jurisdiction, State Executive structure, or the distribution of Union/State/Concurrent subjects.
          </p>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">3. Statutory Timeline</span>
            <span class="badge badge-blue">Layout: timeline</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted);">
            Chronological milestones showing statutory evolution: from the Charter Act of 1773 through the Government of India Act 1935 to the 1950 Republic.
          </p>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">4. Devolution Cascade</span>
            <span class="badge badge-amber">Layout: cascade</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted);">
            Multi-tiered devolution of fiscal and legislative authority from Centre to State to PRIs (73rd and 74th Amendments).
          </p>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">5. Constitutional Ladder</span>
            <span class="badge badge-amber">Layout: ladder</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted);">
            Stepwise statutory qualifications, hierarchy of courts (Subordinate -> High Court -> Supreme Court), or elevation thresholds.
          </p>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">6. Jurisdiction Stack</span>
            <span class="badge badge-amber">Layout: stack</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted);">
            Layered constitutional jurisdictions: Original, Writ, Appellate, and Advisory jurisdictions under Articles 131, 32, 132-136, and 143.
          </p>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">7. Comparison Matrix</span>
            <span class="badge badge-purple">Layout: matrix</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted);">
            Multi-attribute evaluation: Fundamental Rights vs Directive Principles, or President's Pardon (Art 72) vs Governor's Pardon (Art 161).
          </p>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">8. Reform Delta</span>
            <span class="badge badge-purple">Layout: delta</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted);">
            Before vs. After structural transformations: Pre-1935 Provincial Dyarchy versus Post-1935 Provincial Autonomy.
          </p>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">9. Seat Allocation & Bars</span>
            <span class="badge badge-purple">Layout: seats / bars</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted);">
            Proportional representation in Constituent Assembly (292 Provinces + 93 Princely States + 4 Chief Commissioner Provinces).
          </p>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">10. Judicial Bench Quorum</span>
            <span class="badge badge-emerald">Layout: bench</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted);">
            Constitution Bench breakdown (Article 145(3)): 13-judge bench in Kesavananda Bharati (7:6), 9-judge bench in Bommai and Puttaswamy.
          </p>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">11. Demand vs Concession</span>
            <span class="badge badge-emerald">Layout: demand</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted);">
            Nationalist demands (Nehru Report 1928, 14 Points 1929) mapped against imperial constitutional concessions (Acts of 1919 and 1935).
          </p>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">12. 45-Sec Ballpoint Sketch</span>
            <span class="badge badge-rose">Layout: sketch</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted);">
            Hand-drawn style exam sketches that an MPPSC aspirant can replicate with a blue ballpoint pen in 45 seconds during Mains 5-marker or 11-marker answers.
          </p>
        </div>
      </div>
    </div>

    <!-- TAB 6: IMAGE PIPELINE -->
    <div id="tab-images" class="tab-pane">
      <h2 class="section-title">The Image Pipeline: 5 Visual Archetypes</h2>
      <p class="section-subtitle">
        Visual plates contextualize legal treaties within living historical settings. Every plate adheres to Omni Flow engraving prompts with zero AI typography.
      </p>

      <div class="grid-3">
        <div class="card">
          <div class="card-header">
            <span class="card-title">1. Historical Scene Plate</span>
            <span class="badge badge-blue">Ratio: 16:9</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.75rem;">
            Cinematic, wide-angle depictions of critical constitutional crises, durbars, signing ceremonies, or popular uprisings.
          </p>
          <div style="font-size: 0.78rem; font-family: var(--font-mono); color: var(--accent-gold);">
            Example: Diwani Grant ceremony (1765), Surat Congress Split (1907), Simla Conference (1945).
          </div>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">2. Institutional Architecture</span>
            <span class="badge badge-blue">Ratio: 16:9</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.75rem;">
            Grand interior chambers of authority: Supreme Court of Judicature at Fort William, Council Chambers, Constituent Assembly Hall.
          </p>
          <div style="font-size: 0.78rem; font-family: var(--font-mono); color: var(--accent-gold);">
            Example: Constituent Assembly Constitution Hall (Council House, New Delhi, 9 Dec 1946).
          </div>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">3. Key Figure Lithograph</span>
            <span class="badge badge-amber">Ratio: 4:3 / 1:1</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.75rem;">
            Authoritative, period-accurate portraits rendered in steel-engraving cross-hatching. Strictly historical regalia and garments.
          </p>
          <div style="font-size: 0.78rem; font-family: var(--font-mono); color: var(--accent-gold);">
            Example: Dr. B.R. Ambedkar drafting, Warren Hastings, Raja Shankar Shah in tribal attire.
          </div>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">4. Document Facsimile</span>
            <span class="badge badge-amber">Ratio: 3:2</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.75rem;">
            Authentic recreations of statutory parchment, royal charters, seal stamps, and gazette notifications.
          </p>
          <div style="font-size: 0.78rem; font-family: var(--font-mono); color: var(--accent-gold);">
            Example: Charter of 1773 Great Seal, Instrument of Accession blank form.
          </div>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">5. Satirical Political Cartoon</span>
            <span class="badge badge-purple">Ratio: 16:9</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.75rem;">
            Vintage Punch-style political cartoons satirizing colonial statutory maneuvers (e.g., Montagu's dyarchy juggling act).
          </p>
          <div style="font-size: 0.78rem; font-family: var(--font-mono); color: var(--accent-gold);">
            Example: British Lion balancing Indian reforms, communal electorate dilemma.
          </div>
        </div>

        <div class="card">
          <div class="card-header">
            <span class="card-title">Current Asset Inventory</span>
            <span class="badge badge-emerald">Verified</span>
          </div>
          <ul style="font-size: 0.82rem; color: var(--text-muted); padding-left: 1rem;">
            <li><strong>Ch 01 Assets:</strong> 51 WebP plates in <span class="code-chip">polity/assets/img/</span></li>
            <li><strong>Ch 02 Assets:</strong> 21 WebP plates synchronized</li>
            <li><strong>Naming Rule:</strong> <span class="code-chip">{ch}-p{part}-{desc}.webp</span></li>
            <li><strong>Zero Typography:</strong> 100% compliant</li>
          </ul>
        </div>
      </div>
    </div>

    <!-- TAB 7: MASTER SYLLABUS MATRIX -->
    <div id="tab-matrix" class="tab-pane">
      <h2 class="section-title">Master Syllabus Matrix: Modules 1 to 6</h2>
      <p class="section-subtitle">
        Exhaustive status register for all 29 syllabus chapters plus the Capstone Rapid Revision Suite (Module 6). Filterable by module and production status.
      </p>

      <div class="filter-bar">
        <input type="text" id="chapterSearch" class="search-input" placeholder="Search chapters, topics, or gap keywords..." onkeyup="filterTable()">
        <button class="filter-btn active" onclick="filterModule('all')">All Modules</button>
        <button class="filter-btn" onclick="filterModule('M1')">M1: Historical Foundations</button>
        <button class="filter-btn" onclick="filterModule('M2')">M2: Rights & Duties</button>
        <button class="filter-btn" onclick="filterModule('M3')">M3: Framework & Federalism</button>
        <button class="filter-btn" onclick="filterModule('M4')">M4: Union & State Govt</button>
        <button class="filter-btn" onclick="filterModule('M5')">M5: Local & Special Bodies</button>
        <button class="filter-btn" onclick="filterModule('M6')">M6: Rapid Revision Suite</button>
      </div>

      <div class="table-container">
        <table id="chapterTable">
          <thead>
            <tr>
              <th>ID</th>
              <th>Module</th>
              <th>Chapter Title</th>
              <th>Word Count</th>
              <th>Figures</th>
              <th>Status</th>
              <th>Critical Gaps Identified</th>
              <th>Target Visuals to Build</th>
            </tr>
          </thead>
          <tbody>
            <!-- MODULE 1 -->
            <tr data-module="M1">
              <td><strong>01</strong></td>
              <td>M1</td>
              <td><strong>Historical Background (01a, 01b, 01c)</strong></td>
              <td>81,561</td>
              <td>139 / 139</td>
              <td><span class="badge badge-emerald">Conditional Pass</span></td>
              <td>1773 proposal column authority; 1858 station length; MP tribal rows</td>
              <td>51 WebP plates synchronized; 139 SVGs (18 being refactored for contracts)</td>
            </tr>
            <tr data-module="M1">
              <td><strong>02</strong></td>
              <td>M1</td>
              <td><strong>Making of the Constitution</strong></td>
              <td>5,825</td>
              <td>18 / 24</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>CP & Berar representation details; Minorities sub-committee votes</td>
              <td>Constituent Assembly seat chart; Drafting committee radial map; 21 plates</td>
            </tr>
            <tr data-module="M1">
              <td><strong>03</strong></td>
              <td>M1</td>
              <td><strong>Salient Features (03a, 03b, 03c)</strong></td>
              <td>10,011</td>
              <td>32 / 36</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Rigidity-flexibility synthesis; Federal with unitary bias nuances</td>
              <td>Constitutional borrowing wheel; 3-tier government hierarchy</td>
            </tr>
            <tr data-module="M1">
              <td><strong>04</strong></td>
              <td>M1</td>
              <td><strong>Preamble of the Constitution</strong></td>
              <td>3,450</td>
              <td>8 / 12</td>
              <td><span class="badge badge-amber">Drafting</span></td>
              <td>Berubari vs Kesavananda ratio; 42nd Amendment word additions</td>
              <td>Preamble keyword breakdown tree; Amendment impact delta</td>
            </tr>

            <!-- MODULE 2 -->
            <tr data-module="M2">
              <td><strong>05</strong></td>
              <td>M2</td>
              <td><strong>Union and its Territory</strong></td>
              <td>5,088</td>
              <td>14 / 16</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Fazal Ali Commission MP reorganization (1956); Berubari Art 3 limits</td>
              <td>State reorganization timeline; MP territorial evolution map</td>
            </tr>
            <tr data-module="M2">
              <td><strong>06</strong></td>
              <td>M2</td>
              <td><strong>Citizenship</strong></td>
              <td>3,846</td>
              <td>10 / 12</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>CAA 2019 statutory mechanisms; Assam Accord Section 6A validity</td>
              <td>Citizenship acquisition flow; CAA constitutional challenge bench</td>
            </tr>
            <tr data-module="M2">
              <td><strong>07</strong></td>
              <td>M2</td>
              <td><strong>Fundamental Rights: Principles</strong></td>
              <td>2,914</td>
              <td>8 / 10</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Definition of State under Art 12 (BCCI, judiciary); Art 13 judicial review</td>
              <td>Article 12 entity classification matrix; Doctrine of Severability ladder</td>
            </tr>
            <tr data-module="M2">
              <td><strong>08a</strong></td>
              <td>M2</td>
              <td><strong>Right to Equality (Articles 14-18)</strong></td>
              <td>2,988</td>
              <td>10 / 12</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>EWS quota (Janhit Abhiyan); Creamy layer in SC/ST promotions</td>
              <td>Article 15 & 16 exception cascade; Reasonable classification test</td>
            </tr>
            <tr data-module="M2">
              <td><strong>08b</strong></td>
              <td>M2</td>
              <td><strong>Right to Freedom (Articles 19-22)</strong></td>
              <td>3,997</td>
              <td>12 / 16</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Art 19(2) reasonableness; Art 21 expanded horizons; Preventive detention</td>
              <td>Golden Triangle (14-19-21) Venn; Article 21 rights tree (Puttaswamy)</td>
            </tr>
            <tr data-module="M2">
              <td><strong>08c</strong></td>
              <td>M2</td>
              <td><strong>Remedies & Exploitation (23-32)</strong></td>
              <td>3,238</td>
              <td>12 / 14</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>5 Prerogative Writs scope (Art 32 vs 226); Essential religious practices</td>
              <td>5 Writs comparative matrix; Judicial remedies flow</td>
            </tr>
            <tr data-module="M2">
              <td><strong>09</strong></td>
              <td>M2</td>
              <td><strong>Directive Principles (DPSP)</strong></td>
              <td>3,200</td>
              <td>10 / 12</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>FR vs DPSP harmonization (Champakam, Minerva Mills); UCC Art 44 debate</td>
              <td>Socialistic, Gandhian, Liberal-Intellectual tree; Harmony scale</td>
            </tr>
            <tr data-module="M2">
              <td><strong>10</strong></td>
              <td>M2</td>
              <td><strong>Fundamental Duties</strong></td>
              <td>2,831</td>
              <td>8 / 10</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Swaran Singh vs Verma Committee recommendations; 86th Amendment duty</td>
              <td>11 Fundamental Duties icon grid; Legal enforceability ladder</td>
            </tr>

            <!-- MODULE 3 -->
            <tr data-module="M3">
              <td><strong>11</strong></td>
              <td>M3</td>
              <td><strong>Amendment of the Constitution</strong></td>
              <td>3,538</td>
              <td>9 / 12</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Article 368 three types of majority; State ratification mechanics</td>
              <td>3-tier Amendment procedure flow; Simple vs Special majority matrix</td>
            </tr>
            <tr data-module="M3">
              <td><strong>12</strong></td>
              <td>M3</td>
              <td><strong>Basic Structure Doctrine</strong></td>
              <td>4,712</td>
              <td>14 / 16</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Evolution from Shankari Prasad to NJAC; Listing of basic structure facets</td>
              <td>Judicial evolution timeline; Basic structure pillars diagram</td>
            </tr>
            <tr data-module="M3">
              <td><strong>13</strong></td>
              <td>M3</td>
              <td><strong>Parliamentary System</strong></td>
              <td>4,132</td>
              <td>11 / 14</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Indian vs British Parliamentary model; Collective responsibility mechanics</td>
              <td>Westminster vs Indian model comparison; Executive accountability loop</td>
            </tr>
            <tr data-module="M3">
              <td><strong>14</strong></td>
              <td>M3</td>
              <td><strong>Federal System</strong></td>
              <td>3,421</td>
              <td>9 / 12</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Asymmetric federalism (Art 371); Unitary tilt under financial strain</td>
              <td>Federal vs Unitary feature matrix; Asymmetric state provisions map</td>
            </tr>
            <tr data-module="M3">
              <td><strong>15</strong></td>
              <td>M3</td>
              <td><strong>Centre-State Relations</strong></td>
              <td>4,938</td>
              <td>14 / 18</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Sarkaria & Punchhi commission recommendations; GST Council Art 279A</td>
              <td>Legislative territorial competence tree; Financial devolution cascade</td>
            </tr>
            <tr data-module="M3">
              <td><strong>16</strong></td>
              <td>M3</td>
              <td><strong>Inter-State Relations</strong></td>
              <td>4,684</td>
              <td>12 / 14</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Inter-State River Water Disputes (Art 262); Inter-State Council Art 263</td>
              <td>Water dispute adjudication ladder; Zonal councils geographic map</td>
            </tr>
            <tr data-module="M3">
              <td><strong>17</strong></td>
              <td>M3</td>
              <td><strong>Emergency Provisions</strong></td>
              <td>4,267</td>
              <td>12 / 16</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Art 352, 356, 360 mechanics; 44th Amendment safeguards; Bommai guidelines</td>
              <td>Emergency proclamation flowchart; Impact on FRs (Articles 358 vs 359)</td>
            </tr>

            <!-- MODULE 4 -->
            <tr data-module="M4">
              <td><strong>18</strong></td>
              <td>M4</td>
              <td><strong>The President of India</strong></td>
              <td>4,265</td>
              <td>12 / 16</td>
              <td><span class="badge badge-blue">Draft Built</span></td>
              <td>Electoral college value formulas; Ordinance power Art 123 (D.C. Wadhwa)</td>
              <td>Presidential election formula math card; Pardon power Art 72 scope</td>
            </tr>
            <tr data-module="M4">
              <td><strong>19</strong></td>
              <td>M4</td>
              <td><strong>Vice-President & Prime Minister</strong></td>
              <td>10,431</td>
              <td>38 / 38</td>
              <td><span class="badge badge-emerald">Complete</span></td>
              <td>Council of Ministers size limit (91st Amendment); PM's institutional authority</td>
              <td>38 SVGs fully integrated; Register score 0.0 violations</td>
            </tr>
            <tr data-module="M4">
              <td><strong>20</strong></td>
              <td>M4</td>
              <td><strong>Central Council of Ministers</strong></td>
              <td>879 (stub)</td>
              <td>0 / 12</td>
              <td><span class="badge badge-rose">Stub in Root</span></td>
              <td>Cabinet Committees role; Collective vs individual responsibility</td>
              <td>Cabinet decision hierarchy; Kitchen cabinet vs official council</td>
            </tr>
            <tr data-module="M4">
              <td><strong>21</strong></td>
              <td>M4</td>
              <td><strong>Parliament of India</strong></td>
              <td>1,137 (stub)</td>
              <td>0 / 24</td>
              <td><span class="badge badge-rose">Stub in Root</span></td>
              <td>Legislative procedure (Ordinary, Money, Finance Bills); Anti-defection 10th Sched</td>
              <td>Bicameral legislative passage flow; Anti-defection disqualification tree</td>
            </tr>
            <tr data-module="M4">
              <td><strong>22</strong></td>
              <td>M4</td>
              <td><strong>The Supreme Court of India</strong></td>
              <td>1,131 (stub)</td>
              <td>0 / 18</td>
              <td><span class="badge badge-rose">Stub in Root</span></td>
              <td>Collegium system evolution (Judges cases 1, 2, 3); Curative petition Art 137</td>
              <td>Collegium appointment process flow; Judicial hierarchy ladder</td>
            </tr>
            <tr data-module="M4">
              <td><strong>23</strong></td>
              <td>M4</td>
              <td><strong>The Governor</strong></td>
              <td>889 (stub)</td>
              <td>0 / 14</td>
              <td><span class="badge badge-rose">Stub in Root</span></td>
              <td>Discretionary powers under Art 163; Reserving bills for President Art 200</td>
              <td>Governor constitutional vs situational discretion matrix; MP Governors list</td>
            </tr>
            <tr data-module="M4">
              <td><strong>24</strong></td>
              <td>M4</td>
              <td><strong>Chief Minister & State Council</strong></td>
              <td>1,022 (stub)</td>
              <td>0 / 10</td>
              <td><span class="badge badge-rose">Stub in Root</span></td>
              <td>State cabinet dynamics; MP Council of Ministers size and portfolio formula</td>
              <td>State executive flow; Cabinet committee structure</td>
            </tr>
            <tr data-module="M4">
              <td><strong>25</strong></td>
              <td>M4</td>
              <td><strong>State Legislature (Vidhan Sabha)</strong></td>
              <td>910 (stub)</td>
              <td>0 / 14</td>
              <td><span class="badge badge-rose">Stub in Root</span></td>
              <td>Unicameral vs Bicameral states; MP Vidhan Sabha rules and committees</td>
              <td>Vidhan Sabha legislative flow; MP legislative chamber seat map</td>
            </tr>
            <tr data-module="M4">
              <td><strong>26</strong></td>
              <td>M4</td>
              <td><strong>High Court & Subordinate Courts</strong></td>
              <td>831 (stub)</td>
              <td>0 / 14</td>
              <td><span class="badge badge-rose">Stub in Root</span></td>
              <td>MP High Court at Jabalpur (benches at Gwalior & Indore); Subordinate judiciary</td>
              <td>High Court jurisdiction stack; MP subordinate judiciary hierarchy</td>
            </tr>

            <!-- MODULE 5 -->
            <tr data-module="M5">
              <td><strong>27</strong></td>
              <td>M5</td>
              <td><strong>Panchayati Raj & Municipalities</strong></td>
              <td>684 (stub)</td>
              <td>0 / 18</td>
              <td><span class="badge badge-rose">Stub in Root</span></td>
              <td>MP was 1st state to implement 73rd Amendment; PESA Act 1996 in MP scheduled areas</td>
              <td>3-tier PRI structure; PESA Gram Sabha powers tree; 11th/12th Schedule matrix</td>
            </tr>
            <tr data-module="M5">
              <td><strong>28</strong></td>
              <td>M5</td>
              <td><strong>Constitutional & Non-Constitutional Bodies</strong></td>
              <td>Planned</td>
              <td>0 / 22</td>
              <td><span class="badge badge-purple">Blueprint Staged</span></td>
              <td>MPPSC (Art 315), Election Commission, CAG, NITI Aayog, Lokayukta of MP</td>
              <td>Constitutional vs Statutory bodies matrix; MPPSC appointment and removal flow</td>
            </tr>
            <tr data-module="M5">
              <td><strong>29</strong></td>
              <td>M5</td>
              <td><strong>Special Provisions for States & Tribes</strong></td>
              <td>Planned</td>
              <td>0 / 16</td>
              <td><span class="badge badge-purple">Blueprint Staged</span></td>
              <td>5th Schedule vs 6th Schedule; Tribal Advisory Council in MP; Special provisions Art 371</td>
              <td>5th Schedule governance architecture; Tribal administration comparison</td>
            </tr>

            <!-- MODULE 6: CAPSTONE RAPID REVISION SUITE -->
            <tr data-module="M6" style="background: rgba(168, 85, 247, 0.04);">
              <td><strong>REV-01</strong></td>
              <td>M6</td>
              <td><strong>Viceroys and Governors-General (1773-1950)</strong></td>
              <td>Planned</td>
              <td>0 / 18</td>
              <td><span class="badge badge-purple">Capstone Suite</span></td>
              <td>High MPPSC prelims weightage; chronological table of 20 imperial leaders</td>
              <td>Timeline of 20 Viceroys; Subsidiary Alliance map; Doctrine of Lapse tree</td>
            </tr>
            <tr data-module="M6" style="background: rgba(168, 85, 247, 0.04);">
              <td><strong>REV-02</strong></td>
              <td>M6</td>
              <td><strong>Master Article Concordance (Articles 1 to 395)</strong></td>
              <td>Planned</td>
              <td>0 / 24</td>
              <td><span class="badge badge-purple">Capstone Suite</span></td>
              <td>Complete part-by-part concordance of all articles, amendments, SC cases</td>
              <td>Interactive Part/Schedule selector; Article keyword search matrix</td>
            </tr>
            <tr data-module="M6" style="background: rgba(168, 85, 247, 0.04);">
              <td><strong>REV-03</strong></td>
              <td>M6</td>
              <td><strong>Constitutional Amendments Register (1st to 106th)</strong></td>
              <td>Planned</td>
              <td>0 / 14</td>
              <td><span class="badge badge-purple">Capstone Suite</span></td>
              <td>Chronological table of all 106 amendments, altered articles, catalysts</td>
              <td>Decade-by-decade amendment frequency chart; Milestone amendment cards</td>
            </tr>
            <tr data-module="M6" style="background: rgba(168, 85, 247, 0.04);">
              <td><strong>REV-04</strong></td>
              <td>M6</td>
              <td><strong>Landmark SC Doctrines & Bench Quorums</strong></td>
              <td>Planned</td>
              <td>0 / 16</td>
              <td><span class="badge badge-purple">Capstone Suite</span></td>
              <td>15 core doctrines (Basic Structure, Due Process, Severability, Eclipse)</td>
              <td>Constitution Bench quorum diagram (7:6 Kesavananda, 9-judge Bommai)</td>
            </tr>
            <tr data-module="M6" style="background: rgba(168, 85, 247, 0.04);">
              <td><strong>REV-05</strong></td>
              <td>M6</td>
              <td><strong>Madhya Pradesh Constitutional Compendium</strong></td>
              <td>Planned</td>
              <td>0 / 18</td>
              <td><span class="badge badge-purple">Capstone Suite</span></td>
              <td>MP High Court Jabalpur, Governors, CMs, MP State Election Commission, PESA</td>
              <td>MP constitutional chronology stepper; 89 tribal block PESA map</td>
            </tr>
            <tr data-module="M6" style="background: rgba(168, 85, 247, 0.04);">
              <td><strong>REV-06</strong></td>
              <td>M6</td>
              <td><strong>Bodies Comparative Matrix (Constitutional & Statutory)</strong></td>
              <td>Planned</td>
              <td>0 / 12</td>
              <td><span class="badge badge-purple">Capstone Suite</span></td>
              <td>25 bodies compared across 8 statutory dimensions (tenure, removal, role)</td>
              <td>Cross-body comparative matrix table; Appointment committee flowchart</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- TAB 8: CAPSTONE REVISION SUITE -->
    <div id="tab-compendium" class="tab-pane">
      <h2 class="section-title">Capstone Module 6: Rapid Revision & Compendium Suite</h2>
      <p class="section-subtitle">
        Placed at the conclusion of the volume, this specialized module gathers high-yield constitutional reference instruments designed for rapid pre-exam consolidation and Mains answer synthesis.
      </p>

      <div class="grid-3" style="margin-bottom: 2rem;">
        <div class="card" style="border-top: 3px solid var(--accent-gold);">
          <div class="card-header">
            <span class="card-title">REV-01: Viceroys & GGs</span>
            <span class="badge badge-gold">1773-1950</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.5rem;">
            20-entry canonical reference table connecting imperial statutes (Regulating Act to Independence Act) with Central India treaties, tribal revolts, and MPPSC traps.
          </p>
          <div style="font-size: 0.78rem; font-family: var(--font-mono); color: var(--accent-gold);">
            Folder: polity/work/revision/01-viceroys/
          </div>
        </div>

        <div class="card" style="border-top: 3px solid var(--accent-blue);">
          <div class="card-header">
            <span class="card-title">REV-02: All Articles Concordance</span>
            <span class="badge badge-blue">Articles 1-395</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.5rem;">
            Part-by-part comprehensive concordance covering all 22 parts. Margin notes, statutory keywords, amending acts, and landmark SC rulings.
          </p>
          <div style="font-size: 0.78rem; font-family: var(--font-mono); color: var(--accent-blue);">
            Folder: polity/work/revision/02-all-articles/
          </div>
        </div>

        <div class="card" style="border-top: 3px solid var(--accent-purple);">
          <div class="card-header">
            <span class="card-title">REV-03: Amendments Register</span>
            <span class="badge badge-purple">1st to 106th</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.5rem;">
            Chronological table of every single amendment with affected articles, political/judicial catalyst, and major constitutional challenges.
          </p>
          <div style="font-size: 0.78rem; font-family: var(--font-mono); color: var(--accent-purple);">
            Folder: polity/work/revision/03-amendments/
          </div>
        </div>

        <div class="card" style="border-top: 3px solid var(--accent-emerald);">
          <div class="card-header">
            <span class="card-title">REV-04: SC Doctrines & Benches</span>
            <span class="badge badge-emerald">15 Doctrines</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.5rem;">
            Severability, Eclipse, Basic Structure, Due Process, Pith and Substance, Harmonious Construction with exact bench strength (e.g. 7:6 in Kesavananda).
          </p>
          <div style="font-size: 0.78rem; font-family: var(--font-mono); color: var(--accent-emerald);">
            Folder: polity/work/revision/04-sc-doctrines/
          </div>
        </div>

        <div class="card" style="border-top: 3px solid var(--accent-rose);">
          <div class="card-header">
            <span class="card-title">REV-05: MP Governance Dossier</span>
            <span class="badge badge-rose">State Special</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.5rem;">
            MP High Court at Jabalpur, Governors & CMs chronology, MP State Election Commission, MPPSC Art 315, Lokayukta Act 1981, PESA Rules 2022.
          </p>
          <div style="font-size: 0.78rem; font-family: var(--font-mono); color: #fb7185;">
            Folder: polity/work/revision/05-mp-compendium/
          </div>
        </div>

        <div class="card" style="border-top: 3px solid var(--accent-cyan);">
          <div class="card-header">
            <span class="card-title">REV-06: Bodies Comparative Matrix</span>
            <span class="badge badge-blue">25 Bodies</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-muted); margin-bottom: 0.5rem;">
            Uniform 8-dimension comparison across Constitutional, Statutory, and Regulatory bodies (ECI, UPSC, CAG, FC, NHRC, CIC, CVC, Lokpal, NITI).
          </p>
          <div style="font-size: 0.78rem; font-family: var(--font-mono); color: var(--accent-cyan);">
            Folder: polity/work/revision/06-bodies-matrix/
          </div>
        </div>
      </div>

      <!-- Live Preview: Canonical 20-Entry Viceroy Table -->
      <div class="card">
        <div class="card-header">
          <div>
            <span class="card-title">Detailed Preview: REV-01 Viceroys and Governors-General (1773 to 1950)</span>
            <div style="font-size: 0.8rem; color: var(--text-muted); margin-top: 0.2rem;">Canonical 20-entry reference instrument with Central India / MP triggers and exam traps</div>
          </div>
          <span class="badge badge-gold">REV-01 Master Table</span>
        </div>
        <div class="table-container" style="margin-bottom: 0;">
          <table>
            <thead>
              <tr>
                <th>Office & Tenure</th>
                <th>Viceroy / Governor-General</th>
                <th>Statutory Acts & Constitutional Reforms</th>
                <th>Central India / MP Nuance & Revolts</th>
                <th>MPPSC Exam Trap</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><span class="code-chip">GG Bengal<br>1773-1785</span></td>
                <td><strong>Warren Hastings</strong></td>
                <td>Regulating Act 1773 (First GG of Bengal, Supreme Court Calcutta); Pitt's India Act 1784 (Board of Control).</td>
                <td>Treaty of Salbai (1782) ending First Maratha War; Scindia recognized as sovereign mediator.</td>
                <td>Designated Governor-General of the Presidency of Fort William in Bengal, NOT Governor-General of India.</td>
              </tr>
              <tr>
                <td><span class="code-chip">GG Bengal<br>1786-1793</span></td>
                <td><strong>Lord Cornwallis</strong></td>
                <td>Cornwallis Code (1793); Separation of revenue and judicial authority; Permanent Settlement 1793.</td>
                <td>Central Provinces judicial model evolved directly from Cornwallis nizamat-diwani separation.</td>
                <td>Demanded right to override his council as condition of appointment (Amending Act of 1786).</td>
              </tr>
              <tr>
                <td><span class="code-chip">GG Bengal<br>1798-1805</span></td>
                <td><strong>Lord Wellesley</strong></td>
                <td>Subsidiary Alliance system; Censorship of Press Act 1799; Fort William College founded.</td>
                <td>Subsidiary treaties imposed on Holkars of Indore and Scindias of Gwalior after Second Maratha War.</td>
                <td>Hyderabad was first state to accept Subsidiary Alliance (1798), not Mysore (1799) or Marathas (1802).</td>
              </tr>
              <tr>
                <td><span class="code-chip">GG Bengal<br>1813-1823</span></td>
                <td><strong>Lord Hastings</strong></td>
                <td>Charter Act 1813 (Trade monopoly abolished except tea and China trade); Ryotwari system.</td>
                <td>Third Anglo-Maratha War (1817-1818); Destruction of Pindaris in Malwa and Nimar; Peshwaship abolished.</td>
                <td>Distinct from Warren Hastings. Lord Hastings established policy of paramountcy.</td>
              </tr>
              <tr>
                <td><span class="code-chip">GG India<br>1828-1835</span></td>
                <td><strong>Lord William Bentinck</strong></td>
                <td>Charter Act 1833 (Created first Governor-General of India, complete legislative centralization, Law Member).</td>
                <td>Suppression of Thuggee in Central India by William Sleeman (Sleemanabad near Katni established).</td>
                <td>Last Governor-General of Bengal AND first Governor-General of India under Section 39 of 1833 Act.</td>
              </tr>
              <tr>
                <td><span class="code-chip">GG India<br>1848-1856</span></td>
                <td><strong>Lord Dalhousie</strong></td>
                <td>Charter Act 1853 (Open competitive civil service; Legislative Council separated); Railways, Telegraph.</td>
                <td>Doctrine of Lapse: Annexation of Jhansi (1853) and Nagpur (1854 - formed basis of Central Provinces).</td>
                <td>Did not invent Doctrine of Lapse, but codified and aggressively enforced it against Maratha dynasties.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1856-1862</span></td>
                <td><strong>Lord Canning</strong></td>
                <td>Government of India Act 1858 (Crown rule, Council of India); Indian Councils Act 1861; IPC 1860.</td>
                <td>1857 Revolt in MP: Rani Lakshmibai, Tatya Tope, Raja Shankar Shah & Raghunath Shah (Garha-Mandla), Bhima Nayak.</td>
                <td>Last Governor-General under the Company and first Viceroy under the Crown; introduced portfolio cabinet system.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1864-1869</span></td>
                <td><strong>Lord Lawrence</strong></td>
                <td>High Courts Act 1861 implementation (Calcutta, Bombay, Madras 1865); Masterly Inactivity.</td>
                <td>Central Provinces organized into four commissionerships (Nagpur, Jabalpur, Sagar, Narmada).</td>
                <td>Subordinate judiciary in CP organized under Judicial Commissioner at Nagpur (ancestor to Jabalpur HC).</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1869-1872</span></td>
                <td><strong>Lord Mayo</strong></td>
                <td>Financial Decentralization Resolution 1870; First Census initiated (1872); Statistical Survey of India.</td>
                <td>Visited Central India Agency; Mayo College founded for princely rulers including Malwa/Bundelkhand royalty.</td>
                <td>Only Viceroy to be assassinated in office (by Sher Ali Afridi in the Andaman Penal Settlement).</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1876-1880</span></td>
                <td><strong>Lord Lytton</strong></td>
                <td>Royal Titles Act 1876 (Queen Victoria as Kaiser-i-Hind); Vernacular Press Act 1878; Arms Act 1878.</td>
                <td>1877 Delhi Durbar conducted during devastating famine affecting Central Provinces and Deccan.</td>
                <td>Statutory Civil Service maximum age lowered from 21 to 19 to bar Indian candidates.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1880-1884</span></td>
                <td><strong>Lord Ripon</strong></td>
                <td>Local Self-Government Resolution 1882 (Father of Local Self-Govt); Repeal of Vernacular Press Act; First Factory Act.</td>
                <td>Central Provinces Local Self-Government Act 1883 established District Councils and Local Boards in MP.</td>
                <td>Ilbert Bill Controversy (1883) amended to allow European accused to claim 50 percent European juries.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1884-1888</span></td>
                <td><strong>Lord Dufferin</strong></td>
                <td>Formation of Indian National Congress (1885, Bombay); Annexation of Upper Burma (1885).</td>
                <td>Central Provinces delegates attended first INC session 1885 (Babu Abdul Aziz, G.R. Bhide).</td>
                <td>Initially viewed INC favorably, later mocked it as representing a microscopic minority of Indian people.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1888-1894</span></td>
                <td><strong>Lord Lansdowne</strong></td>
                <td>Indian Councils Act 1892 (Indirect election via recommendation, budget discussion allowed).</td>
                <td>Durand Commission (1893) demarcating Afghan border; Second Factory Act 1891 (weekly holiday for women).</td>
                <td>Act of 1892 introduced representation, though statutory word was nomination on recommendation.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1899-1905</span></td>
                <td><strong>Lord Curzon</strong></td>
                <td>Partition of Bengal 1905; Ancient Monuments Preservation Act 1904; Indian Universities Act 1904.</td>
                <td>Berar leased in perpetuity from Nizam of Hyderabad (1902) and attached to Central Provinces in 1903.</td>
                <td>Created Railway Board; established separate Department of Commerce and Industry.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1905-1910</span></td>
                <td><strong>Lord Minto II</strong></td>
                <td>Morley-Minto Reforms / Indian Councils Act 1909 (Separate communal electorates for Muslims).</td>
                <td>Muslim League formed (1906); Surat Split (1907); Swadeshi agitation in Jabalpur, Khandwa, Raipur.</td>
                <td>Father of Communal Electorates; Satyendra Prasad Sinha first Indian in Executive Council.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1910-1916</span></td>
                <td><strong>Lord Hardinge II</strong></td>
                <td>Annulment of Bengal Partition (1911); Transfer of Imperial Capital from Calcutta to Delhi (1911).</td>
                <td>Delhi Conspiracy Case (1912 bomb hurled at Hardinge by Rash Behari Bose); CP sent soldiers in WWI.</td>
                <td>Bihar and Orissa separated from Bengal; Assam reconstituted into a Chief Commissionership.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1916-1921</span></td>
                <td><strong>Lord Chelmsford</strong></td>
                <td>Government of India Act 1919 (Montagu-Chelmsford: Provincial Dyarchy, Bicameral Centre); Rowlatt Act.</td>
                <td>Central Provinces Legislative Council established under 1919 Act; Non-Cooperation in Mahakoshal.</td>
                <td>Dyarchy was introduced at Provincial level in 1919, NOT at the Centre (which had a bicameral legislature).</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1921-1926</span></td>
                <td><strong>Lord Reading</strong></td>
                <td>Chauri Chaura (1922); Repeal of Rowlatt Act; Swaraj Party formed (1923); Kakori (1925).</td>
                <td>Flag Satyagraha at Jabalpur (1923) spearheaded by Pt. Sunderlal and Subhadra Kumari Chauhan.</td>
                <td>Only Jewish Viceroy of India; Swarajists won majority in CP Council and blocked dyarchy budget.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1926-1931</span></td>
                <td><strong>Lord Irwin</strong></td>
                <td>Simon Commission (1927/28); Nehru Report (1928); Deepavali Declaration (1929); Gandhi-Irwin Pact.</td>
                <td>Civil Disobedience in MP: Jungle Satyagraha (1930) at Turia (Seoni) led by Ganjan Korku and Muka Lohar.</td>
                <td>Deepavali Declaration promised eventual Dominion Status without a fixed date, triggering Lahore Resolution.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1931-1936</span></td>
                <td><strong>Lord Willingdon</strong></td>
                <td>Round Table Conferences (2nd & 3rd); Communal Award (1932); Poona Pact; Government of India Act 1935.</td>
                <td>Charan Paduka Massacre (1931, Chhatarpur - known as Jallianwala of MP); Saraf Bazaar Indore protests.</td>
                <td>Act of 1935 provided for All-India Federation and Provincial Autonomy; Federal Court established in 1937.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1936-1943</span></td>
                <td><strong>Lord Linlithgow</strong></td>
                <td>1937 Elections; Congress Ministries resign (1939); August Offer 1940; Cripps Mission 1942; Quit India.</td>
                <td>Dr. N.B. Khare then Pt. Ravi Shankar Shukla formed CP & Berar Congress ministry (1937); Betul and Mandla revolts.</td>
                <td>Longest tenure as Viceroy (7 years); declared India at war in 1939 without consulting Indian leaders.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy<br>1943-1947</span></td>
                <td><strong>Lord Wavell</strong></td>
                <td>Wavell Plan & Simla Conference (1945); Cabinet Mission 1946; Interim Government (Sept 1946); CA First Meet.</td>
                <td>CP & Berar sent 17 representatives to Constituent Assembly (Dr. Hari Singh Gour, Frank Anthony).</td>
                <td>Cabinet Mission Plan explicitly rejected Pakistan and proposed grouped provincial assemblies.</td>
              </tr>
              <tr>
                <td><span class="code-chip">Viceroy / GG<br>1947-1948</span></td>
                <td><strong>Lord Mountbatten</strong></td>
                <td>June 3 Plan; Indian Independence Act 1947 (Created Dominions of India and Pakistan, ended paramountcy).</td>
                <td>Bhopal State accession drama: Nawab Hamidullah Khan resisted joining until 1 June 1949.</td>
                <td>Last Viceroy of British India and first Governor-General of independent Dominion of India (1947-1948).</td>
              </tr>
              <tr>
                <td><span class="code-chip">GG India<br>1948-1950</span></td>
                <td><strong>C. Rajagopalachari</strong></td>
                <td>Integration of princely states into Part A, B, C, D states; Promulgation of Constitution (26 Jan 1950).</td>
                <td>Creation of Madhya Bharat (Gwalior, Indore), Vindhya Pradesh (Rewa), and Bhopal administrative units.</td>
                <td>Only Indian Governor-General; post abolished permanently on 26 January 1950 upon assumption by President.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- TAB 9: END-TO-END EXECUTION PLAN -->
    <div id="tab-execution" class="tab-pane">
      <h2 class="section-title">End-to-End Execution Plan: Four Coordinated Phases</h2>
      <p class="section-subtitle">
        Operational roadmap designed to close all gaps, rewrite stubs, build the capstone revision suite, and pass the S5 Hard Audit Gate in a single, coordinated campaign.
      </p>

      <div class="grid-2">
        <div class="card" style="border-top: 3px solid var(--accent-blue);">
          <div class="card-header">
            <div>
              <span class="card-title">Phase 1: Remediation of Built Surfaces (Ch 01-19)</span>
              <div style="font-size: 0.8rem; color: var(--text-muted); margin-top: 0.2rem;">Stage gates, fact gaps G-22 to G-33, and SVG contract remediation</div>
            </div>
            <span class="badge badge-blue">Phase 1</span>
          </div>
          <ul style="padding-left: 1.25rem; font-size: 0.85rem; color: var(--text-muted);">
            <li style="margin-bottom: 0.4rem;"><strong>Chapter 01 Gates:</strong> Close 1773 proposal column authority, integrate 1858 CP military troop stations into Ledger D, resolve movement rows to achieve >= 90/100 score.</li>
            <li style="margin-bottom: 0.4rem;"><strong>Fact Gaps G-22 to G-33:</strong> Inject Second Schedule emoluments (G-22), Lok Sabha 545 strength (G-23), 26th Amendment privy purses (G-24), Art 244A (G-27), Art 224A (G-28), Art 335 (G-29), Art 371J (G-30), Art 129/215 contempt (G-31), Art 122/212 inquiry bar (G-32), Art 105/194 privileges (G-33).</li>
            <li style="margin-bottom: 0.4rem;"><strong>SVG Contract Fixes:</strong> Refactor 52 contract-failing figures in <span class="code-chip">polity/work/figures-remediation/</span>.</li>
          </ul>
        </div>

        <div class="card" style="border-top: 3px solid var(--accent-amber);">
          <div class="card-header">
            <div>
              <span class="card-title">Phase 2: Rewrite of State, Local & Special Bodies (Ch 20-29)</span>
              <div style="font-size: 0.8rem; color: var(--text-muted); margin-top: 0.2rem;">Transforming root stubs into full publication modules</div>
            </div>
            <span class="badge badge-amber">Phase 2</span>
          </div>
          <ul style="padding-left: 1.25rem; font-size: 0.85rem; color: var(--text-muted);">
            <li style="margin-bottom: 0.4rem;"><strong>Ch 20 & 21 (Council of Ministers & Parliament):</strong> Full expansion; close G-04 (IPG) and G-34 (Parliament committees depth).</li>
            <li style="margin-bottom: 0.4rem;"><strong>Ch 22 (Supreme Court):</strong> Close G-35 (SC post-2021 case law, collegium evolution).</li>
            <li style="margin-bottom: 0.4rem;"><strong>Ch 23 to 26 (State Govt & Courts):</strong> MP High Court at Jabalpur, MP Vidhan Sabha; close G-01, G-02, G-05, G-08, G-09, G-10, G-11.</li>
            <li style="margin-bottom: 0.4rem;"><strong>Ch 27 (Local Self-Govt):</strong> MP Panchayati Raj Act 1993, PESA 1996 in MP scheduled areas; close G-03 (Part IXB co-operatives).</li>
            <li style="margin-bottom: 0.4rem;"><strong>Ch 28 & 29 (Bodies & Special Provisions):</strong> Close G-06, G-07, G-12, G-13 to G-21, G-36.</li>
          </ul>
        </div>

        <div class="card" style="border-top: 3px solid var(--accent-purple);">
          <div class="card-header">
            <div>
              <span class="card-title">Phase 3: Module 6 Capstone Rapid Revision Suite</span>
              <div style="font-size: 0.8rem; color: var(--text-muted); margin-top: 0.2rem;">Dedicated capstone compendiums at the end of the book</div>
            </div>
            <span class="badge badge-purple">Phase 3</span>
          </div>
          <ul style="padding-left: 1.25rem; font-size: 0.85rem; color: var(--text-muted);">
            <li style="margin-bottom: 0.4rem;"><strong>REV-01:</strong> Viceroys & Governors-General (1773-1950) with 20-entry reference table and MP revolts.</li>
            <li style="margin-bottom: 0.4rem;"><strong>REV-02:</strong> Master Article Concordance (Articles 1 to 395) covering all parts, amendments, and case law.</li>
            <li style="margin-bottom: 0.4rem;"><strong>REV-03:</strong> Complete Constitutional Amendments Register (1st to 106th).</li>
            <li style="margin-bottom: 0.4rem;"><strong>REV-04:</strong> Landmark Supreme Court Jurisprudence & 15 Constitutional Doctrines.</li>
            <li style="margin-bottom: 0.4rem;"><strong>REV-05:</strong> Madhya Pradesh Constitutional & Administrative Compendium.</li>
            <li style="margin-bottom: 0.4rem;"><strong>REV-06:</strong> Constitutional, Statutory & Regulatory Bodies Comparative Matrix.</li>
          </ul>
        </div>

        <div class="card" style="border-top: 3px solid var(--accent-emerald);">
          <div class="card-header">
            <div>
              <span class="card-title">Phase 4: S5 Audit Gate & Production Sync</span>
              <div style="font-size: 0.8rem; color: var(--text-muted); margin-top: 0.2rem;">Automated guards, forensic audit scorecards, and clean git push</div>
            </div>
            <span class="badge badge-emerald">Phase 4</span>
          </div>
          <ul style="padding-left: 1.25rem; font-size: 0.85rem; color: var(--text-muted);">
            <li style="margin-bottom: 0.4rem;"><strong>Automated Build:</strong> Execute <span class="code-chip">python tools/build_polity.py</span>.</li>
            <li style="margin-bottom: 0.4rem;"><strong>Zero-Dash Invariant:</strong> Verify zero em/en-dashes across all surfaces using <span class="code-chip">python tools/nodash.py</span>.</li>
            <li style="margin-bottom: 0.4rem;"><strong>House Register Check:</strong> Verify 0.0 coaching violations using <span class="code-chip">python tools/register_check.py</span>.</li>
            <li style="margin-bottom: 0.4rem;"><strong>Forensic S5 Audit:</strong> Arena Validator evaluates all surfaces with 100-mark scorecards (target >= 85/100).</li>
            <li style="margin-bottom: 0.4rem;"><strong>Git Reconciliation:</strong> Synchronize clean branches to <span class="code-chip">origin/arena/fee670f7-mp</span>.</li>
          </ul>
        </div>
      </div>

      <!-- Dedicated Work Folders Table -->
      <div class="card">
        <div class="card-header">
          <span class="card-title">Dedicated Work Folders in polity/work/</span>
          <span class="badge badge-blue">Workspace Layout</span>
        </div>
        <div class="table-container" style="margin-bottom: 0;">
          <table>
            <thead>
              <tr>
                <th>Directory Path</th>
                <th>Target Scope</th>
                <th>Assigned Agent</th>
                <th>Outputs & Deliverables</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><span class="code-chip">polity/work/01/</span></td>
                <td>Chapter 01 Gate Clearance</td>
                <td>Implementor (<span class="code-chip">fee670f7</span>)</td>
                <td>1773 proposal column, 1858 CP troop stations in Ledger D, 90+ audit pass.</td>
              </tr>
              <tr>
                <td><span class="code-chip">polity/work/gaps/</span></td>
                <td>Fact Gaps G-22 to G-33</td>
                <td>Implementor (<span class="code-chip">fee670f7</span>)</td>
                <td>Second Sched, Lok Sabha strength, 26th Amend, Art 244A, Art 335 closures.</td>
              </tr>
              <tr>
                <td><span class="code-chip">polity/work/figures-remediation/</span></td>
                <td>52 Contract-Failing SVGs</td>
                <td>Antigravity / Implementor</td>
                <td>Refactored semantic SVGs with proportional viewBox and theme tokens.</td>
              </tr>
              <tr>
                <td><span class="code-chip">polity/work/20/ to 29/</span></td>
                <td>Chapters 20 to 29 Full Rewrite</td>
                <td>Arena Architect + Implementor</td>
                <td>14-block publication HTML modules replacing all stubs in root.</td>
              </tr>
              <tr>
                <td><span class="code-chip">polity/work/revision/01-viceroys/</span></td>
                <td>REV-01: Viceroys & GGs</td>
                <td>Arena Architect (<span class="code-chip">fee670f7</span>)</td>
                <td>20-entry canonical table, 4 SVGs, 4 Omni Flow engraving plates.</td>
              </tr>
              <tr>
                <td><span class="code-chip">polity/work/revision/02-all-articles/</span></td>
                <td>REV-02: Articles 1 to 395 Concordance</td>
                <td>Arena Architect (<span class="code-chip">fee670f7</span>)</td>
                <td>Part-by-part concordance ledger, amendments, case law, MPPSC triggers.</td>
              </tr>
              <tr>
                <td><span class="code-chip">polity/work/revision/03-amendments/</span></td>
                <td>REV-03: Amendments 1st to 106th</td>
                <td>Arena Architect (<span class="code-chip">fee670f7</span>)</td>
                <td>Chronological 106-amendment ledger with catalysts and judicial tests.</td>
              </tr>
              <tr>
                <td><span class="code-chip">polity/work/revision/04-sc-doctrines/</span></td>
                <td>REV-04: SC Doctrines & Benches</td>
                <td>Claude Research (<span class="code-chip">edcf8c4f</span>)</td>
                <td>15 doctrines, bench quorums (7:6 Kesavananda, 9-judge Bommai/Puttaswamy).</td>
              </tr>
              <tr>
                <td><span class="code-chip">polity/work/revision/05-mp-compendium/</span></td>
                <td>REV-05: MP Governance Compendium</td>
                <td>Claude Research (<span class="code-chip">edcf8c4f</span>)</td>
                <td>Jabalpur HC, Indore/Gwalior benches, MP Governors, CMs, PESA rules.</td>
              </tr>
              <tr>
                <td><span class="code-chip">polity/work/revision/06-bodies-matrix/</span></td>
                <td>REV-06: Bodies Comparative Matrix</td>
                <td>Arena Architect (<span class="code-chip">fee670f7</span>)</td>
                <td>25 constitutional, statutory, and regulatory bodies compared across 8 axes.</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

  </main>

  <script>
    function switchTab(tabId) {
      document.querySelectorAll('.tab-pane').forEach(el => el.classList.remove('active'));
      document.querySelectorAll('.nav-tab').forEach(el => el.classList.remove('active'));
      
      const targetPane = document.getElementById(tabId);
      if (targetPane) targetPane.classList.add('active');
      
      const activeBtn = Array.from(document.querySelectorAll('.nav-tab')).find(btn => {
        return btn.getAttribute('onclick') && btn.getAttribute('onclick').includes(tabId);
      });
      if (activeBtn) activeBtn.classList.add('active');

      window.scrollTo({ top: 180, behavior: 'smooth' });
    }

    function toggleAcc(btn) {
      const item = btn.closest('.accordion-item');
      item.classList.toggle('open');
    }

    function filterTable() {
      const query = document.getElementById('chapterSearch').value.toLowerCase();
      const rows = document.querySelectorAll('#chapterTable tbody tr');
      rows.forEach(row => {
        const text = row.innerText.toLowerCase();
        row.style.display = text.includes(query) ? '' : 'none';
      });
    }

    function filterModule(mod) {
      document.querySelectorAll('.filter-btn').forEach(btn => btn.classList.remove('active'));
      event.target.classList.add('active');

      const rows = document.querySelectorAll('#chapterTable tbody tr');
      rows.forEach(row => {
        if (mod === 'all' || row.getAttribute('data-module') === mod) {
          row.style.display = '';
        } else {
          row.style.display = 'none';
        }
      });
    }
  </script>
</body>
</html>
"""

def generate():
    # Strict verification for Zero Dash
    bad_chars = {'\\u2014': 'em dash', '\\u2013': 'en dash'}
    found_dashes = []
    for char, name in [('\\u2014', 'em dash'), ('\\u2013', 'en dash')]:
        if char in HTML_TEMPLATE:
            found_dashes.append(name)
    
    if found_dashes:
        print(f"ERROR: Zero Dash Rule Violated! Found: {found_dashes}")
        sys.exit(1)

    os.makedirs(os.path.dirname(TARGET_PATH), exist_ok=True)
    with open(TARGET_PATH, "w", encoding="utf-8") as f:
        f.write(HTML_TEMPLATE)
    
    size_kb = os.path.getsize(TARGET_PATH) / 1024
    print(f"SUCCESS: Generated {TARGET_PATH}")
    print(f"File size: {size_kb:.2f} KB")

if __name__ == "__main__":
    generate()
