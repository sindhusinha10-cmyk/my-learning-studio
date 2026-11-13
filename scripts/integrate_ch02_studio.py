import json
import re

# Load Chapter 2 taxonomy
with open('subjects/polity/01-blueprints/part-01/ch-02/ch-02-full-taxonomy.json', 'r', encoding='utf-8') as f:
    ch02_data = json.load(f)

with open('subjects/polity/blueprint-studio.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Insert ch02_data into atomData in blueprint-studio.html
# Convert ch02_data dictionary to JS object snippet
js_entries = []
for k, v in ch02_data.items():
    js_entries.append(f'  "{k}": ' + json.dumps(v, indent=4))

js_block = ",\n" + ",\n".join(js_entries)

# Find where atomData starts
atom_data_idx = html.find('const atomData = {')
if atom_data_idx != -1 and '"SUB-2.1.1":' not in html:
    insert_pos = atom_data_idx + len('const atomData = {')
    html = html[:insert_pos] + js_block + html[insert_pos:]
    print("Injected Chapter 2 atoms into atomData!")

# 2. Build Chapter 2 Sidebar Accordion
# Group subtopics by topic
topics = {}
for k, v in ch02_data.items():
    t_name = v['topic']
    if t_name not in topics:
        topics[t_name] = []
    topics[t_name].append((k, v['title']))

accordion_html = """
    <!-- CHAPTER 2: MAKING OF THE CONSTITUTION (1946 TO 1950) ACCORDION -->
    <div style="margin-top: 1rem; border-top: 1px dashed #cbd5e1; padding-top: 0.75rem;">
      <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.4rem;">
        <div style="font-size: 0.78rem; font-weight: 800; color: #1e3a8a; text-transform: uppercase;">
          Chapter 2: Making of Constitution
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
    accordion_html += f"""
      <details style="margin-bottom: 0.35rem; border: 1px solid #e2e8f0; border-radius: 6px; background: #ffffff;">
        <summary style="padding: 0.4rem 0.55rem; font-size: 0.78rem; font-weight: 700; color: #1e293b; cursor: pointer; user-select: none; display: flex; justify-content: space-between; align-items: center; background: #f8fafc; border-radius: 5px;">
          <span style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 220px;" title="Topic {t_idx}: {short_topic_title}">Topic {t_idx}: {short_topic_title}</span>
          <span style="font-size: 0.68rem; color: #64748b; font-weight: 500;">{count} subs</span>
        </summary>
        <div style="padding: 0.25rem 0.35rem;">
"""
    for sub_key, sub_title in sub_list:
        clean_title = sub_title.split(':', 1)[1].strip() if ':' in sub_title else sub_title
        accordion_html += f"""          <div class="nav-item" data-key="{sub_key}" onclick="switchAtom('{sub_key}', this)" style="padding: 0.35rem 0.5rem; font-size: 0.76rem; display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.15rem;">
            <span style="white-space: nowrap; overflow: hidden; text-overflow: ellipsis; max-width: 190px;" title="{sub_title}">{clean_title}</span>
            <span class="nav-count" style="font-size: 0.65rem;">{sub_key}</span>
          </div>\n"""
    accordion_html += """        </div>\n      </details>\n"""

accordion_html += "    </div>\n"

# Insert accordion into sidebar after Chapter 1 details
ch1_end_pattern = r'</details>\s*</div>\s*<!-- 3\. CHAPTER 01C:'
ch1_match = re.search(ch1_end_pattern, html)
if ch1_match and 'Chapter 2: Making of Constitution' not in html:
    pos = ch1_match.start() + len('</details>\n')
    html = html[:pos] + accordion_html + html[pos:]
    print("Injected Chapter 2 accordion into sidebar!")

# Ensure zero dashes
html = html.replace('\u2014', ' - ').replace('\u2013', ' - ')

with open('subjects/polity/blueprint-studio.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved updated subjects/polity/blueprint-studio.html with Chapter 2 taxonomy!")
