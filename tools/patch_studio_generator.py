import re

with open('tools/generate_polity_studio.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Read the META dictionary part (from start until html_content = """)
split_marker = 'html_content = """<!DOCTYPE html>'
parts = content.split(split_marker)
if len(parts) != 2:
    print(f"Error: expected 2 parts, got {len(parts)}")
    exit(1)

meta_part = parts[0]

# Now construct the modern, executive, high-contrast UI
new_html_template = """html_content = \"\"\"<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Polity Master Chapter Studio: 42-Chapter Review, Planning & Input Deck</title>
<style>
/* Executive Design System: Clean, Crisp, High Contrast */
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
  
  --danger-crimson: #b91c1c;
  --danger-crimson-bg: #fef2f2;
  --danger-crimson-border: #fecaca;
  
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
  
  --danger-crimson-bg: rgba(185, 28, 28, 0.15);
  --danger-crimson-border: rgba(239, 68, 68, 0.35);
  
  --purple-regal-bg: rgba(109, 40, 217, 0.15);
  --purple-regal-border: rgba(139, 92, 246, 0.35);
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: var(--font-sans);
  background-color: var(--bg-page);
  color: var(--text-body);
  line-height: 1.55;
  padding-bottom: 90px;
  transition: background-color 0.2s ease, color 0.2s ease;
}

/* Master Top Banner */
.top-header {
  background: var(--bg-header);
  color: #ffffff;
  padding: 24px 32px;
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
  font-size: 1.85rem;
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

/* Sticky Master Navigation & Filter Dock */
.sticky-command-dock {
  position: sticky;
  top: 0;
  z-index: 9999;
  background: #ffffff;
  border-bottom: 2px solid var(--border-card);
  padding: 12px 32px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
  box-shadow: 0 4px 16px rgba(0,0,0,0.06);
  transition: background-color 0.2s ease, border-color 0.2s ease;
}

body.dark-theme .sticky-command-dock {
  background: #0d1322;
  border-bottom-color: #243048;
  box-shadow: 0 4px 20px rgba(0,0,0,0.4);
}

.search-filter-group {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.search-input {
  background: var(--bg-subtle);
  border: 1.5px solid var(--border-card);
  color: var(--text-main);
  padding: 8px 14px;
  border-radius: 6px;
  font-size: 0.88rem;
  width: 270px;
  outline: none;
  font-weight: 500;
}
.search-input:focus {
  border-color: var(--primary-blue);
  background: #ffffff;
  box-shadow: 0 0 0 3px rgba(37,99,235,0.12);
}
body.dark-theme .search-input:focus {
  background: #1e293b;
}

.filter-select {
  background: var(--bg-subtle);
  border: 1.5px solid var(--border-card);
  color: var(--text-main);
  padding: 8px 12px;
  border-radius: 6px;
  font-size: 0.85rem;
  cursor: pointer;
  outline: none;
  font-weight: 600;
}
.filter-select:focus { border-color: var(--primary-blue); }

.stat-pills {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.stat-pill {
  background: var(--bg-subtle);
  border: 1px solid var(--border-subtle);
  padding: 5px 11px;
  border-radius: 6px;
  font-size: 0.8rem;
  font-family: var(--font-mono);
  color: var(--text-muted);
}
.stat-pill strong { color: var(--text-main); }
.stat-pill strong.danger { color: #dc2626; }
.stat-pill strong.success { color: #16a34a; }

.action-buttons {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.btn {
  padding: 7px 14px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s ease;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  text-decoration: none;
}

.btn-primary {
  background: #2563eb;
  color: #ffffff;
  border: 1px solid #1d4ed8;
}
.btn-primary:hover { background: #1d4ed8; }

.btn-save-all {
  background: #059669;
  color: #ffffff;
  border: 1px solid #047857;
}
.btn-save-all:hover { background: #047857; }

.btn-export {
  background: #b45309;
  color: #ffffff;
  border: 1px solid #92400e;
}
.btn-export:hover { background: #92400e; }

.btn-theme-toggle {
  background: var(--bg-subtle);
  color: var(--text-main);
  border: 1px solid var(--border-card);
}
.btn-theme-toggle:hover { background: var(--border-subtle); }

/* Master Layout */
.container {
  max-width: 1440px;
  margin: 24px auto;
  padding: 0 24px;
}

.chapter-grid {
  display: flex;
  flex-direction: column;
  gap: 22px;
}

/* Individual Chapter Card */
.chapter-card {
  background: var(--bg-card);
  border: 1px solid var(--border-card);
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.04);
  transition: transform 0.15s ease, box-shadow 0.15s ease, border-color 0.15s ease;
}
.chapter-card:hover {
  border-color: #94a3b8;
  box-shadow: 0 6px 18px rgba(0,0,0,0.07);
}
.chapter-card.has-user-input {
  border-left: 6px solid #10b981;
}

/* Card Header */
.card-header {
  background: var(--bg-subtle);
  border-bottom: 1px solid var(--border-subtle);
  padding: 14px 22px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
}

.card-title-group {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.chapter-code-badge {
  background: #0f172a;
  color: #ffffff;
  font-family: var(--font-mono);
  font-weight: 800;
  font-size: 0.82rem;
  padding: 3px 9px;
  border-radius: 4px;
  letter-spacing: 0.5px;
}
body.dark-theme .chapter-code-badge {
  background: #1e293b;
  color: #f8fafc;
  border: 1px solid #475569;
}

.chapter-filename {
  font-size: 1.15rem;
  font-weight: 800;
  color: var(--text-main);
  letter-spacing: -0.2px;
}

.unit-tag {
  font-size: 0.76rem;
  font-weight: 700;
  color: #475569;
  background: #e2e8f0;
  padding: 3px 9px;
  border-radius: 4px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}
body.dark-theme .unit-tag {
  background: #334155;
  color: #cbd5e1;
}

.header-metrics {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.8rem;
  font-family: var(--font-mono);
}

.metric-pill {
  padding: 4px 10px;
  border-radius: 5px;
  font-weight: 600;
  border: 1px solid var(--border-card);
  background: var(--bg-card);
  color: var(--text-main);
}
.metric-pill.zero-svg {
  background: var(--danger-crimson-bg);
  color: var(--danger-crimson);
  border-color: var(--danger-crimson-border);
}
.metric-pill.has-svg {
  background: var(--success-emerald-bg);
  color: var(--success-emerald);
  border-color: var(--success-emerald-border);
}

/* Card Body: Split Grid */
.card-body {
  padding: 20px 22px;
  display: grid;
  grid-template-columns: 1.18fr 0.82fr;
  gap: 22px;
}

@media (max-width: 1080px) {
  .card-body { grid-template-columns: 1fr; }
}

/* Left Column: Pedagogical Architecture */
.section-block {
  margin-bottom: 14px;
}
.section-block:last-child { margin-bottom: 0; }

.section-label {
  font-size: 0.72rem;
  text-transform: uppercase;
  font-weight: 800;
  letter-spacing: 0.6px;
  color: var(--text-muted);
  margin-bottom: 5px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.info-box {
  background: var(--bg-subtle);
  border: 1px solid var(--border-subtle);
  border-radius: 6px;
  padding: 10px 14px;
  font-size: 0.88rem;
  color: var(--text-main);
  line-height: 1.5;
}
.info-box strong { color: var(--text-main); font-weight: 700; }

.pedagogy-box {
  background: var(--primary-blue-bg);
  border: 1px solid var(--primary-blue-border);
  border-left: 4px solid var(--primary-blue);
  color: var(--text-main);
}

.visual-box {
  background: var(--purple-regal-bg);
  border: 1px solid var(--purple-regal-border);
  border-left: 4px solid var(--purple-regal);
  border-radius: 6px;
  padding: 10px 14px;
  font-size: 0.86rem;
  color: var(--text-main);
}

.omni-box {
  background: var(--accent-amber-bg);
  border: 1px solid var(--accent-amber-border);
  border-left: 4px solid var(--accent-amber);
  border-radius: 6px;
  padding: 10px 14px;
  font-size: 0.85rem;
  color: var(--text-main);
  font-style: italic;
}

.current-box {
  background: var(--success-emerald-bg);
  border: 1px solid var(--success-emerald-border);
  border-left: 4px solid var(--success-emerald);
  border-radius: 6px;
  padding: 10px 14px;
  font-size: 0.86rem;
  color: var(--text-main);
}

.ai-recommendation-box {
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-left: 4px solid #475569;
  border-radius: 6px;
  padding: 10px 14px;
  font-size: 0.84rem;
  color: var(--text-body);
}
body.dark-theme .ai-recommendation-box {
  background: #162032;
  border-color: #334155;
  color: #cbd5e1;
}

/* Right Column: User Review & Directive Center */
.user-input-center {
  background: var(--bg-subtle);
  border: 1px solid var(--border-card);
  border-radius: 8px;
  padding: 18px;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.user-input-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.88rem;
  font-weight: 800;
  color: var(--text-main);
}

.status-indicator {
  font-size: 0.76rem;
  font-family: var(--font-mono);
  font-weight: 600;
  color: var(--text-muted);
}

.user-textarea {
  width: 100%;
  height: 128px;
  background: var(--bg-card);
  border: 1.5px solid var(--border-card);
  border-radius: 6px;
  color: var(--text-main);
  padding: 11px 13px;
  font-size: 0.86rem;
  font-family: var(--font-sans);
  resize: vertical;
  outline: none;
  line-height: 1.45;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}
.user-textarea:focus {
  border-color: var(--primary-blue);
  box-shadow: 0 0 0 3px rgba(37,99,235,0.12);
}
.user-textarea::placeholder {
  color: #94a3b8;
}

.quick-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.quick-tag-btn {
  background: var(--bg-card);
  border: 1px solid var(--border-card);
  color: var(--text-body);
  font-size: 0.75rem;
  font-weight: 600;
  padding: 4px 9px;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.15s ease;
}
.quick-tag-btn:hover {
  background: var(--primary-blue);
  color: #ffffff;
  border-color: var(--primary-blue);
}

.input-ctrl-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  flex-wrap: wrap;
}

.save-btn {
  background: #059669;
  color: #ffffff;
  border: 1px solid #047857;
  padding: 6px 15px;
  border-radius: 5px;
  font-weight: 700;
  font-size: 0.82rem;
  cursor: pointer;
  transition: background 0.2s ease;
}
.save-btn:hover { background: #047857; }

/* Toast Notification */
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
  <span class="top-badge">👑 Autonomous Multi-Agent Polity Engineering Studio</span>
  <h1>MPPSC Polity Master Chapter Studio: 42-Chapter Review &amp; Input Deck</h1>
  <p>Live interactive workspace uniting Chief Antigravity, Implementor 1, Kilo, Cline, iCline, and Omni Flow. Review every chapter's current metrics, pedagogical vehicles, planned SVGs, Omni scene prompts, and verified 2022-2024 current affairs. Save your custom chapter directives directly to local storage and export them for multi-agent execution.</p>
</header>

<!-- STICKY MASTER COMMAND BAR -->
<div class="sticky-command-dock">
  <div class="search-filter-group">
    <input type="text" id="searchInput" class="search-input" placeholder="🔍 Search chapter, topic, or keyword..." oninput="filterChapters()">
    
    <select id="unitFilter" class="filter-select" onchange="filterChapters()">
      <option value="ALL">All Units (42 Files)</option>
      <option value="Unit 1">Unit 1: Constitutional History &amp; Assembly</option>
      <option value="Unit 2">Unit 2: Citizenship &amp; Territories</option>
      <option value="Unit 3">Unit 3: Fundamental Rights</option>
      <option value="Unit 4">Unit 4: DPSP &amp; Basic Structure</option>
      <option value="Unit 5">Unit 5: System of Government</option>
      <option value="Unit 6">Unit 6: Union Executive &amp; Legislature</option>
      <option value="Unit 7">Unit 7: State Executive &amp; Legislature</option>
      <option value="Unit 8">Unit 8: Judiciary (Supreme &amp; High Courts)</option>
      <option value="Unit 9">Unit 9: Emergency Provisions</option>
      <option value="Unit 10">Unit 10: Federalism &amp; Inter-State</option>
      <option value="Unit 11">Unit 11: Local Governance (Panchayats)</option>
      <option value="Unit 12">Unit 12: Special Areas &amp; Tribals</option>
      <option value="Unit 13">Unit 13: Constitutional Bodies</option>
      <option value="Unit 14">Unit 14: Non-Constitutional &amp; Regulatory</option>
      <option value="Unit 15">Unit 15: Elections &amp; RPA</option>
      <option value="Unit 16">Unit 16: Governance &amp; Accountability</option>
      <option value="Unit 17">Unit 17: Prelims Suite (28a-e)</option>
      <option value="Unit 18">Unit 18: Mains Suite (29a-e)</option>
    </select>
    
    <select id="svgFilter" class="filter-select" onchange="filterChapters()">
      <option value="ALL">All Visual Statuses</option>
      <option value="ZERO">Zero SVGs (27 Chapters - Starvation)</option>
      <option value="HAS">Has SVGs (15 Chapters)</option>
      <option value="HAS_INPUT">Has Saved User Input</option>
    </select>
  </div>

  <div class="stat-pills">
    <div class="stat-pill">Words: <strong>326,658</strong></div>
    <div class="stat-pill">Files: <strong>42</strong></div>
    <div class="stat-pill">Zero-SVG Deficit: <strong class="danger">27 files</strong></div>
    <div class="stat-pill">Saved Directives: <strong id="savedCountDisplay" class="success">0</strong></div>
  </div>

  <div class="action-buttons">
    <button class="btn btn-theme-toggle" onclick="toggleTheme()" id="themeBtn">🌓 Dark / Light</button>
    <button class="btn btn-save-all" onclick="saveAllInputs()">💾 Save All Inputs</button>
    <button class="btn btn-export" onclick="exportUserDirectives()">📤 Export JSON</button>
  </div>
</div>

<main class="container">
  <div class="chapter-grid" id="chapterGrid">
\"\"\"

# Render 42 cards
for ch in chapters:
    fn = ch["file"]
    meta = META.get(fn, {
        "unit": "General Polity",
        "topic": ch.get("title", fn),
        "vehicle": "Diagnostic Concept Breakdown",
        "svg_needed": "Concept structural flowchart",
        "omni_prompt": "Historical legal document review setting, period accurate, zero text",
        "current_affairs": "Statutory concordance and recent judicial rulings",
        "ai_recommendation": "Review structure and ensure authentic MPPSC answer lab integration."
    })
    
    words = ch["words"]
    svgs = ch["svgs"]
    figs = ch["figs"]
    unit = meta["unit"]
    topic = meta["topic"]
    vehicle = meta["vehicle"]
    svg_needed = meta["svg_needed"]
    omni_prompt = meta["omni_prompt"]
    current_affairs = meta["current_affairs"]
    ai_recommendation = meta["ai_recommendation"]
    
    svg_badge = f'<span class="metric-pill zero-svg">⚠️ 0 SVGs (Starvation)</span>' if svgs == 0 else f'<span class="metric-pill has-svg">✅ {svgs} SVGs ({figs} Figs)</span>'

    card_html = f\"\"\"
    <div class="chapter-card" id="card-{fn}" data-unit="{unit}" data-svgs="{svgs}" data-file="{fn}">
      <div class="card-header">
        <div class="card-title-group">
          <span class="chapter-code-badge">{fn[:3].rstrip('-')}</span>
          <span class="chapter-filename">{fn}</span>
          <span class="unit-tag">{unit}</span>
        </div>
        <div class="header-metrics">
          <span class="metric-pill">📄 {words:,} words</span>
          {svg_badge}
        </div>
      </div>

      <div class="card-body">
        <!-- LEFT: Pedagogical Architecture -->
        <div class="pedagogy-details">
          <div class="section-block">
            <div class="section-label">🎯 Chapter Scope &amp; Core Focus</div>
            <div class="info-box"><strong>{topic}</strong></div>
          </div>

          <div class="section-block">
            <div class="section-label">⚙️ Tailored Pedagogical Vehicle</div>
            <div class="info-box pedagogy-box"><strong>{vehicle}</strong></div>
          </div>

          <div class="section-block">
            <div class="section-label">📊 Required Static Inline SVG (Kilo / Cline)</div>
            <div class="visual-box">📐 <strong>SVG Specification:</strong> {svg_needed}</div>
          </div>

          <div class="section-block">
            <div class="section-label">🎨 Omni Flow 16:9 Master Scene Prompt</div>
            <div class="omni-box">🎬 <strong>Prompt:</strong> &ldquo;{omni_prompt}&rdquo;</div>
          </div>

          <div class="section-block">
            <div class="section-label">📰 Station 5: Verified Current Affairs (2022-2024)</div>
            <div class="current-box">⚖️ <strong>Gazette &amp; Case:</strong> {current_affairs}</div>
          </div>

          <div class="section-block">
            <div class="section-label">🤖 Multi-Agent Consensus &amp; Auditor Recommendations</div>
            <div class="ai-recommendation-box">💡 {ai_recommendation}</div>
          </div>
        </div>

        <!-- RIGHT: User Custom Input & Directives -->
        <div class="user-input-center">
          <div class="user-input-header">
            <span>✍️ Your Custom Review &amp; Directives</span>
            <span class="status-indicator" id="status-{fn}">No saved directives</span>
          </div>

          <textarea id="input-{fn}" class="user-textarea" placeholder="Type your specific instructions for this chapter (e.g. 'Add comparison table between X and Y', 'Focus on 11-marker diagram', 'Emphasize MP PESA 2022 notification rules', 'Simplify legal jargon')..." oninput="markUnsaved('{fn}')"></textarea>

          <div class="quick-tags">
            <button class="quick-tag-btn" onclick="appendTag('{fn}', 'Add 11-marker ballpoint sketch')">+ 11-Marker Sketch</button>
            <button class="quick-tag-btn" onclick="appendTag('{fn}', 'Deepen 2023-2024 Gazette data')">+ 2024 Gazette Data</button>
            <button class="quick-tag-btn" onclick="appendTag('{fn}', 'Simplify jargon with real-world analogy')">+ Everyday Analogy</button>
            <button class="quick-tag-btn" onclick="appendTag('{fn}', 'Prioritize MPPSC 15-year past questions')">+ MPPSC 15-Yr Focus</button>
          </div>

          <div class="input-ctrl-row">
            <span style="font-size: 0.74rem; color: var(--text-muted);">Persisted in LocalStorage &amp; exportable</span>
            <button class="save-btn" onclick="saveSingleInput('{fn}')">Save Chapter Input</button>
          </div>
        </div>
      </div>
    </div>
    \"\"\"
    html_content += card_html

# JavaScript
html_content += \"\"\"
  </div>
</main>

<div id="toast">Directive saved successfully!</div>

<script>
const chapters = \"\"\" + json.dumps([ch["file"] for ch in chapters]) + \"\"\" ;

// Theme toggle
function toggleTheme() {
  document.body.classList.toggle('dark-theme');
  const isDark = document.body.classList.contains('dark-theme');
  localStorage.setItem('polity_studio_theme', isDark ? 'dark' : 'light');
  document.getElementById('themeBtn').innerText = isDark ? '☀️ Light Mode' : '🌙 Dark Mode';
}

// Initial setup
window.addEventListener('DOMContentLoaded', () => {
  // Theme restore
  const savedTheme = localStorage.getItem('polity_studio_theme');
  if (savedTheme === 'dark') {
    document.body.classList.add('dark-theme');
    document.getElementById('themeBtn').innerText = '☀️ Light Mode';
  } else {
    document.getElementById('themeBtn').innerText = '🌙 Dark Mode';
  }

  // Restore chapter inputs
  let count = 0;
  chapters.forEach(fn => {
    const saved = localStorage.getItem('polity_input_' + fn);
    if (saved) {
      const textarea = document.getElementById('input-' + fn);
      const status = document.getElementById('status-' + fn);
      const card = document.getElementById('card-' + fn);
      if (textarea) textarea.value = saved;
      if (status) {
        status.innerText = '✅ Saved locally';
        status.style.color = '#10b981';
      }
      if (card) card.classList.add('has-user-input');
      count++;
    }
  });
  updateSavedCountDisplay();
});

function markUnsaved(fn) {
  const status = document.getElementById('status-' + fn);
  if (status) {
    status.innerText = '⏳ Unsaved changes...';
    status.style.color = '#f59e0b';
  }
}

function saveSingleInput(fn) {
  const textarea = document.getElementById('input-' + fn);
  const status = document.getElementById('status-' + fn);
  const card = document.getElementById('card-' + fn);
  if (textarea) {
    const val = textarea.value.trim();
    if (val) {
      localStorage.setItem('polity_input_' + fn, val);
      if (status) {
        status.innerText = '✅ Saved locally';
        status.style.color = '#10b981';
      }
      if (card) card.classList.add('has-user-input');
    } else {
      localStorage.removeItem('polity_input_' + fn);
      if (status) {
        status.innerText = 'No saved directives';
        status.style.color = 'var(--text-muted)';
      }
      if (card) card.classList.remove('has-user-input');
    }
    showToast('Directives for ' + fn + ' saved!');
    updateSavedCountDisplay();
  }
}

function saveAllInputs() {
  chapters.forEach(fn => {
    const textarea = document.getElementById('input-' + fn);
    if (textarea && textarea.value.trim()) {
      localStorage.setItem('polity_input_' + fn, textarea.value.trim());
      const status = document.getElementById('status-' + fn);
      const card = document.getElementById('card-' + fn);
      if (status) {
        status.innerText = '✅ Saved locally';
        status.style.color = '#10b981';
      }
      if (card) card.classList.add('has-user-input');
    }
  });
  showToast('All chapter directives saved to LocalStorage!');
  updateSavedCountDisplay();
}

function appendTag(fn, tagText) {
  const textarea = document.getElementById('input-' + fn);
  if (textarea) {
    if (textarea.value.trim()) {
      textarea.value += ' | ' + tagText;
    } else {
      textarea.value = tagText;
    }
    markUnsaved(fn);
  }
}

function updateSavedCountDisplay() {
  let count = 0;
  chapters.forEach(fn => {
    if (localStorage.getItem('polity_input_' + fn)) count++;
  });
  const disp = document.getElementById('savedCountDisplay');
  if (disp) disp.innerText = count;
}

function showToast(msg) {
  const toast = document.getElementById('toast');
  toast.innerText = msg;
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), 2500);
}

function exportUserDirectives() {
  const exportData = {};
  let total = 0;
  chapters.forEach(fn => {
    const val = localStorage.getItem('polity_input_' + fn);
    if (val) {
      exportData[fn] = val;
      total++;
    }
  });

  if (total === 0) {
    alert('No directives have been entered yet! Type your notes into any chapter card and save before exporting.');
    return;
  }

  const jsonStr = JSON.stringify(exportData, null, 2);
  const blob = new Blob([jsonStr], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'polity_user_chapter_directives.json';
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
  showToast('Exported ' + total + ' chapter directives as JSON!');
}

function filterChapters() {
  const search = document.getElementById('searchInput').value.toLowerCase();
  const unit = document.getElementById('unitFilter').value;
  const svg = document.getElementById('svgFilter').value;

  chapters.forEach(fn => {
    const card = document.getElementById('card-' + fn);
    if (!card) return;

    const cardUnit = card.getAttribute('data-unit');
    const svgs = parseInt(card.getAttribute('data-svgs') || '0', 10);
    const text = card.innerText.toLowerCase();
    const hasInput = localStorage.getItem('polity_input_' + fn) !== null;

    let matchSearch = text.includes(search);
    let matchUnit = (unit === 'ALL' || cardUnit.includes(unit));
    let matchSvg = true;

    if (svg === 'ZERO') matchSvg = (svgs === 0);
    else if (svg === 'HAS') matchSvg = (svgs > 0);
    else if (svg === 'HAS_INPUT') matchSvg = hasInput;

    if (matchSearch && matchUnit && matchSvg) {
      card.style.display = 'block';
    } else {
      card.style.display = 'none';
    }
  });
}
</script>
</body>
</html>
\"\"\"

output_path = 'polity/work/POLITY-MASTER-CHAPTER-STUDIO.html'
with open(output_path, 'w', encoding='utf-8') as out:
    out.write(html_content)

print(f"Generated {output_path} successfully with executive high-contrast theme.")
"""

full_new_code = meta_part + new_html_template

with open('tools/generate_polity_studio.py', 'w', encoding='utf-8') as f:
    f.write(full_new_code)

print("Successfully updated tools/generate_polity_studio.py")

