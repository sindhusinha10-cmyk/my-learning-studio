#!/usr/bin/env python3
"""Syncs Auditor 3 mailboxes into a live self-refreshing split-screen HTML monitor for the user."""
import datetime
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
DISPATCH_FILE = ROOT / 'work' / 'mailboxes' / 'auditor-3' / 'DISPATCH.md'
REPLY_FILE = ROOT / 'work' / 'mailboxes' / 'auditor-3' / 'REPLY.md'
OUT_HTML = ROOT / 'work' / 'auditor-3' / 'LIVE-MONITOR.html'

def md_to_simple_html(text: str) -> str:
    # Basic markdown formatting without dependencies
    lines = text.splitlines()
    html_lines = []
    in_list = False
    
    for line in lines:
        s = line.strip()
        if s.startswith('### '):
            if in_list: html_lines.append('</ul>'); in_list = False
            html_lines.append(f'<h3>{s[4:]}</h3>')
        elif s.startswith('## '):
            if in_list: html_lines.append('</ul>'); in_list = False
            html_lines.append(f'<h2>{s[3:]}</h2>')
        elif s.startswith('# '):
            if in_list: html_lines.append('</ul>'); in_list = False
            html_lines.append(f'<h1>{s[2:]}</h1>')
        elif s.startswith('- ') or s.startswith('* '):
            if not in_list: html_lines.append('<ul>'); in_list = True
            html_lines.append(f'<li>{s[2:]}</li>')
        elif re.match(r'^\d+\.\s+', s):
            if in_list: html_lines.append('</ul>'); in_list = False
            html_lines.append(f'<p><b>{s}</b></p>')
        elif s == '---':
            if in_list: html_lines.append('</ul>'); in_list = False
            html_lines.append('<hr>')
        elif not s:
            if in_list: html_lines.append('</ul>'); in_list = False
        else:
            if in_list: html_lines.append('</ul>'); in_list = False
            # Handle inline bold and code
            formatted = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', s)
            formatted = re.sub(r'`(.*?)`', r'<code>\1</code>', formatted)
            html_lines.append(f'<p>{formatted}</p>')
            
    if in_list: html_lines.append('</ul>')
    return '\n'.join(html_lines)

def build_monitor():
    dispatch_text = DISPATCH_FILE.read_text(encoding='utf-8') if DISPATCH_FILE.exists() else "No dispatch found."
    reply_text = REPLY_FILE.read_text(encoding='utf-8') if REPLY_FILE.exists() else "No reply found."
    
    dispatch_html = md_to_simple_html(dispatch_text)
    reply_html = md_to_simple_html(reply_text)
    now_str = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="10">
<title>Auditor 3 Live Split-Screen Monitor</title>
<style>
  * {{ box-sizing: border-box; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
    margin: 0; padding: 0; background: #0f172a; color: #f8fafc; line-height: 1.5;
  }}
  header {{
    background: #1e293b; border-bottom: 2px solid #334155; padding: 12px 24px;
    display: flex; justify-content: space-between; align-items: center;
  }}
  header h1 {{ font-size: 1.25rem; margin: 0; color: #38bdf8; }}
  .timestamp {{ font-size: 0.85rem; color: #94a3b8; font-family: monospace; }}
  .container {{
    display: grid; grid-template-columns: 1fr 1fr; gap: 16px; padding: 16px;
    height: calc(100vh - 65px);
  }}
  .pane {{
    background: #1e293b; border: 1px solid #334155; border-radius: 8px;
    display: flex; flex-direction: column; overflow: hidden;
  }}
  .pane-header {{
    padding: 10px 16px; border-bottom: 1px solid #334155; font-weight: bold; font-size: 0.95rem;
    display: flex; justify-content: space-between; align-items: center;
  }}
  .pane-header.dispatch {{ background: #1e3a5f; color: #7dd3fc; border-color: #0284c7; }}
  .pane-header.reply {{ background: #064e3b; color: #6ee7b7; border-color: #059669; }}
  .pane-content {{
    padding: 16px; overflow-y: auto; flex: 1; font-size: 0.92rem;
  }}
  h2 {{ font-size: 1.1rem; color: #38bdf8; border-bottom: 1px solid #334155; padding-bottom: 4px; margin-top: 14px; }}
  h3 {{ font-size: 0.95rem; color: #fbbf24; margin-top: 12px; }}
  code {{ background: #0f172a; padding: 2px 6px; border-radius: 4px; font-family: monospace; color: #f43f5e; }}
  hr {{ border: 0; border-top: 1px solid #334155; margin: 16px 0; }}
  ul {{ padding-left: 20px; }}
  li {{ margin-bottom: 4px; }}
  p {{ margin: 0 0 8px; }}
</style>
</head>
<body>
<header>
  <h1>Auditor 3 Live Mission & Communication Monitor</h1>
  <div class="timestamp">Auto-refreshes every 10s | Last synced: {now_str}</div>
</header>
<div class="container">
  <div class="pane">
    <div class="pane-header dispatch">
      <span>LEFT: DISPATCH (Prepared for Auditor 3 by Chief & User)</span>
      <span>Source: DISPATCH.md</span>
    </div>
    <div class="pane-content">
      {dispatch_html}
    </div>
  </div>
  <div class="pane">
    <div class="pane-header reply">
      <span>RIGHT: REPLY & PROGRESS (Live responses from Auditor 3)</span>
      <span>Source: REPLY.md</span>
    </div>
    <div class="pane-content">
      {reply_html}
    </div>
  </div>
</div>
</body>
</html>
"""
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(html, encoding='utf-8')
    print(f"Monitor updated: {OUT_HTML}")

if __name__ == '__main__':
    build_monitor()
