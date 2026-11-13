# tools/build_simple_orchestrator.py
# Rebuilds the Master Orchestrator WebApp with an ultra-clean, minimalist, single-column reading UI.
# Eliminates all cramped split-panes and eliminates the bottom dock.
# Strictly adheres to Zero-Dash Invariant (0 em-dashes, 0 en-dashes).

import json
import os
import html

# Load master inventory
with open('polity-New/01-blueprints/master-inventory.json', 'r', encoding='utf-8') as f:
    syllabus = json.load(f)

# Flatten chapters
chapters = []
for p_idx, part in enumerate(syllabus):
    part_id = part["part_id"]
    part_title = part["part_title"]
    for ch in part["chapters"]:
        chapters.append({
            "part_id": part_id,
            "part_title": part_title,
            "chapter_id": ch["chapter_id"],
            "chapter_file": ch["chapter_file"],
            "chapter_title": ch["chapter_title"],
            "subtopics": ch["subtopics"]
        })

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Polity Blueprint Studio: Clean Reading and Review</title>
<style>
/* Clean, Minimalist, Distraction-Free Design (StudyForge Style) */
:root {
  --bg: #f8fafc;
  --surface: #ffffff;
  --surface-subtle: #f1f5f9;
  --header-bg: #090d16;
  --text: #0f172a;
  --text-body: #334155;
  --text-muted: #64748b;
  --border: #cbd5e1;
  --border-light: #e2e8f0;
  
  --primary: #1d4ed8;
  --primary-bg: #eff6ff;
  --accent: #b45309;
  --accent-light: #f59e0b;
  --success: #047857;
  --success-bg: #ecfdf5;
  --danger: #b91c1c;
  
  --font-serif: Georgia, Cambria, "Times New Roman", Times, serif;
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  --font-mono: SFMono-Regular, Menlo, Monaco, Consolas, monospace;
}

body.dark-theme {
  --bg: #0b0f19;
  --surface: #131c2e;
  --surface-subtle: #1e293b;
  --header-bg: #070a12;
  --text: #f8fafc;
  --text-body: #cbd5e1;
  --text-muted: #94a3b8;
  --border: #334155;
  --border-light: #1e293b;
  --primary-bg: rgba(29, 78, 216, 0.15);
  --success-bg: rgba(4, 120, 87, 0.15);
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: var(--font-sans);
  background: var(--bg);
  color: var(--text-body);
  line-height: 1.6;
  padding-bottom: 80px;
  transition: background-color 0.2s ease, color 0.2s ease;
}

/* Slim, Clean Header */
.top-nav {
  position: sticky;
  top: 0;
  z-index: 1000;
  background: var(--header-bg);
  color: #ffffff;
  padding: 12px 28px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 14px;
  border-bottom: 3px solid var(--accent-light);
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

.brand-group {
  display: flex;
  align-items: center;
  gap: 10px;
}

.brand-badge {
  background: rgba(245, 158, 11, 0.2);
  color: #fbbf24;
  font-family: var(--font-mono);
  font-size: 0.72rem;
  font-weight: 800;
  padding: 3px 8px;
  border-radius: 4px;
  border: 1px solid rgba(245, 158, 11, 0.4);
}

.brand-title {
  font-family: var(--font-serif);
  font-size: 1.15rem;
  font-weight: 700;
  color: #ffffff;
}

.nav-controls {
  display: flex;
  align-items: center;
  gap: 10px;
  flex-wrap: wrap;
}

.chapter-selector {
  background: #1e293b;
  color: #ffffff;
  border: 1.5px solid var(--accent-light);
  padding: 6px 14px;
  border-radius: 6px;
  font-size: 0.85rem;
  font-weight: 700;
  cursor: pointer;
  outline: none;
  max-width: 380px;
}

.btn-nav {
  background: #1e293b;
  color: #f1f5f9;
  border: 1px solid #475569;
  padding: 6px 12px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.15s ease;
}
.btn-nav:hover { background: #334155; color: #ffffff; }

.btn-approve-chapter {
  background: var(--success);
  color: #ffffff;
  border: none;
  padding: 7px 14px;
  border-radius: 6px;
  font-size: 0.82rem;
  font-weight: 700;
  cursor: pointer;
}
.btn-approve-chapter:hover { background: #065f46; }

/* Main Reading Canvas: Clean, Centered, Spacious */
.reading-container {
  max-width: 920px;
  margin: 28px auto;
  padding: 0 20px;
}

/* Chapter Overview Card */
.chapter-hero {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 24px 30px;
  margin-bottom: 24px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

.part-label {
  font-family: var(--font-mono);
  font-size: 0.76rem;
  font-weight: 800;
  color: var(--accent);
  text-transform: uppercase;
  margin-bottom: 4px;
}

.chapter-hero h1 {
  font-family: var(--font-serif);
  font-size: 1.7rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 8px;
}

.chapter-meta-line {
  font-size: 0.84rem;
  color: var(--text-muted);
  display: flex;
  align-items: center;
  gap: 14px;
  flex-wrap: wrap;
}

/* Sub-Topic Block: Clear, Sequential, Easy to Read */
.subtopic-card {
  background: var(--surface);
  border: 1.5px solid var(--border);
  border-radius: 12px;
  padding: 26px 30px;
  margin-bottom: 24px;
  box-shadow: 0 3px 10px rgba(0,0,0,0.03);
  transition: border-color 0.2s ease;
}

.subtopic-card.approved {
  border-left: 6px solid #10b981;
}

.subtopic-card.revision {
  border-left: 6px solid #f59e0b;
}

.subtopic-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
  flex-wrap: wrap;
  gap: 8px;
}

.sub-id-pill {
  background: var(--text);
  color: #ffffff;
  font-family: var(--font-mono);
  font-size: 0.76rem;
  font-weight: 800;
  padding: 3px 8px;
  border-radius: 4px;
}
body.dark-theme .sub-id-pill { background: #3b82f6; }

.status-badge {
  font-family: var(--font-mono);
  font-size: 0.72rem;
  font-weight: 800;
  padding: 3px 10px;
  border-radius: 12px;
  text-transform: uppercase;
}
.status-badge.pending { background: #e2e8f0; color: #475569; }
.status-badge.approved { background: var(--success-bg); color: var(--success); }
.status-badge.revision { background: #fef3c7; color: var(--accent); }

.subtopic-title {
  font-family: var(--font-serif);
  font-size: 1.3rem;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 18px;
}

/* Clean Sequential Content Sections */
.blueprint-step {
  margin-bottom: 16px;
  border-left: 3px solid var(--border);
  padding-left: 14px;
}

.blueprint-step.cognitive { border-left-color: var(--primary); }
.blueprint-step.data { border-left-color: #6366f1; }
.blueprint-step.svg { border-left-color: #10b981; }
.blueprint-step.image { border-left-color: #8b5cf6; }
.blueprint-step.current { border-left-color: #f59e0b; }
.blueprint-step.mains { border-left-color: #3b82f6; }

.step-label {
  font-size: 0.74rem;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.6px;
  color: var(--text-muted);
  margin-bottom: 4px;
  display: flex;
  align-items: center;
  gap: 6px;
}

.step-content {
  font-size: 0.92rem;
  line-height: 1.6;
  color: var(--text-body);
}

.step-content.cognitive-text {
  font-weight: 500;
  color: var(--text);
}

/* User Review & Decision Box right below the content */
.review-box-simple {
  margin-top: 22px;
  padding-top: 18px;
  border-top: 1.5px dashed var(--border);
  background: var(--surface-subtle);
  border-radius: 8px;
  padding: 16px 20px;
}

.review-box-title {
  font-size: 0.8rem;
  font-weight: 800;
  text-transform: uppercase;
  color: var(--text);
  margin-bottom: 8px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.review-textarea-simple {
  width: 100%;
  height: 80px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 6px;
  padding: 10px;
  font-family: var(--font-sans);
  font-size: 0.85rem;
  color: var(--text);
  outline: none;
  resize: vertical;
  margin-bottom: 10px;
}
.review-textarea-simple:focus { border-color: var(--primary); }

.review-controls-simple {
  display: flex;
  align-items: center;
  justify-content: space-between;
  flex-wrap: wrap;
  gap: 10px;
}

.quick-chips {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
}

.chip {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 3px 8px;
  border-radius: 12px;
  font-size: 0.72rem;
  font-weight: 600;
  cursor: pointer;
  color: var(--text-muted);
}
.chip:hover { color: var(--text); border-color: var(--text-muted); }

.decision-btn-group {
  display: flex;
  align-items: center;
  gap: 8px;
}

.btn-approve-sm {
  background: var(--success);
  color: #ffffff;
  border: none;
  padding: 6px 14px;
  border-radius: 6px;
  font-size: 0.8rem;
  font-weight: 700;
  cursor: pointer;
}
.btn-approve-sm:hover { background: #065f46; }

.btn-revision-sm {
  background: var(--accent);
  color: #ffffff;
  border: none;
  padding: 6px 14px;
  border-radius: 6px;
  font-size: 0.8rem;
  font-weight: 700;
  cursor: pointer;
}
.btn-revision-sm:hover { background: #92400e; }

.btn-copy-prompt {
  background: transparent;
  border: 1px solid var(--border);
  color: var(--text-muted);
  padding: 6px 10px;
  border-radius: 6px;
  font-size: 0.76rem;
  font-weight: 700;
  cursor: pointer;
}
.btn-copy-prompt:hover { color: var(--text); background: var(--surface); }

/* Toast */
#toast {
  visibility: hidden;
  min-width: 220px;
  background-color: #0f172a;
  color: #ffffff;
  text-align: center;
  border-radius: 8px;
  padding: 10px 18px;
  position: fixed;
  z-index: 10000;
  left: 50%;
  bottom: 30px;
  transform: translateX(-50%);
  font-size: 0.85rem;
  font-weight: 700;
  box-shadow: 0 4px 16px rgba(0,0,0,0.25);
}
#toast.show { visibility: visible; animation: fadein 0.3s, fadeout 0.3s 1.8s; }
@keyframes fadein { from { opacity: 0; bottom: 10px; } to { opacity: 1; bottom: 30px; } }
@keyframes fadeout { from { opacity: 1; bottom: 30px; } to { opacity: 0; bottom: 10px; } }
</style>
</head>
<body>

<!-- Slim Top Navigation -->
<nav class="top-nav">
  <div class="brand-group">
    <div class="brand-badge">StudyForge Clean</div>
    <div class="brand-title">Polity Blueprint Studio</div>
  </div>

  <div class="nav-controls">
    <button class="btn-nav" onclick="prevChapter()">&larr; Prev</button>
    <select class="chapter-selector" id="chapterSelect" onchange="renderChapter(parseInt(this.value))">
"""

for idx, ch in enumerate(chapters):
    html_content += f'      <option value="{idx}">{ch["chapter_id"]}: {html.escape(ch["chapter_title"])}</option>\n'

html_content += """    </select>
    <button class="btn-nav" onclick="nextChapter()">Next &rarr;</button>

    <button class="btn-approve-chapter" onclick="approveCurrentChapter()">Approve Chapter</button>
    <button class="btn-nav" onclick="exportJSON()">Export JSON</button>
    <button class="btn-nav" id="themeBtn" onclick="toggleTheme()">🌙 Theme</button>
  </div>
</nav>

<!-- Main Reading View -->
<main class="reading-container">
  <!-- Chapter Header Hero -->
  <div class="chapter-hero">
    <div class="part-label" id="heroPart">Part 1: Constitutional History</div>
    <h1 id="heroTitle">The Trading Company (1600 to 1757)</h1>
    <div class="chapter-meta-line">
      <span id="heroFile">File: 01a-trading-company.html</span>
      <span id="heroSubCount">Sub-Topics: 2</span>
      <span id="heroApprovalStatus" style="color: #10b981; font-weight: 700;">Status: 0 of 2 Approved</span>
    </div>
  </div>

  <!-- Sub-Topic Cards Container -->
  <div id="subtopicsContainer">
    <!-- Rendered dynamically by JavaScript -->
  </div>
</main>

<div id="toast">Directive saved!</div>

<script>
const CHAPTERS_DATA = """ + json.dumps(chapters) + """;
let currentChapterIndex = 0;

window.addEventListener('DOMContentLoaded', () => {
  const savedTheme = localStorage.getItem('clean_studio_theme');
  if (savedTheme === 'dark') {
    document.body.classList.add('dark-theme');
    document.getElementById('themeBtn').innerText = '☀️ Theme';
  }

  // Restore last chapter index if any
  const savedIdx = localStorage.getItem('clean_studio_ch_idx');
  if (savedIdx !== null && !isNaN(parseInt(savedIdx))) {
    currentChapterIndex = parseInt(savedIdx);
    document.getElementById('chapterSelect').value = currentChapterIndex;
  }

  renderChapter(currentChapterIndex);
});

function renderChapter(index) {
  if (index < 0 || index >= CHAPTERS_DATA.length) return;
  currentChapterIndex = index;
  localStorage.setItem('clean_studio_ch_idx', index);
  document.getElementById('chapterSelect').value = index;

  const ch = CHAPTERS_DATA[index];
  document.getElementById('heroPart').innerText = ch.part_title;
  document.getElementById('heroTitle').innerText = ch.chapter_id + ': ' + ch.chapter_title;
  document.getElementById('heroFile').innerText = 'File: ' + ch.chapter_file;
  document.getElementById('heroSubCount').innerText = 'Sub-Topics: ' + ch.subtopics.length;

  let approvedCount = 0;
  let containerHtml = '';

  ch.subtopics.forEach(sub => {
    const rawId = sub.sub_id.replace('.', '_');
    const st = localStorage.getItem('blueprint_status_' + rawId) || 'PENDING';
    const review = localStorage.getItem('blueprint_review_' + rawId) || '';

    let cardClass = 'subtopic-card';
    let statusText = 'PENDING REVIEW';
    let statusClass = 'status-badge pending';

    if (st === 'APPROVED') {
      cardClass += ' approved';
      statusText = 'APPROVED';
      statusClass = 'status-badge approved';
      approvedCount++;
    } else if (st === 'REVISION') {
      cardClass += ' revision';
      statusText = 'NEEDS REVISION';
      statusClass = 'status-badge revision';
    }

    containerHtml += `
      <article class="${cardClass}" id="card-${rawId}">
        <div class="subtopic-header">
          <span class="sub-id-pill">${sub.sub_id}</span>
          <span class="${statusClass}" id="badge-${rawId}">${statusText}</span>
        </div>

        <h2 class="subtopic-title">${escapeHtml(sub.title)}</h2>

        <!-- 1. Cognitive Progression -->
        <div class="blueprint-step cognitive">
          <div class="step-label">1. How to Teach Step-by-Step (Cognitive Flow)</div>
          <div class="step-content cognitive-text">${escapeHtml(sub.cognitive_flow)}</div>
        </div>

        <!-- 2. Data Plan -->
        <div class="blueprint-step data">
          <div class="step-label">2. Data, Statutes and Primary Sources Plan</div>
          <div class="step-content">${escapeHtml(sub.data_implementation)}</div>
        </div>

        <!-- 3. SVG Visual Plan -->
        <div class="blueprint-step svg">
          <div class="step-label">3. Static Inline SVG Specification</div>
          <div class="step-content">${escapeHtml(sub.svg_implementation)}</div>
        </div>

        <!-- 4. Omni Image Plan -->
        <div class="blueprint-step image">
          <div class="step-label">4. Omni Flow 16:9 Historical Scene Plate Prompt</div>
          <div class="step-content"><em>${escapeHtml(sub.image_implementation)}</em></div>
        </div>

        <!-- 5. Current Affairs -->
        <div class="blueprint-step current">
          <div class="step-label">5. Station 5: Verified Current Affairs (2020-2024+)</div>
          <div class="step-content">${escapeHtml(sub.current_affairs)}</div>
        </div>

        <!-- 6. Mains Answers -->
        <div class="blueprint-step mains">
          <div class="step-label">6. MPPSC Mains Answer Models (3, 5 and 11 Markers)</div>
          <div class="step-content" style="font-family: var(--font-mono); font-size: 0.85rem;">${escapeHtml(sub.mains_answers)}</div>
        </div>

        <!-- User Review Box -->
        <div class="review-box-simple">
          <div class="review-box-title">
            <span>Your Notes &amp; Directives</span>
            <span id="save-status-${rawId}" style="font-size: 0.72rem; color: var(--text-muted); font-weight: normal;">Saved locally</span>
          </div>

          <textarea class="review-textarea-simple" id="review-${rawId}" placeholder="Type any specific changes or guidance here..." oninput="autoSaveReview('${rawId}')">${escapeHtml(review)}</textarea>

          <div class="review-controls-simple">
            <div class="quick-chips">
              <span class="chip" onclick="addChip('${rawId}', 'Add 45-sec ballpoint diagram sketch')">+ 11-Marker Sketch</span>
              <span class="chip" onclick="addChip('${rawId}', 'Emphasize 2024 Gazette data and notifications')">+ 2024 Gazette</span>
              <span class="chip" onclick="addChip('${rawId}', 'Include everyday analogy for complex legal term')">+ Everyday Analogy</span>
              <span class="chip" onclick="addChip('${rawId}', 'Pin MPPSC past 15-year question trend')">+ MPPSC Focus</span>
            </div>

            <div class="decision-btn-group">
              <button class="btn-copy-prompt" onclick="copyPrompt('${sub.sub_id}')">📋 Copy for AI</button>
              <button class="btn-revision-sm" onclick="setSubtopicStatus('${rawId}', 'REVISION')">⚠️ Request Changes</button>
              <button class="btn-approve-sm" onclick="setSubtopicStatus('${rawId}', 'APPROVED')">✅ Approve</button>
            </div>
          </div>
        </div>
      </article>
    `;
  });

  document.getElementById('subtopicsContainer').innerHTML = containerHtml;
  document.getElementById('heroApprovalStatus').innerText = 'Status: ' + approvedCount + ' of ' + ch.subtopics.length + ' Approved';
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

function prevChapter() {
  if (currentChapterIndex > 0) {
    renderChapter(currentChapterIndex - 1);
  }
}

function nextChapter() {
  if (currentChapterIndex < CHAPTERS_DATA.length - 1) {
    renderChapter(currentChapterIndex + 1);
  }
}

function setSubtopicStatus(rawId, status) {
  localStorage.setItem('blueprint_status_' + rawId, status);
  const card = document.getElementById('card-' + rawId);
  const badge = document.getElementById('badge-' + rawId);

  if (status === 'APPROVED') {
    if (card) { card.classList.remove('revision'); card.classList.add('approved'); }
    if (badge) { badge.innerText = 'APPROVED'; badge.className = 'status-badge approved'; }
    showToast('Approved ' + rawId.replace('_', '.'));
  } else {
    if (card) { card.classList.remove('approved'); card.classList.add('revision'); }
    if (badge) { badge.innerText = 'NEEDS REVISION'; badge.className = 'status-badge revision'; }
    showToast('Marked for revision: ' + rawId.replace('_', '.'));
  }

  // Update hero counter
  updateHeroCounter();
}

function approveCurrentChapter() {
  const ch = CHAPTERS_DATA[currentChapterIndex];
  ch.subtopics.forEach(sub => {
    const rawId = sub.sub_id.replace('.', '_');
    localStorage.setItem('blueprint_status_' + rawId, 'APPROVED');
    const card = document.getElementById('card-' + rawId);
    const badge = document.getElementById('badge-' + rawId);
    if (card) { card.classList.remove('revision'); card.classList.add('approved'); }
    if (badge) { badge.innerText = 'APPROVED'; badge.className = 'status-badge approved'; }
  });
  updateHeroCounter();
  showToast('Approved all sub-topics in Chapter ' + ch.chapter_id + '!');
}

function updateHeroCounter() {
  const ch = CHAPTERS_DATA[currentChapterIndex];
  let approvedCount = 0;
  ch.subtopics.forEach(sub => {
    const rawId = sub.sub_id.replace('.', '_');
    if (localStorage.getItem('blueprint_status_' + rawId) === 'APPROVED') approvedCount++;
  });
  document.getElementById('heroApprovalStatus').innerText = 'Status: ' + approvedCount + ' of ' + ch.subtopics.length + ' Approved';
}

function autoSaveReview(rawId) {
  const text = document.getElementById('review-' + rawId).value;
  localStorage.setItem('blueprint_review_' + rawId, text);
  const indicator = document.getElementById('save-status-' + rawId);
  if (indicator) {
    indicator.innerText = 'Saved';
    indicator.style.color = '#10b981';
  }
}

function addChip(rawId, text) {
  const ta = document.getElementById('review-' + rawId);
  if (ta.value.trim().length > 0) {
    ta.value += '\\n- ' + text;
  } else {
    ta.value = '- ' + text;
  }
  autoSaveReview(rawId);
  showToast('Added note');
}

function copyPrompt(subId) {
  const ch = CHAPTERS_DATA[currentChapterIndex];
  const sub = ch.subtopics.find(s => s.sub_id === subId);
  if (!sub) return;

  const promptText = `TASK FOR KILO / IMPLEMENTOR:\\n\\nSub-Topic: ${sub.sub_id} - ${sub.title}\\nChapter: ${ch.chapter_title} (${ch.chapter_file})\\n\\nCognitive Flow: ${sub.cognitive_flow}\\nSVG Specification: ${sub.svg_implementation}\\nStation 5 Current Affairs: ${sub.current_affairs}\\nMains Models: ${sub.mains_answers}\\n\\nEnforce Zero-Dash rule strictly.`;

  navigator.clipboard.writeText(promptText).then(() => {
    showToast('Copied prompt for ' + subId + '!');
  });
}

function exportJSON() {
  const data = {};
  let count = 0;
  CHAPTERS_DATA.forEach(ch => {
    ch.subtopics.forEach(sub => {
      const rawId = sub.sub_id.replace('.', '_');
      const st = localStorage.getItem('blueprint_status_' + rawId) || 'PENDING';
      const rev = localStorage.getItem('blueprint_review_' + rawId) || '';
      data[sub.sub_id] = { status: st, review: rev };
      if (st !== 'PENDING' || rev !== '') count++;
    });
  });

  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'polity_chapter_reviews.json';
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
  showToast('Exported ' + count + ' reviews to JSON!');
}

function toggleTheme() {
  document.body.classList.toggle('dark-theme');
  const isDark = document.body.classList.contains('dark-theme');
  localStorage.setItem('clean_studio_theme', isDark ? 'dark' : 'light');
  document.getElementById('themeBtn').innerText = isDark ? '☀️ Theme' : '🌙 Theme';
}

function escapeHtml(text) {
  if (!text) return '';
  const div = document.createElement('div');
  div.innerText = text;
  return div.innerHTML;
}

function showToast(msg) {
  const t = document.getElementById('toast');
  t.innerText = msg;
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 1800);
}
</script>
</body>
</html>
"""

# Write to both orchestrator/MASTER-ORCHESTRATOR.html and polity-New/MASTER-ORCHESTRATOR.html
paths = [
    "orchestrator/MASTER-ORCHESTRATOR.html",
    "polity-New/MASTER-ORCHESTRATOR.html"
]

for p in paths:
    with open(p, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"Generated {p} successfully. Total chapters: {len(chapters)}")
