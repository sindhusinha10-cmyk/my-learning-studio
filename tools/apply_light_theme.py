"""
Apply modern readable light mode with matte colors across subjects/polity/app.py and subjects/polity/blueprint-studio.html.
Ensures 100% Zero-Dash compliance.
"""

import os
import re

APP_PY_PATH = "subjects/polity/app.py"
STUDIO_PATH = "subjects/polity/blueprint-studio.html"

def update_app_py():
    with open(APP_PY_PATH, "r", encoding="utf-8") as f:
        code = f.read()

    # 1. Update get_base_css() in app.py
    old_css_pattern = r"def get_base_css\(\):\s*return \"\"\"[\s\S]*?\"\"\""
    
    new_css = '''def get_base_css():
    return """
    :root {
      --bg: #f8fafc;
      --panel: #ffffff;
      --card: #ffffff;
      --card-hover: #f1f5f9;
      --border: #e2e8f0;
      --border-subtle: #cbd5e1;
      --accent: #2563eb;
      --accent-hover: #1d4ed8;
      --accent-light: #eff6ff;
      --accent-border: #bfdbfe;
      --emerald: #059669;
      --emerald-light: #ecfdf5;
      --emerald-border: #a7f3d0;
      --amber: #d97706;
      --amber-light: #fffbeb;
      --amber-border: #fde68a;
      --rose: #dc2626;
      --rose-light: #fef2f2;
      --rose-border: #fecaca;
      --purple: #7c3aed;
      --purple-light: #f5f3ff;
      --purple-border: #ddd6fe;
      --text: #0f172a;
      --text-secondary: #334155;
      --text-muted: #64748b;
      --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      --font-mono: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      background: var(--bg);
      color: var(--text-secondary);
      font-family: var(--font-sans);
      line-height: 1.6;
      font-size: 15px;
      min-height: 100vh;
      display: flex;
      flex-direction: column;
    }
    a { color: var(--accent); text-decoration: none; }
    a:hover { text-decoration: underline; }
    
    /* LIGHT MATTE HEADER */
    .app-header {
      background: rgba(255, 255, 255, 0.96);
      backdrop-filter: blur(8px);
      border-bottom: 1px solid var(--border);
      padding: 0.75rem 2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      position: sticky;
      top: 0;
      z-index: 100;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
    }
    .brand-logo {
      background: linear-gradient(135deg, var(--accent), var(--purple));
      color: #ffffff;
      font-weight: 900;
      font-size: 1.1rem;
      width: 36px;
      height: 36px;
      border-radius: 8px;
      display: flex;
      align-items: center;
      justify-content: center;
    }
    .brand-title { font-weight: 800; font-size: 1.05rem; color: var(--text); }
    .brand-sub { font-size: 0.72rem; color: var(--text-muted); font-family: var(--font-mono); }
    .nav-links { display: flex; gap: 0.5rem; }
    .nav-link {
      padding: 0.45rem 0.85rem;
      border-radius: 6px;
      color: var(--text-secondary);
      font-weight: 600;
      font-size: 0.85rem;
      transition: all 0.15s ease;
      border: 1px solid transparent;
    }
    .nav-link:hover {
      background: #f1f5f9;
      color: var(--text);
      text-decoration: none;
    }
    .nav-link.active {
      background: var(--accent-light);
      color: var(--accent);
      border-color: var(--accent-border);
      font-weight: 700;
    }
    .btn {
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      padding: 0.45rem 0.85rem;
      border-radius: 6px;
      font-size: 0.82rem;
      font-weight: 700;
      cursor: pointer;
      border: none;
      transition: all 0.15s ease;
      text-decoration: none;
    }
    .btn-studio {
      background: #ffffff;
      color: var(--accent);
      border: 1px solid var(--accent-border);
    }
    .btn-studio:hover {
      background: var(--accent-light);
      text-decoration: none;
    }
    
    /* LAYOUT CONTAINERS */
    .container {
      max-width: 1400px;
      margin: 0 auto;
      padding: 2rem;
      flex: 1;
      width: 100%;
    }
    .hero-banner {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 2rem;
      margin-bottom: 2rem;
      display: flex;
      justify-content: space-between;
      align-items: center;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
    }
    .hero-title { font-size: 1.85rem; font-weight: 900; color: var(--text); margin-bottom: 0.4rem; }
    .hero-desc { color: var(--text-secondary); font-size: 0.95rem; max-width: 750px; }
    
    /* STATS GRID */
    .stats-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
      gap: 1rem;
      margin-bottom: 2rem;
    }
    .stat-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 1.25rem;
      display: flex;
      flex-direction: column;
      gap: 0.25rem;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }
    .stat-num { font-size: 1.85rem; font-weight: 900; color: var(--text); }
    .stat-label { font-size: 0.78rem; text-transform: uppercase; color: var(--text-muted); font-weight: 700; }
    
    /* CARDS & PANELS */
    .card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 1.5rem;
      margin-bottom: 1.5rem;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }
    .card-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 1rem;
      border-bottom: 1px solid var(--border);
      padding-bottom: 0.75rem;
    }
    .card-title { font-size: 1.15rem; font-weight: 800; color: var(--text); }
    
    /* TABLES */
    .data-table {
      width: 100%;
      border-collapse: collapse;
      font-size: 0.88rem;
    }
    .data-table th, .data-table td {
      padding: 0.75rem 1rem;
      border: 1px solid var(--border);
      text-align: left;
    }
    .data-table th {
      background: #f8fafc;
      color: #1e293b;
      font-weight: 800;
      text-transform: uppercase;
      font-size: 0.75rem;
      letter-spacing: 0.05em;
    }
    .data-table td {
      background: #ffffff;
      color: var(--text-secondary);
    }
    .data-table tr:hover td {
      background: #f8fafc;
    }
    
    /* BADGES */
    .badge {
      display: inline-flex;
      align-items: center;
      padding: 0.2rem 0.5rem;
      border-radius: 4px;
      font-size: 0.72rem;
      font-weight: 700;
    }
    .badge-blue { background: var(--accent-light); color: #1e40af; border: 1px solid var(--accent-border); }
    .badge-green { background: var(--emerald-light); color: #065f46; border: 1px solid var(--emerald-border); }
    .badge-amber { background: var(--amber-light); color: #92400e; border: 1px solid var(--amber-border); }
    .badge-purple { background: var(--purple-light); color: #5b21b6; border: 1px solid var(--purple-border); }
    
    /* SPLIT VIEW */
    .split-layout {
      display: grid;
      grid-template-columns: 340px 1fr;
      gap: 1.5rem;
      height: calc(100vh - 140px);
    }
    .sidebar-panel {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 10px;
      overflow-y: auto;
      padding: 1rem;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }
    .content-panel {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: 10px;
      overflow-y: auto;
      padding: 1.5rem;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.02);
    }
    
    /* SEARCH INPUT */
    .search-input {
      width: 100%;
      background: #ffffff;
      border: 1px solid var(--border-subtle);
      border-radius: 6px;
      padding: 0.6rem 0.85rem;
      color: var(--text);
      font-size: 0.88rem;
      margin-bottom: 1rem;
      outline: none;
      transition: border-color 0.15s;
    }
    .search-input:focus {
      border-color: var(--accent);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
    }
    
    /* 4-PILLAR BOXES */
    .pillar-box {
      border-radius: 6px;
      padding: 0.85rem 1rem;
      margin-bottom: 0.75rem;
      font-size: 0.86rem;
    }
    .pillar-why { background: var(--accent-light); border-left: 4px solid var(--accent); color: #1e40af; }
    .pillar-how { background: var(--emerald-light); border-left: 4px solid var(--emerald); color: #065f46; }
    .pillar-outcome { background: var(--amber-light); border-left: 4px solid var(--amber); color: #92400e; }
    .pillar-trap { background: var(--rose-light); border-left: 4px solid var(--rose); color: #991b1b; }
    
    @media (max-width: 900px) {
      .split-layout { grid-template-columns: 1fr; height: auto; }
      .app-header { flex-direction: column; gap: 0.75rem; }
    }
    """'''

    code = re.sub(old_css_pattern, new_css, code)

    # 2. Replace hardcoded dark-mode inline styles in templates
    replacements = [
        ('<h3 style="font-size: 1.15rem; font-weight: 800; margin-bottom: 1rem; color: #fff;">',
         '<h3 style="font-size: 1.15rem; font-weight: 800; margin-bottom: 1rem; color: var(--text);">'),
        ('<h4 style="font-size: 0.9rem; font-weight: 800; color: #fff; margin-bottom: 0.5rem; text-transform: uppercase;',
         '<h4 style="font-size: 0.9rem; font-weight: 800; color: var(--text); margin-bottom: 0.5rem; text-transform: uppercase;'),
        ('<h2 style="font-size: 1.35rem; font-weight: 900; color: #fff; margin-top: 0.4rem;">',
         '<h2 style="font-size: 1.35rem; font-weight: 900; color: var(--text); margin-top: 0.4rem;">'),
        ('<h4 style="font-size: 0.95rem; font-weight: 800; color: #fff; margin-bottom: 0.6rem;">',
         '<h4 style="font-size: 0.95rem; font-weight: 800; color: var(--text); margin-bottom: 0.6rem;">'),
        ('<h4 style="font-size: 0.95rem; font-weight: 800; color: #fff; margin: 1.25rem 0 0.6rem 0;">',
         '<h4 style="font-size: 0.95rem; font-weight: 800; color: var(--text); margin: 1.25rem 0 0.6rem 0;">'),
        ('<td style="font-weight: 800; color: #fff;">',
         '<td style="font-weight: 800; color: var(--text);">'),
        ('<h3 style="font-size: 1.15rem; font-weight: 800; color: #fff; margin-top: 0.35rem;">',
         '<h3 style="font-size: 1.15rem; font-weight: 800; color: var(--text); margin-top: 0.35rem;">'),
        ('<h2 style="font-size: 1.35rem; font-weight: 800; color: #fff;">PDF Vault',
         '<h2 style="font-size: 1.35rem; font-weight: 800; color: var(--text);">PDF Vault'),
        ('<h4 style="font-size: 0.85rem; font-weight: 800; color: #fff; margin-bottom: 0.5rem; text-transform: uppercase;',
         '<h4 style="font-size: 0.85rem; font-weight: 800; color: var(--text); margin-bottom: 0.5rem; text-transform: uppercase;'),
        ('<div style="font-weight: 700; color: #fff; margin: 0.35rem 0;">',
         '<div style="font-weight: 700; color: var(--text); margin: 0.35rem 0;">'),
        ('active_class = "border-blue" if is_selected else ""',
         'active_class = "active-subtopic" if is_selected else ""'),
        # Styling for active subtopic in blueprint view
        ('''<style>{get_base_css()}</style>''',
         '''<style>{get_base_css()}
    .subtopic-item {
      padding: 0.75rem;
      border: 1px solid var(--border);
      border-radius: 6px;
      margin-bottom: 0.5rem;
      cursor: pointer;
      background: #ffffff;
      transition: all 0.15s;
    }
    .subtopic-item:hover {
      background: var(--card-hover);
      border-color: var(--border-subtle);
    }
    .subtopic-item.active-subtopic {
      background: var(--accent-light);
      border-color: var(--accent);
      color: var(--accent);
      font-weight: 700;
    }
    .subtopic-title {
      font-weight: 700;
      font-size: 0.88rem;
      color: var(--text);
    }
    .active-subtopic .subtopic-title {
      color: var(--accent);
    }
    .pdf-file-item {
      padding: 0.6rem 0.85rem;
      border-radius: 6px;
      margin-bottom: 0.4rem;
      cursor: pointer;
      border: 1px solid var(--border);
      background: #ffffff;
      color: var(--text-secondary);
      font-size: 0.85rem;
      transition: all 0.15s;
    }
    .pdf-file-item:hover {
      background: var(--card-hover);
      color: var(--text);
    }
    .pdf-file-item.active {
      background: var(--accent-light);
      border-color: var(--accent);
      color: var(--accent);
      font-weight: 700;
    }
         </style>''')
    ]

    for old, new in replacements:
        if old in code:
            code = code.replace(old, new)
        else:
            print("Note: target not found for replacement:", old[:50])

    # Ensure zero dash
    code = code.replace('\u2014', ' - ').replace('\u2013', ' - ')

    with open(APP_PY_PATH, "w", encoding="utf-8") as f:
        f.write(code)
    print("Updated app.py for modern readable light mode!")

def update_studio_header():
    with open(STUDIO_PATH, "r", encoding="utf-8") as f:
        studio = f.read()

    # Change studio header to matte light mode
    old_header_css = """/* TOP APP BAR */
header {
  background: var(--navy);
  color: #ffffff;
  padding: 0.65rem 1.5rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 3px solid var(--accent);
  position: sticky;
  top: 0;
  z-index: 100;
  box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);
}"""

    new_header_css = """/* TOP APP BAR (MODERN LIGHT MATTE) */
header {
  background: #ffffff;
  color: var(--navy);
  padding: 0.65rem 1.5rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 2px solid var(--border);
  position: sticky;
  top: 0;
  z-index: 100;
  box-shadow: 0 1px 3px rgba(0,0,0,0.04);
}"""

    if old_header_css in studio:
        studio = studio.replace(old_header_css, new_header_css)
        print("Updated studio header CSS!")
    else:
        print("Studio header CSS target not found exactly, searching partial...")
        studio = re.sub(r'/\* TOP APP BAR \*/\s*header\s*\{[^}]+\}', new_header_css, studio)

    # Change quick-jump-select in studio
    old_select_css = """.quick-jump-select {
  background: var(--navy-light);
  color: #ffffff;
  border: 1px solid #334155;"""

    new_select_css = """.quick-jump-select {
  background: var(--slate-50);
  color: var(--navy);
  border: 1px solid var(--slate-300);"""

    if old_select_css in studio:
        studio = studio.replace(old_select_css, new_select_css)
        print("Updated studio select CSS!")

    # Change secondary buttons in studio header
    old_btn_sec = """.btn-secondary { background: #1e293b; color: #f8fafc; border: 1px solid #334155; }
.btn-secondary:hover { background: #334155; }"""

    new_btn_sec = """.btn-secondary { background: var(--slate-50); color: var(--slate-700); border: 1px solid var(--slate-300); }
.btn-secondary:hover { background: var(--slate-200); color: var(--navy); }"""

    if old_btn_sec in studio:
        studio = studio.replace(old_btn_sec, new_btn_sec)
        print("Updated studio secondary buttons CSS!")

    # Ensure zero dash
    studio = studio.replace('\u2014', ' - ').replace('\u2013', ' - ')

    with open(STUDIO_PATH, "w", encoding="utf-8") as f:
        f.write(studio)
    print("Updated blueprint-studio.html for light mode header!")

if __name__ == "__main__":
    update_app_py()
    update_studio_header()
