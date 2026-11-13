import json
import re

# Load Chapter 2 taxonomy
with open('subjects/polity/01-blueprints/part-01/ch-02/ch-02-full-taxonomy.json', 'r', encoding='utf-8') as f:
    ch02_data = json.load(f)

with open('subjects/polity/blueprint-studio.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Group subtopics by topic
topics = {}
for k, v in ch02_data.items():
    t_name = v['topic']
    if t_name not in topics:
        topics[t_name] = []
    topics[t_name].append((k, v['title']))

accordion_html = """    <!-- CHAPTER 02: MAKING OF THE CONSTITUTION (1946 TO 1950) -->
    <div style="margin-top: 1rem; border-top: 1px dashed #cbd5e1; padding-top: 0.75rem;">
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.4rem;">
        <div class="nav-group-title" style="margin: 0; color: #1e3a8a; font-weight: 800;">
          Chapter 02: Making of Constitution
        </div>
        <span class="badge badge-emerald">40 Subtopics</span>
      </div>
      <div style="font-size: 0.72rem; color: #64748b; margin-bottom: 0.6rem; padding-left: 0.2rem;">
        Constituent Assembly, Drafting, Enactment &amp; MP Links (1946 to 1950)
      </div>
"""

for t_idx, (t_name, sub_list) in enumerate(topics.items(), 1):
    short_topic_title = t_name.split(':')[1].strip() if ':' in t_name else t_name
    count = len(sub_list)
    accordion_html += f"""      <details style="margin-bottom: 0.35rem; border: 1px solid #e2e8f0; border-radius: 6px; background: #ffffff;">
        <summary style="padding: 0.4rem 0.55rem; font-size: 0.78rem; font-weight: 700; color: #1e293b; cursor: pointer; user-select: none; display: flex; justify-content: space-between; align-items: center; background: #f8fafc; border-radius: 5px;">
          <span style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 220px;" title="Topic {t_idx}: {short_topic_title}">Topic {t_idx}: {short_topic_title}</span>
          <span style="font-size: 0.68rem; color: #64748b; font-weight: 500;">{count} subs</span>
        </summary>
        <div style="padding: 0.25rem 0.35rem;">\n"""
    for sub_key, sub_title in sub_list:
        clean_title = sub_title.split(':', 1)[1].strip() if ':' in sub_title else sub_title
        accordion_html += f"""          <div class="nav-item" data-key="{sub_key}" onclick="switchAtom('{sub_key}', this)" style="padding: 0.35rem 0.5rem; font-size: 0.76rem; display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.15rem;">
            <span style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 190px;" title="{sub_title}">{clean_title}</span>
            <span class="nav-count" style="font-size: 0.65rem;">{sub_key}</span>
          </div>\n"""
    accordion_html += """        </div>
      </details>\n"""

accordion_html += "    </div>\n\n"

# Insert before <!-- 4. PRODUCTION CHAPTER MODULES (/execute 1) -->
target = "<!-- 4. PRODUCTION CHAPTER MODULES (/execute 1) -->"
if "Chapter 02: Making of Constitution" not in html:
    pos = html.find(target)
    if pos != -1:
        html = html[:pos] + accordion_html + html[pos:]
        print("Injected Chapter 2 accordion into sidebar before group 4!")
    else:
        print("Could not find target group 4 in html!")
else:
    print("Chapter 02 accordion already in sidebar.")

# Ensure zero dashes
html = html.replace('\u2014', ' - ').replace('\u2013', ' - ')

with open('subjects/polity/blueprint-studio.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved subjects/polity/blueprint-studio.html successfully!")
