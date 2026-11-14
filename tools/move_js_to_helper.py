"""
Move JavaScript to a dedicated non-f-string function get_blueprint_client_js()
"""

with open("subjects/polity/app.py", "r", encoding="utf-8") as f:
    text = f.read()

# Define get_blueprint_client_js
js_func = '''
def get_blueprint_client_js() -> str:
    return """
        function filterSubtopics(q) {
          q = q.toLowerCase();
          document.querySelectorAll('.subtopic-nav-item').forEach(function(el) {
            el.style.display = el.textContent.toLowerCase().includes(q) ? 'block' : 'none';
          });
        }

        function closeModal(e) {
          if (e.target.id === 'audit-modal') {
            document.getElementById('audit-modal').style.display = 'none';
          }
        }

        async function runAudit(topicId) {
          const modal = document.getElementById('audit-modal');
          const body = document.getElementById('modal-body');
          modal.style.display = 'flex';
          body.innerHTML = '<div style="text-align:center; padding: 2rem;"><p style="font-weight:700; color:var(--accent);">Auditing station against publication gates and rendered text...</p></div>';

          try {
            const res = await fetch('/api/audit?topic_id=' + encodeURIComponent(topicId));
            const data = await res.json();
            
            let checklistHtml = '';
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
          } catch (err) {
            body.innerHTML = '<div style="color:red; padding: 1rem;">Failed to fetch audit: ' + err.message + '</div>';
          }
        }
    """
'''

# Place get_blueprint_client_js before blueprint_page
text = text.replace("async def blueprint_page(", js_func + "\nasync def blueprint_page(")

# In blueprint_page HTML, replace the <script>...</script> block with <script>{get_blueprint_client_js()}</script>
start_script = text.find("<script>\n        function filterSubtopics")
end_script = text.find("</script>", start_script) + 9

if start_script != -1 and end_script > start_script:
    text = text[:start_script] + "<script>\n        {get_blueprint_client_js()}\n      </script>" + text[end_script:]
    print("Replaced script block with helper call.")
else:
    print(f"Script block not found directly, start_script={start_script}")

with open("subjects/polity/app.py", "w", encoding="utf-8") as f:
    f.write(text)

print("Saved updated app.py")
