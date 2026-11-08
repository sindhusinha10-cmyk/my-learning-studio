"""
generate_story_infographics.py

Author: Antigravity Multi-Agent Pipeline
Role: Generates high-fidelity standalone SVG infographics for the most difficult economics topics:
1. INFOG-E01-P01: The Value-Added Supply Chain & Double Counting Trap (Wheat -> Flour -> Bread)
2. INFOG-E01-P02: Nominal vs Real GDP & The GDP Deflator Illusion (Price vs Quantity Decomposition)
3. INFOG-E07-P01: RBI Monetary Transmission Mechanism & Inflation Targeting (Repo Rate to Real Economy)
4. INFOG-E08-P01: 2018 IL&FS Crisis: The Asset-Liability Maturity Mismatch (ALM Spiral)
5. INFOG-E16-P01: 1991 Balance of Payments Crisis & Rupee Devaluation (Gold Airlift to 1991 Reforms)
6. INFOG-E12-P01: Sen Entitlement Approach & Food Security (PDS, Buffer Norms, Availability vs Access)
7. INFOG-E18-P01: Madhya Pradesh Agriculture Transformation (Canal Network, Krishi Karman & Bhavantar)
8. INFOG-E06-P01: Debt Dynamics: Domar Condition & Fiscal Deficit Trap (r vs g)

Each infographic is built with:
- Rich vector art composites (farms, mills, banks, central bank, cargo ships, ports, ledgers)
- Step-by-step conversational dialogues between real-world actors (e.g. Mill Worker & Accountant, Banker & Infrastructure Developer, RBI Governor & Market Analyst)
- Concrete numerical formulas and exam trap callouts for MPPSC & UPSC
- Zero em-dashes and zero en-dashes
- 100% valid XML and SVG syntax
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

  <!-- Header Banner -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">VALUE ADDED METHOD (GVA) vs DOUBLE COUNTING FALLACY</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Core Macroeconomics: Production Approach to National Income: GDP = Sum of GVA Across All Stages</text>

  <!-- Stage 1: Wheat Farm -->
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

  <!-- Stage 2: Flour Mill -->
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

  <!-- Stage 3: Commercial Bakery -->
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

  <!-- Stage 4: Final Consumer -->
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

  <!-- Conversational Narrative Dialogue Box -->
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

  <!-- The Mathematical Formula & Exam Trap -->
  <g transform="translate(595, 405)" filter="url(#shadow-01)">
    <rect x="0" y="0" width="560" height="135" rx="10" fill="#FEF2F2" stroke="#EF4444" stroke-width="2"/>
    <text x="20" y="26" fill="#B91C1C" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM TRAP: GROSS VALUE OF OUTPUT vs GROSS VALUE ADDED</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold">Common Mistake (Sum of Outputs):</tspan> Rs 1,000 + Rs 1,400 + Rs 2,000 = <tspan fill="#DC2626" font-weight="bold">Rs 4,400 (FALSE)</tspan></text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold">Correct Measure (Sum of GVA):</tspan> Rs 1,000 + Rs 400 + Rs 600 = <tspan fill="#059669" font-weight="bold">Rs 2,000 (TRUE GDP)</tspan></text>
    <line x1="20" y1="88" x2="540" y2="88" stroke="#FECACA" stroke-width="1"/>
    <text x="20" y="108" fill="#1E293B" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Fundamental Identity: GDP at MP = Total GVA = Value of Final Product</text>
    <text x="20" y="126" fill="#4B5563" font-family="Arial, sans-serif" font-size="12">GVA at Basic Prices = GVA at Factor Cost + Production Taxes - Production Subsidies</text>
  </g>

  <!-- Footer Key Takeaway -->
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

  <!-- Header -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">NOMINAL GDP vs REAL GDP: DECOMPOSING THE INFLATION ILLUSION</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Macroeconomic Growth vs Price Level Changes · Base Year Constant Prices (2011-12) vs Current Prices</text>

  <!-- Panel 1: Year 1 (Base Year) -->
  <g transform="translate(50, 105)" filter="url(#shadow-02)">
    <rect x="0" y="0" width="340" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="340" height="42" rx="12" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1"/>
    <text x="170" y="27" fill="#1E293B" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">YEAR 1 (BASE YEAR: 2011-12)</text>
    
    <!-- Vector Art: 10 Crates -->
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

  <!-- Panel 2: Year 2 Case A (Pure Inflation Illusion) -->
  <g transform="translate(430, 105)" filter="url(#shadow-02)">
    <rect x="0" y="0" width="340" height="280" rx="12" fill="#FFFFFF" stroke="#EF4444" stroke-width="2"/>
    <rect x="0" y="0" width="340" height="42" rx="12" fill="#FEE2E2" stroke="#EF4444" stroke-width="1"/>
    <text x="170" y="27" fill="#B91C1C" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">YEAR 2: THE INFLATION ILLUSION</text>
    
    <!-- Same 10 Crates, but tagged with higher price -->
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

  <!-- Panel 3: Deflator Math & Real Truth -->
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

  <!-- Conversational Narrative Dialogue Box -->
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

  <!-- Exam Nuance & Differences Box -->
  <g transform="translate(620, 405)" filter="url(#shadow-02)">
    <rect x="0" y="0" width="530" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM COMPARISON: GDP DEFLATOR vs CONSUMER PRICE INDEX (CPI)</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Coverage:</tspan> Deflator covers all domestically produced goods and services; CPI is a fixed basket.</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Imported Goods:</tspan> CPI includes imported consumer goods (e.g. crude, phones); Deflator excludes imports.</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Weighting:</tspan> CPI weights are fixed by household survey; Deflator weights change dynamically.</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Headline Target: RBI uses CPI-Combined (headline inflation), not the GDP Deflator.</text>
  </g>

  <!-- Footer Key Takeaway -->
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

  <!-- Header -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">RBI MONETARY TRANSMISSION: FROM REPO RATE TO MARKET PRICES</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Flexible Inflation Targeting Framework · Statutory Target: 4% (+/- 2% Tolerance Band) Under Section 45ZA of RBI Act 1934</text>

  <!-- Step 1: RBI MPC Decision -->
  <g transform="translate(45, 105)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#DBEAFE" stroke="#3B82F6" stroke-width="1"/>
    <text x="125" y="27" fill="#1E40AF" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">STEP 1: MPC POLICY ACTION</text>
    
    <!-- Central Bank vector -->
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

  <!-- Step 2: Commercial Bank Transmission -->
  <g transform="translate(345, 105)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1"/>
    <text x="125" y="27" fill="#92400E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">STEP 2: BANK LENDING RATES</text>
    
    <!-- Commercial Bank vector -->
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

  <!-- Step 3: Consumer & Business Reaction -->
  <g transform="translate(645, 105)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FCE7F3" stroke="#EC4899" stroke-width="1"/>
    <text x="125" y="27" fill="#9D174D" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">STEP 3: DEMAND DAMPENING</text>
    
    <!-- Vector Cart & Factory -->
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

  <!-- Step 4: Macro Target Reached -->
  <g transform="translate(945, 105)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="210" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="210" height="42" rx="12" fill="#CCFBF1" stroke="#14B8A6" stroke-width="1"/>
    <text x="105" y="27" fill="#0F766E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">PRICE STABILITY</text>
    
    <!-- Balance Scale vector -->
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

  <!-- Narrative Dialogue Box -->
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

  <!-- MPC Structure & Statutory Framework Box -->
  <g transform="translate(595, 405)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="560" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM ARCHITECTURE: MONETARY POLICY COMMITTEE (MPC)</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Composition:</tspan> 6 members (3 RBI including Governor + 3 Central Govt nominees).</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Casting Vote:</tspan> Governor has casting vote in case of tie; each member writes reasoned statement.</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Failure to Meet Target:</tspan> If inflation breaches 2% or 6% for 3 consecutive quarters,</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">RBI must write statutory explanation letter to Parliament stating remedies and timeline.</text>
  </g>

  <!-- Footer Key Takeaway -->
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

  <!-- Header -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#991B1B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">THE 2018 IL&amp;FS LIQUIDITY SHOCK: ASSET-LIABILITY MISMATCH (ALM)</text>
  <text x="50" y="72" fill="#FECACA" font-family="Arial, sans-serif" font-size="14">Case Laboratory · How Short-Term Commercial Paper Froze Long-Term Infrastructure Loans</text>

  <!-- Left: Liability Side (Short-Term) -->
  <g transform="translate(45, 105)" filter="url(#shadow-08)">
    <rect x="0" y="0" width="260" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="260" height="42" rx="12" fill="#FEE2E2" stroke="#DC2626" stroke-width="1"/>
    <text x="130" y="27" fill="#B91C1C" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">LIABILITIES (BORROWING)</text>
    
    <!-- Short paper vector -->
    <rect x="80" y="60" width="100" height="65" rx="6" fill="#FCA5A5" stroke="#B91C1C" stroke-width="2"/>
    <text x="130" y="98" fill="#7F1D1D" font-family="Arial, sans-serif" font-size="13" font-weight="bold" text-anchor="middle">90-DAY CP</text>

    <rect x="15" y="160" width="230" height="105" rx="8" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
    <text x="25" y="182" fill="#B91C1C" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Maturity: 3 to 6 Months</text>
    <text x="25" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">Must roll over constantly</text>
    <line x1="25" y1="212" x2="235" y2="212" stroke="#FEE2E2" stroke-width="1"/>
    <text x="25" y="232" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Fatal Flaw: If market panics,</text>
    <text x="25" y="252" fill="#DC2626" font-family="Arial, sans-serif" font-size="12" font-weight="bold">nobody buys new CP!</text>
  </g>

  <!-- Center: The Mismatch Gap -->
  <g transform="translate(325, 105)" filter="url(#shadow-08)">
    <rect x="0" y="0" width="240" height="280" rx="12" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
    <rect x="0" y="0" width="240" height="42" rx="12" fill="#FEF3C7" stroke="#D97706" stroke-width="1"/>
    <text x="120" y="27" fill="#B45309" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">THE ALM MISMATCH GAP</text>
    
    <!-- Balance Scale Tilted -->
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

  <!-- Right: Asset Side (Long-Term Illiquid) -->
  <g transform="translate(585, 105)" filter="url(#shadow-08)">
    <rect x="0" y="0" width="260" height="280" rx="12" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <rect x="0" y="0" width="260" height="42" rx="12" fill="#DBEAFE" stroke="#2563EB" stroke-width="1"/>
    <text x="130" y="27" fill="#1D4ED8" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">ASSETS (INVESTMENTS)</text>
    
    <!-- Bridge / Toll Road vector -->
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

  <!-- Far Right: Resolution Architecture -->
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

  <!-- Conversational Narrative Dialogue Box -->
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

  <!-- Exam Nuances Box -->
  <g transform="translate(595, 405)" filter="url(#shadow-08)">
    <rect x="0" y="0" width="560" height="135" rx="10" fill="#FEF2F2" stroke="#EF4444" stroke-width="2"/>
    <text x="20" y="26" fill="#B91C1C" font-family="Arial, sans-serif" font-size="14" font-weight="bold">MPPSC &amp; UPSC MAINS CONCEPT: LIQUIDITY RISK vs SOLVENCY RISK</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Insolvency:</tspan> Liabilities exceed total assets (Net Worth &lt; 0). The firm is fundamentally broke.</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Illiquidity:</tspan> Assets exceed liabilities, but assets are illiquid and cannot meet immediate obligations.</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Regulatory Reform:</tspan> RBI introduced Scale-Based Regulation (SBR) in 2022 dividing NBFCs</text>
    <text x="20" y="122" fill="#991B1B" font-family="Arial, sans-serif" font-size="13" font-weight="bold">into 4 tiers (Base, Middle, Upper, Top) with mandatory Liquidity Risk Management Framework.</text>
  </g>

  <!-- Footer Key Takeaway -->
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

  <!-- Header -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">THE 1991 BALANCE OF PAYMENTS (BoP) CRISIS: CATALYST TO LPG REFORMS</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">External Sector Crucible · 3 Weeks Import Cover · Gold Pledge to Bank of England · July 1991 Devaluation</text>

  <!-- Step 1: Catalyst - Gulf War & Twin Deficit -->
  <g transform="translate(45, 105)" filter="url(#shadow-16)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEE2E2" stroke="#DC2626" stroke-width="1"/>
    <text x="125" y="27" fill="#B91C1C" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">1. THE DUAL SHOCK</text>
    
    <!-- Crude Oil barrel & Tanker vector -->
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

  <!-- Step 2: The Depleted FOREX Chest -->
  <g transform="translate(345, 105)" filter="url(#shadow-16)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEF3C7" stroke="#D97706" stroke-width="1"/>
    <text x="125" y="27" fill="#B45309" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">2. FOREX DRAIN</text>
    
    <!-- Empty Vault vector -->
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

  <!-- Step 3: Emergency Action: The Gold Pledge -->
  <g transform="translate(645, 105)" filter="url(#shadow-16)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#EAB308" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEF08A" stroke="#EAB308" stroke-width="1"/>
    <text x="125" y="27" fill="#854D0E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">3. THE GOLD PLEDGE</text>
    
    <!-- Airplane & Gold Ingot vector -->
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

  <!-- Step 4: The 1991 LPG Turnaround -->
  <g transform="translate(945, 105)" filter="url(#shadow-16)">
    <rect x="0" y="0" width="210" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="210" height="42" rx="12" fill="#D1FAE5" stroke="#059669" stroke-width="1"/>
    <text x="105" y="27" fill="#065F46" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">4. LPG REFORMS</text>
    
    <!-- Open Gate vector -->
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

  <!-- Narrative Dialogue Box -->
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

  <!-- Exam Nuances Box -->
  <g transform="translate(595, 405)" filter="url(#shadow-07)">
    <rect x="0" y="0" width="560" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">MPPSC &amp; UPSC MAINS ANSWER STRUCTURE: 1991 REFORMS PILLARS</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Exchange Rate:</tspan> LERMS (Dual Rate) in 1992 -> Unified Market Rate (Current Account Convertibility) in 1994.</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Trade Policy:</tspan> Quantitative import restrictions (QRs) and peak tariffs drastically slashed.</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Fiscal Discipline:</tspan> Ended automatic monetisation of deficits via ad-hoc Treasury bills (1997).</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Contrast Today: India has over $640 Billion in FOREX reserves (over 11 months of import cover).</text>
  </g>

  <!-- Footer Key Takeaway -->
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

  <!-- Header -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">FOOD SECURITY ARCHITECTURE: AVAILABILITY vs ACCESS (SEN ENTITLEMENT)</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">FCI Buffer Norms · Public Distribution System · National Food Security Act (NFSA) 2013 Legal Rights</text>

  <!-- Step 1: FCI Procurement & Buffer Stock -->
  <g transform="translate(45, 105)" filter="url(#shadow-12)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1"/>
    <text x="125" y="27" fill="#92400E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">1. FCI PROCUREMENT</text>
    
    <!-- FCI Silo vector -->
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

  <!-- Step 2: Logistics & Fair Price Shops -->
  <g transform="translate(345, 105)" filter="url(#shadow-12)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#DBEAFE" stroke="#3B82F6" stroke-width="1"/>
    <text x="125" y="27" fill="#1E40AF" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">2. PDS DISTRIBUTION</text>
    
    <!-- Ration Shop vector -->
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

  <!-- Step 3: Beneficiary Entitlements (NFSA 2013) -->
  <g transform="translate(645, 105)" filter="url(#shadow-12)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FCE7F3" stroke="#EC4899" stroke-width="1"/>
    <text x="125" y="27" fill="#9D174D" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">3. LEGAL ENTITLEMENT</text>
    
    <!-- Beneficiary Card vector -->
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

  <!-- Step 4: Nutritional Outcome & The Sen Insight -->
  <g transform="translate(945, 105)" filter="url(#shadow-12)">
    <rect x="0" y="0" width="210" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="210" height="42" rx="12" fill="#CCFBF1" stroke="#14B8A6" stroke-width="1"/>
    <text x="105" y="27" fill="#0F766E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">4. SEN ENTITLEMENT</text>
    
    <!-- Plate & Nutrition vector -->
    <circle cx="105" cy="95" r="30" fill="#CCFBF1" stroke="#0D9488" stroke-width="2"/>
    <circle cx="105" cy="95" r="18" fill="#F0FDFA" stroke="#0D9488" stroke-width="1.5"/>

    <rect x="12" y="160" width="186" height="105" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.5"/>
    <text x="18" y="182" fill="#0F766E" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Beyond Calories</text>
    <text x="18" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Stunting &amp; Wasting</text>
    <line x1="18" y1="212" x2="188" y2="212" stroke="#CCFBF1" stroke-width="1"/>
    <text x="18" y="232" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">PM-POSHAN &amp; ICDS</text>
    <text x="18" y="252" fill="#059669" font-family="Arial, sans-serif" font-size="12" font-weight="bold">First 1,000 Days Window</text>
  </g>

  <!-- Narrative Dialogue Box -->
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

  <!-- Exam Nuances Box -->
  <g transform="translate(595, 405)" filter="url(#shadow-12)">
    <rect x="0" y="0" width="560" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">EXAM TRAP: AVAILABILITY vs ACCESSIBILITY vs ABSORPTION</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Availability:</tspan> Physical presence of food grains via production, buffer stock and imports.</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Accessibility:</tspan> Economic and physical purchasing power to acquire nutritious food (NFSA focus).</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">3. <tspan font-weight="bold">Absorption:</tspan> Biological utilization through clean drinking water, sanitation and primary health.</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">PMGKAY 2024: Free food grains extended for 5 years covering 81.35 crore beneficiaries.</text>
  </g>

  <!-- Footer Key Takeaway -->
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

  <!-- Header -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#047857"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">MADHYA PRADESH AGRICULTURE: IRRIGATION REVOLUTION &amp; BHAVANTAR</text>
  <text x="50" y="72" fill="#A7F3D0" font-family="Arial, sans-serif" font-size="14">State Economy Special · 7-Time Krishi Karman Awardee · Canal Infrastructure · Price Deficiency Payment</text>

  <!-- Step 1: Irrigation Expansion -->
  <g transform="translate(45, 105)" filter="url(#shadow-18)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#CCFBF1" stroke="#14B8A6" stroke-width="1"/>
    <text x="125" y="27" fill="#0F766E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">1. IRRIGATION LEAP</text>
    
    <!-- Canal & Water vector -->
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

  <!-- Step 2: Crop Production Surges -->
  <g transform="translate(345, 105)" filter="url(#shadow-18)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1"/>
    <text x="125" y="27" fill="#92400E" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">2. PRODUCTION SURGE</text>
    
    <!-- Wheat & Soybean vector -->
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

  <!-- Step 3: Bhavantar Bhugtan Mechanism -->
  <g transform="translate(645, 105)" filter="url(#shadow-18)">
    <rect x="0" y="0" width="250" height="280" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2"/>
    <rect x="0" y="0" width="250" height="42" rx="12" fill="#DBEAFE" stroke="#3B82F6" stroke-width="1"/>
    <text x="125" y="27" fill="#1E40AF" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">3. BHAVANTAR SCHEME</text>
    
    <!-- Balance & Cash transfer vector -->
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

  <!-- Step 4: The Evaluation & Future -->
  <g transform="translate(945, 105)" filter="url(#shadow-18)">
    <rect x="0" y="0" width="210" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="210" height="42" rx="12" fill="#D1FAE5" stroke="#059669" stroke-width="1"/>
    <text x="105" y="27" fill="#065F46" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">4. POLICY APPRAISAL</text>
    
    <!-- Award Trophy vector -->
    <path d="M 85 65 L 125 65 L 125 105 L 105 125 L 85 105 Z" fill="#FBBF24" stroke="#B45309" stroke-width="1.5"/>
    <circle cx="105" cy="80" r="10" fill="#F59E0B"/>

    <rect x="12" y="160" width="186" height="105" rx="8" fill="#F0FDFA" stroke="#99F6E4" stroke-width="1.5"/>
    <text x="18" y="182" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Mandi Cartelization</text>
    <text x="18" y="202" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Traders suppressed bids</text>
    <line x1="18" y1="212" x2="188" y2="212" stroke="#CCFBF1" stroke-width="1"/>
    <text x="18" y="232" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">Future: PM-AASHA</text>
    <text x="18" y="252" fill="#047857" font-family="Arial, sans-serif" font-size="12" font-weight="bold">PDPS pilot model</text>
  </g>

  <!-- Narrative Dialogue Box -->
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

  <!-- Exam Nuances Box -->
  <g transform="translate(595, 405)" filter="url(#shadow-18)">
    <rect x="0" y="0" width="560" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">CRITICAL EVALUATION OF BHAVANTAR FOR MPPSC MAINS</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. <tspan font-weight="bold">Advantages:</tspan> Eliminates procurement, transport, and FCI warehousing storage costs.</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. <tspan font-weight="bold">Market Distortion (Exam Trap):</tspan> Knowing govt pays the difference, traders formed cartels</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">to deliberately bid below normal market prices, causing state fiscal bill to balloon.</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Conclusion: Direct benefit transfer works best when physical mandi competition is robust.</text>
  </g>

  <!-- Footer Key Takeaway -->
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

  <!-- Header -->
  <rect x="30" y="20" width="1140" height="65" rx="10" fill="#12355B"/>
  <text x="50" y="52" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="22" font-weight="bold">SOVEREIGN DEBT DYNAMICS &amp; THE DOMAR CONDITION (r vs g)</text>
  <text x="50" y="72" fill="#93C5FD" font-family="Arial, sans-serif" font-size="14">Fiscal Federalism &amp; Debt Sustainability · NK Singh FRBM Review Committee · Primary Deficit vs Interest Burden</text>

  <!-- Panel 1: Case 1: The Debt Trap (r > g) -->
  <g transform="translate(50, 105)" filter="url(#shadow-06)">
    <rect x="0" y="0" width="340" height="280" rx="12" fill="#FFFFFF" stroke="#DC2626" stroke-width="2"/>
    <rect x="0" y="0" width="340" height="42" rx="12" fill="#FEE2E2" stroke="#DC2626" stroke-width="1"/>
    <text x="170" y="27" fill="#B91C1C" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">CASE 1: THE DEBT SPIRAL (r &gt; g)</text>
    
    <!-- Upward exploding arrow vector -->
    <path d="M 50 140 Q 150 140 250 60" stroke="#DC2626" stroke-width="4" fill="none"/>
    <polygon points="250,50 265,65 240,75" fill="#DC2626"/>

    <rect x="20" y="165" width="300" height="98" rx="8" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.5"/>
    <text x="30" y="188" fill="#B91C1C" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Real Interest Rate (r) &gt; Real Growth (g)</text>
    <text x="30" y="208" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">Debt stock grows faster than tax base</text>
    <line x1="30" y1="218" x2="310" y2="218" stroke="#FECACA" stroke-width="1"/>
    <text x="30" y="244" fill="#DC2626" font-family="Arial, sans-serif" font-size="15" font-weight="bold">Outcome: Sovereign Debt Trap</text>
  </g>

  <!-- Panel 2: Case 2: Golden Sustainability (g > r) -->
  <g transform="translate(430, 105)" filter="url(#shadow-06)">
    <rect x="0" y="0" width="340" height="280" rx="12" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="0" y="0" width="340" height="42" rx="12" fill="#D1FAE5" stroke="#059669" stroke-width="1"/>
    <text x="170" y="27" fill="#065F46" font-family="Arial, sans-serif" font-size="15" font-weight="bold" text-anchor="middle">CASE 2: SUSTAINABLE EXPANSION (g &gt; r)</text>
    
    <!-- Smooth downward stabilizing path vector -->
    <path d="M 50 60 Q 150 130 250 130" stroke="#059669" stroke-width="4" fill="none"/>
    <polygon points="265,130 250,120 250,140" fill="#059669"/>

    <rect x="20" y="165" width="300" height="98" rx="8" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1.5"/>
    <text x="30" y="188" fill="#065F46" font-family="Arial, sans-serif" font-size="13" font-weight="bold">Real Growth (g) &gt; Real Interest (r)</text>
    <text x="30" y="208" fill="#1F2937" font-family="Arial, sans-serif" font-size="12">GDP denominator outgrows debt numerator</text>
    <line x1="30" y1="218" x2="310" y2="218" stroke="#A7F3D0" stroke-width="1"/>
    <text x="30" y="244" fill="#059669" font-family="Arial, sans-serif" font-size="15" font-weight="bold">Debt-to-GDP Ratio Falls Automatically!</text>
  </g>

  <!-- Panel 3: The Domar Equation & NK Singh Targets -->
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

  <!-- Narrative Dialogue Box -->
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

  <!-- Exam Formula & Takeaway Box -->
  <g transform="translate(620, 405)" filter="url(#shadow-06)">
    <rect x="0" y="0" width="530" height="135" rx="10" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
    <text x="20" y="26" fill="#92400E" font-family="Arial, sans-serif" font-size="14" font-weight="bold">THE MATHEMATICAL DOMAR STABILITY EQUATION</text>
    <text x="20" y="52" fill="#1F2937" font-family="Arial, sans-serif" font-size="13"><tspan font-weight="bold">Equation:</tspan> Delta(Debt / GDP) = (r - g) x (Debt / GDP) + Primary Deficit</text>
    <text x="20" y="76" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">1. If <tspan font-weight="bold">r &gt; g</tspan>: Country MUST run a Primary Surplus just to prevent debt explosion.</text>
    <text x="20" y="100" fill="#1F2937" font-family="Arial, sans-serif" font-size="13">2. If <tspan font-weight="bold">g &gt; r</tspan>: Country can sustain a modest primary deficit without debt explosion.</text>
    <text x="20" y="122" fill="#B45309" font-family="Arial, sans-serif" font-size="13" font-weight="bold">MPPSC Mains Nuance: Primary Deficit = Fiscal Deficit - Interest Payments.</text>
  </g>

  <!-- Footer Key Takeaway -->
  <rect x="30" y="560" width="1140" height="95" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
  <text x="50" y="588" fill="#1E293B" font-family="Arial, sans-serif" font-size="14" font-weight="bold">Key Exam Takeaways:</text>
  <text x="50" y="612" fill="#475569" font-family="Arial, sans-serif" font-size="13">1. High capital expenditure (Capex) financed by borrowing is sustainable because Capex expands long-term GDP growth (g).</text>
  <text x="50" y="634" fill="#475569" font-family="Arial, sans-serif" font-size="13">2. High revenue expenditure financed by borrowing causes interest payments to crowd out health, education and public investment.</text>
</svg>"""

ALL_SVGS = [
    ("INFOG-E01-P01-value-added-double-counting.svg", E01_P01_SVG),
    ("INFOG-E01-P02-nominal-vs-real-deflator.svg", E01_P02_SVG),
    ("INFOG-E07-P01-rbi-monetary-transmission.svg", E07_P01_SVG),
    ("INFOG-E08-P01-ilfs-alm-liquidity-crisis.svg", E08_P01_SVG),
    ("INFOG-E16-P01-1991-bop-gold-reforms.svg", E16_P01_SVG),
    ("INFOG-E12-P01-food-security-sen-entitlement.svg", E12_P01_SVG),
    ("INFOG-E18-P01-mp-agriculture-bhavantar.svg", E18_P01_SVG),
    ("INFOG-E06-P01-debt-sustainability-domar.svg", E06_P01_SVG),
]

def main():
    print(f"Generating {len(ALL_SVGS)} high-fidelity narrative infographic SVGs...")
    for filename, svg_content in ALL_SVGS:
        # Check XML validity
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

