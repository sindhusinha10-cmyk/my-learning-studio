with open('subjects/polity/blueprint-studio.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Fix visualPreviews["MOD-01"]["B"] typography and factual grounding
old_upper_track = """          <!-- UPPER TRACK: East India Company Diwani Authority (Soft Matte Slate) -->
          <rect x="25" y="25" width="600" height="135" rx="6" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.5"/>
          <rect x="25" y="25" width="600" height="30" rx="6" fill="#e2e8f0"/>
          <text x="40" y="45" fill="#f1f5f9" font-size="11" font-weight="800" letter-spacing="0.5">UPPER TRACK: EAST INDIA COMPANY (DIWANI AUTHORITY)</text>
          
          <text x="40" y="80" fill="#0f172a" font-size="14" font-weight="700">Treaty of Allahabad (1765) : Clive Acquires Diwani</text>
          <text x="40" y="105" fill="#475569" font-size="11">Territories: Bengal, Bihar, Orissa | Revenue Control + Civil Judicature</text>
          <rect x="40" y="120" width="570" height="26" rx="4" fill="#ffffff" stroke="#cbd5e1"/>
          <text x="50" y="137" fill="#f1f5f9" font-size="11" font-weight="700">Extracted: 2.5+ Crore Rupees Net Surplus -> Remitted to London Shareholders</text>"""

new_upper_track = """          <!-- UPPER TRACK: East India Company Diwani Authority (Calm Matte Slate) -->
          <rect x="25" y="25" width="600" height="135" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <rect x="25" y="25" width="600" height="30" rx="6" fill="#eff6ff"/>
          <text x="40" y="45" fill="#1e40af" font-size="11" font-weight="800" letter-spacing="0.5">UPPER TRACK: EAST INDIA COMPANY (DIWANI AUTHORITY)</text>
          
          <text x="40" y="80" fill="#0f172a" font-size="14" font-weight="700">Treaty of Allahabad (August 1765) : Clive Acquires Diwani</text>
          <text x="40" y="105" fill="#334155" font-size="11">Territories: Bengal, Bihar, Orissa | Revenue Collection &amp; Civil Justice</text>
          <rect x="40" y="120" width="570" height="26" rx="4" fill="#ffffff" stroke="#cbd5e1"/>
          <text x="50" y="137" fill="#0f172a" font-size="11" font-weight="600">Company Authority: Full Fiscal Extraction via Amils without Administrative Liability</text>"""

if old_upper_track in html:
    html = html.replace(old_upper_track, new_upper_track)
    print("Replaced old upper track with calm matte readable typography!")
else:
    print("Old upper track pattern not matched exactly, checking variants...")

# Fix right panel in Option B
old_right_panel = """          <!-- RIGHT SHOCKWAVE PANEL: 1770 Bengal Famine (Soft Matte Rose) -->
          <rect x="645" y="25" width="280" height="210" rx="6" fill="#fff1f2" stroke="#fda4af" stroke-width="1.5"/>
          <rect x="645" y="25" width="280" height="30" rx="6" fill="#ffe4e6"/>
          <text x="785" y="45" fill="#9f1239" font-size="11" font-weight="800" text-anchor="middle" letter-spacing="0.5">STRUCTURAL CRISIS</text>
          
          <text x="785" y="90" fill="#881337" font-size="17" font-weight="800" text-anchor="middle">1770 Bengal Famine</text>
          <rect x="660" y="110" width="250" height="42" rx="4" fill="#ffffff" stroke="#fecdd3"/>
          <text x="785" y="128" fill="#9f1239" font-size="12" font-weight="700" text-anchor="middle">10 Million Peasant Deaths</text>
          <text x="785" y="144" fill="#713f12" font-size="10" text-anchor="middle">(One Third of Bengal Population)</text>"""

new_right_panel = """          <!-- RIGHT PANEL: Factual Institutional Catalyst (Calm Matte Slate) -->
          <rect x="645" y="25" width="280" height="210" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>
          <rect x="645" y="25" width="280" height="30" rx="6" fill="#f1f5f9"/>
          <text x="785" y="45" fill="#334155" font-size="11" font-weight="800" text-anchor="middle" letter-spacing="0.5">INSTITUTIONAL CRISIS (1769-1772)</text>
          
          <text x="785" y="90" fill="#0f172a" font-size="16" font-weight="800" text-anchor="middle">1770 Bengal Famine</text>
          <rect x="660" y="110" width="250" height="42" rx="4" fill="#ffffff" stroke="#e2e8f0"/>
          <text x="785" y="128" fill="#b91c1c" font-size="12" font-weight="700" text-anchor="middle">Agrarian &amp; Demographic Shock</text>
          <text x="785" y="144" fill="#475569" font-size="10" text-anchor="middle">Severe population loss &amp; revenue collapse</text>"""

if old_right_panel in html:
    html = html.replace(old_right_panel, new_right_panel)
    print("Replaced old right shockwave panel with calm factual panel!")

# Ensure zero dashes
html = html.replace('\u2014', ' - ').replace('\u2013', ' - ')

with open('subjects/polity/blueprint-studio.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Saved subjects/polity/blueprint-studio.html successfully!")

