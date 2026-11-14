import re

with open("subjects/polity/app.py", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Models block
text = text.replace("color: #93c5fd;", "color: var(--accent);")
text = text.replace("color: #34d399;", "color: var(--emerald);")
text = text.replace("color: #fbbf24;", "color: var(--amber);")
text = text.replace("color: #e2e8f0;", "color: var(--text-secondary);")
text = text.replace("background: rgba(255,255,255,0.03);", "background: var(--bg);")
text = text.replace("background: var(--card);", "background: #ffffff;")

# 2. Subtopic nav item
target_nav = "background: {'#2563eb' if is_sel else 'transparent'}; color: {'#fff' if is_sel else '#cbd5e1'};"
replace_nav = "background: {'var(--accent-light)' if is_sel else 'transparent'}; color: {'var(--accent)' if is_sel else 'var(--text-secondary)'}; border: 1px solid {'var(--accent-border)' if is_sel else 'transparent'}; font-weight: {'700' if is_sel else '500'};"
text = text.replace(target_nav, replace_nav)

target_nav_sub = "color: {'#bfdbfe' if is_sel else '#94a3b8'};"
replace_nav_sub = "color: {'var(--accent)' if is_sel else 'var(--text-muted)'};"
text = text.replace(target_nav_sub, replace_nav_sub)

# 3. MP & Sketch blocks
text = text.replace("background: rgba(139, 92, 246, 0.1); border: 1px solid rgba(139, 92, 246, 0.3);",
                    "background: var(--purple-light); border: 1px solid var(--purple-border);")
text = text.replace("color: #c4b5fd;", "color: #6b21a8;")
text = text.replace("color: #e9d5ff;", "color: #3b0764;")

text = text.replace("background: rgba(245, 158, 11, 0.1); border: 1px solid rgba(245, 158, 11, 0.3);",
                    "background: var(--amber-light); border: 1px solid var(--amber-border);")
text = text.replace("color: #fde68a;", "color: #92400e;")
text = text.replace("color: #fef3c7;", "color: #78350f;")

# 4. Table strengths & gaps colors in book-coverage
text = text.replace("color: #a7f3d0;", "color: #065f46; font-size: 0.86rem; line-height: 1.5;")
text = text.replace("color: #fca5a5;", "color: #991b1b; font-size: 0.86rem; line-height: 1.5;")
text = text.replace("color: #c4b5fd; margin-bottom: 0.5rem;", "color: var(--purple); margin-bottom: 0.5rem;")

# 5. Topic breakdown colors
text = text.replace("background: rgba(16, 185, 129, 0.08); border: 1px solid rgba(16, 185, 129, 0.25);",
                    "background: var(--emerald-light); border: 1px solid var(--emerald-border);")
text = text.replace("color: #6ee7b7;", "color: #065f46;")
text = text.replace("color: #d1fae5;", "color: #044e39;")

text = text.replace("background: rgba(239, 68, 68, 0.08); border: 1px solid rgba(239, 68, 68, 0.25);",
                    "background: var(--rose-light); border: 1px solid var(--rose-border);")
text = text.replace("color: #fca5a5;", "color: #991b1b;")
text = text.replace("color: #fee2e2;", "color: #7f1d1d;")

text = text.replace("background: rgba(59, 130, 246, 0.08); border: 1px solid rgba(59, 130, 246, 0.25);",
                    "background: var(--accent-light); border: 1px solid var(--accent-border);")
text = text.replace("color: #93c5fd;", "color: #1e40af;")
text = text.replace("color: #e0e7ff;", "color: #1e3a8a;")

# 6. PDF Viewer
text = text.replace("background: #111;", "background: #ffffff;")
text = text.replace("color: #60a5fa;", "color: var(--accent);")
text = text.replace("color: #cbd5e1; background: rgba(0,0,0,0.3);", "color: var(--text-secondary); background: #f8fafc; border: 1px solid var(--border);")

# 7. Research Vault
target_file_nav = "background: {'#2563eb' if is_sel else 'rgba(255,255,255,0.03)'}; color: {'#fff' if is_sel else '#cbd5e1'}; font-size: 0.82rem; font-weight: 600;"
replace_file_nav = "background: {'var(--accent-light)' if is_sel else '#ffffff'}; color: {'var(--accent)' if is_sel else 'var(--text-secondary)'}; border: 1px solid {'var(--accent-border)' if is_sel else 'var(--border)'}; font-size: 0.82rem; font-weight: {'700' if is_sel else '500'};"
text = text.replace(target_file_nav, replace_file_nav)
text = text.replace("color: #60a5fa; font-size: 1.15rem;", "color: var(--accent); font-size: 1.15rem;")

# Add markdown prose styles
md_styles = """
    #rendered-markdown h1, #rendered-markdown h2, #rendered-markdown h3, #rendered-markdown h4 {
      color: var(--text);
      margin-top: 1.25rem;
      margin-bottom: 0.5rem;
      font-weight: 800;
    }
    #rendered-markdown h1 { font-size: 1.45rem; border-bottom: 2px solid var(--border); padding-bottom: 0.4rem; }
    #rendered-markdown h2 { font-size: 1.25rem; border-bottom: 1px solid var(--border); padding-bottom: 0.3rem; }
    #rendered-markdown h3 { font-size: 1.05rem; }
    #rendered-markdown p { margin-bottom: 0.85rem; color: var(--text-secondary); line-height: 1.65; }
    #rendered-markdown ul, #rendered-markdown ol { padding-left: 1.5rem; margin-bottom: 1rem; color: var(--text-secondary); }
    #rendered-markdown li { margin-bottom: 0.35rem; }
    #rendered-markdown table { width: 100%; border-collapse: collapse; margin-bottom: 1.25rem; font-size: 0.88rem; }
    #rendered-markdown th, #rendered-markdown td { border: 1px solid var(--border); padding: 0.6rem 0.85rem; text-align: left; }
    #rendered-markdown th { background: #f8fafc; color: var(--text); font-weight: 800; }
    #rendered-markdown td { background: #ffffff; color: var(--text-secondary); }
    #rendered-markdown tr:hover td { background: #f8fafc; }
    #rendered-markdown code { background: #f1f5f9; border: 1px solid var(--border); color: #0f172a; padding: 0.15rem 0.35rem; border-radius: 4px; font-family: var(--font-mono); font-size: 0.85em; }
    #rendered-markdown pre { background: #f8fafc; border: 1px solid var(--border); padding: 1rem; border-radius: 6px; overflow-x: auto; margin-bottom: 1rem; }
    #rendered-markdown pre code { background: transparent; border: none; padding: 0; }
    #rendered-markdown blockquote { border-left: 4px solid var(--accent); padding-left: 1rem; color: var(--text-muted); margin-bottom: 1rem; font-style: italic; background: var(--accent-light); padding: 0.75rem 1rem; border-radius: 0 6px 6px 0; }
    #rendered-markdown hr { border: none; border-top: 1px solid var(--border); margin: 1.5rem 0; }
"""

if "#rendered-markdown h1" not in text:
    text = text.replace("/* 4-PILLAR BOXES */", md_styles + "\n    /* 4-PILLAR BOXES */")

# Ensure zero dash
text = text.replace('\u2014', ' - ').replace('\u2013', ' - ')

with open("subjects/polity/app.py", "w", encoding="utf-8") as f:
    f.write(text)

print("subjects/polity/app.py successfully upgraded to modern readable matte light UI!")
