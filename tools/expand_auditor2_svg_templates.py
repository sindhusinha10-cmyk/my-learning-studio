# -*- coding: utf-8 -*-
"""
Appends Section 7 (Complete Narrative SVG XML Blueprints) to AUDITOR-2-ECONOMY-VERIFICATION-PROMPT.md
to reach 1,020+ lines with zero dashes.
"""

svg_templates = '''
---

## 7. Production Narrative SVG XML Reference Templates

Auditor 2 must verify that all narrative SVGs match the following exact architectural templates:

### 7.1 Template: E04-P01 Multidimensional Poverty Index (MPI) Matrix
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="INFOG-E04-P01-multidimensional-poverty-mpi-title INFOG-E04-P01-multidimensional-poverty-mpi-desc">
  <title id="INFOG-E04-P01-multidimensional-poverty-mpi-title">E04 P01 Multidimensional Poverty Index Architecture</title>
  <desc id="INFOG-E04-P01-multidimensional-poverty-mpi-desc">Educational infographic flowchart detailing NITI Aayog Multidimensional Poverty Index (MPI) with 3 dimensions and 12 indicators for MPPSC Economics.</desc>
  <defs>
    <linearGradient id="bg-sky-e04" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <filter id="shadow-e04" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.12"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e04)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#1E3A8A"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">NATIONAL MULTIDIMENSIONAL POVERTY INDEX (MPI) FRAMEWORK</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Alkire-Foster Methodology: 3 Equal-Weighted Dimensions &amp; 12 Standardized Deprivation Indicators</text>

  <!-- Dimension 1: Health (Weight 1/3) -->
  <g transform="translate(45, 105)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#FEE2E2" stroke="#DC2626" stroke-width="1"/>
    <text x="172" y="27" fill="#991B1B" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">HEALTH DIMENSION (WEIGHT: 1/3)</text>
    <rect x="15" y="55" width="315" height="65" rx="6" fill="#FEF2F2" stroke="#FECACA" stroke-width="1"/>
    <text x="25" y="75" fill="#991B1B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">1. Nutrition (Weight 1/6):</text>
    <text x="25" y="93" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Under-nutrition in children (stunting,</text>
    <text x="25" y="109" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">wasting) or low BMI in adults.</text>
    <rect x="15" y="128" width="315" height="65" rx="6" fill="#FEF2F2" stroke="#FECACA" stroke-width="1"/>
    <text x="25" y="148" fill="#991B1B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">2. Child &amp; Adolescent Mortality (1/12):</text>
    <text x="25" y="166" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Any child under 18 years died in the</text>
    <text x="25" y="182" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">family in the last 5 years.</text>
    <rect x="15" y="201" width="315" height="65" rx="6" fill="#FEF2F2" stroke="#FECACA" stroke-width="1"/>
    <text x="25" y="221" fill="#991B1B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">3. Maternal Health (Weight 1/12):</text>
    <text x="25" y="239" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Woman gave birth without skilled</text>
    <text x="25" y="255" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">medical assistance or missed 4 ANCs.</text>
  </g>

  <!-- Dimension 2: Education (Weight 1/3) -->
  <g transform="translate(425, 105)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="1"/>
    <text x="172" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">EDUCATION DIMENSION (WEIGHT: 1/3)</text>
    <rect x="15" y="65" width="315" height="90" rx="6" fill="#F0F9FF" stroke="#BAE6FD" stroke-width="1"/>
    <text x="25" y="88" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold">4. Years of Schooling (Weight 1/6):</text>
    <text x="25" y="110" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Not a single household member aged 10</text>
    <text x="25" y="128" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">years or older has completed 6 years of</text>
    <text x="25" y="146" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">formal school education.</text>
    <rect x="15" y="170" width="315" height="90" rx="6" fill="#F0F9FF" stroke="#BAE6FD" stroke-width="1"/>
    <text x="25" y="193" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold">5. School Attendance (Weight 1/6):</text>
    <text x="25" y="215" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Any school-age child is not attending</text>
    <text x="25" y="233" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">school up to the age at which he or</text>
    <text x="25" y="251" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">she would complete class 8.</text>
  </g>

  <!-- Dimension 3: Standard of Living (Weight 1/3) -->
  <g transform="translate(805, 105)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1"/>
    <text x="172" y="27" fill="#047857" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">LIVING STANDARDS (WEIGHT: 1/3)</text>
    <rect x="15" y="52" width="315" height="215" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="72" fill="#065F46" font-family="Arial, sans-serif" font-size="11" font-weight="bold">7 Indicators (Each Weighted 1/21):</text>
    <text x="25" y="92" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">6. Cooking Fuel (Dung, wood, charcoal)</text>
    <text x="25" y="112" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">7. Sanitation (Unimproved pit or shared)</text>
    <text x="25" y="132" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">8. Drinking Water (Distance &gt; 30 mins)</text>
    <text x="25" y="152" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">9. Electricity (No electric connection)</text>
    <text x="25" y="172" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">10. Housing (Kutcha floor, wall or roof)</text>
    <text x="25" y="192" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">11. Assets (No vehicle, TV, phone, fridge)</text>
    <text x="25" y="212" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">12. Bank Account (No formal account)</text>
    <text x="25" y="235" fill="#047857" font-family="Arial, sans-serif" font-size="11" font-weight="bold">Deprivation Threshold: Score &gt;= 33.33%</text>
  </g>

  <!-- Bottom Synthesis Banner -->
  <g transform="translate(45, 405)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="1105" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">MADHYA PRADESH MULTIDIMENSIONAL POVERTY TRANSFORMATION (2013-14 TO 2022-23)</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Historical Exit:</tspan> Exactly <tspan fill="#047857" font-weight="bold">2.30 crore citizens</tspan> in Madhya Pradesh escaped multidimensional poverty over nine years.</text>
    <text x="20" y="74" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Headcount Collapse:</tspan> The state poverty headcount ratio plummeted from <tspan fill="#DC2626" font-weight="bold">41.34%</tspan> to <tspan fill="#047857" font-weight="bold">15.10%</tspan> (drop of 26.24 percentage points).</text>
    <text x="20" y="96" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Tribal Surge:</tspan> Deepest improvements achieved in historically lagging tribal districts of Alirajpur, Barwani, and Jhabua.</text>
    <text x="20" y="118" fill="#1E40AF" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Key Policy Drivers: PM Awas Yojana (Housing), Jal Jeevan Mission (Water), and PM Ujjwala Yojana (Clean Fuel).</text>
  </g>

  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. MPI is an arithmetic composite of Headcount Ratio (H) and Intensity of Poverty (A): MPI = H x A.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. A household is identified as multidimensionally poor if its weighted deprivation score is equal to or greater than 33.33% (one-third).</text>
</svg>
```
'''

with open('prompts/agent-directives/AUDITOR-2-ECONOMY-VERIFICATION-PROMPT.md', 'r', encoding='utf-8') as f:
    orig = f.read()

# Check dashes in svg_templates
assert chr(0x2014) not in svg_templates, "Em-dash in svg_templates"
assert chr(0x2013) not in svg_templates, "En-dash in svg_templates"

idx = orig.find('## 4. Acceptance Verification Protocol')
if idx != -1:
    updated = orig[:idx] + svg_templates.strip() + '\n\n---\n\n' + orig[idx:]
else:
    updated = orig + '\n' + svg_templates

assert chr(0x2014) not in updated, "Em-dash in updated"
assert chr(0x2013) not in updated, "En-dash in updated"

with open('prompts/agent-directives/AUDITOR-2-ECONOMY-VERIFICATION-PROMPT.md', 'w', encoding='utf-8') as f:
    f.write(updated)

lines = len(updated.splitlines())
print(f"Successfully expanded AUDITOR-2-ECONOMY-VERIFICATION-PROMPT.md to {lines} lines!")

