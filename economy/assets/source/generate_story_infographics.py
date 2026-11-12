"""
generate_story_infographics.py - Wave 2 Extension

Author: Antigravity Multi-Agent Pipeline (Branch A)
Role: Generates high-fidelity standalone SVG infographics with rich scene composites,
character dialogues, worked equations, and exam traps for tough economics topics:

Wave 1 Assets:
1. INFOG-E01-P01: Value Added Method vs Double Counting Fallacy
2. INFOG-E01-P02: Nominal vs Real GDP & The GDP Deflator Illusion
3. INFOG-E07-P01: RBI Monetary Transmission Mechanism & Inflation Targeting
4. INFOG-E08-P01: 2018 IL&FS Crisis: The Asset-Liability Maturity Mismatch
5. INFOG-E16-P01: 1991 Balance of Payments Crisis & Rupee Devaluation
6. INFOG-E12-P01: Sen Entitlement Approach & Food Security (PDS, Buffer Norms)
7. INFOG-E18-P01: Madhya Pradesh Agriculture Transformation (Canal Network, Krishi Karman & Bhavantar)
8. INFOG-E06-P01: Debt Dynamics: Domar Condition & Fiscal Deficit Trap (r vs g)

Wave 2 Bulk Additions:
9.  INFOG-E02-P01: CPI vs WPI vs GDP Deflator: The Inflation Measurement Matrix
10. INFOG-E05-P01: Union Budget Architecture: Revenue vs Capital Receipts & The Deficit Cascade
"""

import os
import xml.etree.ElementTree as ET

OUTPUT_DIR = "economy/assets/generated/infographics/narratives"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 1. E01-P01: Value Added vs Double Counting
E01_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e01-p01-title infog-e01-p01-desc">
  <title id="infog-e01-p01-title">Value Added Chain and Avoiding Double Counting</title>
  <desc id="infog-e01-p01-desc">Conversational step by step illustration of Farmer to Mill to Bakery to Consumer showing gross output versus value added.</desc>
  <defs>
    <linearGradient id="bg-sky-01" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#EFF6FF"/>
    </linearGradient>
    <marker id="arrow-flow-01" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <filter id="shadow-01" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.10"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-01)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">VALUE ADDED METHOD (GVA) vs DOUBLE COUNTING FALLACY</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Core Macroeconomics: Production Approach to National Income: GDP = Sum of GVA Across All Stages</text>
  <g transform="translate(45, 105)" filter="url(#shadow-01)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1"/>
    <text x="125" y="27" fill="#92400E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">STAGE 1: WHEAT FARM</text>
    <circle cx="125" cy="95" r="32" fill="#FEF08A" stroke="#CA8A04" stroke-width="2"/>
    <path d="M 105 145 Q 125 110 125 75 Q 125 110 145 145 Z" fill="#EAB308"/>
    <path d="M 90 145 Q 115 120 110 90" stroke="#CA8A04" stroke-width="2.5" fill="none"/>
    <path d="M 160 145 Q 135 120 140 90" stroke="#CA8A04" stroke-width="2.5" fill="none"/>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="182" fill="#4B5563" font-family="Arial, sans-serif" font-size="13">Intermediate Input: Rs 0</text>
    <text x="25" y="204" fill="#1F2937" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Gross Output: Rs 1,000</text>
    <line x1="25" y1="214" x2="220" y2="214" stroke="#E5E7EB" stroke-width="1"/>
    <text x="25" y="234" fill="#059669" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Value Added (GVA):</text>
    <text x="25" y="254" fill="#059669" font-family="Arial, sans-serif" font-size="18" font-weight="bold">+ Rs 1,000</text>
  </g>
  <path d="M 300 245 L 335 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-01)"/>
  <g transform="translate(345, 105)" filter="url(#shadow-01)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#E0E7FF" stroke="#6366F1" stroke-width="1"/>
    <text x="125" y="27" fill="#3730A3" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">STAGE 2: FLOUR MILL</text>
    <rect x="85" y="65" width="80" height="65" fill="#E2E8F0" stroke="#475569" stroke-width="2"/>
    <polygon points="75,65 125,40 175,65" fill="#94A3B8" stroke="#475569" stroke-width="2"/>
    <circle cx="125" cy="100" r="15" fill="#CBD5E1" stroke="#475569" stroke-width="2"/>
    <line x1="125" y1="85" x2="125" y2="115" stroke="#475569" stroke-width="2"/>
    <line x1="110" y1="100" x2="140" y2="100" stroke="#475569" stroke-width="2"/>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#EEF2FF" stroke="#C7D2FE" stroke-width="1.5"/>
    <text x="25" y="182" fill="#DC2626" font-family="Arial, sans-serif" font-size="13">Input (Wheat): Rs 1,000</text>
    <text x="25" y="204" fill="#1F2937" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Flour Sold: Rs 1,400</text>
    <line x1="25" y1="214" x2="220" y2="214" stroke="#E5E7EB" stroke-width="1"/>
    <text x="25" y="234" fill="#059669" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Value Added (GVA):</text>
    <text x="25" y="254" fill="#059669" font-family="Arial, sans-serif" font-size="18" font-weight="bold">+ Rs 400</text>
  </g>
  <path d="M 600 245 L 635 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-01)"/>
  <g transform="translate(645, 105)" filter="url(#shadow-01)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FCE7F3" stroke="#EC4899" stroke-width="1"/>
    <text x="125" y="27" fill="#9D174D" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">STAGE 3: BAKERY</text>
    <rect x="85" y="65" width="80" height="60" rx="6" fill="#FDE047" stroke="#D97706" stroke-width="2"/>
    <ellipse cx="125" cy="95" rx="24" ry="14" fill="#B45309"/>
    <path d="M 105 138 Q 125 125 145 138" stroke="#D97706" stroke-width="3" fill="none"/>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#FDF2F8" stroke="#FBCFE8" stroke-width="1.5"/>
    <text x="25" y="182" fill="#DC2626" font-family="Arial, sans-serif" font-size="13">Input (Flour): Rs 1,400</text>
    <text x="25" y="204" fill="#1F2937" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Bread Sold: Rs 2,000</text>
    <line x1="25" y1="214" x2="220" y2="214" stroke="#E5E7EB" stroke-width="1"/>
    <text x="25" y="234" fill="#059669" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Value Added (GVA):</text>
    <text x="25" y="254" fill="#059669" font-family="Arial, sans-serif" font-size="18" font-weight="bold">+ Rs 600</text>
  </g>
  <path d="M 900 245 L 935 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-01)"/>
  <g transform="translate(945, 105)" filter="url(#shadow-01)">
    <rect x="0" y="0" width="210" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="210" height="42" rx="12" fill="#CCFBF1" stroke="#14B8A6" stroke-width="1"/>
    <text x="105" y="27" fill="#0F766E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">FINAL CONSUMER</text>
    <polygon points="105,55 70,80 140,80" fill="#0D9488"/>
    <rect x="78" y="80" width="54" height="52" fill="#CCFBF1" stroke="#0D9488" stroke-width="2"/>
    <rect x="96" y="104" width="18" height="28" fill="#0F766E"/>
    <rect x="12" y="160" width="186" height="105" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.5"/>
    <text x="18" y="182" fill="#374151" font-family="Arial, sans-serif" font-size="12">Final Good Purchased</text>
    <text x="18" y="202" fill="#0F766E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Expenditure: Rs 2,000</text>
    <line x1="18" y1="212" x2="188" y2="212" stroke="#CCFBF1" stroke-width="1"/>
    <text x="18" y="230" fill="#1E3A8A" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Matches Total GVA:</text>
    <text x="18" y="252" fill="#1E3A8A" font-family="Arial, sans-serif" font-size="18" font-weight="bold">= Rs 2,000</text>
  </g>
  <g transform="translate(45, 405)" filter="url(#shadow-01)">
    <rect x="0" y="0" width="530" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="260,0 270,-14 280,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="255" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">The Classroom Story: Mill Worker and the National Income Auditor</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Mill Worker:</tspan> "Our mill dispatched Rs 1,400 in flour. That means we created Rs 1,400 for GDP!"</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Auditor:</tspan> "Careful! You used Rs 1,000 of wheat produced by the farmer to make that flour."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Auditor:</tspan> "If we count your entire Rs 1,400, that Rs 1,000 wheat gets counted twice in the book!"</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"Your real contribution to society is your value added: Rs 1,400 minus Rs 1,000 = Rs 400."</text>
  </g>
  <g transform="translate(595, 405)" filter="url(#shadow-01)">
    <rect x="0" y="0" width="560" height="135" rx="10" fill="#FEF2F2" stroke="#EF4444" stroke-width="2"/>
    <text x="20" y="26" fill="#B91C1C" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM TRAP: GROSS VALUE OF OUTPUT vs GROSS VALUE ADDED</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Common Mistake (Sum of Outputs):</tspan> Rs 1,000 + Rs 1,400 + Rs 2,000 = <tspan fill="#DC2626" font-weight="bold">Rs 4,400 (FALSE)</tspan></text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold">Correct Measure (Sum of GVA):</tspan> Rs 1,000 + Rs 400 + Rs 600 = <tspan fill="#059669" font-weight="bold">Rs 2,000 (TRUE GDP)</tspan></text>
    <line x1="20" y1="88" x2="540" y2="88" stroke="#FECACA" stroke-width="1"/>
    <text x="20" y="108" fill="#1E293B" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Fundamental Identity: GDP at MP = Total GVA = Value of Final Product</text>
    <text x="20" y="126" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">GVA at Basic Prices = GVA at Factor Cost + Production Taxes - Production Subsidies</text>
  </g>
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">MPPSC Mains &amp; UPSC Answer Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. Intermediate consumption must be deducted from output at every step to prevent artificial inflation of GDP.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. National Income Accounts (CSO/NSO base year 2011-12) reports sector growth via GVA at Basic Prices.</text>
</svg>"""

# 2. E01-P02: Nominal vs Real GDP & The GDP Deflator
E01_P02_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e01-p02-title infog-e01-p02-desc">
  <title id="infog-e01-p02-title">Nominal vs Real GDP and the Deflator Decomposition</title>
  <desc id="infog-e01-p02-desc">Conversational comparison showing how price inflation creates an illusion of growth without physical output change.</desc>
  <defs>
    <linearGradient id="bg-sky-02" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#F0FDF4"/>
    </linearGradient>
    <filter id="shadow-02" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.10"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-02)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">NOMINAL GDP vs REAL GDP: DECOMPOSING THE INFLATION ILLUSION</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Macroeconomic Growth vs Price Level Changes · Base Year Constant Prices (2011-12) vs Current Prices</text>
  <g transform="translate(50, 105)" filter="url(#shadow-02)">
    <rect x="0" y="0" width="340" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="340" height="42" rx="12" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1"/>
    <text x="170" y="27" fill="#1E293B" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">YEAR 1 (BASE YEAR: 2011-12)</text>
    <g transform="translate(30, 60)">
      <rect x="10" y="10" width="45" height="35" rx="4" fill="#F59E0B" stroke="#B45309" stroke-width="1.5"/>
      <rect x="65" y="10" width="45" height="35" rx="4" fill="#F59E0B" stroke="#B45309" stroke-width="1.5"/>
      <rect x="120" y="10" width="45" height="35" rx="4" fill="#F59E0B" stroke="#B45309" stroke-width="1.5"/>
      <rect x="175" y="10" width="45" height="35" rx="4" fill="#F59E0B" stroke="#B45309" stroke-width="1.5"/>
      <rect x="230" y="10" width="45" height="35" rx="4" fill="#F59E0B" stroke="#B45309" stroke-width="1.5"/>
      <rect x="10" y="55" width="45" height="35" rx="4" fill="#F59E0B" stroke="#B45309" stroke-width="1.5"/>
      <rect x="65" y="55" width="45" height="35" rx="4" fill="#F59E0B" stroke="#B45309" stroke-width="1.5"/>
      <rect x="120" y="55" width="45" height="35" rx="4" fill="#F59E0B" stroke="#B45309" stroke-width="1.5"/>
      <rect x="175" y="55" width="45" height="35" rx="4" fill="#F59E0B" stroke="#B45309" stroke-width="1.5"/>
      <rect x="230" y="55" width="45" height="35" rx="4" fill="#F59E0B" stroke="#B45309" stroke-width="1.5"/>
    </g>
    <rect x="20" y="165" width="300" height="98" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="30" y="188" fill="#374151" font-family="Arial, sans-serif" font-size="13">Physical Goods Produced: 10 units</text>
    <text x="30" y="210" fill="#374151" font-family="Arial, sans-serif" font-size="13">Base Price per Unit: Rs 100</text>
    <line x1="30" y1="220" x2="310" y2="220" stroke="#E2E8F0" stroke-width="1"/>
    <text x="30" y="244" fill="#1E3A8A" font-family="Arial, sans-serif" font-size="16" font-weight="bold">Base Year GDP: Rs 1,000</text>
  </g>
  <g transform="translate(430, 105)" filter="url(#shadow-02)">
    <rect x="0" y="0" width="340" height="280" rx="12" fill="#FFFFFF" stroke="#EF4444" stroke-width="2"/>
    <rect x="0" y="0" width="340" height="42" rx="12" fill="#FEE2E2" stroke="#EF4444" stroke-width="1"/>
    <text x="170" y="27" fill="#B91C1C" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">YEAR 2: THE INFLATION ILLUSION</text>
    <g transform="translate(30, 60)">
      <rect x="10" y="10" width="45" height="35" rx="4" fill="#FCA5A5" stroke="#DC2626" stroke-width="1.5"/>
      <rect x="65" y="10" width="45" height="35" rx="4" fill="#FCA5A5" stroke="#DC2626" stroke-width="1.5"/>
      <rect x="120" y="10" width="45" height="35" rx="4" fill="#FCA5A5" stroke="#DC2626" stroke-width="1.5"/>
      <rect x="175" y="10" width="45" height="35" rx="4" fill="#FCA5A5" stroke="#DC2626" stroke-width="1.5"/>
      <rect x="230" y="10" width="45" height="35" rx="4" fill="#FCA5A5" stroke="#DC2626" stroke-width="1.5"/>
      <rect x="10" y="55" width="45" height="35" rx="4" fill="#FCA5A5" stroke="#DC2626" stroke-width="1.5"/>
      <rect x="65" y="55" width="45" height="35" rx="4" fill="#FCA5A5" stroke="#DC2626" stroke-width="1.5"/>
      <rect x="120" y="55" width="45" height="35" rx="4" fill="#FCA5A5" stroke="#DC2626" stroke-width="1.5"/>
      <rect x="175" y="55" width="45" height="35" rx="4" fill="#FCA5A5" stroke="#DC2626" stroke-width="1.5"/>
      <rect x="230" y="55" width="45" height="35" rx="4" fill="#FCA5A5" stroke="#DC2626" stroke-width="1.5"/>
    </g>
    <rect x="20" y="165" width="300" height="98" rx="8" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
    <text x="30" y="188" fill="#374151" font-family="Arial, sans-serif" font-size="13">Physical Goods: 10 units (Zero Growth!)</text>
    <text x="30" y="210" fill="#DC2626" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Inflated Price: Rs 200 per unit (+100%)</text>
    <line x1="30" y1="220" x2="310" y2="220" stroke="#FECACA" stroke-width="1"/>
    <text x="30" y="244" fill="#DC2626" font-family="Arial, sans-serif" font-size="15" font-weight="bold">Nominal GDP: Rs 2,000 (+100%)</text>
  </g>
  <g transform="translate(810, 105)" filter="url(#shadow-02)">
    <rect x="0" y="0" width="340" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="340" height="42" rx="12" fill="#D1FAE5" stroke="#059669" stroke-width="1"/>
    <text x="170" y="27" fill="#065F46" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">REAL ECONOMIC TRUTH</text>
    <rect x="20" y="60" width="300" height="85" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>
    <text x="30" y="84" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Real GDP Formula:</text>
    <text x="30" y="104" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Real GDP = Quantity (Yr 2) x Price (Yr 1)</text>
    <text x="30" y="126" fill="#047857" font-family="Arial, sans-serif" font-size="16" font-weight="bold">Real GDP = 10 x Rs 100 = Rs 1,000</text>
    <rect x="20" y="165" width="300" height="98" rx="8" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1.5"/>
    <text x="30" y="188" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">GDP Deflator Formula:</text>
    <text x="30" y="208" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">(Nominal GDP / Real GDP) x 100</text>
    <line x1="30" y1="218" x2="310" y2="218" stroke="#D1FAE5" stroke-width="1"/>
    <text x="30" y="244" fill="#059669" font-family="Arial, sans-serif" font-size="16" font-weight="bold">Deflator = (2000 / 1000) x 100 = 200</text>
  </g>
  <g transform="translate(50, 405)" filter="url(#shadow-02)">
    <rect x="0" y="0" width="530" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="260,0 270,-14 280,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="255" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Conversational Clarification: Politician and the Chief Statistician</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Politician:</tspan> "Our GDP doubled from Rs 1,000 to Rs 2,000! We have achieved 100% growth!"</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Statistician:</tspan> "Sir, count the boxes. We produced 10 boxes last year, and exactly 10 boxes this year."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Statistician:</tspan> "Not a single additional job or product was created. Only the price tags doubled!"</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"Real growth is 0%. The remaining 100% is purely the illusion of price inflation."</text>
  </g>
  <g transform="translate(620, 405)" filter="url(#shadow-02)">
    <rect x="0" y="0" width="530" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM COMPARISON: GDP DEFLATOR vs CONSUMER PRICE INDEX (CPI)</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Coverage:</tspan> Deflator covers all domestically produced goods and services; CPI is a fixed basket.</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Imported Goods:</tspan> CPI includes imported consumer goods (e.g. crude, phones); Deflator excludes imports.</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Weighting:</tspan> CPI weights are fixed by household survey; Deflator weights change dynamically.</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Headline Target: RBI uses CPI-Combined (headline inflation), not the GDP Deflator.</text>
  </g>
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. Nominal GDP reflects current prices (volume x current price); Real GDP evaluates constant price quantities (volume x base price).</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. When comparing cross-country living standards, Real GDP and GDP at Purchasing Power Parity (PPP) must be cited.</text>
</svg>"""

# 3. E07-P01: RBI Monetary Transmission & Inflation Targeting
E07_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e07-p01-title infog-e07-p01-desc">
  <title id="infog-e07-p01-title">RBI Monetary Policy Transmission and Inflation Targeting</title>
  <desc id="infog-e07-p01-desc">Detailed infographic depicting the transmission channels from the RBI Repo Rate to commercial banks and borrower consumption.</desc>
  <defs>
    <linearGradient id="bg-sky-07" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#EFF6FF"/>
    </linearGradient>
    <marker id="arrow-flow-07" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <filter id="shadow-07" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.10"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-07)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">RBI MONETARY TRANSMISSION: FROM REPO RATE TO MARKET PRICES</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Flexible Inflation Targeting Framework · Statutory Target: 4% (+/- 2% Tolerance Band) Under Section 45ZA of RBI Act 1934</text>
  <g transform="translate(45, 105)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#DBEAFE" stroke="#3B82F6" stroke-width="1"/>
    <text x="125" y="27" fill="#1E40AF" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">STEP 1: MPC POLICY ACTION</text>
    <rect x="85" y="60" width="80" height="65" fill="#E2E8F0" stroke="#1E3A8A" stroke-width="2"/>
    <polygon points="75,60 125,35 175,60" fill="#1E3A8A"/>
    <line x1="95" y1="65" x2="95" y2="120" stroke="#1E3A8A" stroke-width="3"/>
    <line x1="115" y1="65" x2="115" y2="120" stroke="#1E3A8A" stroke-width="3"/>
    <line x1="135" y1="65" x2="135" y2="120" stroke="#1E3A8A" stroke-width="3"/>
    <line x1="155" y1="65" x2="155" y2="120" stroke="#1E3A8A" stroke-width="3"/>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
    <text x="25" y="182" fill="#1E3A8A" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Instrument: Repo Rate</text>
    <text x="25" y="202" fill="#DC2626" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Action: Rate Hike (+50 bps)</text>
    <line x1="25" y1="212" x2="220" y2="212" stroke="#DBEAFE" stroke-width="1"/>
    <text x="25" y="232" fill="#475569" font-family="Arial, sans-serif" font-size="12">Objective: Curb Inflation</text>
    <text x="25" y="252" fill="#475569" font-family="Arial, sans-serif" font-size="12">Mechanism: Liquidity drain</text>
  </g>
  <path d="M 300 245 L 335 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-07)"/>
  <g transform="translate(345, 105)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1"/>
    <text x="125" y="27" fill="#92400E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">STEP 2: BANK LENDING RATES</text>
    <rect x="75" y="60" width="100" height="65" fill="#FEF9C3" stroke="#CA8A04" stroke-width="2"/>
    <polygon points="65,60 125,35 185,60" fill="#CA8A04"/>
    <text x="125" y="98" fill="#854D0E" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">BANK</text>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="182" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Cost of Funds Rises</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">EBLR / MCLR increased</text>
    <line x1="25" y1="212" x2="220" y2="212" stroke="#FEF3C7" stroke-width="1"/>
    <text x="25" y="232" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Home Loan: 7.5% -> 8.5%</text>
    <text x="25" y="252" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Auto Loan: 8.5% -> 9.5%</text>
  </g>
  <path d="M 600 245 L 635 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-07)"/>
  <g transform="translate(645, 105)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FCE7F3" stroke="#EC4899" stroke-width="1"/>
    <text x="125" y="27" fill="#9D174D" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">STEP 3: DEMAND DAMPENING</text>
    <rect x="85" y="65" width="80" height="50" rx="6" fill="#FCE7F3" stroke="#DB2777" stroke-width="2"/>
    <circle cx="100" cy="125" r="8" fill="#BE185D"/>
    <circle cx="150" cy="125" r="8" fill="#BE185D"/>
    <line x1="85" y1="85" x2="165" y2="85" stroke="#DB2777" stroke-width="2"/>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#FDF2F8" stroke="#FBCFE8" stroke-width="1.5"/>
    <text x="25" y="182" fill="#9D174D" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Borrowing Disincentivized</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Higher EMI lowers budget</text>
    <line x1="25" y1="212" x2="220" y2="212" stroke="#FCE7F3" stroke-width="1"/>
    <text x="25" y="232" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Firms delay Capex projects</text>
    <text x="25" y="252" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Aggregate Demand cools down</text>
  </g>
  <path d="M 900 245 L 935 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-07)"/>
  <g transform="translate(945, 105)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="210" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="210" height="42" rx="12" fill="#CCFBF1" stroke="#14B8A6" stroke-width="1"/>
    <text x="105" y="27" fill="#0F766E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">PRICE STABILITY</text>
    <line x1="60" y1="70" x2="150" y2="70" stroke="#0D9488" stroke-width="3"/>
    <line x1="105" y1="70" x2="105" y2="125" stroke="#0D9488" stroke-width="3"/>
    <polygon points="105,125 80,140 130,140" fill="#0D9488"/>
    <circle cx="60" cy="85" r="14" fill="#99F6E4"/>
    <circle cx="150" cy="85" r="14" fill="#99F6E4"/>
    <rect x="12" y="160" width="186" height="105" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.5"/>
    <text x="18" y="182" fill="#0F766E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Inflation Cools</text>
    <text x="18" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Target achieved: 4%</text>
    <line x1="18" y1="212" x2="188" y2="212" stroke="#CCFBF1" stroke-width="1"/>
    <text x="18" y="232" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Transmission Lag:</text>
    <text x="18" y="252" fill="#059669" font-family="Arial, sans-serif" font-size="14" font-weight="bold">3 to 4 Quarters</text>
  </g>
  <g transform="translate(45, 405)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="530" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="260,0 270,-14 280,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="255" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Conversational Clarification: Homebuyer and Central Banker</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Borrower:</tspan> "Why did RBI raise interest rates when vegetable prices were soaring?"</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Central Banker:</tspan> "Repo rate does not directly stop a monsoon crop failure or vegetable shock."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Central Banker:</tspan> "It prevents high food prices from leaking into generalised core inflation expectations!"</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"It anchors core inflation so salaries and business prices do not enter a wage-price spiral."</text>
  </g>
  <g transform="translate(595, 405)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="560" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM ARCHITECTURE: MONETARY POLICY COMMITTEE (MPC)</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Composition:</tspan> 6 members (3 RBI including Governor + 3 Central Govt nominees).</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Casting Vote:</tspan> Governor has casting vote in case of tie; each member writes reasoned statement.</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Failure to Meet Target:</tspan> If inflation breaches 2% or 6% for 3 consecutive quarters,</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">RBI must write statutory explanation letter to Parliament stating remedies and timeline.</text>
  </g>
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Key Exam Takeaways:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. EBLR (External Benchmark Lending Rate) mandated since October 2019 has accelerated repo transmission to borrowers.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. Standing Deposit Facility (SDF) introduced in 2022 absorbs liquidity without requiring collateral securities.</text>
</svg>"""

# 4. E08-P01: 2018 IL&FS Crisis & Asset-Liability Mismatch (ALM)
E08_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e08-p01-title infog-e08-p01-desc">
  <title id="infog-e08-p01-title">2018 IL and FS Crisis and the Asset Liability Mismatch Spiral</title>
  <desc id="infog-e08-p01-desc">Conversational infographic illustrating the structural collapse of short term commercial paper funding long term infrastructure projects.</desc>
  <defs>
    <linearGradient id="bg-sky-08" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#FEF2F2"/>
    </linearGradient>
    <marker id="arrow-flow-08" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#DC2626"/>
    </marker>
    <filter id="shadow-08" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.10"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-08)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#991B1B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">THE 2018 IL&amp;FS LIQUIDITY SHOCK: ASSET-LIABILITY MISMATCH (ALM)</text>
  <text x="50" y="72" fill="#FECACA" font-family="Arial, sans-serif" font-size="14">Case Laboratory · How Short-Term Commercial Paper Froze Long-Term Infrastructure Loans</text>
  <g transform="translate(45, 105)" filter="url(#shadow-08)">
    <rect x="0" y="0" width="260" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="260" height="42" rx="12" fill="#FEE2E2" stroke="#DC2626" stroke-width="1"/>
    <text x="130" y="27" fill="#B91C1C" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">LIABILITIES (BORROWING)</text>
    <rect x="80" y="60" width="100" height="65" rx="6" fill="#FCA5A5" stroke="#B91C1C" stroke-width="2"/>
    <text x="130" y="98" fill="#7F1D1D" font-family="Arial, sans-serif" font-size="13" font-weight="bold" text-anchor="middle">90-DAY CP</text>
    <rect x="15" y="160" width="230" height="105" rx="8" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
    <text x="25" y="182" fill="#B91C1C" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Maturity: 3 to 6 Months</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Must roll over constantly</text>
    <line x1="25" y1="212" x2="235" y2="212" stroke="#FEE2E2" stroke-width="1"/>
    <text x="25" y="232" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Fatal Flaw: If market panics,</text>
    <text x="25" y="252" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">nobody buys new CP!</text>
  </g>
  <g transform="translate(325, 105)" filter="url(#shadow-08)">
    <rect x="0" y="0" width="240" height="280" rx="12" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
    <rect x="0" y="0" width="240" height="42" rx="12" fill="#FEF3C7" stroke="#D97706" stroke-width="1"/>
    <text x="120" y="27" fill="#B45309" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">THE ALM MISMATCH GAP</text>
    <line x1="40" y1="65" x2="200" y2="115" stroke="#B45309" stroke-width="3"/>
    <circle cx="120" cy="90" r="8" fill="#B45309"/>
    <line x1="120" y1="90" x2="120" y2="135" stroke="#B45309" stroke-width="3"/>
    <rect x="15" y="160" width="210" height="105" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="182" fill="#92400E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Liquidity Squeeze</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">September 2018 default</text>
    <line x1="25" y1="212" x2="215" y2="212" stroke="#FEF3C7" stroke-width="1"/>
    <text x="25" y="232" fill="#B45309" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Short-term repayment due,</text>
    <text x="25" y="252" fill="#B45309" font-family="Arial, sans-serif" font-size="12" font-weight="bold">but long cash locked!</text>
  </g>
  <g transform="translate(585, 105)" filter="url(#shadow-08)">
    <rect x="0" y="0" width="260" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="260" height="42" rx="12" fill="#DBEAFE" stroke="#2563EB" stroke-width="1"/>
    <text x="130" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">ASSETS (INVESTMENTS)</text>
    <path d="M 60 115 Q 130 65 200 115" stroke="#1D4ED8" stroke-width="3" fill="none"/>
    <line x1="90" y1="95" x2="90" y2="115" stroke="#1D4ED8" stroke-width="2"/>
    <line x1="130" y1="85" x2="130" y2="115" stroke="#1D4ED8" stroke-width="2"/>
    <line x1="170" y1="95" x2="170" y2="115" stroke="#1D4ED8" stroke-width="2"/>
    <rect x="15" y="160" width="230" height="105" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
    <text x="25" y="182" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Maturity: 15 to 25 Years</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Highways, Tollways, Bridges</text>
    <line x1="25" y1="212" x2="235" y2="212" stroke="#DBEAFE" stroke-width="1"/>
    <text x="25" y="232" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Cannot be liquidated quickly</text>
    <text x="25" y="252" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Tolls trickling slowly</text>
  </g>
  <g transform="translate(865, 105)" filter="url(#shadow-08)">
    <rect x="0" y="0" width="290" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="290" height="42" rx="12" fill="#D1FAE5" stroke="#059669" stroke-width="1"/>
    <text x="145" y="27" fill="#065F46" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">GOVT &amp; RBI RESOLUTION</text>
    <rect x="15" y="60" width="260" height="85" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>
    <text x="25" y="82" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">1. Board Supersession (NCLT)</text>
    <text x="25" y="102" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Govt replaced management like Satyam</text>
    <text x="25" y="122" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Uday Kotak committee appointed</text>
    <rect x="15" y="160" width="260" height="105" rx="8" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1.5"/>
    <text x="25" y="182" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">2. RBI Scale-Based Regulation</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">NBFC-UL (Upper Layer) brought</text>
    <text x="25" y="222" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">under bank-like ALM liquidity rules</text>
    <text x="25" y="244" fill="#059669" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Liquidity Coverage Ratio (LCR) enforced</text>
  </g>
  <g transform="translate(45, 405)" filter="url(#shadow-08)">
    <rect x="0" y="0" width="530" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="260,0 270,-14 280,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="255" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">The Boardroom Story: NBFC Treasurer and Credit Analyst</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Treasurer:</tspan> "Why borrow for 20 years at 11% when 3-month Commercial Paper is at 7.5%?"</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Analyst:</tspan> "Because if mutual funds stop rolling your CP next quarter, you cannot sell a concrete highway!"</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Analyst:</tspan> "Borrowing short to lend long is walking on a knife-edge: Liquidity risk turns into insolvency."</text>
    <text x="20" y="122" fill="#DC2626" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"When IL&amp;FS missed a Rs 450 Cr repayment, the entire NBFC bond market froze overnight."</text>
  </g>
  <g transform="translate(595, 405)" filter="url(#shadow-08)">
    <rect x="0" y="0" width="560" height="135" rx="10" fill="#FEF2F2" stroke="#EF4444" stroke-width="2"/>
    <text x="20" y="26" fill="#B91C1C" font-family="Arial, sans-serif" font-size="14" font-weight="bold">MPPSC &amp; UPSC MAINS CONCEPT: LIQUIDITY RISK vs SOLVENCY RISK</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Insolvency:</tspan> Liabilities exceed total assets (Net Worth &lt; 0). The firm is fundamentally broke.</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Illiquidity:</tspan> Assets exceed liabilities, but assets are illiquid and cannot meet immediate obligations.</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Regulatory Reform:</tspan> RBI introduced Scale-Based Regulation (SBR) in 2022 dividing NBFCs</text>
    <text x="20" y="122" fill="#991B1B" font-family="Arial, sans-serif" font-size="13" font-weight="bold">into 4 tiers (Base, Middle, Upper, Top) with mandatory Liquidity Risk Management Framework.</text>
  </g>
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Key Exam Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. Non-Banking Financial Companies (NBFCs) bridge credit to unbanked sectors, but systemic risk emerges if wholesale funding freezes.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. NaBFID (National Bank for Financing Infrastructure and Development) was established in 2021 specifically to provide genuine long-term debt.</text>
</svg>"""

# 5. E16-P01: 1991 Balance of Payments Crisis & Gold Airlift
E16_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e16-p01-title infog-e16-p01-desc">
  <title id="infog-e16-p01-title">The 1991 Balance of Payments Crisis and Structural Reform</title>
  <desc id="infog-e16-p01-desc">Step by step historical economic journey of the 1991 BoP crisis from the twin deficit catalyst to the gold pledge and LPG reforms.</desc>
  <defs>
    <linearGradient id="bg-sky-16" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#FEF3C7"/>
    </linearGradient>
    <marker id="arrow-flow-16" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <filter id="shadow-16" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.10"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-16)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">THE 1991 BALANCE OF PAYMENTS (BoP) CRISIS: CATALYST TO LPG REFORMS</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">External Sector Crucible · 3 Weeks Import Cover · Gold Pledge to Bank of England · July 1991 Devaluation</text>
  <g transform="translate(45, 105)" filter="url(#shadow-16)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEE2E2" stroke="#DC2626" stroke-width="1"/>
    <text x="125" y="27" fill="#B91C1C" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">1. THE DUAL SHOCK</text>
    <rect x="85" y="65" width="80" height="55" rx="8" fill="#4B5563" stroke="#1F2937" stroke-width="2"/>
    <ellipse cx="125" cy="65" rx="40" ry="12" fill="#374151"/>
    <text x="125" y="100" fill="#F3F4F6" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">OIL SHOCK</text>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
    <text x="25" y="182" fill="#B91C1C" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Gulf War 1990-91</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Crude oil import bill spiked</text>
    <line x1="25" y1="212" x2="220" y2="212" stroke="#FEE2E2" stroke-width="1"/>
    <text x="25" y="232" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Gulf remittances stopped</text>
    <text x="25" y="252" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Fiscal deficit hit 8.4% of GDP</text>
  </g>
  <path d="M 300 245 L 335 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-16)"/>
  <g transform="translate(345, 105)" filter="url(#shadow-16)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEF3C7" stroke="#D97706" stroke-width="1"/>
    <text x="125" y="27" fill="#B45309" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">2. FOREX DRAIN</text>
    <rect x="80" y="60" width="90" height="65" rx="6" fill="#FEF08A" stroke="#CA8A04" stroke-width="2"/>
    <circle cx="125" cy="92" r="14" fill="#CA8A04"/>
    <line x1="125" y1="80" x2="125" y2="104" stroke="#FEF08A" stroke-width="3"/>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="182" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">FOREX: $1.1 Billion Only</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Barely 3 weeks import cover</text>
    <line x1="25" y1="212" x2="220" y2="212" stroke="#FEF3C7" stroke-width="1"/>
    <text x="25" y="232" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Sovereign rating downgrade</text>
    <text x="25" y="252" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Commercial credit blocked</text>
  </g>
  <path d="M 600 245 L 635 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-16)"/>
  <g transform="translate(645, 105)" filter="url(#shadow-16)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#EAB308" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEF08A" stroke="#EAB308" stroke-width="1"/>
    <text x="125" y="27" fill="#854D0E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">3. THE GOLD PLEDGE</text>
    <path d="M 80 85 L 140 85 L 160 70 L 145 85 L 170 85 L 175 75 L 180 85 L 190 85" stroke="#1E3A8A" stroke-width="2.5" fill="none"/>
    <rect x="95" y="110" width="60" height="20" rx="3" fill="#F59E0B" stroke="#B45309" stroke-width="1.5"/>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="182" fill="#854D0E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">47 Tons Pledged (BoE/BoJ)</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Secured $405M loan</text>
    <line x1="25" y1="212" x2="220" y2="212" stroke="#FEF08A" stroke-width="1"/>
    <text x="25" y="232" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Averted sovereign default</text>
    <text x="25" y="252" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Gold later redeemed fully!</text>
  </g>
  <path d="M 900 245 L 935 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-16)"/>
  <g transform="translate(945, 105)" filter="url(#shadow-16)">
    <rect x="0" y="0" width="210" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="210" height="42" rx="12" fill="#D1FAE5" stroke="#059669" stroke-width="1"/>
    <text x="105" y="27" fill="#065F46" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">4. LPG REFORMS</text>
    <line x1="60" y1="65" x2="60" y2="120" stroke="#0D9488" stroke-width="4"/>
    <line x1="150" y1="65" x2="150" y2="120" stroke="#0D9488" stroke-width="4"/>
    <path d="M 60 75 Q 105 100 130 80" stroke="#0D9488" stroke-width="2" fill="none"/>
    <rect x="12" y="160" width="186" height="105" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.5"/>
    <text x="18" y="182" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">July 1991 Devaluation</text>
    <text x="18" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Rupee devalued ~19%</text>
    <line x1="18" y1="212" x2="188" y2="212" stroke="#CCFBF1" stroke-width="1"/>
    <text x="18" y="232" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Industrial Delicensing</text>
    <text x="18" y="252" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Abolished License Raj</text>
  </g>
  <g transform="translate(45, 405)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="530" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="260,0 270,-14 280,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="255" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Historical Dialogue: Finance Minister Dr. Manmohan Singh and the Cabinet</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Cabinet Colleague:</tspan> "Can we not simply print more rupees or borrow from local banks to pay oil bills?"</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Finance Minister:</tspan> "No foreign oil seller accepts domestic currency rupees! We need US Dollars."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Finance Minister:</tspan> "Our cupboard is bare: unless we dismantle License Raj, exports and capital will never enter!"</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"No power on earth can stop an idea whose time has come. India will open its doors."</text>
  </g>
  <g transform="translate(595, 405)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="560" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">MPPSC &amp; UPSC MAINS ANSWER STRUCTURE: 1991 REFORMS PILLARS</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Exchange Rate:</tspan> LERMS (Dual Rate) in 1992 -> Unified Market Rate (Current Account Convertibility) in 1994.</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Trade Policy:</tspan> Quantitative import restrictions (QRs) and peak tariffs drastically slashed.</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Fiscal Discipline:</tspan> Ended automatic monetisation of deficits via ad-hoc Treasury bills (1997).</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Contrast Today: India has over $640 Billion in FOREX reserves (over 11 months of import cover).</text>
  </g>
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. Balance of Payments comprises Current Account (Trade + Invisibles) and Capital Account (FDI + FPI + External Debt).</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. Current Account Deficit (CAD) is sustainable up to 2.5-3.0% of GDP only if financed by non-debt creating FDI flows.</text>
</svg>"""

# 6. E12-P01: Food Security, Buffer Norms & Sen Entitlement Approach
E12_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e12-p01-title infog-e12-p01-desc">
  <title id="infog-e12-p01-title">Food Security: Sen Entitlement Approach, Buffer Norms, and NFSA Architecture</title>
  <desc id="infog-e12-p01-desc">Conversational comparison contrasting grain availability in warehouses with household economic accessibility under NFSA.</desc>
  <defs>
    <linearGradient id="bg-sky-12" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#EFF6FF"/>
    </linearGradient>
    <marker id="arrow-flow-12" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <filter id="shadow-12" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.10"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-12)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">FOOD SECURITY ARCHITECTURE: AVAILABILITY vs ACCESS (SEN ENTITLEMENT)</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">FCI Buffer Norms · Public Distribution System · National Food Security Act (NFSA) 2013 Legal Rights</text>
  <g transform="translate(45, 105)" filter="url(#shadow-12)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1"/>
    <text x="125" y="27" fill="#92400E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">1. FCI PROCUREMENT</text>
    <rect x="85" y="60" width="80" height="65" rx="10" fill="#E2E8F0" stroke="#475569" stroke-width="2"/>
    <ellipse cx="125" cy="60" rx="40" ry="12" fill="#94A3B8"/>
    <text x="125" y="98" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">FCI SILO</text>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="182" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Procured at MSP</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Wheat &amp; Paddy from Mandis</text>
    <line x1="25" y1="212" x2="220" y2="212" stroke="#FEF3C7" stroke-width="1"/>
    <text x="25" y="232" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Buffer Norms Maintained</text>
    <text x="25" y="252" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Operational + Strategic Stock</text>
  </g>
  <path d="M 300 245 L 335 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-12)"/>
  <g transform="translate(345, 105)" filter="url(#shadow-12)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#DBEAFE" stroke="#3B82F6" stroke-width="1"/>
    <text x="125" y="27" fill="#1E40AF" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">2. PDS DISTRIBUTION</text>
    <rect x="75" y="60" width="100" height="65" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
    <polygon points="65,60 125,35 185,60" fill="#2563EB"/>
    <text x="125" y="98" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="13" font-weight="bold" text-anchor="middle">RATION SHOP</text>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
    <text x="25" y="182" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold">5.4 Lakh Fair Price Shops</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">e-POS Device Biometric</text>
    <line x1="25" y1="212" x2="220" y2="212" stroke="#DBEAFE" stroke-width="1"/>
    <text x="25" y="232" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">One Nation One Ration Card</text>
    <text x="25" y="252" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Nationwide Portability</text>
  </g>
  <path d="M 600 245 L 635 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-12)"/>
  <g transform="translate(645, 105)" filter="url(#shadow-12)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FCE7F3" stroke="#EC4899" stroke-width="1"/>
    <text x="125" y="27" fill="#9D174D" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">3. LEGAL ENTITLEMENT</text>
    <rect x="80" y="60" width="90" height="60" rx="6" fill="#FCE7F3" stroke="#DB2777" stroke-width="2"/>
    <line x1="95" y1="80" x2="155" y2="80" stroke="#DB2777" stroke-width="2"/>
    <line x1="95" y1="95" x2="135" y2="95" stroke="#DB2777" stroke-width="2"/>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#FDF2F8" stroke="#FBCFE8" stroke-width="1.5"/>
    <text x="25" y="182" fill="#9D174D" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Priority Households (PHH):</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">5 kg per person / month</text>
    <line x1="25" y1="212" x2="220" y2="212" stroke="#FCE7F3" stroke-width="1"/>
    <text x="25" y="232" fill="#1E293B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Antyodaya Anna Yojana (AAY):</text>
    <text x="25" y="252" fill="#1E293B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">35 kg per family / month</text>
  </g>
  <path d="M 900 245 L 935 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-12)"/>
  <g transform="translate(945, 105)" filter="url(#shadow-12)">
    <rect x="0" y="0" width="210" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="210" height="42" rx="12" fill="#D1FAE5" stroke="#059669" stroke-width="1"/>
    <text x="105" y="27" fill="#0F766E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">4. SEN ENTITLEMENT</text>
    <circle cx="105" cy="95" r="30" fill="#CCFBF1" stroke="#0D9488" stroke-width="2"/>
    <circle cx="105" cy="95" r="18" fill="#F0FDFA" stroke="#0D9488" stroke-width="1.5"/>
    <rect x="12" y="160" width="186" height="105" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.5"/>
    <text x="18" y="182" fill="#0F766E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Beyond Calories</text>
    <text x="18" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Stunting &amp; Wasting</text>
    <line x1="18" y1="212" x2="188" y2="212" stroke="#CCFBF1" stroke-width="1"/>
    <text x="18" y="232" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">PM-POSHAN &amp; ICDS</text>
    <text x="18" y="252" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">First 1,000 Days Window</text>
  </g>
  <g transform="translate(45, 405)" filter="url(#shadow-12)">
    <rect x="0" y="0" width="530" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="260,0 270,-14 280,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="255" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Conversational Clarification: Warehouse Officer and Economics Professor</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Warehouse Officer:</tspan> "Our godowns are overflowing with 70 million tons of wheat! Famine is impossible."</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Prof. Amartya Sen:</tspan> "Starvation is the characteristic of some people not having enough food to eat."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Prof. Amartya Sen:</tspan> "It is NOT the characteristic of there being not enough food in the country."</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"If a landless laborer loses purchasing power or entitlement, they starve beside full silos!"</text>
  </g>
  <g transform="translate(595, 405)" filter="url(#shadow-12)">
    <rect x="0" y="0" width="560" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM TRAP: AVAILABILITY vs ACCESSIBILITY vs ABSORPTION</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Availability:</tspan> Physical presence of food grains via production, buffer stock and imports.</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Accessibility:</tspan> Economic and physical purchasing power to acquire nutritious food (NFSA focus).</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Absorption:</tspan> Biological utilization through clean drinking water, sanitation and primary health.</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">PMGKAY 2024: Free food grains extended for 5 years covering 81.35 crore beneficiaries.</text>
  </g>
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Key Exam Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. NFSA Section 12 mandates progressive reforms: doorstep delivery of food grains, Aadhaar seeding, and end-to-end computerisation.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. Shanta Kumar Committee (2015) recommended reducing NFSA coverage from 67% to 40% and introducing cash transfers in urban areas.</text>
</svg>"""

# 7. E18-P01: MP Agriculture Transformation & Bhavantar
E18_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e18-p01-title infog-e18-p01-desc">
  <title id="infog-e18-p01-title">Madhya Pradesh Agriculture Transformation and Bhavantar Bhugtan</title>
  <desc id="infog-e18-p01-desc">Detailed infographic highlighting MP irrigation growth, Krishi Karman awards, and the price deficiency payment system.</desc>
  <defs>
    <linearGradient id="bg-sky-18" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#F0FDF4"/>
    </linearGradient>
    <marker id="arrow-flow-18" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <filter id="shadow-18" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.10"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-18)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#047857"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">MADHYA PRADESH AGRICULTURE: IRRIGATION REVOLUTION &amp; BHAVANTAR</text>
  <text x="50" y="72" fill="#A7F3D0" font-family="Arial, sans-serif" font-size="14">State Economy Special · 7-Time Krishi Karman Awardee · Canal Infrastructure · Price Deficiency Payment</text>
  <g transform="translate(45, 105)" filter="url(#shadow-18)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#CCFBF1" stroke="#14B8A6" stroke-width="1"/>
    <text x="125" y="27" fill="#0F766E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">1. IRRIGATION LEAP</text>
    <path d="M 80 65 Q 125 90 170 65 L 170 120 Q 125 145 80 120 Z" fill="#99F6E4" stroke="#0D9488" stroke-width="2"/>
    <text x="125" y="100" fill="#0F766E" font-family="Arial, sans-serif" font-size="13" font-weight="bold" text-anchor="middle">CANAL GRID</text>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.5"/>
    <text x="25" y="182" fill="#0F766E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">From 7.5 to 45+ Lakh Ha</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Narmada Valley projects</text>
    <line x1="25" y1="212" x2="220" y2="212" stroke="#CCFBF1" stroke-width="1"/>
    <text x="25" y="232" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Feeder separation (power)</text>
    <text x="25" y="252" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">24x7 rural + 10hr farm power</text>
  </g>
  <path d="M 300 245 L 335 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-18)"/>
  <g transform="translate(345, 105)" filter="url(#shadow-18)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1"/>
    <text x="125" y="27" fill="#92400E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">2. PRODUCTION SURGE</text>
    <circle cx="125" cy="95" r="32" fill="#FEF08A" stroke="#CA8A04" stroke-width="2"/>
    <text x="125" y="100" fill="#854D0E" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">SOYA BOWL</text>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="182" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Wheat, Pulses, Oilseeds</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">MP surpassed Punjab in</text>
    <line x1="25" y1="212" x2="220" y2="212" stroke="#FEF3C7" stroke-width="1"/>
    <text x="25" y="232" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">wheat procurement in 2020!</text>
    <text x="25" y="252" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Largest pulses producer</text>
  </g>
  <path d="M 600 245 L 635 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-18)"/>
  <g transform="translate(645, 105)" filter="url(#shadow-18)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#DBEAFE" stroke="#3B82F6" stroke-width="1"/>
    <text x="125" y="27" fill="#1E40AF" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">3. BHAVANTAR SCHEME</text>
    <rect x="80" y="60" width="90" height="60" rx="6" fill="#DBEAFE" stroke="#2563EB" stroke-width="2"/>
    <text x="125" y="95" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold" text-anchor="middle">DEFICIENCY</text>
    <rect x="15" y="160" width="220" height="105" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
    <text x="25" y="182" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Price Deficiency Payment</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">If Mandi Price &lt; MSP,</text>
    <line x1="25" y1="212" x2="220" y2="212" stroke="#DBEAFE" stroke-width="1"/>
    <text x="25" y="232" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Govt pays difference via DBT</text>
    <text x="25" y="252" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Without physical procurement!</text>
  </g>
  <path d="M 900 245 L 935 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-18)"/>
  <g transform="translate(945, 105)" filter="url(#shadow-18)">
    <rect x="0" y="0" width="210" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="210" height="42" rx="12" fill="#D1FAE5" stroke="#059669" stroke-width="1"/>
    <text x="105" y="27" fill="#065F46" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">4. POLICY APPRAISAL</text>
    <path d="M 85 65 L 125 65 L 125 105 L 105 125 L 85 105 Z" fill="#FBBF24" stroke="#B45309" stroke-width="1.5"/>
    <circle cx="105" cy="80" r="10" fill="#F59E0B"/>
    <rect x="12" y="160" width="186" height="105" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.5"/>
    <text x="18" y="182" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Mandi Cartelization</text>
    <text x="18" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Traders suppressed bids</text>
    <line x1="18" y1="212" x2="188" y2="212" stroke="#CCFBF1" stroke-width="1"/>
    <text x="18" y="232" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Future: PM-AASHA</text>
    <text x="18" y="252" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">PDPS pilot model</text>
  </g>
  <g transform="translate(45, 405)" filter="url(#shadow-18)">
    <rect x="0" y="0" width="530" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="260,0 270,-14 280,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="255" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Conversational Story: MP Farmer and Agriculture Officer at Sehore Mandi</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Farmer:</tspan> "MSP is Rs 3,050 for Urad, but the private trader in the mandi is bidding only Rs 2,200!"</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Officer:</tspan> "Sell at Rs 2,200 and log your mandi slip on the Bhavantar portal."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Officer:</tspan> "The state government will transfer the Rs 850 price gap directly into your bank account!"</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"You get the support price without government spending billions on storage godowns and rotting grain."</text>
  </g>
  <g transform="translate(595, 405)" filter="url(#shadow-18)">
    <rect x="0" y="0" width="560" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">CRITICAL EVALUATION OF BHAVANTAR FOR MPPSC MAINS</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Advantages:</tspan> Eliminates procurement, transport, and FCI warehousing storage costs.</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Market Distortion (Exam Trap):</tspan> Knowing govt pays the difference, traders formed cartels</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">to deliberately bid below normal market prices, causing state fiscal bill to balloon.</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Conclusion: Direct benefit transfer works best when physical mandi competition is robust.</text>
  </g>
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Key Exam Takeaways:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. MP's agricultural growth rate sustained over 14% across multiple years, driven primarily by canal irrigation expansion.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. The Bhavantar experience provided the blueprint for PM-AASHA's Price Deficiency Payment Scheme (PDPS) nationwide.</text>
</svg>"""

# 8. E06-P01: Debt Sustainability & Domar Condition (r vs g)
E06_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e06-p01-title infog-e06-p01-desc">
  <title id="infog-e06-p01-title">Public Debt Dynamics and the Domar Condition</title>
  <desc id="infog-e06-p01-desc">Conversational comparison illustrating the mathematics of sovereign debt sustainability when economic growth exceeds interest rates.</desc>
  <defs>
    <linearGradient id="bg-sky-06" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#EFF6FF"/>
    </linearGradient>
    <filter id="shadow-06" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.10"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-06)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">SOVEREIGN DEBT DYNAMICS &amp; THE DOMAR CONDITION (r vs g)</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Fiscal Federalism &amp; Debt Sustainability · NK Singh FRBM Review Committee · Primary Deficit vs Interest Burden</text>
  <g transform="translate(50, 105)" filter="url(#shadow-06)">
    <rect x="0" y="0" width="340" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="340" height="42" rx="12" fill="#FEE2E2" stroke="#DC2626" stroke-width="1"/>
    <text x="170" y="27" fill="#B91C1C" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">CASE 1: THE DEBT SPIRAL (r &gt; g)</text>
    <path d="M 50 140 Q 150 140 250 60" stroke="#DC2626" stroke-width="4" fill="none"/>
    <polygon points="250,50 265,65 240,75" fill="#DC2626"/>
    <rect x="20" y="165" width="300" height="98" rx="8" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
    <text x="30" y="188" fill="#B91C1C" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Real Interest Rate (r) &gt; Real Growth (g)</text>
    <text x="30" y="208" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Debt stock grows faster than tax base</text>
    <line x1="30" y1="218" x2="310" y2="218" stroke="#FECACA" stroke-width="1"/>
    <text x="30" y="244" fill="#DC2626" font-family="Arial, sans-serif" font-size="15" font-weight="bold">Outcome: Sovereign Debt Trap</text>
  </g>
  <g transform="translate(430, 105)" filter="url(#shadow-06)">
    <rect x="0" y="0" width="340" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="340" height="42" rx="12" fill="#D1FAE5" stroke="#059669" stroke-width="1"/>
    <text x="170" y="27" fill="#065F46" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">CASE 2: SUSTAINABLE EXPANSION (g &gt; r)</text>
    <path d="M 50 60 Q 150 130 250 130" stroke="#059669" stroke-width="4" fill="none"/>
    <polygon points="265,130 250,120 250,140" fill="#059669"/>
    <rect x="20" y="165" width="300" height="98" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>
    <text x="30" y="188" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Real Growth (g) &gt; Real Interest (r)</text>
    <text x="30" y="208" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">GDP denominator outgrows debt numerator</text>
    <line x1="30" y1="218" x2="310" y2="218" stroke="#A7F3D0" stroke-width="1"/>
    <text x="30" y="244" fill="#059669" font-family="Arial, sans-serif" font-size="15" font-weight="bold">Debt-to-GDP Ratio Falls Automatically!</text>
  </g>
  <g transform="translate(810, 105)" filter="url(#shadow-06)">
    <rect x="0" y="0" width="340" height="280" rx="12" fill="#FFFFFF" stroke="#12355B" stroke-width="2"/>
    <rect x="0" y="0" width="340" height="42" rx="12" fill="#DBEAFE" stroke="#12355B" stroke-width="1"/>
    <text x="170" y="27" fill="#1E3A8A" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">THE NK SINGH TARGETS</text>
    <rect x="20" y="60" width="300" height="85" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
    <text x="30" y="84" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Debt-to-GDP Target: 60%</text>
    <text x="30" y="104" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">40% for Central Government</text>
    <text x="30" y="126" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">20% for State Governments (combined)</text>
    <rect x="20" y="165" width="300" height="98" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="30" y="188" fill="#1E293B" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Fiscal Deficit Target: 3.0%</text>
    <text x="30" y="208" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Escape Clause: 0.5% for national security,</text>
    <line x1="30" y1="218" x2="310" y2="218" stroke="#E2E8F0" stroke-width="1"/>
    <text x="30" y="244" fill="#B45309" font-family="Arial, sans-serif" font-size="14" font-weight="bold">calamity, or structural collapse</text>
  </g>
  <g transform="translate(50, 405)" filter="url(#shadow-06)">
    <rect x="0" y="0" width="530" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="260,0 270,-14 280,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="255" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">The Budget Dialogue: Finance Secretary and Member of Parliament</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">MP:</tspan> "Our sovereign debt crossed Rs 160 Lakh Crore! Are we heading for bankruptcy like Sri Lanka?"</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Finance Secretary:</tspan> "Not at all. Over 95% of Indian public debt is in internal currency (rupees)."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Finance Secretary:</tspan> "More importantly, our nominal GDP growth (10.5%) exceeds the interest rate on bonds (7.2%)."</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"Because g &gt; r (the Domar Condition holds), the economy grows faster than debt accumulates!"</text>
  </g>
  <g transform="translate(620, 405)" filter="url(#shadow-06)">
    <rect x="0" y="0" width="530" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">THE MATHEMATICAL DOMAR STABILITY EQUATION</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Equation:</tspan> Delta(Debt / GDP) = (r - g) x (Debt / GDP) + Primary Deficit</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. If <tspan font-weight="bold">r &gt; g</tspan>: Country MUST run a Primary Surplus just to prevent debt explosion.</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. If <tspan font-weight="bold">g &gt; r</tspan>: Country can sustain a modest primary deficit without debt explosion.</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">MPPSC Mains Nuance: Primary Deficit = Fiscal Deficit - Interest Payments.</text>
  </g>
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Key Exam Takeaways:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. High capital expenditure (Capex) financed by borrowing is sustainable because Capex expands long-term GDP growth (g).</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. High revenue expenditure financed by borrowing causes interest payments to crowd out health, education and public investment.</text>
</svg>"""

# 9. INFOG-E02-P01: CPI vs WPI vs GDP Deflator Matrix
E02_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e02-p01-title infog-e02-p01-desc">
  <title id="infog-e02-p01-title">Inflation Measurement Matrix: CPI vs WPI vs GDP Deflator</title>
  <desc id="infog-e02-p01-desc">Conversational comparison showing the differences in basket composition, base years, and policy usage for Indian price indices.</desc>
  <defs>
    <linearGradient id="bg-sky-e02" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#EFF6FF"/>
    </linearGradient>
    <filter id="shadow-e02" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.10"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e02)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">INFLATION MEASUREMENT MATRIX: CPI vs WPI vs GDP DEFLATOR</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Display 02: Price Indices and Macro Stability · Headline Inflation vs Core Inflation · Policy Lenses</text>

  <!-- Card 1: Consumer Price Index (CPI-Combined) -->
  <g transform="translate(45, 105)" filter="url(#shadow-e02)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#DBEAFE" stroke="#2563EB" stroke-width="1"/>
    <text x="172" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">CPI-COMBINED (RETAIL)</text>
    <rect x="15" y="55" width="315" height="100" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
    <text x="25" y="78" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Base Year: 2012 = 100 (NSO/MoSPI)</text>
    <text x="25" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Food and Beverages Weight: 45.86%</text>
    <text x="25" y="120" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Includes Services (Education, Health, Rent)</text>
    <text x="25" y="140" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Includes Imported Consumer Goods</text>
    <rect x="15" y="165" width="315" height="100" rx="8" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1.5"/>
    <text x="25" y="190" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Statutory Policy Anchor:</text>
    <text x="25" y="212" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Used by RBI MPC for 4% +/- 2% target.</text>
    <text x="25" y="234" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Reflects true consumer cost of living.</text>
  </g>

  <!-- Card 2: Wholesale Price Index (WPI) -->
  <g transform="translate(425, 105)" filter="url(#shadow-e02)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#FEF3C7" stroke="#D97706" stroke-width="1"/>
    <text x="172" y="27" fill="#B45309" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">WPI (WHOLESALE / FACTORY)</text>
    <rect x="15" y="55" width="315" height="100" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="78" fill="#92400E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Base Year: 2011-12 = 100 (DPIIT/MoCI)</text>
    <text x="25" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Manufactured Products Weight: 64.23%</text>
    <text x="25" y="120" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">ZERO Services Included (Goods Only!)</text>
    <text x="25" y="140" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Primary Articles: 22.62%, Fuel: 13.15%</text>
    <rect x="15" y="165" width="315" height="100" rx="8" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
    <text x="25" y="190" fill="#991B1B" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Producer Input Cost Lens:</text>
    <text x="25" y="212" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Measures wholesale pricing pressure.</text>
    <text x="25" y="234" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Can diverge widely from CPI during shocks.</text>
  </g>

  <!-- Card 3: GDP Deflator (Comprehensive) -->
  <g transform="translate(805, 105)" filter="url(#shadow-e02)">
    <rect x="0" y="0" width="350" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="350" height="42" rx="12" fill="#D1FAE5" stroke="#059669" stroke-width="1"/>
    <text x="175" y="27" fill="#065F46" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">GDP DEFLATOR (IMPLICIT)</text>
    <rect x="15" y="55" width="320" height="100" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>
    <text x="25" y="78" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Formula: (Nominal GDP / Real GDP) x 100</text>
    <text x="25" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Covers entire economy (all goods + services)</text>
    <text x="25" y="120" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Dynamic weights (changes with output)</text>
    <text x="25" y="140" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Excludes imported goods completely!</text>
    <rect x="15" y="165" width="320" height="100" rx="8" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1.5"/>
    <text x="25" y="190" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Reporting Frequency: Quarterly</text>
    <text x="25" y="212" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Released along with GDP estimates.</text>
    <text x="25" y="234" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Broadest measure of domestic price change.</text>
  </g>

  <!-- Narrative Dialogue Box -->
  <g transform="translate(45, 405)" filter="url(#shadow-e02)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="270,0 280,-14 290,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="265" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Dialogue: RBI Policy Researcher &amp; Trade Representative</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Trader:</tspan> "WPI fell to -1.5%, why is RBI not cutting interest rates immediately?"</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Researcher:</tspan> "Because CPI is at 5.5%! Food prices hit household pockets directly."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Researcher:</tspan> "WPI gives 64% weight to manufacturing commodities, but zero to services."</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"Urjit Patel Committee (2014) shifted India to CPI headline inflation for monetary policy."</text>
  </g>

  <!-- Exam Nuances Box -->
  <g transform="translate(615, 405)" filter="url(#shadow-e02)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM TRAP: HEADLINE vs CORE INFLATION</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Headline Inflation:</tspan> Measures total CPI basket including volatile food and fuel prices.</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Core Inflation:</tspan> Headline CPI minus Food and Fuel items (measures underlying demand).</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Base Effect:</tspan> A high index level in the previous year automatically lowers current inflation.</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Statutory Rule: Section 45ZA targets Headline CPI-Combined, NOT Core or WPI.</text>
  </g>

  <!-- Footer Key Takeaway -->
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. WPI captures producer wholesale transactions; CPI captures final consumer purchase prices including services.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. Imported crude price shocks appear immediately in CPI fuel and WPI, but do NOT enter the GDP Deflator.</text>
</svg>"""

# 10. INFOG-E05-P01: Union Budget Flow & The Deficit Cascade
E05_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e05-p01-title infog-e05-p01-desc">
  <title id="infog-e05-p01-title">Union Budget Flow: Receipts, Expenditures, and Deficit Cascade</title>
  <desc id="infog-e05-p01-desc">Visual flowchart illustrating Revenue and Capital budgets, and the derivation of Fiscal, Revenue, and Primary Deficits.</desc>
  <defs>
    <linearGradient id="bg-sky-e05" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#EFF6FF"/>
    </linearGradient>
    <marker id="arrow-flow-e05" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
    <filter id="shadow-e05" x="-5%" y="-5%" width="110%" height="115%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.10"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e05)"/>
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">UNION BUDGET ANATOMY: RECEIPTS, EXPENDITURES &amp; DEFICIT CASCADE</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Article 112 Annual Financial Statement · Revenue vs Capital Accounts · Fiscal Deficit = Net Borrowing</text>

  <!-- Left: Receipts Side -->
  <g transform="translate(45, 105)" filter="url(#shadow-e05)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#D1FAE5" stroke="#059669" stroke-width="1"/>
    <text x="172" y="27" fill="#065F46" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">TOTAL RECEIPTS</text>
    <rect x="15" y="55" width="315" height="98" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>
    <text x="25" y="78" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">1. Revenue Receipts (No Liability)</text>
    <text x="25" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">• Tax: GST, Income Tax, Corp Tax</text>
    <text x="25" y="120" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">• Non-Tax: RBI Dividend, Fees, Disinvestment</text>
    <rect x="15" y="165" width="315" height="98" rx="8" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1.5"/>
    <text x="25" y="190" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">2. Capital Receipts</text>
    <text x="25" y="212" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">• Non-Debt Capital: Loan Recoveries</text>
    <text x="25" y="234" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">• Debt Capital: Market Borrowings (G-Secs)</text>
  </g>

  <!-- Flow Arrow -->
  <path d="M 405 245 L 435 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-e05)"/>

  <!-- Center: Expenditures Side -->
  <g transform="translate(445, 105)" filter="url(#shadow-e05)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#DBEAFE" stroke="#2563EB" stroke-width="1"/>
    <text x="172" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">TOTAL EXPENDITURE</text>
    <rect x="15" y="55" width="315" height="98" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
    <text x="25" y="78" fill="#1E40AF" font-family="Arial, sans-serif" font-size="13" font-weight="bold">1. Revenue Expenditure (Consumption)</text>
    <text x="25" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">• Interest Payments (Largest chunk ~20%)</text>
    <text x="25" y="120" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">• Salaries, Pensions, Subsidies (Food/Fert)</text>
    <rect x="15" y="165" width="315" height="98" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.5"/>
    <text x="25" y="190" fill="#0D9488" font-family="Arial, sans-serif" font-size="13" font-weight="bold">2. Capital Expenditure (Capex)</text>
    <text x="25" y="212" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">• Highways, Railways, Defence equipment</text>
    <text x="25" y="234" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">• Creates durable physical assets for growth</text>
  </g>

  <!-- Flow Arrow -->
  <path d="M 805 245 L 835 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-e05)"/>

  <!-- Right: Deficit Equations -->
  <g transform="translate(845, 105)" filter="url(#shadow-e05)">
    <rect x="0" y="0" width="310" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="310" height="42" rx="12" fill="#FEE2E2" stroke="#DC2626" stroke-width="1"/>
    <text x="155" y="27" fill="#B91C1C" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">DEFICIT HIERARCHY</text>
    <rect x="15" y="55" width="280" height="60" rx="6" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
    <text x="22" y="76" fill="#991B1B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Fiscal Deficit (FD):</text>
    <text x="22" y="96" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Total Exp - (Rev Rec + Non-Debt Cap Rec)</text>
    <rect x="15" y="125" width="280" height="60" rx="6" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="22" y="146" fill="#B45309" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Revenue Deficit (RD):</text>
    <text x="22" y="166" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Revenue Exp - Revenue Receipts</text>
    <rect x="15" y="195" width="280" height="68" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
    <text x="22" y="216" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Primary Deficit (PD):</text>
    <text x="22" y="236" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Fiscal Deficit - Interest Payments</text>
  </g>

  <!-- Narrative Dialogue Box -->
  <g transform="translate(45, 405)" filter="url(#shadow-e05)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="270,0 280,-14 290,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="265" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Dialogue: Finance Ministry Budget Officer &amp; Civil Service Aspirant</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Aspirant:</tspan> "If Budget Total Receipts equal Total Expenditure, why is there a deficit?"</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Officer:</tspan> "Because Total Receipts include borrowing! Government balances accounts on paper."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Officer:</tspan> "Fiscal Deficit measures that exact sovereign borrowing requirement."</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"Fiscal Deficit = Market Borrowing + Other Liabilities = The Net Debt Gap."</text>
  </g>

  <!-- Exam Nuances Box -->
  <g transform="translate(615, 405)" filter="url(#shadow-e05)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM TRAP: EFFECTIVE REVENUE DEFICIT &amp; CAPEX MULTIPLIER</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Effective Revenue Deficit:</tspan> Revenue Deficit minus Grants for Creation of Capital Assets.</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Capex Multiplier:</tspan> RBI estimates 1 rupee of Capex generates Rs 2.45 to Rs 3.25 in GDP,</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">whereas 1 rupee of Revenue Expenditure yields only Rs 0.45 to Rs 0.98.</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">FRBM Act Mandate: Target 3.0% Fiscal Deficit by glide path.</text>
  </g>

  <!-- Footer Key Takeaway -->
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. Primary Deficit isolates current-year fiscal effort from the accumulated interest legacy of past borrowings.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. Union Budget capex was expanded above Rs 10 Lakh Crore in FY24 to drive post-pandemic infrastructure revival.</text>
</svg>"""



E03_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e03-p01-title infog-e03-p01-desc">
  <title id="infog-e03-p01-title">Structural Shift in Indian Planning: Mahalanobis Heavy Industrialization vs 1991 LPG Reforms</title>
  <desc id="infog-e03-p01-desc">Comparative visual matrix contrasting the state-led import-substitution industrialization model of the Second Five Year Plan with the post-1991 market-oriented Liberalisation, Privatisation, and Globalisation architecture.</desc>
  <defs>
    <linearGradient id="bg-sky-e03" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <filter id="shadow-e03" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.12"/>
    </filter>
    <marker id="arrow-flow-e03" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#12355B"/>
    </marker>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e03)"/>

  <!-- Header Banner -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">MAHALANOBIS HEAVY INDUSTRY MODEL (1956) vs 1991 LPG STRUCTURAL REFORMS</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Structural Transformation: From Capital Goods Allocation Push to Delicensing, De-reservation &amp; Global Integration</text>

  <!-- Stage 1: 1956 Mahalanobis Strategy -->
  <g transform="translate(45, 105)" filter="url(#shadow-e03)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1"/>
    <text x="172" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">1956: 2ND PLAN MAHALANOBIS MODEL</text>
    
    <circle cx="60" cy="85" r="24" fill="#DBEAFE" stroke="#2563EB" stroke-width="2"/>
    <path d="M 45 95 L 75 95 L 60 65 Z" fill="#2563EB"/>
    <text x="95" y="80" fill="#1E3A8A" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Feldman-Mahalanobis Logic:</text>
    <text x="95" y="98" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Heavy machines build machines</text>

    <rect x="15" y="125" width="315" height="135" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="25" y="148" fill="#1E293B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Investment Allocation Formula:</text>
    <text x="25" y="168" fill="#2563EB" font-family="Arial, sans-serif" font-size="13" font-weight="bold">&#955;k (Capital Goods) &#8776; 33% | &#955;c (Consumer) &#8776; 67%</text>
    <text x="25" y="188" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">&#8226; Focus: Steel (Bhilai, Rourkela), Power, Coal</text>
    <text x="25" y="206" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">&#8226; Import Substitution: Protect nascent industry</text>
    <text x="25" y="226" fill="#B45309" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Tradeoff: High future capacity vs low consumer supply</text>
  </g>

  <!-- Arrow 1 to 2 -->
  <path d="M 400 245 L 435 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-e03)"/>

  <!-- Stage 2: License Raj Friction -->
  <g transform="translate(445, 105)" filter="url(#shadow-e03)">
    <rect x="0" y="0" width="335" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="335" height="42" rx="12" fill="#FEF2F2" stroke="#DC2626" stroke-width="1"/>
    <text x="167" y="27" fill="#B91C1C" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">1965-1985: THE REGULATORY BOTTLENECK</text>
    
    <circle cx="55" cy="85" r="24" fill="#FEE2E2" stroke="#DC2626" stroke-width="2"/>
    <rect x="43" y="77" width="24" height="18" fill="#DC2626" rx="2"/>
    <path d="M 49 77 V 71 A 6 6 0 0 1 61 71 V 77" stroke="#DC2626" stroke-width="2.5" fill="none"/>
    <text x="90" y="80" fill="#991B1B" font-family="Arial, sans-serif" font-size="13" font-weight="bold">License-Permit-Quota Raj:</text>
    <text x="90" y="98" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">IDRA 1951, MRTP 1969, FERA 1973</text>

    <rect x="15" y="125" width="305" height="135" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="148" fill="#92400E" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Systemic Distortions:</text>
    <text x="25" y="168" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Capacity creation capped by administrative fiat</text>
    <text x="25" y="188" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; High ICOR (Incremental Capital Output Ratio)</text>
    <text x="25" y="208" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">&#8226; Hindu Rate of Growth: GDP growth hovered at ~3.5%</text>
    <text x="25" y="228" fill="#B45309" font-family="Arial, sans-serif" font-size="12">&#8226; Forex rationing culminated in 1991 BoP crisis</text>
  </g>

  <!-- Arrow 2 to 3 -->
  <path d="M 790 245 L 825 245" stroke="#12355B" stroke-width="4" fill="none" marker-end="url(#arrow-flow-e03)"/>

  <!-- Stage 3: 1991 LPG Paradigm Shift -->
  <g transform="translate(835, 105)" filter="url(#shadow-e03)">
    <rect x="0" y="0" width="320" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="320" height="42" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1"/>
    <text x="160" y="27" fill="#047857" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">1991: LPG PARADIGM SHIFT</text>
    
    <circle cx="50" cy="85" r="24" fill="#D1FAE5" stroke="#059669" stroke-width="2"/>
    <path d="M 38 85 L 46 93 L 62 77" stroke="#059669" stroke-width="3" fill="none"/>
    <text x="85" y="80" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">New Industrial Policy 1991:</text>
    <text x="85" y="98" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Market efficiency and global scale</text>

    <rect x="15" y="125" width="290" height="135" rx="8" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1.5"/>
    <text x="22" y="148" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Key Structural Levers:</text>
    <text x="22" y="168" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Delicensing: Industrial licensing abolished</text>
    <text x="22" y="188" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Public Sector: Pruned from 17 to 2 reserved</text>
    <text x="22" y="208" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; MRTP ceiling removed; FEMA replaced FERA</text>
    <text x="22" y="228" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">&#8226; Result: Private capex and service export surge</text>
  </g>

  <!-- Narrative Dialogue Box -->
  <g transform="translate(45, 405)" filter="url(#shadow-e03)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="270,0 280,-14 290,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="265" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Dialogue: 1956 Planning Economist &amp; 1991 Reform Architect</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">1956 Planner:</tspan> "Domestic capital goods guarantee self-reliance. Consumer goods can wait."</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">1991 Reformer:</tspan> "Self-reliance without competition bred high-cost, obsolete monopolies!"</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">1991 Reformer:</tspan> "Delicensing unleashes entrepreneurship while foreign exchange floats on market fundamentals."</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"Capital efficiency (lower ICOR) matters as much as capital accumulation."</text>
  </g>

  <!-- Exam Nuances Box -->
  <g transform="translate(615, 405)" filter="url(#shadow-e03)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM TRAP: CLOSED ECONOMY ASSUMPTION &amp; ICOR ESCALATION</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Feldman-Mahalanobis Premise:</tspan> Assumed foreign trade was inelastic (export pessimism),</text>
    <text x="20" y="72" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">meaning India had to produce its own capital machines domestically.</text>
    <text x="20" y="94" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">ICOR Escalation:</tspan> Incremental Capital Output Ratio climbed from ~3.8 in 1950s to &gt;5.5 in 1970s.</text>
    <text x="20" y="116" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Reserved for Public Sector today: Only Atomic Energy and Railway Operations.</text>
  </g>

  <!-- Footer Key Takeaway -->
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. Structural transformation shifted from state-commanded heavy industry to market allocation, lowering ICOR and raising trend growth.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. The 1991 reforms removed industrial licensing under IDRA 1951 for all but 4 to 5 hazardous and defense lines.</text>
</svg>"""

E04_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e04-p01-title infog-e04-p01-desc">
  <title id="infog-e04-p01-title">NITI Aayog National Multidimensional Poverty Index: Three Dimensions and Twelve Indicators</title>
  <desc id="infog-e04-p01-desc">Decomposition of the Alkire-Foster MPI methodology illustrating the weighted deprivation indicators across Health, Education, and Standard of Living in India and Madhya Pradesh.</desc>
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

  <!-- Header Banner -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#0E7C7B"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">MULTIDIMENSIONAL POVERTY INDEX (MPI) vs CONSUMPTION POVERTY LINES</text>
  <text x="50" y="72" fill="#CCFBF1" font-family="Arial, sans-serif" font-size="14">Alkire-Foster Methodology: 12 Indicators across Health, Education, and Standard of Living (Deprivation Cutoff c &#8805; 33.33%)</text>

  <!-- Panel 1: Traditional Consumption Lines -->
  <g transform="translate(45, 105)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="330" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="330" height="42" rx="12" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1"/>
    <text x="165" y="27" fill="#334155" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">CONSUMPTION BASKET APPROACH</text>
    
    <rect x="15" y="55" width="300" height="100" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="78" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Tendulkar Committee (2009):</text>
    <text x="25" y="98" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Rural: Rs 816 / cap / mo (Rs 27 / day)</text>
    <text x="25" y="118" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Urban: Rs 1,000 / cap / mo (Rs 33 / day)</text>
    <text x="25" y="138" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Poverty Ratio (2011-12): 21.9% (MRP)</text>

    <rect x="15" y="165" width="300" height="100" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
    <text x="25" y="188" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Rangarajan Committee (2014):</text>
    <text x="25" y="208" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Rural: Rs 972 / cap / mo (Rs 32 / day)</text>
    <text x="25" y="228" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Urban: Rs 1,407 / cap / mo (Rs 47 / day)</text>
    <text x="25" y="248" fill="#B91C1C" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Poverty Ratio (2011-12): 29.5% (MMRP)</text>
  </g>

  <!-- Panel 2: National MPI 3 Dimensions & 12 Indicators -->
  <g transform="translate(395, 105)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="430" height="280" rx="12" fill="#FFFFFF" stroke="#0E7C7B" stroke-width="2"/>
    <rect x="0" y="0" width="430" height="42" rx="12" fill="#CCFBF1" stroke="#0E7C7B" stroke-width="1"/>
    <text x="215" y="27" fill="#0F766E" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">NATIONAL MPI: 3 DIMENSIONS &amp; 12 INDICATORS</text>

    <!-- Health -->
    <rect x="15" y="55" width="395" height="65" rx="6" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
    <text x="25" y="75" fill="#991B1B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">HEALTH (Weight: 1/3)</text>
    <text x="25" y="93" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">&#8226; Nutrition (1/6)</text>
    <text x="145" y="93" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">&#8226; Child &amp; Adolescent Mortality (1/12)</text>
    <text x="25" y="110" fill="#B91C1C" font-family="Arial, sans-serif" font-size="11" font-weight="bold">&#8226; Maternal Health (1/12) [India-Specific Addition]</text>

    <!-- Education -->
    <rect x="15" y="125" width="395" height="52" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
    <text x="25" y="143" fill="#1E40AF" font-family="Arial, sans-serif" font-size="12" font-weight="bold">EDUCATION (Weight: 1/3)</text>
    <text x="25" y="161" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">&#8226; Years of Schooling (1/6)</text>
    <text x="185" y="161" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">&#8226; School Attendance (1/6)</text>

    <!-- Standard of Living -->
    <rect x="15" y="183" width="395" height="85" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1.5"/>
    <text x="25" y="201" fill="#166534" font-family="Arial, sans-serif" font-size="12" font-weight="bold">STANDARD OF LIVING (Weight: 1/3: 7 indicators @ 1/21 each)</text>
    <text x="25" y="219" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">&#8226; Cooking Fuel</text>
    <text x="125" y="219" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">&#8226; Sanitation</text>
    <text x="215" y="219" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">&#8226; Drinking Water</text>
    <text x="320" y="219" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">&#8226; Electricity</text>
    <text x="25" y="238" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">&#8226; Housing</text>
    <text x="95" y="238" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">&#8226; Assets</text>
    <text x="165" y="238" fill="#047857" font-family="Arial, sans-serif" font-size="11" font-weight="bold">&#8226; Bank Account [India Addition]</text>
    <text x="25" y="258" fill="#0E7C7B" font-family="Arial, sans-serif" font-size="11" font-weight="bold">Cutoff: Deprived in &#8805; 33.33% of weighted indicators = MPI Poor</text>
  </g>

  <!-- Panel 3: Madhya Pradesh Trajectory -->
  <g transform="translate(845, 105)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="310" height="280" rx="12" fill="#FFFFFF" stroke="#F59E0B" stroke-width="2"/>
    <rect x="0" y="0" width="310" height="42" rx="12" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1"/>
    <text x="155" y="27" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">MADHYA PRADESH MPI SHIFT</text>

    <rect x="15" y="55" width="280" height="95" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="78" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Headcount Ratio (H):</text>
    <text x="25" y="98" fill="#DC2626" font-family="Arial, sans-serif" font-size="12">NFHS-4 (2015-16): 36.57%</text>
    <text x="25" y="118" fill="#059669" font-family="Arial, sans-serif" font-size="14" font-weight="bold">NFHS-5 (2019-21): 20.63%</text>
    <text x="25" y="136" fill="#1E3A8A" font-family="Arial, sans-serif" font-size="11" font-weight="bold">&#8595; 15.94% drop: ~1.35 Cr people lifted</text>

    <rect x="15" y="160" width="280" height="105" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="25" y="182" fill="#334155" font-family="Arial, sans-serif" font-size="12" font-weight="bold">District Disparities in MP:</text>
    <text x="25" y="202" fill="#B91C1C" font-family="Arial, sans-serif" font-size="12">&#8226; High Poverty: Alirajpur, Barwani</text>
    <text x="25" y="222" fill="#047857" font-family="Arial, sans-serif" font-size="12">&#8226; Low Poverty: Indore, Bhopal</text>
    <text x="25" y="244" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="11" font-weight="bold">Drivers: PM Awas, Ujjwala, Jal Jeevan</text>
  </g>

  <!-- Narrative Dialogue Box -->
  <g transform="translate(45, 405)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="270,0 280,-14 290,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="265" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Dialogue: Village Surveyor &amp; NITI Aayog Policy Analyst</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Surveyor:</tspan> "This family spends Rs 35 per person daily. Under Tendulkar, they are above the poverty line."</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Analyst:</tspan> "Yet they cook with cow dung firewood, lack a toilet, and their daughter missed 2 years of school."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Analyst:</tspan> "Their deprivation score is 38%. Under MPI, they are officially multidimensionally poor."</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"Income alone hides non-monetary capability deprivation."</text>
  </g>

  <!-- Exam Nuances Box -->
  <g transform="translate(615, 405)" filter="url(#shadow-e04)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM TRAP: INDIA-SPECIFIC INDICATORS &amp; MPI FORMULA</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Global vs National MPI:</tspan> Global MPI has 10 indicators. NITI Aayog added 2 indicators:</text>
    <text x="20" y="72" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold">Maternal Health</tspan> (Health dimension) and <tspan font-weight="bold">Bank Account</tspan> (Standard of living dimension).</text>
    <text x="20" y="94" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">MPI Equation:</tspan> MPI = H &#215; A, where H = Headcount Ratio and A = Intensity of Deprivation.</text>
    <text x="20" y="116" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Deprivation Cutoff: 33.33% (1/3 of total weighted indicators).</text>
  </g>

  <!-- Footer Key Takeaway -->
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. Multidimensional poverty measures overlapping deprivations across health, education and living standards rather than monetary spending alone.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. Madhya Pradesh achieved one of India's steepest MPI declines between NFHS-4 and NFHS-5, lifting ~1.35 crore individuals out of multidimensional poverty.</text>
</svg>"""

E13_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e13-p01-title infog-e13-p01-desc">
  <title id="infog-e13-p01-title">Revised Composite MSME Classification: Investment and Turnover Thresholds under Udyam</title>
  <desc id="infog-e13-p01-desc">Statutory criteria established under the MSMED Act 2006 revised in 2020 defining Micro, Small, and Medium Enterprises based on dual investment and annual turnover ceilings.</desc>
  <defs>
    <linearGradient id="bg-sky-e13" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <filter id="shadow-e13" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.12"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e13)"/>

  <!-- Header Banner -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#1E3A8A"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">REVISED MSME CLASSIFICATION (JULY 2020) &amp; UDYAM PORTAL</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Composite Criteria: Unified Investment &amp; Turnover Thresholds for Manufacturing and Services (Exports Excluded from Turnover)</text>

  <!-- Category 1: Micro -->
  <g transform="translate(45, 105)" filter="url(#shadow-e13)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1"/>
    <text x="172" y="27" fill="#047857" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">MICRO ENTERPRISE</text>

    <circle cx="60" cy="85" r="24" fill="#D1FAE5" stroke="#059669" stroke-width="2"/>
    <path d="M 50 95 L 70 95 L 60 72 Z" fill="#059669"/>
    <text x="95" y="80" fill="#065F46" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Base Threshold:</text>
    <text x="95" y="98" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Cottage, artisan &amp; small units</text>

    <rect x="15" y="125" width="315" height="135" rx="8" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1.5"/>
    <text x="25" y="152" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Investment in Plant &amp; Machinery:</text>
    <text x="25" y="174" fill="#047857" font-family="Arial, sans-serif" font-size="16" font-weight="bold">&#8804; Rs 1 Crore</text>
    <line x1="25" y1="186" x2="305" y2="186" stroke="#BBF7D0" stroke-width="1"/>
    <text x="25" y="206" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Annual Turnover:</text>
    <text x="25" y="228" fill="#047857" font-family="Arial, sans-serif" font-size="16" font-weight="bold">&#8804; Rs 5 Crore</text>
    <text x="25" y="248" fill="#4B5563" font-family="Arial, sans-serif" font-size="11">Ratio: Turnover is exactly 5x Investment</text>
  </g>

  <!-- Category 2: Small -->
  <g transform="translate(425, 105)" filter="url(#shadow-e13)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="1"/>
    <text x="172" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">SMALL ENTERPRISE</text>

    <circle cx="60" cy="85" r="24" fill="#DBEAFE" stroke="#2563EB" stroke-width="2"/>
    <rect x="48" y="73" width="24" height="24" fill="#2563EB" rx="4"/>
    <text x="95" y="80" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Expanded Scale:</text>
    <text x="95" y="98" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Toolrooms, assembly, tech hubs</text>

    <rect x="15" y="125" width="315" height="135" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
    <text x="25" y="152" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Investment in Plant &amp; Machinery:</text>
    <text x="25" y="174" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="16" font-weight="bold">&#8804; Rs 10 Crore</text>
    <line x1="25" y1="186" x2="305" y2="186" stroke="#BFDBFE" stroke-width="1"/>
    <text x="25" y="206" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Annual Turnover:</text>
    <text x="25" y="228" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="16" font-weight="bold">&#8804; Rs 50 Crore</text>
    <text x="25" y="248" fill="#4B5563" font-family="Arial, sans-serif" font-size="11">Ratio: Turnover is exactly 5x Investment</text>
  </g>

  <!-- Category 3: Medium -->
  <g transform="translate(805, 105)" filter="url(#shadow-e13)">
    <rect x="0" y="0" width="350" height="280" rx="12" fill="#FFFFFF" stroke="#B45309" stroke-width="2"/>
    <rect x="0" y="0" width="350" height="42" rx="12" fill="#FEF3C7" stroke="#B45309" stroke-width="1"/>
    <text x="175" y="27" fill="#92400E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">MEDIUM ENTERPRISE</text>

    <circle cx="60" cy="85" r="24" fill="#FDE68A" stroke="#B45309" stroke-width="2"/>
    <polygon points="60,67 76,97 44,97" fill="#B45309"/>
    <text x="95" y="80" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Advanced Operation:</text>
    <text x="95" y="98" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Supply chain vendors &amp; auto ancillaries</text>

    <rect x="15" y="125" width="320" height="135" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="152" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Investment in Plant &amp; Machinery:</text>
    <text x="25" y="174" fill="#B45309" font-family="Arial, sans-serif" font-size="16" font-weight="bold">&#8804; Rs 50 Crore</text>
    <line x1="25" y1="186" x2="310" y2="186" stroke="#FDE68A" stroke-width="1"/>
    <text x="25" y="206" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Annual Turnover:</text>
    <text x="25" y="228" fill="#B45309" font-family="Arial, sans-serif" font-size="16" font-weight="bold">&#8804; Rs 250 Crore</text>
    <text x="25" y="248" fill="#4B5563" font-family="Arial, sans-serif" font-size="11">Ratio: Turnover is exactly 5x Investment</text>
  </g>

  <!-- Narrative Dialogue Box -->
  <g transform="translate(45, 405)" filter="url(#shadow-e13)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="270,0 280,-14 290,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="265" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Dialogue: Pithampur Factory Owner &amp; MSME Facilitator</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Owner:</tspan> "My plant investment is Rs 8 Crore, but exports reached Rs 30 Crore and domestic sales Rs 30 Crore (Total Rs 60 Cr). Am I Medium now?"</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Facilitator:</tspan> "No! Export turnover of goods and services is fully excluded from the turnover ceiling under Notification 2119(E)!"</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Facilitator:</tspan> "Your qualifying turnover is only your domestic Rs 30 Crore, which is below the Rs 50 Crore cap."</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"You remain a Small Enterprise and keep your priority credit benefits!"</text>
  </g>

  <!-- Exam Nuances Box -->
  <g transform="translate(615, 405)" filter="url(#shadow-e13)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM TRAP: COMPOSITE CRITERIA &amp; EXPORT EXEMPTION</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Composite Rule:</tspan> Both Investment AND Turnover must stay within bracket limits.</text>
    <text x="20" y="72" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">If an enterprise exceeds <tspan font-weight="bold" fill="#B91C1C">either</tspan> ceiling, it moves up to the next category.</text>
    <text x="20" y="94" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Uniform Limits:</tspan> The distinction between manufacturing and services was abolished in 2020.</text>
    <text x="20" y="116" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Udyam Registration: Paperless, self-declaration linked to CBDT PAN &amp; GSTN.</text>
  </g>

  <!-- Footer Key Takeaway -->
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. MSME classification revised from 1 July 2020 applies a uniform composite criterion (Investment and Turnover) across both manufacturing and service units.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. Export turnover is completely exempted from classification thresholds to encourage MSMEs to build global scale without losing domestic benefits.</text>
</svg>"""

E14_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e14-p01-title infog-e14-p01-desc">
  <title id="infog-e14-p01-title">PM Gati Shakti National Master Plan: Integrated Multi-Modal Logistics Infrastructure</title>
  <desc id="infog-e14-p01-desc">Synchronised infrastructure planning framework connecting seven economic engines: roads, railways, airports, ports, mass transport, waterways, and logistics nodes.</desc>
  <defs>
    <linearGradient id="bg-sky-e14" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <filter id="shadow-e14" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.12"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e14)"/>

  <!-- Header Banner -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#065F46"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">PM GATI SHAKTI NATIONAL MASTER PLAN &amp; NATIONAL LOGISTICS POLICY (NLP 2022)</text>
  <text x="50" y="72" fill="#A7F3D0" font-family="Arial, sans-serif" font-size="14">Multi-Modal Connectivity: 7 Engines, GIS Spatial Coordination &amp; Reducing Logistics Costs from 13-14% of GDP</text>

  <!-- Panel 1: The Logistics Friction Problem -->
  <g transform="translate(45, 105)" filter="url(#shadow-e14)">
    <rect x="0" y="0" width="320" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="320" height="42" rx="12" fill="#FEF2F2" stroke="#DC2626" stroke-width="1"/>
    <text x="160" y="27" fill="#B91C1C" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">THE LOGISTICS BOTTLENECK</text>

    <rect x="15" y="55" width="290" height="95" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="78" fill="#92400E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Modal Imbalance in India:</text>
    <text x="25" y="98" fill="#DC2626" font-family="Arial, sans-serif" font-size="12">&#8226; Road Freight: 65% (High cost, fuel-heavy)</text>
    <text x="25" y="118" fill="#2563EB" font-family="Arial, sans-serif" font-size="12">&#8226; Rail Freight: 27% (Down from 86% in 1950)</text>
    <text x="25" y="138" fill="#047857" font-family="Arial, sans-serif" font-size="12">&#8226; Waterways: Under 2% of total freight</text>

    <rect x="15" y="160" width="290" height="105" rx="8" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
    <text x="25" y="182" fill="#991B1B" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Economic Burden:</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Logistics Cost: 13-14% of GDP (vs 8% OECD)</text>
    <text x="25" y="222" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Silo execution: Roads dug up after laying pipe</text>
    <text x="25" y="244" fill="#B91C1C" font-family="Arial, sans-serif" font-size="11" font-weight="bold">Eats export competitiveness &amp; farmers' margins</text>
  </g>

  <!-- Panel 2: The 7 Engines -->
  <g transform="translate(390, 105)" filter="url(#shadow-e14)">
    <rect x="0" y="0" width="440" height="280" rx="12" fill="#FFFFFF" stroke="#0E7C7B" stroke-width="2"/>
    <rect x="0" y="0" width="440" height="42" rx="12" fill="#CCFBF1" stroke="#0E7C7B" stroke-width="1"/>
    <text x="220" y="27" fill="#0F766E" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">PM GATI SHAKTI: 7 ENGINES OF GROWTH</text>

    <g transform="translate(20, 55)">
      <!-- 7 Engine pills -->
      <rect x="0" y="0" width="190" height="38" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1"/>
      <text x="95" y="24" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="12" font-weight="bold" text-anchor="middle">1. ROADS (Bharatmala)</text>

      <rect x="210" y="0" width="190" height="38" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1"/>
      <text x="305" y="24" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="12" font-weight="bold" text-anchor="middle">2. RAILWAYS (DFCs)</text>

      <rect x="0" y="46" width="190" height="38" rx="6" fill="#F0FDF4" stroke="#10B981" stroke-width="1"/>
      <text x="95" y="70" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold" text-anchor="middle">3. AIRPORTS (UDAN)</text>

      <rect x="210" y="46" width="190" height="38" rx="6" fill="#F0FDF4" stroke="#10B981" stroke-width="1"/>
      <text x="305" y="70" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold" text-anchor="middle">4. PORTS (Sagarmala)</text>

      <rect x="0" y="92" width="190" height="38" rx="6" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1"/>
      <text x="95" y="116" fill="#B45309" font-family="Arial, sans-serif" font-size="12" font-weight="bold" text-anchor="middle">5. MASS TRANSPORT</text>

      <rect x="210" y="92" width="190" height="38" rx="6" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1"/>
      <text x="305" y="116" fill="#B45309" font-family="Arial, sans-serif" font-size="12" font-weight="bold" text-anchor="middle">6. WATERWAYS (NW-1..)</text>

      <rect x="105" y="138" width="190" height="38" rx="6" fill="#FDF2F8" stroke="#EC4899" stroke-width="1"/>
      <text x="200" y="162" fill="#BE185D" font-family="Arial, sans-serif" font-size="12" font-weight="bold" text-anchor="middle">7. LOGISTICS INFRA</text>
    </g>

    <rect x="15" y="235" width="410" height="32" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>
    <text x="220" y="256" fill="#334155" font-family="Arial, sans-serif" font-size="12" font-weight="bold" text-anchor="middle">BISAG-N GIS Spatial Platform: 200+ Layer Institutional Coordination</text>
  </g>

  <!-- Panel 3: NLP 2022 Levers -->
  <g transform="translate(855, 105)" filter="url(#shadow-e14)">
    <rect x="0" y="0" width="300" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="300" height="42" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="1"/>
    <text x="150" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">NLP 2022 KEY LEVERS</text>

    <rect x="15" y="55" width="270" height="65" rx="6" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1.5"/>
    <text x="22" y="75" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">ULIP (Unified Interface):</text>
    <text x="22" y="93" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Integrates 30+ logistics systems</text>
    <text x="22" y="110" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">across 7 ministries into one API</text>

    <rect x="15" y="125" width="270" height="65" rx="6" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="22" y="145" fill="#B45309" font-family="Arial, sans-serif" font-size="12" font-weight="bold">ELOG (Ease of Logistics):</text>
    <text x="22" y="163" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">Direct grievance redressal for</text>
    <text x="22" y="180" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">freight &amp; transport operators</text>

    <rect x="15" y="195" width="270" height="70" rx="6" fill="#FDF2F8" stroke="#FBCFE8" stroke-width="1.5"/>
    <text x="22" y="215" fill="#BE185D" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Indore MMLP in MP:</text>
    <text x="22" y="233" fill="#1F2937" font-family="Arial, sans-serif" font-size="11">First Multi-Modal Logistics Park</text>
    <text x="22" y="250" fill="#047857" font-family="Arial, sans-serif" font-size="11" font-weight="bold">Seamless road-rail cargo transfer</text>
  </g>

  <!-- Narrative Dialogue Box -->
  <g transform="translate(45, 405)" filter="url(#shadow-e14)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="270,0 280,-14 290,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="265" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Dialogue: Pithampur Cargo Transporter &amp; Logistics Director</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Transporter:</tspan> "Our trucks reach the port in 3 days, but container tracking requires checking 5 different portals."</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Director:</tspan> "ULIP unites customs, railways, tolls, and port operations under a single API credential."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Director:</tspan> "And at Indore MMLP, containers shift from road to dedicated freight trains in minutes, not days."</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"Target: Cut national logistics cost from 14% to single digits by 2030."</text>
  </g>

  <!-- Exam Nuances Box -->
  <g transform="translate(615, 405)" filter="url(#shadow-e14)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM TRAP: MASTER PLANNING PLATFORM vs SEPARATE BUDGET HEAD</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Institutional Nature:</tspan> PM Gati Shakti is <tspan fill="#DC2626" font-weight="bold">not</tspan> a separate funding program or budget head;</text>
    <text x="20" y="72" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">it is a digital spatial coordination mechanism hosted on the BISAG-N platform.</text>
    <text x="20" y="94" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">State Incentives:</tspan> 50-year interest-free loans are provided under the Scheme for</text>
    <text x="20" y="116" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Special Assistance to States for Capital Investment to align state plans with Gati Shakti.</text>
  </g>

  <!-- Footer Key Takeaway -->
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. PM Gati Shakti synchronizes infrastructure planning across 16 ministries through a GIS-based digital master plan to end departmental silos.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. National Logistics Policy (NLP 2022) complements Gati Shakti through soft infrastructure: ULIP, ELOG, and Multi-Modal Logistics Parks (MMLPs).</text>
</svg>"""

E21_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e21-p01-title infog-e21-p01-desc">
  <title id="infog-e21-p01-title">Madhya Pradesh Tribal Economy: Forest Produce Rights and Gram Sabha Empowerment under PESA</title>
  <desc id="infog-e21-p01-desc">Institutional structure of customary tribal economic rights in 89 development blocks covering minor forest produce collection, Tendu leaf marketing, and local mineral governance.</desc>
  <defs>
    <linearGradient id="bg-sky-e21" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <filter id="shadow-e21" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.12"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e21)"/>

  <!-- Header Banner -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#78350F"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">MADHYA PRADESH TRIBAL ECONOMY: PESA RULES 2022 &amp; VAN DHAN VALUE CHAINS</text>
  <text x="50" y="72" fill="#FDE68A" font-family="Arial, sans-serif" font-size="14">Gram Sabha MFP Ownership, Tendu Patta Remuneration &amp; TRIFED Van Dhan Vikas Kendras across 89 Tribal Blocks</text>

  <!-- Panel 1: MP PESA Rules 2022 -->
  <g transform="translate(45, 105)" filter="url(#shadow-e21)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1"/>
    <text x="172" y="27" fill="#047857" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">MP PESA RULES NOTIFIED (15 NOV 2022)</text>

    <circle cx="60" cy="85" r="24" fill="#D1FAE5" stroke="#059669" stroke-width="2"/>
    <path d="M 45 95 L 75 95 L 60 70 Z" fill="#059669"/>
    <text x="95" y="80" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Janjatiya Gaurav Diwas:</text>
    <text x="95" y="98" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Notified on Birsa Munda birth anniversary</text>

    <rect x="15" y="125" width="315" height="135" rx="8" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1.5"/>
    <text x="25" y="148" fill="#1F2937" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Statutory Gram Sabha Powers:</text>
    <text x="25" y="168" fill="#047857" font-family="Arial, sans-serif" font-size="12">&#8226; Direct ownership &amp; trade of Minor Forest Produce</text>
    <text x="25" y="188" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Management of village water bodies &amp; fisheries</text>
    <text x="25" y="208" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Mandatory consent for land acquisition / mining</text>
    <text x="25" y="228" fill="#1E3A8A" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Coverage: 89 Blocks in 20 MP Districts</text>
  </g>

  <!-- Panel 2: Tendu Patta & MFP Economics -->
  <g transform="translate(425, 105)" filter="url(#shadow-e21)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#FEF3C7" stroke="#D97706" stroke-width="1"/>
    <text x="172" y="27" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">TENDU PATTA &amp; MFP VALUE CHAINS</text>

    <circle cx="60" cy="85" r="24" fill="#FDE68A" stroke="#D97706" stroke-width="2"/>
    <ellipse cx="60" cy="85" rx="15" ry="8" fill="#D97706"/>
    <text x="95" y="80" fill="#92400E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Remunerative Rates:</text>
    <text x="95" y="98" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Direct tribal income surge</text>

    <rect x="15" y="125" width="315" height="135" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="148" fill="#B45309" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Tendu Patta Plucking Wage:</text>
    <text x="25" y="170" fill="#047857" font-family="Arial, sans-serif" font-size="15" font-weight="bold">Hiked to Rs 4,000 / standard bag</text>
    <text x="25" y="190" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">&#8226; 100% net profit distributed as bonus to gatherers</text>
    <text x="25" y="210" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">&#8226; MSP for MFP: Price floor for Chironji, Mahua, Lac</text>
    <text x="25" y="230" fill="#B45309" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Direct Bank Transfer (DBT) eliminates middlemen</text>
  </g>

  <!-- Panel 3: Van Dhan Vikas Kendras -->
  <g transform="translate(805, 105)" filter="url(#shadow-e21)">
    <rect x="0" y="0" width="350" height="280" rx="12" fill="#FFFFFF" stroke="#0E7C7B" stroke-width="2"/>
    <rect x="0" y="0" width="350" height="42" rx="12" fill="#CCFBF1" stroke="#0E7C7B" stroke-width="1"/>
    <text x="175" y="27" fill="#0F766E" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">TRIFED VAN DHAN VIKAS KENDRAS</text>

    <circle cx="60" cy="85" r="24" fill="#99F6E4" stroke="#0E7C7B" stroke-width="2"/>
    <rect x="48" y="73" width="24" height="24" fill="#0E7C7B" rx="4"/>
    <text x="95" y="80" fill="#0F766E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Processing &amp; Branding:</text>
    <text x="95" y="98" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">Gatherers into Micro-Entrepreneurs</text>

    <rect x="15" y="125" width="320" height="135" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.5"/>
    <text x="25" y="148" fill="#0F766E" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Value Addition Clusters in MP:</text>
    <text x="25" y="168" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Mahua value addition (nutri-beverages, cookies)</text>
    <text x="25" y="188" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Chironji grading &amp; vacuum packaging</text>
    <text x="25" y="208" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Wild honey processing, Harra-Baheda grading</text>
    <text x="25" y="228" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">&#8226; Tribal SHGs capture 60-70% retail value share</text>
  </g>

  <!-- Narrative Dialogue Box -->
  <g transform="translate(45, 405)" filter="url(#shadow-e21)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="270,0 280,-14 290,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="265" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Dialogue: Mandla Tribal Gatherer &amp; Gram Sabha President</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Gatherer:</tspan> "Can private merchants confiscate our collected Mahua if we reject their offer?"</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">President:</tspan> "Never again! Under MP PESA Rules 2022, ownership vests entirely with our Gram Sabha."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">President:</tspan> "We decide when to sell, and the Van Dhan Kendra processes our harvest into value-added products."</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"From subsistence gathering to autonomous collective commerce."</text>
  </g>

  <!-- Exam Nuances Box -->
  <g transform="translate(615, 405)" filter="url(#shadow-e21)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM TRAP: TIMBER EXCLUSION &amp; MP TRIBAL DEMOGRAPHICS</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">MFP Scope:</tspan> Minor Forest Produce under PESA 1996 and FRA 2006 includes bamboo,</text>
    <text x="20" y="72" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">cane, tendu patta, and lac, but strictly <tspan fill="#DC2626" font-weight="bold">excludes timber</tspan> species (Teak, Sal trees).</text>
    <text x="20" y="94" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">MP Demographics:</tspan> MP has India's highest tribal headcount (1.53 Crore, 21.1% of state total).</text>
    <text x="20" y="116" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Three PVTGs in MP: Baiga (Mandla/Balaghat), Sahariya (Gwalior/Chambal), Bharia (Patalkot).</text>
  </g>

  <!-- Footer Key Takeaway -->
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. MP PESA Rules 2022 transferred statutory ownership of Minor Forest Produce to village Gram Sabhas across 89 Scheduled development blocks.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. Van Dhan Vikas Kendras integrate tribal collectors into cooperative processing hubs, enhancing profit margins on non-timber forest produce.</text>
</svg>"""

E23_P01_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 675" width="1200" height="675" role="img" aria-labelledby="infog-e23-p01-title infog-e23-p01-desc">
  <title id="infog-e23-p01-title">Madhya Pradesh Public Finance: Fiscal Consolidation and Debt Trajectory under MP FRBM Act</title>
  <desc id="infog-e23-p01-desc">Analysis of Madhya Pradesh state finances illustrating revenue surplus trends, capital expenditure priorities, and fiscal deficit limits compliance.</desc>
  <defs>
    <linearGradient id="bg-sky-e23" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#E2E8F0"/>
    </linearGradient>
    <filter id="shadow-e23" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="2" dy="4" stdDeviation="4" flood-color="#000000" flood-opacity="0.12"/>
    </filter>
  </defs>
  <rect x="0" y="0" width="1200" height="675" fill="url(#bg-sky-e23)"/>

  <!-- Header Banner -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#1E3A8A"/>
  <text x="50" y="50" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">MADHYA PRADESH STATE PUBLIC FINANCE &amp; MP FRBM ACT DISCIPLINE</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">State Budget Architecture: Own Tax Revenue (SOTR), Central Tax Devolution, Capital Outlay &amp; Fiscal Deficit Glide Path</text>

  <!-- Panel 1: Revenue Architecture -->
  <g transform="translate(45, 105)" filter="url(#shadow-e23)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#ECFDF5" stroke="#059669" stroke-width="1"/>
    <text x="172" y="27" fill="#047857" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">STATE REVENUE COMPOSITION</text>

    <rect x="15" y="55" width="315" height="100" rx="8" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1.5"/>
    <text x="25" y="78" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">State's Own Tax Revenue (SOTR):</text>
    <text x="25" y="98" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; State GST (SGST): Largest single tax pillar</text>
    <text x="25" y="118" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; State Excise: Alcoholic liquor duties</text>
    <text x="25" y="138" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Stamp &amp; Registration Duties + VAT on fuel</text>

    <rect x="15" y="165" width="315" height="100" rx="8" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.5"/>
    <text x="25" y="188" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Central Inflows to MP:</text>
    <text x="25" y="208" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Central Tax Devolution (Art 270): 7.85% share</text>
    <text x="25" y="228" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Grants-in-Aid (Art 275) + Centrally Sponsored</text>
    <text x="25" y="248" fill="#0E7C7B" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Revenue Receipts form &gt;75% of Total Inflows</text>
  </g>

  <!-- Panel 2: Expenditure Allocation -->
  <g transform="translate(425, 105)" filter="url(#shadow-e23)">
    <rect x="0" y="0" width="345" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="345" height="42" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="1"/>
    <text x="172" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">EXPENDITURE QUALITY</text>

    <rect x="15" y="55" width="315" height="100" rx="8" fill="#FFFBEB" stroke="#FDE68A" stroke-width="1.5"/>
    <text x="25" y="78" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Revenue Expenditure (Committed):</text>
    <text x="25" y="98" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Salaries, Pensions, and Interest Payments</text>
    <text x="25" y="118" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Social DBT: Ladli Behna Yojana (Rs 1,250/mo)</text>
    <text x="25" y="138" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">High committed spending limits fiscal space</text>

    <rect x="15" y="165" width="315" height="100" rx="8" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1.5"/>
    <text x="25" y="188" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Capital Outlay (Growth Engine):</text>
    <text x="25" y="208" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Canal &amp; dam construction (Ken-Betwa link)</text>
    <text x="25" y="228" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; State Highways, PWD bridges, power grid</text>
    <text x="25" y="248" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Target Capex &gt; 4% of GSDP for asset creation</text>
  </g>

  <!-- Panel 3: MP FRBM Act Discipline -->
  <g transform="translate(805, 105)" filter="url(#shadow-e23)">
    <rect x="0" y="0" width="350" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="350" height="42" rx="12" fill="#FEF2F2" stroke="#DC2626" stroke-width="1"/>
    <text x="175" y="27" fill="#B91C1C" font-family="Arial, sans-serif" font-size="14" font-weight="bold" text-anchor="middle">MP FRBM ACT 2005 NORMS</text>

    <rect x="15" y="55" width="320" height="100" rx="8" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
    <text x="25" y="78" fill="#991B1B" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Fiscal Deficit Ceiling:</text>
    <text x="25" y="100" fill="#DC2626" font-family="Arial, sans-serif" font-size="16" font-weight="bold">&#8804; 3.0% of GSDP</text>
    <text x="25" y="122" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">&#8226; Additional 0.5% window linked to power</text>
    <text x="25" y="140" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">distribution sector efficiency benchmarks</text>

    <rect x="15" y="165" width="320" height="100" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
    <text x="25" y="188" fill="#334155" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Debt-to-GSDP Ceiling:</text>
    <text x="25" y="208" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Target &#8804; 27-30% of GSDP</text>
    <text x="25" y="228" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">&#8226; Article 293(3): Centre approval needed for loans</text>
    <text x="25" y="248" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Zero Revenue Deficit mandated by statute</text>
  </g>

  <!-- Narrative Dialogue Box -->
  <g transform="translate(45, 405)" filter="url(#shadow-e23)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <polygon points="270,0 280,-14 290,0" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="265" y="-1" width="30" height="3" fill="#EFF6FF"/>
    <text x="20" y="26" fill="#1E40AF" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Dialogue: Finance Department Secretary &amp; Vidhan Sabha Auditor</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#B45309">Auditor:</tspan> "State total debt crossed Rs 3.5 Lakh Crore. Are we breaching statutory safety thresholds?"</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Secretary:</tspan> "Our debt-to-GSDP remains ~28%, well within the 30% prudential ceiling of MP FRBM Act."</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold" fill="#1E3A8A">Secretary:</tspan> "Crucially, borrowing is channelled into Capital Outlay (irrigation &amp; roads), expanding our tax base."</text>
    <text x="20" y="122" fill="#047857" font-family="Arial, sans-serif" font-size="13" font-weight="bold">"Debt sustainability depends on whether GDP growth rate (g) exceeds interest cost (r)."</text>
  </g>

  <!-- Exam Nuances Box -->
  <g transform="translate(615, 405)" filter="url(#shadow-e23)">
    <rect x="0" y="0" width="540" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM TRAP: ARTICLE 293(3) &amp; 15TH FINANCE COMMISSION FORMULA</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Article 293(3):</tspan> A State may not raise any loan without Government of India consent</text>
    <text x="20" y="72" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">if there is still outstanding any part of a central loan or guarantee.</text>
    <text x="20" y="94" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">15th Finance Commission Share:</tspan> MP receives <tspan font-weight="bold" fill="#047857">7.85%</tspan> of total divisible pool,</text>
    <text x="20" y="116" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">ranking 4th nationally (after UP, Bihar, and West Bengal).</text>
  </g>

  <!-- Footer Key Takeaway -->
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Exam Scaffolding Takeaway:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. MP FRBM Act 2005 anchors state fiscal stability by capping fiscal deficit at 3.0% of GSDP, allowing 0.5% incentive for power sector reforms.</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. Madhya Pradesh derives 7.85% of the central divisible pool under the 15th Finance Commission recommendation, ranking fourth in India.</text>
</svg>"""

ALL_SVGS = [
    ("INFOG-E03-P01-mahalanobis-vs-1991-lpg.svg", E03_P01_SVG),
    ("INFOG-E04-P01-multidimensional-poverty-mpi.svg", E04_P01_SVG),
    ("INFOG-E13-P01-msme-classification-udyam.svg", E13_P01_SVG),
    ("INFOG-E14-P01-pm-gati-shakti-logistics.svg", E14_P01_SVG),
    ("INFOG-E21-P01-mp-tribal-economy-pesa.svg", E21_P01_SVG),
    ("INFOG-E23-P01-mp-public-finance-frbm.svg", E23_P01_SVG),
    ("INFOG-E01-P01-value-added-double-counting.svg", E01_P01_SVG),
    ("INFOG-E01-P02-nominal-vs-real-deflator.svg", E01_P02_SVG),
    ("INFOG-E07-P01-rbi-monetary-transmission.svg", E07_P01_SVG),
    ("INFOG-E08-P01-ilfs-alm-liquidity-crisis.svg", E08_P01_SVG),
    ("INFOG-E16-P01-1991-bop-gold-reforms.svg", E16_P01_SVG),
    ("INFOG-E12-P01-food-security-sen-entitlement.svg", E12_P01_SVG),
    ("INFOG-E18-P01-mp-agriculture-bhavantar.svg", E18_P01_SVG),
    ("INFOG-E06-P01-debt-sustainability-domar.svg", E06_P01_SVG),
    ("INFOG-E02-P01-cpi-wpi-deflator-matrix.svg", E02_P01_SVG),
    ("INFOG-E05-P01-union-budget-deficit-flow.svg", E05_P01_SVG),
]

def main():
    print(f"Generating {len(ALL_SVGS)} high-fidelity narrative infographic SVGs...")
    for filename, svg_content in ALL_SVGS:
        try:
            ET.fromstring(svg_content)
        except ET.ParseError as e:
            print(f"ERROR: XML parse error in {filename}: {e}")
            raise

        filepath = os.path.join(OUTPUT_DIR, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(svg_content)
        print(f"Generated & Validated: {filepath} ({len(svg_content)} bytes)")

    print("All narrative infographics successfully created and verified with zero XML errors.")

if __name__ == "__main__":
    main()
