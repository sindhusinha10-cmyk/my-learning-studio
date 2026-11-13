# tools/build_master_blueprint_html.py
# Generates polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html
# Strictly adheres to Zero-Dash Invariant (0 em-dashes, 0 en-dashes).

import json
import html

# Load the 10-part syllabus inventory
with open('polity/work/polity_master_blueprint_inventory.json', 'r', encoding='utf-8') as f:
    syllabus = json.load(f)

# Collect all sub-topic IDs
sub_ids = []
for part in syllabus:
    for ch in part["chapters"]:
        for sub in ch["subtopics"]:
            sub_ids.append(sub["sub_id"])

total_subs = len(sub_ids)

html_out = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Polity Master Blueprint Studio: Multi-Agent Chapter Architecture and Review Deck</title>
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
  line-height: 1.55;
  padding-bottom: 90px;
  transition: background-color 0.2s ease, color 0.2s ease;
}

/* Master Header */
.top-header {
  background: var(--bg-header);
  color: #ffffff;
  padding: 26px 36px;
  border-bottom: 4px solid var(--accent-amber-light);
}

.top-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(245, 158, 11, 0.18);
  color: #fbbf24;
  font-family: var(--font-mono);
  font-size: 0.74rem;
  font-weight: 700;
  padding: 4px 12px;
  border-radius: 20px;
  border: 1px solid rgba(245, 158, 11, 0.4);
  margin-bottom: 8px;
  text-transform: uppercase;
  letter-spacing: 0.8px;
}

.top-header h1 {
  font-family: var(--font-serif);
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

/* Sticky Master Action Bar */
.sticky-command-bar {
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

body.dark-theme .sticky-command-bar {
  background: #0d1322;
  border-bottom-color: #243048;
  box-shadow: 0 4px 20px rgba(0,0,0,0.4);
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
  padding: 6px 14px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-family: var(--font-mono);
  color: var(--text-muted);
}
.stat-pill strong { color: var(--text-main); }
.stat-pill strong.success { color: #10b981; }

.action-buttons {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.btn {
  padding: 8px 16px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s ease;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  border: 1px solid transparent;
}

.btn-primary {
  background: #1d4ed8;
  color: #ffffff;
}
.btn-primary:hover { background: #1e40af; }

.btn-success {
  background: #047857;
  color: #ffffff;
}
.btn-success:hover { background: #065f46; }

.btn-theme {
  background: var(--bg-subtle);
  color: var(--text-main);
  border-color: var(--border-card);
}
.btn-theme:hover { background: var(--border-subtle); }

/* Filter & Navigation Bar */
.filter-bar {
  max-width: 1560px;
  margin: 18px auto 0 auto;
  padding: 0 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 14px;
}

.filter-group {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.filter-select {
  background: var(--bg-card);
  color: var(--text-main);
  border: 1.5px solid var(--border-card);
  padding: 7px 14px;
  border-radius: 6px;
  font-size: 0.85rem;
  font-weight: 600;
  outline: none;
  cursor: pointer;
}
.filter-select:focus { border-color: var(--primary-blue); }

.search-input {
  background: var(--bg-card);
  color: var(--text-main);
  border: 1.5px solid var(--border-card);
  padding: 7px 14px;
  border-radius: 6px;
  font-size: 0.85rem;
  width: 260px;
  outline: none;
}
.search-input:focus { border-color: var(--primary-blue); }

.tab-filter-btn {
  background: var(--bg-card);
  color: var(--text-muted);
  border: 1px solid var(--border-card);
  padding: 6px 14px;
  border-radius: 20px;
  font-size: 0.8rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s ease;
}
.tab-filter-btn:hover { color: var(--text-main); border-color: var(--text-muted); }
.tab-filter-btn.active {
  background: #1e293b;
  color: #ffffff;
  border-color: #1e293b;
}
body.dark-theme .tab-filter-btn.active {
  background: #3b82f6;
  border-color: #3b82f6;
}

/* Master Container */
.blueprint-container {
  max-width: 1560px;
  margin: 20px auto;
  padding: 0 24px;
  display: flex;
  flex-direction: column;
  gap: 28px;
}

/* Sub-Topic Blueprint Card */
.blueprint-card {
  background: var(--bg-card);
  border: 1.5px solid var(--border-card);
  border-radius: 12px;
  box-shadow: 0 3px 12px rgba(0,0,0,0.04);
  overflow: hidden;
  transition: transform 0.15s ease, box-shadow 0.15s ease, border-color 0.2s ease;
  position: relative;
}

.blueprint-card:hover {
  box-shadow: 0 8px 24px rgba(0,0,0,0.08);
}

.blueprint-card.approved {
  border-left: 6px solid #10b981;
}

.blueprint-card.revision {
  border-left: 6px solid #f59e0b;
}

/* Card Header */
.card-header {
  background: var(--bg-subtle);
  border-bottom: 1.5px solid var(--border-subtle);
  padding: 16px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 12px;
}

.header-meta {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.sub-id-badge {
  background: #0f172a;
  color: #ffffff;
  font-family: var(--font-mono);
  font-size: 0.78rem;
  font-weight: 800;
  padding: 4px 10px;
  border-radius: 6px;
}
body.dark-theme .sub-id-badge {
  background: #3b82f6;
}

.ch-badge {
  color: var(--text-muted);
  font-size: 0.84rem;
  font-weight: 600;
}

.approval-status-badge {
  font-family: var(--font-mono);
  font-size: 0.74rem;
  font-weight: 800;
  padding: 4px 12px;
  border-radius: 20px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.approval-status-badge.pending {
  background: var(--bg-subtle);
  color: var(--text-muted);
  border: 1px solid var(--border-card);
}

.approval-status-badge.approved {
  background: var(--success-emerald-bg);
  color: var(--success-emerald);
  border: 1px solid var(--success-emerald-border);
}

.approval-status-badge.revision {
  background: var(--accent-amber-bg);
  color: var(--accent-amber);
  border: 1px solid var(--accent-amber-border);
}

/* Sub-Topic Title Banner */
.card-title-banner {
  padding: 14px 24px;
  border-bottom: 1px solid var(--border-subtle);
}

.card-title-banner h3 {
  font-family: var(--font-serif);
  font-size: 1.25rem;
  color: var(--text-main);
  font-weight: 700;
  letter-spacing: -0.2px;
}

/* Two-Column Grid */
.card-grid {
  display: grid;
  grid-template-columns: 1.45fr 1fr;
  gap: 24px;
  padding: 24px;
}

@media (max-width: 1100px) {
  .card-grid { grid-template-columns: 1fr; }
}

/* Section Box Inside Card */
.blueprint-section {
  margin-bottom: 20px;
}
.blueprint-section:last-child { margin-bottom: 0; }

.section-label {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 0.76rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.7px;
  margin-bottom: 8px;
  color: var(--text-muted);
}

.content-box {
  background: var(--bg-subtle);
  border: 1px solid var(--border-subtle);
  border-radius: 8px;
  padding: 14px 16px;
  font-size: 0.88rem;
  line-height: 1.55;
  color: var(--text-body);
}

.cognitive-box {
  background: var(--primary-blue-bg);
  border-color: var(--primary-blue-border);
  color: var(--text-main);
  font-weight: 500;
}

.data-box {
  background: var(--bg-subtle);
  border-left: 3px solid #6366f1;
}

.svg-box {
  background: var(--success-emerald-bg);
  border-color: var(--success-emerald-border);
  border-left: 3px solid #10b981;
}

.image-box {
  background: var(--purple-regal-bg);
  border-color: var(--purple-regal-border);
  border-left: 3px solid #8b5cf6;
}

.current-affairs-box {
  background: var(--accent-amber-bg);
  border-color: var(--accent-amber-border);
  border-left: 3px solid #f59e0b;
}

.mains-box {
  background: var(--bg-subtle);
  border-left: 3px solid #3b82f6;
  font-family: var(--font-mono);
  font-size: 0.82rem;
}

/* Right Column Review Desk */
.review-desk {
  background: var(--bg-subtle);
  border: 1px solid var(--border-subtle);
  border-radius: 10px;
  padding: 20px;
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.review-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.review-title {
  font-size: 0.88rem;
  font-weight: 800;
  color: var(--text-main);
  display: flex;
  align-items: center;
  gap: 6px;
}

.user-textarea {
  width: 100%;
  height: 200px;
  background: var(--bg-card);
  color: var(--text-main);
  border: 1.5px solid var(--border-card);
  border-radius: 8px;
  padding: 12px 14px;
  font-family: var(--font-sans);
  font-size: 0.88rem;
  line-height: 1.5;
  resize: vertical;
  outline: none;
  transition: border-color 0.2s ease;
}
.user-textarea:focus {
  border-color: var(--primary-blue);
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
}

.quick-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.quick-tag-btn {
  background: var(--bg-card);
  border: 1px solid var(--border-card);
  border-radius: 4px;
  padding: 4px 10px;
  font-size: 0.72rem;
  font-weight: 700;
  color: var(--text-muted);
  cursor: pointer;
  transition: all 0.15s ease;
}
.quick-tag-btn:hover {
  background: #e2e8f0;
  color: var(--text-main);
  border-color: var(--text-muted);
}
body.dark-theme .quick-tag-btn:hover {
  background: #334155;
  color: #ffffff;
}

.decision-actions {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
  margin-top: 6px;
}

.btn-approve {
  background: #047857;
  color: #ffffff;
  padding: 8px 16px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-weight: 700;
  border: none;
  cursor: pointer;
  transition: background 0.15s ease;
}
.btn-approve:hover { background: #065f46; }

.btn-revision {
  background: #b45309;
  color: #ffffff;
  padding: 8px 16px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-weight: 700;
  border: none;
  cursor: pointer;
  transition: background 0.15s ease;
}
.btn-revision:hover { background: #92400e; }

.btn-save-sm {
  background: transparent;
  color: var(--text-main);
  border: 1px solid var(--border-card);
  padding: 8px 14px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-weight: 700;
  cursor: pointer;
}
.btn-save-sm:hover { background: var(--border-subtle); }

/* Toast Notification */
#toast {
  visibility: hidden;
  min-width: 280px;
  background-color: #0f172a;
  color: #ffffff;
  text-align: center;
  border-radius: 8px;
  padding: 12px 20px;
  position: fixed;
  z-index: 10000;
  left: 50%;
  bottom: 30px;
  transform: translateX(-50%);
  font-size: 0.88rem;
  font-weight: 700;
  box-shadow: 0 4px 16px rgba(0,0,0,0.3);
}

#toast.show {
  visibility: visible;
  animation: fadein 0.3s, fadeout 0.3s 2.2s;
}

@keyframes fadein {
  from { bottom: 0; opacity: 0; }
  to { bottom: 30px; opacity: 1; }
}

@keyframes fadeout {
  from { bottom: 30px; opacity: 1; }
  to { bottom: 0; opacity: 0; }
}
</style>
</head>
<body>

<!-- Master Top Banner -->
<header class="top-header">
  <div class="top-badge">MPPSC Sovereign Curriculum Blueprint Engine</div>
  <h1>Polity Master Blueprint Studio: 64 Sub-Topic Architecture Deck</h1>
  <p>Every sub-topic structured with Step-by-Step Cognitive Ladder, Data Implementation Plan, Static SVG Spec with Visual-Twin, Omni Flow 16:9 Scene Plate, Station 5 Current Affairs (2020-2024+), and 3/5/11-Marker Mains Models. Review and approve each blueprint below.</p>
</header>

<!-- Sticky Command Bar -->
<div class="sticky-command-bar">
  <div class="stat-pills">
    <div class="stat-pill">Sub-Topics: <strong>""" + str(total_subs) + """</strong></div>
    <div class="stat-pill">Approved: <strong class="success" id="approvedCountDisplay">0 of """ + str(total_subs) + """</strong></div>
    <div class="stat-pill">Parts: <strong>10</strong></div>
    <div class="stat-pill">Production Target: <strong>polity-New/</strong></div>
  </div>
  <div class="action-buttons">
    <button class="btn btn-primary" onclick="saveAllReviews()">💾 Save All Reviews</button>
    <button class="btn btn-success" onclick="exportBlueprintApprovals()">📥 Export JSON Approvals</button>
    <button class="btn btn-theme" id="themeBtn" onclick="toggleTheme()">🌙 Dark Mode</button>
  </div>
</div>

<!-- Filters Bar -->
<div class="filter-bar">
  <div class="filter-group">
    <select id="partFilter" class="filter-select" onchange="applyFilters()">
      <option value="ALL">All 10 Parts</option>
"""

for p in syllabus:
    html_out += f'      <option value="{p["part_id"]}">{html.escape(p["part_title"])}</option>\n'

html_out += """    </select>

    <input type="text" id="searchInput" class="search-input" placeholder="Search keywords, articles, statutes..." oninput="applyFilters()">
  </div>

  <div class="filter-group">
    <button class="tab-filter-btn active" id="filter-all" onclick="setStatusFilter('ALL')">All (64)</button>
    <button class="tab-filter-btn" id="filter-approved" onclick="setStatusFilter('APPROVED')">Approved (0)</button>
    <button class="tab-filter-btn" id="filter-pending" onclick="setStatusFilter('PENDING')">Pending (64)</button>
    <button class="tab-filter-btn" id="filter-revision" onclick="setStatusFilter('REVISION')">Revision (0)</button>
  </div>
</div>

<!-- Main Blueprint Container -->
<main class="blueprint-container" id="blueprintContainer">
"""

# Render subtopic cards
for part in syllabus:
    part_id = part["part_id"]
    part_title = part["part_title"]
    for ch in part["chapters"]:
        ch_id = ch["chapter_id"]
        ch_file = ch["chapter_file"]
        ch_title = ch["chapter_title"]
        for sub in ch["subtopics"]:
            sub_id = sub["sub_id"]
            raw_id = sub_id.replace('.', '_')
            title = sub["title"]
            cog = sub["cognitive_flow"]
            data_plan = sub["data_implementation"]
            svg_plan = sub["svg_implementation"]
            img_plan = sub["image_implementation"]
            ca_plan = sub["current_affairs"]
            mains_plan = sub["mains_answers"]

            card_html = f"""
  <!-- Subtopic Blueprint Card: {sub_id} -->
  <article class="blueprint-card" id="card-{raw_id}" data-part="{part_id}" data-subid="{sub_id}" data-search="{html.escape(title.lower())} {html.escape(ch_title.lower())} {html.escape(cog.lower())}">
    <div class="card-header">
      <div class="header-meta">
        <span class="sub-id-badge">{sub_id}</span>
        <span class="ch-badge">{html.escape(ch_title)} ({ch_file})</span>
        <span style="font-size: 0.78rem; color: var(--text-muted);">&bull; {html.escape(part_title.split(':')[0])}</span>
      </div>
      <div>
        <span class="approval-status-badge pending" id="status-{raw_id}">PENDING REVIEW</span>
      </div>
    </div>

    <div class="card-title-banner">
      <h3>{html.escape(title)}</h3>
    </div>

    <div class="card-grid">
      <!-- Left Column: The Blueprint Architecture -->
      <div class="blueprint-details">
        <!-- 1. Cognitive Flow -->
        <div class="blueprint-section">
          <div class="section-label">🧠 1. Cognitive Progression and Research Flow</div>
          <div class="content-box cognitive-box">{html.escape(cog)}</div>
        </div>

        <!-- 2. Data Implementation -->
        <div class="blueprint-section">
          <div class="section-label">📚 2. Data and Primary Sources Implementation Plan</div>
          <div class="content-box data-box">{html.escape(data_plan)}</div>
        </div>

        <!-- 3. Static Inline SVG -->
        <div class="blueprint-section">
          <div class="section-label">📐 3. Static Inline SVG Specification (Kilo / Cline)</div>
          <div class="content-box svg-box">{html.escape(svg_plan)}</div>
        </div>

        <!-- 4. Omni Scene Plate -->
        <div class="blueprint-section">
          <div class="section-label">🎨 4. Omni Flow 16:9 Historical Scene Plate Prompt</div>
          <div class="content-box image-box">{html.escape(img_plan)}</div>
        </div>

        <!-- 5. Station 5: Current Affairs -->
        <div class="blueprint-section">
          <div class="section-label">⚖️ 5. Station 5: Verified Current Affairs (2020-2024+)</div>
          <div class="content-box current-affairs-box">{html.escape(ca_plan)}</div>
        </div>

        <!-- 6. Mains Answer Models -->
        <div class="blueprint-section">
          <div class="section-label">✍️ 6. MPPSC Mains Answer Writing Architecture (3/5/11 Markers)</div>
          <div class="content-box mains-box">{html.escape(mains_plan)}</div>
        </div>
      </div>

      <!-- Right Column: User Review & Swarm Directives Desk -->
      <div class="review-desk">
        <div class="review-header">
          <div class="review-title">✍️ Your Review and Directives</div>
          <span style="font-size: 0.74rem; color: var(--text-muted);" id="save-indicator-{raw_id}">Persisted locally</span>
        </div>

        <textarea id="review-{raw_id}" class="user-textarea" placeholder="Add specific guidance for this sub-topic (e.g. 'Add 45-sec ballpoint sketch of authority ladder', 'Add 2024 gazette numbers on reservation', 'Use cricket analogy for Westminster vs President')..." oninput="markUnsaved('{raw_id}')"></textarea>

        <div class="quick-tags">
          <button class="quick-tag-btn" onclick="appendTag('{raw_id}', 'Add 45-sec ballpoint diagram sketch')">+ 11-Marker Sketch</button>
          <button class="quick-tag-btn" onclick="appendTag('{raw_id}', 'Emphasize 2024 Gazette data and notifications')">+ 2024 Gazette Data</button>
          <button class="quick-tag-btn" onclick="appendTag('{raw_id}', 'Include everyday analogy for complex legal term')">+ Everyday Analogy</button>
          <button class="quick-tag-btn" onclick="appendTag('{raw_id}', 'Pin MPPSC past 15-year question trend')">+ MPPSC 15-Yr Focus</button>
          <button class="quick-tag-btn" onclick="appendTag('{raw_id}', 'Include subaltern and tribal heritage context')">+ Tribal / MP Context</button>
        </div>

        <div class="decision-actions">
          <button class="btn-approve" onclick="approveBlueprint('{raw_id}')">✅ Approve Blueprint</button>
          <button class="btn-revision" onclick="requestRevision('{raw_id}')">⚠️ Request Revision</button>
          <button class="btn-save-sm" onclick="saveSingleReview('{raw_id}')">Save Notes</button>
        </div>
      </div>
    </div>
  </article>
"""
            html_out += card_html

html_out += """
</main>

<div id="toast">Directive saved successfully!</div>

<script>
const subIds = """ + json.dumps(sub_ids) + """;
let currentStatusFilter = 'ALL';

// Theme Toggle
function toggleTheme() {
  document.body.classList.toggle('dark-theme');
  const isDark = document.body.classList.contains('dark-theme');
  localStorage.setItem('polity_blueprint_theme', isDark ? 'dark' : 'light');
  document.getElementById('themeBtn').innerText = isDark ? '☀️ Light Mode' : '🌙 Dark Mode';
}

// Initial Load
window.addEventListener('DOMContentLoaded', () => {
  const savedTheme = localStorage.getItem('polity_blueprint_theme');
  if (savedTheme === 'dark') {
    document.body.classList.add('dark-theme');
    document.getElementById('themeBtn').innerText = '☀️ Light Mode';
  }

  // Restore reviews and statuses
  subIds.forEach(rawSubId => {
    const id = rawSubId.replace('.', '_');
    const savedStatus = localStorage.getItem('blueprint_status_' + id);
    const savedReview = localStorage.getItem('blueprint_review_' + id);

    if (savedReview) {
      const ta = document.getElementById('review-' + id);
      if (ta) ta.value = savedReview;
    }

    if (savedStatus === 'APPROVED') {
      setCardApproved(id);
    } else if (savedStatus === 'REVISION') {
      setCardRevision(id);
    }
  });

  updateCounts();
});

function markUnsaved(id) {
  const ind = document.getElementById('save-indicator-' + id);
  if (ind) {
    ind.innerText = '⏳ Unsaved changes...';
    ind.style.color = '#f59e0b';
  }
}

function saveSingleReview(id) {
  const ta = document.getElementById('review-' + id);
  if (ta) {
    const val = ta.value.trim();
    if (val) {
      localStorage.setItem('blueprint_review_' + id, val);
    } else {
      localStorage.removeItem('blueprint_review_' + id);
    }
  }
  const ind = document.getElementById('save-indicator-' + id);
  if (ind) {
    ind.innerText = '✅ Saved';
    ind.style.color = '#10b981';
  }
  showToast('Saved notes for ' + id.replace('_', '.'));
}

function appendTag(id, tagText) {
  const ta = document.getElementById('review-' + id);
  if (ta) {
    if (ta.value.trim().length > 0) {
      ta.value += '\\n- ' + tagText;
    } else {
      ta.value = '- ' + tagText;
    }
    markUnsaved(id);
  }
}

function approveBlueprint(id) {
  localStorage.setItem('blueprint_status_' + id, 'APPROVED');
  saveSingleReview(id);
  setCardApproved(id);
  updateCounts();
  showToast('Approved Blueprint ' + id.replace('_', '.') + '!');
}

function requestRevision(id) {
  localStorage.setItem('blueprint_status_' + id, 'REVISION');
  saveSingleReview(id);
  setCardRevision(id);
  updateCounts();
  showToast('Revision Requested for ' + id.replace('_', '.') + '!');
}

function setCardApproved(id) {
  const card = document.getElementById('card-' + id);
  const status = document.getElementById('status-' + id);
  if (card) {
    card.classList.remove('revision');
    card.classList.add('approved');
  }
  if (status) {
    status.innerText = '✅ APPROVED';
    status.className = 'approval-status-badge approved';
  }
}

function setCardRevision(id) {
  const card = document.getElementById('card-' + id);
  const status = document.getElementById('status-' + id);
  if (card) {
    card.classList.remove('approved');
    card.classList.add('revision');
  }
  if (status) {
    status.innerText = '⚠️ REVISION';
    status.className = 'approval-status-badge revision';
  }
}

function updateCounts() {
  let approved = 0;
  let revision = 0;
  let pending = 0;

  subIds.forEach(rawSubId => {
    const id = rawSubId.replace('.', '_');
    const st = localStorage.getItem('blueprint_status_' + id);
    if (st === 'APPROVED') approved++;
    else if (st === 'REVISION') revision++;
    else pending++;
  });

  const appDisplay = document.getElementById('approvedCountDisplay');
  if (appDisplay) appDisplay.innerText = approved + ' of ' + subIds.length;

  document.getElementById('filter-all').innerText = 'All (' + subIds.length + ')';
  document.getElementById('filter-approved').innerText = 'Approved (' + approved + ')';
  document.getElementById('filter-pending').innerText = 'Pending (' + pending + ')';
  document.getElementById('filter-revision').innerText = 'Revision (' + revision + ')';
}

function saveAllReviews() {
  subIds.forEach(rawSubId => {
    const id = rawSubId.replace('.', '_');
    const ta = document.getElementById('review-' + id);
    if (ta && ta.value.trim()) {
      localStorage.setItem('blueprint_review_' + id, ta.value.trim());
      const ind = document.getElementById('save-indicator-' + id);
      if (ind) {
        ind.innerText = '✅ Saved';
        ind.style.color = '#10b981';
      }
    }
  });
  showToast('All reviews saved to LocalStorage!');
}

function exportBlueprintApprovals() {
  const data = {};
  let total = 0;
  subIds.forEach(rawSubId => {
    const id = rawSubId.replace('.', '_');
    const status = localStorage.getItem('blueprint_status_' + id) || 'PENDING';
    const review = localStorage.getItem('blueprint_review_' + id) || '';
    data[rawSubId] = {
      status: status,
      user_directive: review
    };
    if (status !== 'PENDING' || review !== '') total++;
  });

  const jsonStr = JSON.stringify(data, null, 2);
  const blob = new Blob([jsonStr], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'polity_blueprint_approvals.json';
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
  showToast('Exported ' + total + ' blueprint review entries to JSON!');
}

function setStatusFilter(status) {
  currentStatusFilter = status;
  ['all', 'approved', 'pending', 'revision'].forEach(k => {
    const btn = document.getElementById('filter-' + k);
    if (btn) btn.classList.remove('active');
  });
  const activeBtn = document.getElementById('filter-' + status.toLowerCase());
  if (activeBtn) activeBtn.classList.add('active');
  applyFilters();
}

function applyFilters() {
  const partVal = document.getElementById('partFilter').value;
  const searchVal = document.getElementById('searchInput').value.toLowerCase().trim();

  subIds.forEach(rawSubId => {
    const id = rawSubId.replace('.', '_');
    const card = document.getElementById('card-' + id);
    if (!card) return;

    const cardPart = card.getAttribute('data-part');
    const cardSearch = card.getAttribute('data-search') || '';
    const st = localStorage.getItem('blueprint_status_' + id) || 'PENDING';

    let matchPart = (partVal === 'ALL' || cardPart === partVal);
    let matchSearch = (!searchVal || cardSearch.includes(searchVal));
    let matchStatus = true;
    if (currentStatusFilter === 'APPROVED') matchStatus = (st === 'APPROVED');
    else if (currentStatusFilter === 'REVISION') matchStatus = (st === 'REVISION');
    else if (currentStatusFilter === 'PENDING') matchStatus = (st !== 'APPROVED' && st !== 'REVISION');

    if (matchPart && matchSearch && matchStatus) {
      card.style.display = 'block';
    } else {
      card.style.display = 'none';
    }
  });
}

function showToast(msg) {
  const t = document.getElementById('toast');
  t.innerText = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 2200);
}
</script>
</body>
</html>
"""

output_path = 'polity/work/POLITY-MASTER-BLUEPRINT-STUDIO.html'
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_out)

print(f"Generated {output_path} successfully. Total sub-topics: {total_subs}")

