# tools/build_master_orchestrator_webapp.py
# Generates the Master Swarm Orchestrator WebApp:
# orchestrator/MASTER-ORCHESTRATOR.html
# Strictly adheres to Zero-Dash Invariant (0 em-dashes, 0 en-dashes).

import json
import os
import html

# Ensure orchestrator directory exists
os.makedirs("orchestrator", exist_ok=True)
os.makedirs("orchestrator/temp", exist_ok=True)

# Load master inventory
with open('polity-New/01-blueprints/master-inventory.json', 'r', encoding='utf-8') as f:
    syllabus = json.load(f)

# Flatten subtopics for JavaScript lookup
all_subtopics = []
sub_ids = []
for p_idx, part in enumerate(syllabus):
    part_id = part["part_id"]
    part_title = part["part_title"]
    for ch in part["chapters"]:
        ch_id = ch["chapter_id"]
        ch_file = ch["chapter_file"]
        ch_title = ch["chapter_title"]
        for sub in ch["subtopics"]:
            sub_id = sub["sub_id"]
            sub_ids.append(sub_id)
            all_subtopics.append({
                "sub_id": sub_id,
                "part_id": part_id,
                "part_title": part_title,
                "chapter_id": ch_id,
                "chapter_file": ch_file,
                "chapter_title": ch_title,
                "title": sub["title"],
                "cognitive_flow": sub["cognitive_flow"],
                "data_implementation": sub["data_implementation"],
                "svg_implementation": sub["svg_implementation"],
                "image_implementation": sub["image_implementation"],
                "current_affairs": sub["current_affairs"],
                "mains_answers": sub["mains_answers"]
            })

total_subtopics = len(all_subtopics)

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Master Swarm Orchestrator and Multi-Subject Hub</title>
<style>
/* Executive Design System: Clean, Crisp, High Contrast (StudyForge Style) */
:root {
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --bg-subtle: #f1f5f9;
  --bg-header: #090d16;
  --text-main: #0f172a;
  --text-body: #334155;
  --text-muted: #64748b;
  --border-card: #cbd5e1;
  --border-subtle: #e2e8f0;
  
  --primary-blue: #1d4ed8;
  --primary-blue-bg: #eff6ff;
  --primary-blue-border: #bfdbfe;
  
  --accent-amber: #b45309;
  --accent-amber-light: #f59e0b;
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

  --font-serif: Georgia, Cambria, "Times New Roman", Times, serif;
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
  line-height: 1.5;
  height: 100vh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  transition: background-color 0.2s ease, color 0.2s ease;
}

/* Master Top Header */
.top-header {
  background: var(--bg-header);
  color: #ffffff;
  padding: 10px 24px;
  border-bottom: 3px solid var(--accent-amber-light);
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-shrink: 0;
  gap: 16px;
}

.header-brand {
  display: flex;
  align-items: center;
  gap: 12px;
}

.header-badge {
  background: rgba(245, 158, 11, 0.2);
  color: #fbbf24;
  font-family: var(--font-mono);
  font-size: 0.72rem;
  font-weight: 800;
  padding: 3px 10px;
  border-radius: 20px;
  border: 1px solid rgba(245, 158, 11, 0.4);
  text-transform: uppercase;
}

.header-title {
  font-family: var(--font-serif);
  font-size: 1.25rem;
  font-weight: 700;
  color: #ffffff;
}

/* Multi-Subject Switcher */
.subject-selector-box {
  display: flex;
  align-items: center;
  gap: 8px;
}

.subject-label {
  font-size: 0.75rem;
  font-weight: 800;
  color: #94a3b8;
  text-transform: uppercase;
  font-family: var(--font-mono);
}

.subject-select {
  background: #1e293b;
  color: #ffffff;
  border: 1.5px solid #f59e0b;
  padding: 5px 12px;
  border-radius: 6px;
  font-weight: 700;
  font-size: 0.82rem;
  cursor: pointer;
  outline: none;
}

/* Top Command Bar */
.top-command-bar {
  background: #ffffff;
  border-bottom: 1.5px solid var(--border-card);
  padding: 8px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-shrink: 0;
  box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
body.dark-theme .top-command-bar {
  background: #0d1322;
  border-bottom-color: #243048;
}

.stat-pills {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.stat-pill {
  background: var(--bg-subtle);
  border: 1px solid var(--border-subtle);
  padding: 4px 10px;
  border-radius: 6px;
  font-size: 0.78rem;
  font-family: var(--font-mono);
  color: var(--text-muted);
}
.stat-pill strong { color: var(--text-main); }
.stat-pill strong.success { color: #10b981; }

.header-actions {
  display: flex;
  align-items: center;
  gap: 8px;
}

.btn-ctrl {
  background: var(--bg-subtle);
  color: var(--text-main);
  border: 1px solid var(--border-card);
  padding: 5px 12px;
  border-radius: 6px;
  font-size: 0.78rem;
  font-weight: 700;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 6px;
}
.btn-ctrl:hover { background: var(--border-subtle); }
.btn-ctrl.primary { background: #1d4ed8; color: #ffffff; border-color: #1d4ed8; }
.btn-ctrl.primary:hover { background: #1e40af; }
.btn-ctrl.success { background: #047857; color: #ffffff; border-color: #047857; }
.btn-ctrl.success:hover { background: #065f46; }

/* Three-Pane Workspace Container */
.workspace-container {
  display: flex;
  flex: 1;
  overflow: hidden;
  position: relative;
}

/* PANE 1: Left Curriculum Tree */
.pane-left {
  width: 320px;
  min-width: 280px;
  max-width: 400px;
  background: var(--bg-card);
  border-right: 1.5px solid var(--border-card);
  display: flex;
  flex-direction: column;
  overflow: hidden;
  flex-shrink: 0;
}

.pane-left-header {
  padding: 12px 14px;
  border-bottom: 1px solid var(--border-subtle);
  background: var(--bg-subtle);
}

.tree-search {
  width: 100%;
  background: var(--bg-card);
  border: 1px solid var(--border-card);
  border-radius: 6px;
  padding: 6px 10px;
  font-size: 0.8rem;
  outline: none;
  color: var(--text-main);
}
.tree-search:focus { border-color: var(--primary-blue); }

.filter-tags {
  display: flex;
  gap: 4px;
  margin-top: 8px;
  overflow-x: auto;
}

.filter-tag-btn {
  background: transparent;
  border: 1px solid var(--border-card);
  padding: 2px 8px;
  border-radius: 12px;
  font-size: 0.72rem;
  font-weight: 700;
  cursor: pointer;
  color: var(--text-muted);
  white-space: nowrap;
}
.filter-tag-btn.active {
  background: #1e293b;
  color: #ffffff;
  border-color: #1e293b;
}

.tree-list {
  flex: 1;
  overflow-y: auto;
  padding: 6px 0;
}

.tree-part-group {
  margin-bottom: 6px;
}

.tree-part-header {
  padding: 6px 14px;
  font-size: 0.72rem;
  font-weight: 800;
  color: var(--accent-amber);
  text-transform: uppercase;
  background: var(--bg-subtle);
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.batch-approve-link {
  font-size: 0.68rem;
  color: #10b981;
  cursor: pointer;
  text-decoration: underline;
  text-transform: none;
}

.tree-item {
  padding: 8px 14px;
  cursor: pointer;
  border-left: 3px solid transparent;
  display: flex;
  flex-direction: column;
  gap: 2px;
  transition: all 0.15s ease;
  border-bottom: 1px solid var(--border-subtle);
}
.tree-item:hover { background: var(--bg-subtle); }
.tree-item.active {
  background: var(--primary-blue-bg);
  border-left-color: var(--primary-blue);
}

.tree-item-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 6px;
}

.tree-item-id {
  font-family: var(--font-mono);
  font-size: 0.72rem;
  font-weight: 800;
  color: var(--text-main);
}

.tree-item-title {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--text-body);
  line-height: 1.3;
}

.pill-status {
  font-size: 0.64rem;
  font-family: var(--font-mono);
  font-weight: 800;
  padding: 1px 6px;
  border-radius: 10px;
  text-transform: uppercase;
}
.pill-status.pending { background: #e2e8f0; color: #475569; }
.pill-status.approved { background: var(--success-emerald-bg); color: var(--success-emerald); }
.pill-status.revision { background: var(--accent-amber-bg); color: var(--accent-amber); }

/* PANE 2: Center Blueprint Canvas */
.pane-center {
  flex: 1;
  display: flex;
  flex-direction: column;
  background: var(--bg-page);
  overflow-y: auto;
  border-right: 1.5px solid var(--border-card);
}

.blueprint-header-bar {
  background: var(--bg-card);
  padding: 14px 24px;
  border-bottom: 1px solid var(--border-card);
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
}

.blueprint-meta-breadcrumbs {
  font-size: 0.78rem;
  font-family: var(--font-mono);
  color: var(--text-muted);
}

.blueprint-title-area {
  padding: 16px 24px 8px 24px;
}
.blueprint-title-area h2 {
  font-family: var(--font-serif);
  font-size: 1.45rem;
  font-weight: 700;
  color: var(--text-main);
}

.blueprint-body {
  padding: 16px 24px 60px 24px;
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.station-card {
  background: var(--bg-card);
  border: 1px solid var(--border-card);
  border-radius: 8px;
  padding: 14px 18px;
  box-shadow: 0 2px 6px rgba(0,0,0,0.03);
}

.station-card-label {
  font-size: 0.74rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.6px;
  margin-bottom: 6px;
  color: var(--text-muted);
  display: flex;
  align-items: center;
  gap: 6px;
}

.station-content {
  font-size: 0.88rem;
  line-height: 1.55;
  color: var(--text-body);
}

.station-card.cognitive { border-left: 4px solid var(--primary-blue); background: var(--primary-blue-bg); }
.station-card.data { border-left: 4px solid #6366f1; }
.station-card.svg { border-left: 4px solid #10b981; background: var(--success-emerald-bg); }
.station-card.image { border-left: 4px solid #8b5cf6; background: var(--purple-regal-bg); }
.station-card.current { border-left: 4px solid #f59e0b; background: var(--accent-amber-bg); }
.station-card.mains { border-left: 4px solid #3b82f6; font-family: var(--font-mono); font-size: 0.82rem; }

/* PANE 3: Right Multi-Agent Dispatch Desk */
.pane-right {
  width: 380px;
  min-width: 320px;
  max-width: 460px;
  background: var(--bg-card);
  display: flex;
  flex-direction: column;
  overflow: hidden;
  flex-shrink: 0;
}

.pane-right-tabs {
  display: flex;
  border-bottom: 1px solid var(--border-card);
  background: var(--bg-subtle);
}

.pane-right-tab {
  flex: 1;
  padding: 10px;
  text-align: center;
  font-size: 0.78rem;
  font-weight: 700;
  cursor: pointer;
  color: var(--text-muted);
  border-bottom: 2px solid transparent;
}
.pane-right-tab.active {
  color: var(--text-main);
  background: var(--bg-card);
  border-bottom-color: var(--primary-blue);
}

.pane-right-content {
  flex: 1;
  overflow-y: auto;
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}

/* Dispatch Box */
.dispatch-thread-select {
  width: 100%;
  background: var(--bg-subtle);
  border: 1px solid var(--border-card);
  color: var(--text-main);
  padding: 6px 10px;
  border-radius: 6px;
  font-size: 0.8rem;
  font-weight: 700;
}

.prompt-copy-box {
  background: var(--bg-subtle);
  border: 1px solid var(--border-card);
  border-radius: 6px;
  padding: 12px;
  font-family: var(--font-mono);
  font-size: 0.76rem;
  color: var(--text-body);
  white-space: pre-wrap;
  max-height: 220px;
  overflow-y: auto;
  line-height: 1.4;
}

.copy-btn {
  background: #1d4ed8;
  color: #ffffff;
  border: none;
  padding: 8px 14px;
  border-radius: 6px;
  font-size: 0.8rem;
  font-weight: 700;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  justify-content: center;
  width: 100%;
}
.copy-btn:hover { background: #1e40af; }

.ingest-box {
  border-top: 1px dashed var(--border-card);
  padding-top: 12px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.ingest-textarea {
  width: 100%;
  height: 100px;
  background: var(--bg-subtle);
  border: 1px solid var(--border-card);
  border-radius: 6px;
  padding: 8px;
  font-size: 0.78rem;
  outline: none;
  resize: vertical;
}

/* User Review Tab */
.user-review-area {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.review-textarea {
  width: 100%;
  height: 160px;
  background: var(--bg-subtle);
  border: 1px solid var(--border-card);
  border-radius: 6px;
  padding: 10px;
  font-size: 0.82rem;
  outline: none;
  resize: vertical;
}

.quick-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
}

.quick-tag-btn {
  background: var(--bg-subtle);
  border: 1px solid var(--border-card);
  padding: 3px 8px;
  border-radius: 4px;
  font-size: 0.7rem;
  font-weight: 600;
  cursor: pointer;
  color: var(--text-muted);
}
.quick-tag-btn:hover { background: #e2e8f0; color: var(--text-main); }

.review-actions {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.btn-approve-lg {
  background: #047857;
  color: #ffffff;
  border: none;
  padding: 8px 14px;
  border-radius: 6px;
  font-weight: 700;
  font-size: 0.8rem;
  cursor: pointer;
  flex: 1;
}
.btn-approve-lg:hover { background: #065f46; }

.btn-revision-lg {
  background: #b45309;
  color: #ffffff;
  border: none;
  padding: 8px 14px;
  border-radius: 6px;
  font-weight: 700;
  font-size: 0.8rem;
  cursor: pointer;
  flex: 1;
}
.btn-revision-lg:hover { background: #92400e; }

/* BOTTOM DOCK: Living Roadmap Kanban */
.bottom-dock {
  height: 120px;
  background: var(--bg-header);
  color: #ffffff;
  border-top: 2px solid var(--accent-amber);
  display: flex;
  flex-direction: column;
  flex-shrink: 0;
  overflow: hidden;
}

.dock-header {
  padding: 4px 20px;
  background: rgba(255,255,255,0.05);
  font-size: 0.72rem;
  font-weight: 800;
  text-transform: uppercase;
  color: #fbbf24;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.dock-kanban-cols {
  display: flex;
  flex: 1;
  padding: 6px 14px;
  gap: 12px;
  overflow-x: auto;
}

.dock-col {
  flex: 1;
  min-width: 200px;
  background: rgba(255,255,255,0.06);
  border-radius: 6px;
  padding: 6px 10px;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.dock-col-title {
  font-size: 0.68rem;
  font-weight: 800;
  color: #cbd5e1;
  text-transform: uppercase;
}

.dock-card {
  background: #1e293b;
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 4px;
  padding: 4px 8px;
  font-size: 0.7rem;
  color: #f8fafc;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

/* Toast */
#toast {
  visibility: hidden;
  min-width: 240px;
  background-color: #0f172a;
  color: #ffffff;
  text-align: center;
  border-radius: 8px;
  padding: 10px 18px;
  position: fixed;
  z-index: 10000;
  left: 50%;
  bottom: 140px;
  transform: translateX(-50%);
  font-size: 0.84rem;
  font-weight: 700;
  box-shadow: 0 4px 16px rgba(0,0,0,0.3);
}

#toast.show {
  visibility: visible;
  animation: fadein 0.3s, fadeout 0.3s 2s;
}

@keyframes fadein { from { opacity: 0; bottom: 100px; } to { opacity: 1; bottom: 140px; } }
@keyframes fadeout { from { opacity: 1; bottom: 140px; } to { opacity: 0; bottom: 100px; } }
</style>
</head>
<body>

<!-- Master Top Header -->
<header class="top-header">
  <div class="header-brand">
    <div class="header-badge">Swarm OS v4.0</div>
    <div class="header-title">Master Swarm Orchestrator and Multi-Subject Hub</div>
  </div>

  <div class="subject-selector-box">
    <span class="subject-label">Active Subject:</span>
    <select class="subject-select" id="subjectSelect" onchange="switchSubject(this.value)">
      <option value="polity-New">Polity-New (Active Swarm)</option>
      <option value="economy-New">Economy-New (Staging)</option>
      <option value="history-New">History-New (Roadmap)</option>
      <option value="geography-New">Geography-New (Roadmap)</option>
      <option value="mp-heritage-New">MP-Heritage-New (Roadmap)</option>
    </select>
  </div>
</header>

<!-- Top Command Bar -->
<div class="top-command-bar">
  <div class="stat-pills">
    <div class="stat-pill">Sub-Topics: <strong>""" + str(total_subtopics) + """</strong></div>
    <div class="stat-pill">Approved: <strong class="success" id="statApproved">0 of """ + str(total_subtopics) + """</strong></div>
    <div class="stat-pill">Branch: <strong>arena/861081c9-mp</strong></div>
    <div class="stat-pill">Swarm: <strong>Chief + Auditor 2 + Kilo</strong></div>
  </div>

  <div class="header-actions">
    <button class="btn-ctrl" onclick="saveActiveReview()">💾 Save Review</button>
    <button class="btn-ctrl success" onclick="exportApprovalsJSON()">📥 Export Approvals</button>
    <button class="btn-ctrl" id="themeBtn" onclick="toggleTheme()">🌙 Dark Mode</button>
  </div>
</div>

<!-- Three-Pane Workspace -->
<div class="workspace-container">

  <!-- PANE 1: Left Curriculum Tree -->
  <aside class="pane-left">
    <div class="pane-left-header">
      <input type="text" id="treeSearch" class="tree-search" placeholder="Search 64 sub-topics, acts..." oninput="filterTree()">
      <div class="filter-tags">
        <button class="filter-tag-btn active" id="btn-filter-all" onclick="setTreeStatusFilter('ALL')">All (64)</button>
        <button class="filter-tag-btn" id="btn-filter-approved" onclick="setTreeStatusFilter('APPROVED')">Approved (0)</button>
        <button class="filter-tag-btn" id="btn-filter-pending" onclick="setTreeStatusFilter('PENDING')">Pending (64)</button>
        <button class="filter-tag-btn" id="btn-filter-revision" onclick="setTreeStatusFilter('REVISION')">Revision (0)</button>
      </div>
    </div>

    <div class="tree-list" id="treeList">
"""

# Render tree items grouped by Part
current_part = None
for item in all_subtopics:
    part_id = item["part_id"]
    part_title = item["part_title"]
    sub_id = item["sub_id"]
    raw_id = sub_id.replace('.', '_')
    title = item["title"]

    if current_part != part_id:
        if current_part is not None:
            html_content += "      </div>\n"
        current_part = part_id
        html_content += f"""      <div class="tree-part-group" data-part="{part_id}">
        <div class="tree-part-header">
          <span>{html.escape(part_title.split(':')[0])}</span>
          <span class="batch-approve-link" onclick="batchApprovePart('{part_id}')">Approve Part</span>
        </div>
"""

    html_content += f"""        <div class="tree-item" id="tree-item-{raw_id}" data-subid="{sub_id}" data-search="{html.escape(title.lower())} {html.escape(item['chapter_title'].lower())}" onclick="selectSubtopic('{sub_id}')">
          <div class="tree-item-meta">
            <span class="tree-item-id">{sub_id}</span>
            <span class="pill-status pending" id="pill-{raw_id}">Pending</span>
          </div>
          <div class="tree-item-title">{html.escape(title)}</div>
        </div>
"""

html_content += """      </div>
    </div>
  </aside>

  <!-- PANE 2: Center Blueprint Canvas -->
  <main class="pane-center" id="paneCenter">
    <div class="blueprint-header-bar">
      <div class="blueprint-meta-breadcrumbs" id="canvasBreadcrumbs">Part 1 / Chapter 01A / Sub-Topic 01A.1</div>
      <div>
        <span class="pill-status pending" id="canvasStatusPill" style="font-size: 0.74rem; padding: 4px 10px;">PENDING REVIEW</span>
      </div>
    </div>

    <div class="blueprint-title-area">
      <h2 id="canvasTitle">The Royal Charter of 1600 and The Surat Mercantile Foothold (1600-1615)</h2>
    </div>

    <div class="blueprint-body">
      <!-- 1. Cognitive Flow -->
      <div class="station-card cognitive">
        <div class="station-card-label">🧠 1. Cognitive Progression and Research Flow</div>
        <div class="station-content" id="canvasCognitive">Loading cognitive flow...</div>
      </div>

      <!-- 2. Data Implementation -->
      <div class="station-card data">
        <div class="station-card-label">📚 2. Data and Primary Sources Implementation Plan</div>
        <div class="station-content" id="canvasData">Loading data implementation...</div>
      </div>

      <!-- 3. Static Inline SVG -->
      <div class="station-card svg">
        <div class="station-card-label">📐 3. Static Inline SVG Specification (Kilo / Cline)</div>
        <div class="station-content" id="canvasSvg">Loading SVG specification...</div>
      </div>

      <!-- 4. Omni Flow Scene Plate -->
      <div class="station-card image">
        <div class="station-card-label">🎨 4. Omni Flow 16:9 Historical Scene Plate Prompt</div>
        <div class="station-content" id="canvasImage">Loading scene plate prompt...</div>
      </div>

      <!-- 5. Current Affairs -->
      <div class="station-card current">
        <div class="station-card-label">⚖️ 5. Station 5: Verified Current Affairs (2020-2024+)</div>
        <div class="station-content" id="canvasCurrent">Loading current affairs...</div>
      </div>

      <!-- 6. Mains Models -->
      <div class="station-card mains">
        <div class="station-card-label">✍️ 6. MPPSC Mains Answer Writing Architecture (3/5/11 Markers)</div>
        <div class="station-content" id="canvasMains">Loading mains models...</div>
      </div>
    </div>
  </main>

  <!-- PANE 3: Right Multi-Agent Dispatch Desk -->
  <aside class="pane-right">
    <div class="pane-right-tabs">
      <div class="pane-right-tab active" id="tab-btn-dispatch" onclick="switchRightTab('dispatch')">🤖 AI Dispatch Desk</div>
      <div class="pane-right-tab" id="tab-btn-review" onclick="switchRightTab('review')">✍️ Your Review</div>
    </div>

    <div class="pane-right-content" id="paneRightContent">
      <!-- Tab 1: Dispatch Desk -->
      <div id="tabContentDispatch">
        <div style="font-size: 0.74rem; font-weight: 800; color: var(--text-muted); text-transform: uppercase; margin-bottom: 6px;">Select AI Dispatch Thread:</div>
        <select class="dispatch-thread-select" id="dispatchThreadSelect" onchange="updateDispatchPrompt()">
          <option value="chief-to-kilo">Chief -> Kilo: Blueprint Enhancement</option>
          <option value="kilo-to-aud2">Kilo -> Auditor 2: Submission for Forensic Audit</option>
          <option value="aud2-to-chief">Auditor 2 -> Chief: 100-Mark Audit Scorecard</option>
          <option value="chief-to-user">Chief -> User: Blueprint Milestone Sign-off</option>
        </select>

        <div style="font-size: 0.72rem; color: var(--text-muted); margin-top: 8px; margin-bottom: 4px;">Copy-Ready Prompt for Active Sub-Topic:</div>
        <div class="prompt-copy-box" id="promptCopyBox">Loading prompt...</div>

        <button class="copy-btn" onclick="copyActivePrompt()">📋 Copy Prompt to Clipboard</button>

        <div class="ingest-box">
          <div style="font-size: 0.74rem; font-weight: 800; color: var(--text-muted); text-transform: uppercase;">Paste Incoming Agent Response:</div>
          <textarea class="ingest-textarea" id="ingestTextarea" placeholder="Paste Kilo's or Auditor 2's return text here..."></textarea>
          <button class="btn-ctrl primary" style="width: 100%; justify-content: center;" onclick="ingestAgentResponse()">📥 Ingest &amp; Save Response</button>
        </div>
      </div>

      <!-- Tab 2: User Review & Directives Desk -->
      <div id="tabContentReview" style="display: none;">
        <div class="user-review-area">
          <div style="font-size: 0.74rem; font-weight: 800; color: var(--text-muted); text-transform: uppercase;">Your Review &amp; Directives:</div>
          <textarea class="review-textarea" id="userReviewText" placeholder="Add specific guidance (e.g. 'Add 45-sec ballpoint sketch of authority ladder', 'Add 2024 gazette numbers on reservation')..." oninput="markUnsavedActiveReview()"></textarea>

          <div class="quick-tags">
            <button class="quick-tag-btn" onclick="appendTagToReview('Add 45-sec ballpoint diagram sketch')">+ 11-Marker Sketch</button>
            <button class="quick-tag-btn" onclick="appendTagToReview('Emphasize 2024 Gazette data and notifications')">+ 2024 Gazette</button>
            <button class="quick-tag-btn" onclick="appendTagToReview('Include everyday analogy for complex legal term')">+ Everyday Analogy</button>
            <button class="quick-tag-btn" onclick="appendTagToReview('Pin MPPSC past 15-year question trend')">+ MPPSC 15-Yr Focus</button>
            <button class="quick-tag-btn" onclick="appendTagToReview('Include subaltern and tribal heritage context')">+ Tribal / MP Context</button>
          </div>

          <div class="review-actions">
            <button class="btn-approve-lg" onclick="approveActiveSubtopic()">✅ Approve Blueprint</button>
            <button class="btn-revision-lg" onclick="requestRevisionActiveSubtopic()">⚠️ Request Revision</button>
          </div>
        </div>
      </div>
    </div>
  </aside>

</div>

<!-- BOTTOM DOCK: Living Roadmap Kanban -->
<div class="bottom-dock">
  <div class="dock-header">
    <span>Living Multi-Stage Swarm Roadmap ("What To Do Further")</span>
    <span style="font-family: var(--font-mono); font-size: 0.68rem;">Branch: arena/861081c9-mp &bull; Port: 8092</span>
  </div>

  <div class="dock-kanban-cols">
    <div class="dock-col">
      <div class="dock-col-title">1. Backlog (64 Sub-topics)</div>
      <div class="dock-card"><span>All 10 Parts Blueprint Specs</span><span style="color: #60a5fa;">Cataloged</span></div>
    </div>
    <div class="dock-col">
      <div class="dock-col-title">2. In Peer Review (Kilo)</div>
      <div class="dock-card"><span>Parts 1 &amp; 2 Pedagogical Review</span><span style="color: #fbbf24;">In Flight</span></div>
    </div>
    <div class="dock-col">
      <div class="dock-col-title">3. Forensic Audit (Auditor 2)</div>
      <div class="dock-card"><span>AC-1 to AC-7 Verification &amp; Scorecard</span><span style="color: #a78bfa;">Queued</span></div>
    </div>
    <div class="dock-col">
      <div class="dock-col-title">4. Approved for Production</div>
      <div class="dock-card" id="kanbanApprovedCount"><span>0 Sub-topics Approved</span><span style="color: #34d399;">Ready</span></div>
    </div>
  </div>
</div>

<div id="toast">Copied to clipboard!</div>

<script>
const SUBTOPICS_DATA = """ + json.dumps(all_subtopics) + """;
const SUB_IDS = """ + json.dumps(sub_ids) + """;
let activeSubId = '01A.1';
let currentTreeStatusFilter = 'ALL';

window.addEventListener('DOMContentLoaded', () => {
  // Theme check
  const savedTheme = localStorage.getItem('orchestrator_theme');
  if (savedTheme === 'dark') {
    document.body.classList.add('dark-theme');
    document.getElementById('themeBtn').innerText = '☀️ Light Mode';
  }

  // Restore subtopic statuses
  SUB_IDS.forEach(subId => {
    const rawId = subId.replace('.', '_');
    const st = localStorage.getItem('blueprint_status_' + rawId);
    const pill = document.getElementById('pill-' + rawId);
    if (pill) {
      if (st === 'APPROVED') {
        pill.innerText = 'Approved';
        pill.className = 'pill-status approved';
      } else if (st === 'REVISION') {
        pill.innerText = 'Revision';
        pill.className = 'pill-status revision';
      }
    }
  });

  // Select initial subtopic
  selectSubtopic('01A.1');
  updateCounts();
});

function selectSubtopic(subId) {
  activeSubId = subId;
  const rawId = subId.replace('.', '_');

  // Highlight active tree item
  document.querySelectorAll('.tree-item').forEach(el => el.classList.remove('active'));
  const activeTreeItem = document.getElementById('tree-item-' + rawId);
  if (activeTreeItem) activeTreeItem.classList.add('active');

  // Find subtopic data
  const data = SUBTOPICS_DATA.find(s => s.sub_id === subId);
  if (!data) return;

  // Update center canvas
  document.getElementById('canvasBreadcrumbs').innerText = data.part_title.split(':')[0] + ' / ' + data.chapter_title + ' (' + data.chapter_file + ') / ' + data.sub_id;
  document.getElementById('canvasTitle').innerText = data.title;
  document.getElementById('canvasCognitive').innerText = data.cognitive_flow;
  document.getElementById('canvasData').innerText = data.data_implementation;
  document.getElementById('canvasSvg').innerText = data.svg_implementation;
  document.getElementById('canvasImage').innerText = data.image_implementation;
  document.getElementById('canvasCurrent').innerText = data.current_affairs;
  document.getElementById('canvasMains').innerText = data.mains_answers;

  // Status pill
  const st = localStorage.getItem('blueprint_status_' + rawId) || 'PENDING';
  const canvasPill = document.getElementById('canvasStatusPill');
  if (st === 'APPROVED') {
    canvasPill.innerText = '✅ APPROVED BY USER';
    canvasPill.className = 'pill-status approved';
  } else if (st === 'REVISION') {
    canvasPill.innerText = '⚠️ REVISION REQUESTED';
    canvasPill.className = 'pill-status revision';
  } else {
    canvasPill.innerText = 'PENDING REVIEW';
    canvasPill.className = 'pill-status pending';
  }

  // Restore user review text
  const savedReview = localStorage.getItem('blueprint_review_' + rawId) || '';
  document.getElementById('userReviewText').value = savedReview;

  // Update dispatch prompt
  updateDispatchPrompt();
}

function updateDispatchPrompt() {
  const data = SUBTOPICS_DATA.find(s => s.sub_id === activeSubId);
  if (!data) return;

  const thread = document.getElementById('dispatchThreadSelect').value;
  let promptText = '';

  if (thread === 'chief-to-kilo') {
    promptText = `TASK FOR KILO (BLUEPRINT REVIEW):\\n\\nSub-Topic: ${data.sub_id} - ${data.title}\\nChapter: ${data.chapter_title} (${data.chapter_file})\\n\\nReview the cognitive progression, SVG layout, and Station 5 current affairs against AC-1 to AC-7.\\nSuggest enhancements, analogies, and 45-second sketches in:\\npolity-New/04-analysis-and-audits/peer-reviews/kilo/\\n\\nZero-Dash Rule strictly enforced.`;
  } else if (thread === 'kilo-to-aud2') {
    promptText = `SUBMISSION FOR FORENSIC AUDIT (AUDITOR 2):\\n\\nSub-Topic: ${data.sub_id} - ${data.title}\\nStatus: Ready for compliance audit.\\nChecks completed: 0 dashes, canonical sources pinned, SVG visual-twin defined.\\n\\nPlease issue 100-mark evaluation scorecard in:\\npolity-New/04-analysis-and-audits/forensic-audits/auditor-2/`;
  } else if (thread === 'aud2-to-chief') {
    promptText = `AUDITOR 2 AUDIT RETURN & SCORECARD:\\n\\nSub-Topic: ${data.sub_id} - ${data.title}\\nScorecard Verdict: [100/100 PASS] / [REVISION DIRECTIVE]\\nViolations: None detected / [Specify]\\nStatus: Cleared for Master Inventory Merge.`;
  } else if (thread === 'chief-to-user') {
    promptText = `USER APPROVAL REQUEST:\\n\\nSub-Topic: ${data.sub_id} - ${data.title}\\nAuditor 2 has verified compliance (100/100).\\nReady for user ratification in Master Orchestrator WebApp before production HTML authoring in polity-New/06-production-src/.`;
  }

  document.getElementById('promptCopyBox').innerText = promptText;
}

function copyActivePrompt() {
  const text = document.getElementById('promptCopyBox').innerText;
  navigator.clipboard.writeText(text).then(() => {
    showToast('Copied prompt to clipboard!');
  }).catch(() => {
    showToast('Copied text!');
  });
}

function switchRightTab(tabName) {
  if (tabName === 'dispatch') {
    document.getElementById('tabContentDispatch').style.display = 'block';
    document.getElementById('tabContentReview').style.display = 'none';
    document.getElementById('tab-btn-dispatch').classList.add('active');
    document.getElementById('tab-btn-review').classList.remove('active');
  } else {
    document.getElementById('tabContentDispatch').style.display = 'none';
    document.getElementById('tabContentReview').style.display = 'block';
    document.getElementById('tab-btn-dispatch').classList.remove('active');
    document.getElementById('tab-btn-review').classList.add('active');
  }
}

function approveActiveSubtopic() {
  const rawId = activeSubId.replace('.', '_');
  localStorage.setItem('blueprint_status_' + rawId, 'APPROVED');
  saveActiveReview();
  selectSubtopic(activeSubId);
  updateCounts();
  showToast('Approved ' + activeSubId + '!');
}

function requestRevisionActiveSubtopic() {
  const rawId = activeSubId.replace('.', '_');
  localStorage.setItem('blueprint_status_' + rawId, 'REVISION');
  saveActiveReview();
  selectSubtopic(activeSubId);
  updateCounts();
  showToast('Revision requested for ' + activeSubId + '!');
}

function batchApprovePart(partId) {
  const items = SUBTOPICS_DATA.filter(s => s.part_id === partId);
  items.forEach(item => {
    const rawId = item.sub_id.replace('.', '_');
    localStorage.setItem('blueprint_status_' + rawId, 'APPROVED');
    const pill = document.getElementById('pill-' + rawId);
    if (pill) {
      pill.innerText = 'Approved';
      pill.className = 'pill-status approved';
    }
  });
  updateCounts();
  if (items.some(s => s.sub_id === activeSubId)) {
    selectSubtopic(activeSubId);
  }
  showToast('Approved all sub-topics in ' + partId + '!');
}

function saveActiveReview() {
  const rawId = activeSubId.replace('.', '_');
  const val = document.getElementById('userReviewText').value.trim();
  if (val) {
    localStorage.setItem('blueprint_review_' + rawId, val);
  } else {
    localStorage.removeItem('blueprint_review_' + rawId);
  }
  showToast('Review saved for ' + activeSubId);
}

function appendTagToReview(tag) {
  const ta = document.getElementById('userReviewText');
  if (ta.value.trim().length > 0) {
    ta.value += '\\n- ' + tag;
  } else {
    ta.value = '- ' + tag;
  }
  saveActiveReview();
}

function markUnsavedActiveReview() {
  // auto-save on typing
  const rawId = activeSubId.replace('.', '_');
  localStorage.setItem('blueprint_review_' + rawId, document.getElementById('userReviewText').value);
}

function updateCounts() {
  let approved = 0;
  let revision = 0;
  let pending = 0;

  SUB_IDS.forEach(subId => {
    const rawId = subId.replace('.', '_');
    const st = localStorage.getItem('blueprint_status_' + rawId);
    if (st === 'APPROVED') approved++;
    else if (st === 'REVISION') revision++;
    else pending++;
  });

  document.getElementById('statApproved').innerText = approved + ' of ' + SUB_IDS.length;
  document.getElementById('kanbanApprovedCount').innerHTML = '<span>' + approved + ' Sub-topics Approved</span><span style="color: #34d399;">Ready</span>';

  document.getElementById('btn-filter-all').innerText = 'All (' + SUB_IDS.length + ')';
  document.getElementById('btn-filter-approved').innerText = 'Approved (' + approved + ')';
  document.getElementById('btn-filter-pending').innerText = 'Pending (' + pending + ')';
  document.getElementById('btn-filter-revision').innerText = 'Revision (' + revision + ')';
}

function setTreeStatusFilter(st) {
  currentTreeStatusFilter = st;
  ['all', 'approved', 'pending', 'revision'].forEach(k => {
    const btn = document.getElementById('btn-filter-' + k);
    if (btn) btn.classList.remove('active');
  });
  const activeBtn = document.getElementById('btn-filter-' + st.toLowerCase());
  if (activeBtn) activeBtn.classList.add('active');
  filterTree();
}

function filterTree() {
  const query = document.getElementById('treeSearch').value.toLowerCase().trim();

  SUBTOPICS_DATA.forEach(data => {
    const rawId = data.sub_id.replace('.', '_');
    const itemEl = document.getElementById('tree-item-' + rawId);
    if (!itemEl) return;

    const textSearch = (itemEl.getAttribute('data-search') || '') + ' ' + data.sub_id.toLowerCase();
    const st = localStorage.getItem('blueprint_status_' + rawId) || 'PENDING';

    let matchQuery = (!query || textSearch.includes(query));
    let matchStatus = true;
    if (currentTreeStatusFilter === 'APPROVED') matchStatus = (st === 'APPROVED');
    else if (currentTreeStatusFilter === 'REVISION') matchStatus = (st === 'REVISION');
    else if (currentTreeStatusFilter === 'PENDING') matchStatus = (st !== 'APPROVED' && st !== 'REVISION');

    if (matchQuery && matchStatus) {
      itemEl.style.display = 'flex';
    } else {
      itemEl.style.display = 'none';
    }
  });
}

function ingestAgentResponse() {
  const text = document.getElementById('ingestTextarea').value.trim();
  if (!text) {
    showToast('Please paste a response first!');
    return;
  }
  // Store ingested response
  const rawId = activeSubId.replace('.', '_');
  localStorage.setItem('ingested_response_' + rawId, text);
  document.getElementById('ingestTextarea').value = '';
  showToast('Ingested response for ' + activeSubId + '! Saved locally.');
}

function exportApprovalsJSON() {
  const exportData = {};
  let count = 0;
  SUB_IDS.forEach(subId => {
    const rawId = subId.replace('.', '_');
    const st = localStorage.getItem('blueprint_status_' + rawId) || 'PENDING';
    const rev = localStorage.getItem('blueprint_review_' + rawId) || '';
    exportData[subId] = {
      status: st,
      review: rev
    };
    if (st !== 'PENDING' || rev !== '') count++;
  });

  const blob = new Blob([JSON.stringify(exportData, null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'mppsc_swarm_approvals.json';
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
  showToast('Exported ' + count + ' approvals to JSON!');
}

function toggleTheme() {
  document.body.classList.toggle('dark-theme');
  const isDark = document.body.classList.contains('dark-theme');
  localStorage.setItem('orchestrator_theme', isDark ? 'dark' : 'light');
  document.getElementById('themeBtn').innerText = isDark ? '☀️ Light Mode' : '🌙 Dark Mode';
}

function switchSubject(subject) {
  if (subject !== 'polity-New') {
    alert('Subject ' + subject + ' roadmap is staged. Switching active view to ' + subject + ' directory structure.');
  }
}

function showToast(msg) {
  const t = document.getElementById('toast');
  t.innerText = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 2000);
}
</script>
</body>
</html>
"""

output_path = "orchestrator/MASTER-ORCHESTRATOR.html"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Generated {output_path} successfully. Total subtopics: {total_subtopics}")

