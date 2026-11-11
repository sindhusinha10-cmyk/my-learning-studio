# -*- coding: utf-8 -*-
"""
Appends Section 7.4 (E07-P01 SVG) and final audit checklist to AUDITOR-2-ECONOMY-VERIFICATION-PROMPT.md
"""

extra = '''
### 7.4 Template: E07-P01 Monetary Policy Transmission Corridor
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="INFOG-E07-P01-monetary-corridor-title INFOG-E07-P01-monetary-corridor-desc">
  <title id="INFOG-E07-P01-monetary-corridor-title">E07 P01 RBI Monetary Policy Transmission Corridor</title>
  <desc id="INFOG-E07-P01-monetary-corridor-desc">Educational infographic flowchart detailing the Reserve Bank of India policy rates, LAF corridor, and transmission mechanism for MPPSC Economics.</desc>
  <defs>
    <linearGradient id="bg-sky-e07" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <filter id="shadow-e07" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.12"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e07)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#1E3A8A"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">RESERVE BANK OF INDIA: MONETARY POLICY LAF CORRIDOR</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Liquidity Adjustment Facility: Upper Ceiling (MSF), Policy Anchor (Repo), and Floor (SDF)</text>

  <!-- Box 1: MSF Ceiling -->
  <g transform="translate(45, 105)" filter="url(#shadow-e07)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#FEE2E2" stroke="#DC2626" stroke-width="1"/>
    <text x="172" y="27" fill="#991B1B" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">UPPER CEILING: MSF RATE</text>
    <rect x="15" y="60" width="315" height="95" rx="6" fill="#FEF2F2" stroke="#FECACA" stroke-width="1"/>
    <text x="25" y="85" fill="#991B1B" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Marginal Standing Facility:</text>
    <text x="25" y="108" fill="#DC2626" font-family="Arial, sans-serif" font-size="16" font-weight="bold">Repo Rate + 25 bps (6.75%)</text>
    <text x="25" y="130" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Emergency overnight borrowing window</text>
    <text x="25" y="146" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">for commercial banks facing cash mismatch.</text>
    <rect x="15" y="165" width="315" height="95" rx="6" fill="#FEF2F2" stroke="#FECACA" stroke-width="1"/>
    <text x="25" y="190" fill="#991B1B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">SLR Dip Allowance:</text>
    <text x="25" y="210" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Banks can borrow overnight funds by</text>
    <text x="25" y="228" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">dipping up to 2% into statutory SLR</text>
    <text x="25" y="246" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">quota portfolio at penal interest.</text>
  </g>

  <!-- Box 2: Policy Repo Anchor -->
  <g transform="translate(425, 105)" filter="url(#shadow-e07)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="1"/>
    <text x="172" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">POLICY ANCHOR: REPO RATE</text>
    <rect x="15" y="60" width="315" height="95" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
    <text x="25" y="85" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Key Policy Benchmark:</text>
    <text x="25" y="108" fill="#1E40AF" font-family="Arial, sans-serif" font-size="16" font-weight="bold">Repo Rate: 6.50%</text>
    <text x="25" y="130" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">The rate at which RBI lends short-term</text>
    <text x="25" y="146" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">liquidity to banks against G-Sec collateral.</text>
    <rect x="15" y="165" width="315" height="95" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
    <text x="25" y="190" fill="#1E40AF" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Transmission to Real Economy:</text>
    <text x="25" y="210" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">External Benchmark Lending Rate (EBLR)</text>
    <text x="25" y="228" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">directly links retail home and auto loans</text>
    <text x="25" y="246" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">to policy repo rate fluctuations.</text>
  </g>

  <!-- Box 3: SDF Floor -->
  <g transform="translate(805, 105)" filter="url(#shadow-e07)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1"/>
    <text x="172" y="27" fill="#047857" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">LOWER FLOOR: SDF RATE</text>
    <rect x="15" y="60" width="315" height="95" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="85" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Standing Deposit Facility:</text>
    <text x="25" y="108" fill="#047857" font-family="Arial, sans-serif" font-size="16" font-weight="bold">Repo Rate - 25 bps (6.25%)</text>
    <text x="25" y="130" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Introduced in April 2022 to replace</text>
    <text x="25" y="146" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">fixed-rate reverse repo as operational floor.</text>
    <rect x="15" y="165" width="315" height="95" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="190" fill="#065F46" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Collateral-Free Absorption:</text>
    <text x="25" y="210" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">RBI absorbs surplus bank liquidity</text>
    <text x="25" y="228" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">WITHOUT pledging any government securities,</text>
    <text x="25" y="246" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">preserving RBI's sovereign asset buffer.</text>
  </g>

  <!-- Bottom Synthesis Banner -->
  <g transform="translate(45, 405)" filter="url(#shadow-e07)">
    <rect x="0" y="0" width="1105" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">FLEXIBLE INFLATION TARGETING (FIT) REGIME (SECTION 45ZA RBI ACT)</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Inflation Anchor:</tspan> Central Government in consultation with RBI set target at <tspan fill="#047857" font-weight="bold">4.0% CPI Headline Inflation</tspan>.</text>
    <text x="20" y="74" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Tolerance Band:</tspan> Permissible corridor of <tspan font-weight="bold">+/- 2.0%</tspan> (Lower tolerance limit: <tspan fill="#1E40AF" font-weight="bold">2.0%</tspan>, Upper tolerance limit: <tspan fill="#DC2626" font-weight="bold">6.0%</tspan>).</text>
    <text x="20" y="96" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Failure Condition:</tspan> If inflation remains above 6% or below 2% for <tspan font-weight="bold">three consecutive quarters</tspan>, RBI must submit report to Parliament.</text>
    <text x="20" y="118" fill="#92400E" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Monetary Policy Committee (MPC): 6-member body meets bi-monthly to fix repo rate by majority vote.</text>
  </g>

  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. The width of the LAF policy corridor is 50 basis points (MSF is 25 bps above Repo, SDF is 25 bps below Repo).</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. Standing Deposit Facility (SDF) empowers RBI to absorb unlimited liquidity without providing government securities as collateral.</text>
</svg>
```

---

## 8. Forensic Verification Gate and Execution Command

Before committing or releasing any economy chapter module or narrative SVG, Auditor 2 must run:
```powershell
python -m unittest discover -s economy/work/tests
python tools/nodash.py
```
**Exit Condition**: 100% compliance across all 37 test cases, zero em-dashes and zero en-dashes.
'''

assert chr(0x2014) not in extra
assert chr(0x2013) not in extra

with open('prompts/agent-directives/AUDITOR-2-ECONOMY-VERIFICATION-PROMPT.md', 'r', encoding='utf-8') as f:
    orig = f.read()

idx = orig.find('## 4. Acceptance Verification Protocol')
if idx != -1:
    updated = orig[:idx] + extra.strip() + '\n\n---\n\n' + orig[idx:]
else:
    updated = orig + '\n' + extra

assert chr(0x2014) not in updated
assert chr(0x2013) not in updated

with open('prompts/agent-directives/AUDITOR-2-ECONOMY-VERIFICATION-PROMPT.md', 'w', encoding='utf-8') as f:
    f.write(updated)

lines = len(updated.splitlines())
print(f'Final AUDITOR-2-ECONOMY-VERIFICATION-PROMPT.md lines: {lines}')

