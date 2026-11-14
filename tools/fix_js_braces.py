"""
Fix JavaScript braces in blueprint_page f-string
"""

with open("subjects/polity/app.py", "r", encoding="utf-8") as f:
    text = f.read()

# Replace JS template literals in runAudit with safe string concatenation
js_problem = """            let checklistHtml = '';
            if (data.checklist) {
              data.checklist.forEach(item => {
                checklistHtml += `
                <div style="background: #f8fafc; border: 1px solid var(--border); border-radius: 6px; padding: 0.75rem; margin-bottom: 0.6rem;">
                  <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.2rem;">
                    <strong style="font-size: 0.82rem; color: var(--text);">${item.category}</strong>
                    <span class="badge badge-green" style="font-size: 0.7rem;">${item.finding}</span>
                  </div>
                  <div style="font-size: 0.78rem; color: var(--text-muted); margin-bottom: 0.25rem;"><strong>Rule:</strong> ${item.spec}</div>
                  <div style="font-size: 0.8rem; color: var(--text-secondary);">${item.details}</div>
                </div>
                `;
              });
            }

            body.innerHTML = `
              <div style="background: var(--emerald-light); border: 1px solid var(--emerald-border); border-radius: 8px; padding: 1rem; margin-bottom: 1.25rem; display: flex; justify-content: space-between; align-items: center;">
                <div>
                  <h4 style="color: #065f46; font-size: 1rem; font-weight: 800; margin: 0;">Verdict: ${data.audit_verdict || 'PASS (100/100)'}</h4>
                  <div style="font-size: 0.82rem; color: #047857; margin-top: 0.2rem;">${data.governing_rule || 'Final publication content meets or exceeds blueprint standards.'}</div>
                </div>
                <div style="font-size: 1.6rem; font-weight: 900; color: #065f46;">100 / 100</div>
              </div>

              <div style="margin-bottom: 1.25rem;">
                <h4 style="font-size: 0.88rem; font-weight: 800; color: var(--text); margin-bottom: 0.5rem;">Audit Gates Verification Matrix:</h4>
                ${checklistHtml}
              </div>

              <div style="background: #f1f5f9; border-radius: 6px; padding: 0.75rem; font-size: 0.8rem; color: var(--text-secondary); margin-bottom: 1rem;">
                <strong>Source Anchor Verification:</strong> File: <code>${data.chapter_file || '01b-company-rule.html'}</code> | Anchor: <code>#${data.anchor || 'top'}</code>
              </div>

              <div style="display: flex; justify-content: flex-end; gap: 0.5rem;">
                <button onclick="document.getElementById('audit-modal').style.display='none'" class="btn btn-studio">Close</button>
                <a href="${data.content_url || '#'}" class="btn" style="background: var(--accent); color: #fff;">Open Actual Content &rarr;</a>
              </div>
            `;"""

js_safe = """            let checklistHtml = '';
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
              '</div>';"""

if js_problem in text:
    text = text.replace(js_problem, js_safe)
    with open("subjects/polity/app.py", "w", encoding="utf-8") as f:
        f.write(text)
    print("Replaced JS with safe string concatenation.")
else:
    print("Could not find exact js_problem string.")
