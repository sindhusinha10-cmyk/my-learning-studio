with open('subjects/polity/blueprint-studio.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Check if Chapter 02 production entry is already in the sidebar
target_nav = """      <div class="nav-item" data-key="01C" onclick="switchAtom('01C', this)">
        <span>Chapter 01C: Crown Rule</span>
        <span class="badge badge-amber">1858-1950</span>
      </div>"""

ch02_nav = """      <div class="nav-item" data-key="01C" onclick="switchAtom('01C', this)">
        <span>Chapter 01C: Crown Rule</span>
        <span class="badge badge-amber">1858-1950</span>
      </div>
      <div class="nav-item" data-key="02-master" onclick="switchAtom('02-master', this)">
        <span>Chapter 02: Making of Const.</span>
        <span class="badge badge-emerald">1946-1950</span>
      </div>"""

if target_nav in html and "Chapter 02: Making of Const." not in html:
    html = html.replace(target_nav, ch02_nav)
    print("Added Chapter 02 to Production nav in sidebar!")

# Add live textbook link
target_links = """<a href="/polity/book/01c-crown-and-transfer.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; View 01C HTML Book</a>"""
ch02_link = """<a href="/polity/book/01c-crown-and-transfer.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; View 01C HTML Book</a>
          <a href="/polity/book/02-making-of-constitution.html" target="_blank" style="color: #2563eb; text-decoration: none;">&bull; View 02 HTML Book (Real Matter)</a>"""

if target_links in html and "View 02 HTML Book" not in html:
    html = html.replace(target_links, ch02_link)
    print("Added Chapter 02 book link in sidebar!")

# Add atomData['02-master']
ch02_atom_entry = '''  "02-master": {
    "title": "Chapter 02: Making of the Constitution (1946 to 1950)",
    "topic": "Part I: Constitutional Framework - Master Production Chapter",
    "why": "Following the Cabinet Mission Plan (1946) and Mountbatten Plan (1947), India needed an indigenous, sovereign organic law to replace imperial enactments and establish a democratic republic.",
    "how": "Formulated through 8 thematic topics, 40 subtopics, 85 verified facts, 8 specialized committees, 3 comprehensive readings (7,635 amendments tabled, 2,473 debated), and two-tier enforcement under Article 394 and 395.",
    "optionA": "Matrix Layout: 8-Topic Table with seat formulas, CAD debate transcripts, and committee leadership distribution.",
    "optionB": "Matte Editorial SVG: Comprehensive Two-Tier Enforcement Funnel & Sovereign Dual-Role Assembly Architecture.",
    "optionC": "Radial Architecture: Central Assembly Hub branching into 8 Major Committees, Drafting Committee, and MPPSC state delegates.",
    "selected": "B",
    "svgOptionB": `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 220" width="100%" height="100%"><rect width="920" height="220" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/><text x="30" y="35" font-family="sans-serif" font-size="16" font-weight="700" fill="#0f172a">Chapter 02: Making of the Constitution (1946 to 1950) - Master Architecture</text><g transform="translate(30, 60)"><rect width="260" height="130" rx="6" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/><text x="15" y="25" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">1. Inception to Partition</text><text x="15" y="50" font-family="sans-serif" font-size="11" fill="#334155">&bull; 1934 Roy -> 1946 Cabinet Mission</text><text x="15" y="70" font-family="sans-serif" font-size="11" fill="#334155">&bull; 389 Seats -> 299 Post-Partition</text><text x="15" y="90" font-family="sans-serif" font-size="11" fill="#334155">&bull; Objectives Resolution (13 Dec 1946)</text><text x="15" y="112" font-family="sans-serif" font-size="9" font-weight="700" fill="#2563eb">F-02-001 to F-02-049</text></g><g transform="translate(320, 60)"><rect width="280" height="130" rx="6" fill="#f0fdf4" stroke="#bbf7d0" stroke-width="1.5"/><text x="15" y="25" font-family="sans-serif" font-size="12" font-weight="700" fill="#166534">2. Committees &amp; Scrutiny</text><text x="15" y="50" font-family="sans-serif" font-size="11" fill="#334155">&bull; 8 Major Committees (Nehru, Patel, Prasad)</text><text x="15" y="70" font-family="sans-serif" font-size="11" fill="#334155">&bull; 7-Member Drafting Body (Ambedkar)</text><text x="15" y="90" font-family="sans-serif" font-size="11" fill="#334155">&bull; 3 Readings: 7,635 Amendments</text><text x="15" y="112" font-family="sans-serif" font-size="9" font-weight="700" fill="#16a34a">F-02-050 to F-02-070</text></g><g transform="translate(630, 60)"><rect width="260" height="130" rx="6" fill="#fffbeb" stroke="#fde68a" stroke-width="1.5"/><text x="15" y="25" font-family="sans-serif" font-size="12" font-weight="700" fill="#92400e">3. Enforcement &amp; MP Links</text><text x="15" y="50" font-family="sans-serif" font-size="11" fill="#334155">&bull; 26 Nov 1949: 16 Articles (Art. 394)</text><text x="15" y="70" font-family="sans-serif" font-size="11" fill="#334155">&bull; 26 Jan 1950: Full Republic Day</text><text x="15" y="90" font-family="sans-serif" font-size="11" fill="#334155">&bull; Beohar Sinha (Jabalpur) Preamble</text><text x="15" y="112" font-family="sans-serif" font-size="9" font-weight="700" fill="#d97706">F-02-071 to F-02-085</text></g></svg>`,
    "textTwin": "Chapter 02 synthesizes the entire constitutional drafting journey across 8 topics: the transition from M.N. Roy\'s 1934 conception to the 389-seat Cabinet Mission scheme; the 299-seat post-partition sovereign reconstitution; the 8 major committees and Dr. Ambedkar\'s 7-member Drafting Committee; the clause-by-clause three readings scrutiny of 2,473 debated amendments; the two-tier enforcement schedule dividing 16 immediate priority articles on 26 Nov 1949 from full commencement on 26 Jan 1950; and the foundational contributions of Madhya Pradesh leaders including Beohar Rammanohar Sinha of Jabalpur who illuminated the original Preamble manuscript.",
    "sketch": "Draw a tripartite timeline: Block 1 [1934 to 1946: Inception & 389 Seats] -> Block 2 [1947 to 1948: Partition (299 seats) & Drafting Committee] -> Block 3 [1949 to 1950: 3 Readings & Two-Tier Enforcement (Arts 394/395)]. Below Block 3, draw an MP callout box: [Beohar Sinha, Jabalpur: Preamble Art].",
    "trap": "Do not claim that the Constitution came into force entirely on 26 January 1950. 16 critical articles (Citizenship, Elections, Provisional Parliament) took effect on 26 November 1949 itself under Article 394. Furthermore, remember that the Preamble was debated and adopted AFTER the rest of the Constitution was finalized."
  },'''

if '"02-master":' not in html:
    pos = html.find('const atomData = {') + len('const atomData = {\n')
    html = html[:pos] + ch02_atom_entry + '\n' + html[pos:]
    print("Injected 02-master into atomData!")

# Enforce zero-dash
html = html.replace('\u2014', ' - ').replace('\u2013', ' - ')

with open('subjects/polity/blueprint-studio.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved blueprint-studio.html successfully!")

