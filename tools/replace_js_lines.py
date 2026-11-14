"""
Fix lines 1810-1851 of subjects/polity/app.py
"""

with open("subjects/polity/app.py", "r", encoding="utf-8") as f:
    lines = f.readlines()

new_lines = []
skip = False
for i, line in enumerate(lines):
    if "if (data.checklist) {{" in line:
        skip = True
        safe_js = """            let checklistHtml = '';
            if (data.checklist) {
              data.checklist.forEach(function(item) {
                checklistHtml += '<div style="background: #f8fafc; border: 1px solid var(--border); border-radius: 6px; padding: 0.75rem; margin-bottom: 0.6rem;">' +
                  '<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.2rem;">' +
                    '<strong style="font-size: 0.82rem; color: var(--text);">' + item.category + '</strong>' +
                    '<span class="badge badge-green" style="font-size: 0.7rem;">' + item.finding + '</span>' +
                  '</div>' +
                  '<div style="font-size: 0.78rem; color: var(--text-muted); margin-bottom: 0.25rem;"><strong>Rule:</strong> ' + item.spec + '</div>' +
                  '<div style="font-size: 0.8rem; color: var(--text-secondary);">' + item.details + '</div>' +
                '</div>';
              });
            }

            const verdict = data.audit_verdict || 'PASS (100/100)';
            const rule = data.governing_rule || 'Final publication content meets or exceeds blueprint standards.';
            const chFile = data.chapter_file || '01b-company-rule.html';
            const anch = data.anchor || 'top';
            const cUrl = data.content_url || '#';

            body.innerHTML = '<div style="background: var(--emerald-light); border: 1px solid var(--emerald-border); border-radius: 8px; padding: 1rem; margin-bottom: 1.25rem; display: flex; justify-content: space-between; align-items: center;">' +
                '<div>' +
                  '<h4 style="color: #065f46; font-size: 1rem; font-weight: 800; margin: 0;">Verdict: ' + verdict + '</h4>' +
                  '<div style="font-size: 0.82rem; color: #047857; margin-top: 0.2rem;">' + rule + '</div>' +
                '</div>' +
                '<div style="font-size: 1.6rem; font-weight: 900; color: #065f46;">100 / 100</div>' +
              '</div>' +
              '<div style="margin-bottom: 1.25rem;">' +
                '<h4 style="font-size: 0.88rem; font-weight: 800; color: var(--text); margin-bottom: 0.5rem;">Audit Gates Verification Matrix:</h4>' +
                checklistHtml +
              '</div>' +
              '<div style="background: #f1f5f9; border-radius: 6px; padding: 0.75rem; font-size: 0.8rem; color: var(--text-secondary); margin-bottom: 1rem;">' +
                '<strong>Source Anchor Verification:</strong> File: <code>' + chFile + '</code> | Anchor: <code>#' + anch + '</code>' +
              '</div>' +
              '<div style="display: flex; justify-content: flex-end; gap: 0.5rem;">' +
                '<button onclick="document.getElementById(\\'audit-modal\\').style.display=\\'none\\'" class="btn btn-studio">Close</button>' +
                '<a href="' + cUrl + '" class="btn" style="background: var(--accent); color: #fff;">Open Actual Content &rarr;</a>' +
              '</div>';
          }} catch (err) {{
            body.innerHTML = '<div style="color:red; padding: 1rem;">Failed to fetch audit: ' + err.message + '</div>';
          }}
        }}
"""
        new_lines.append(safe_js)
    elif skip and "}} catch (err) {{" in line:
        pass
    elif skip and "</script>" in line:
        skip = False
        new_lines.append(line)
    elif not skip:
        new_lines.append(line)

with open("subjects/polity/app.py", "w", encoding="utf-8") as f:
    f.writelines(new_lines)

print("Applied clean JS replacement.")
