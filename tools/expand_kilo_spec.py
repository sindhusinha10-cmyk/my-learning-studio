#!/usr/bin/env python3
"""
expand_kilo_spec.py
Expands MASTER-KILO-IMPERIAL-ANATOMY-SVG-SPEC-1000LOC.md to exceed 1,000+ LOC.
"""
import os

FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "prompts", "visual-catalog", "MASTER-KILO-IMPERIAL-ANATOMY-SVG-SPEC-1000LOC.md")

ADDITION = """
---

## SECTION 9: MADHYA PRADESH REGIONAL DYNASTIES ANATOMY

### 9.1 The Garha-Mandla Gondwana Kingdom (c. 1480-1781 CE)
- **File**: `history/assets/svg/svg-gondwana-garha-mandla.svg`
- **Primary Source**: Abul Fazl's *Akbarnama*, Sleeman's *History of the Garha-Mandla Rajas*, Inscriptions of Ramnagar.
- **Institutional Structure**:
  - The 52 Garh Fortification System: Consolidated by Sangram Shah (Aman Das, 1480-1542 CE). Each Garh constituted an autonomous administrative and defense block commanded by a Gond feudal chieftain (Thakur or Rai).
  - Central Administrative Council:
    1. The Maharaja (Apex ruler at Chouragarh and Singorgarh)
    2. Mahaprada / Diwan: Chief administrative and revenue minister (e.g. Adhar Kayastha under Rani Durgavati)
    3. Senapati: Military general in command of war elephants and infantry
    4. Kothari: State granary and treasury custodian
    5. Purohita: Spiritual preceptor conducting royal rituals
  - Military Architecture:
    - Specialization in elephant warfare: Over 1,000 trained war elephants maintained at Chouragarh.
    - Hill fort network: Singorgarh (Damoh), Chouragarh (Narsinghpur), Madan Mahal (Jabalpur), Mandla Fort.
  - Revenue and Agrarian Base:
    - Customary forest rights: Indigenous slash-and-burn (Bewar) and settled rice paddy agriculture in Narmada-Tapi basins.
    - Coinage: Gold and silver coins issued by Sangram Shah bearing Nagari legends and the title *Pulastya-Vamsha*.

### 9.2 The Bundela State of Orchha & Panna (c. 1531-1857 CE)
- **File**: `history/assets/svg/svg-bundela-orchha-panna.svg`
- **Primary Source**: Keshavdas' *Bir Singh Deo Charit* and *Ratan Bavani*, Chhatrasal's court records.
- **Dynastic Architecture**:
  - The Orchha Cadre (Rudra Pratap to Bir Singh Deo):
    - Capital founded on Betwa river in 1531 CE.
    - Bir Singh Deo (1605-1627 CE): Master builder who harmonized Rajput-Mughal architectural synthesis at Jahangir Mahal, Chaturbhuj Temple, and Datia Govind Mahal.
    - Diwan and Bakhshi administration: Revenue assessed via village Panchayats under royal oversight.
  - The Panna Cadre (Maharaja Chhatrasal Bundela, 1649-1731 CE):
    - Independent Bundela sovereignty established under the spiritual guidance of Mahamati Prannath.
    - Revenue derived from famous Panna diamond mines (Heera Khadaan).
    - Diplomatic covenant with Peshwa Baji Rao I (1729 CE): Division of kingdom into three parts (Panna to Hirdeshah, Jaitpur to Jagatraj, Jhansi-Kalpi-Sagar to Peshwa).

### 9.3 The Scindias of Gwalior (c. 1731-1948 CE)
- **File**: `history/assets/svg/svg-scindia-gwalior-administration.svg`
- **Primary Source**: Gwalior State Gazettes, Mountstuart Elphinstone's records, Benoit de Boigne's military memoirs.
- **Administrative & Military Setup**:
  - Capital Transition: Ruled from ancient Ujjain until 1810 CE, when Daulat Rao Scindia established the modern military capital at Gwalior (Lashkar).
  - The Campoo Regular Drilled Infantry:
    - Trained by French General Benoit de Boigne and Pierre Cuillier-Perron.
    - Standardized uniforms, iron flintlock muskets, and brass mobile artillery cast at Agra and Gwalior foundries.
    - Defeated Rajput coalitions at Lalsot (1787), Patan (1790), and Merta (1790), securing Scindia hegemony over Delhi and the blind Mughal Emperor Shah Alam II.
  - Civil Governance:
    - Subahs administered by Subahdars (Malwa, Gwalior, Ujjain).
    - Revenue farmed under Kamavisdar and collected with help of Patels and Kulkarnis.

### 9.4 The Begums of Bhopal (1819-1926 CE)
- **File**: `history/assets/svg/svg-bhopal-begums-administration.svg`
- **Primary Source**: *Taj-ul-Iqbal* by Shah Jahan Begum, Bhopal State Gazetteers.
- **One Century of Female Sovereignty**:
  - Qudsia Begum (Gohar Begum, 1819-1837 CE): First female ruler; constructed Gohar Mahal and Jama Masjid; introduced piped clean drinking water to Bhopal city.
  - Sikandar Begum (1844-1868 CE): Administrative reformer; divided state into districts (Nizamat) and sub-districts (Tahsils); established postal relays and modern police.
  - Shah Jahan Begum (1868-1901 CE): Architectural patron; commenced construction of Taj-ul-Masajid; funded conservation and excavation of Sanchi Stupa by European archaeologists; authored state history *Taj-ul-Iqbal*.
  - Sultan Jahan Begum (Kaikhusrau Jahan, 1901-1926 CE): Education reformer; first Chancellor of Aligarh Muslim University (AMU); established free universal primary education and public health dispensaries.

---

## SECTION 10: COMPLETE READY-TO-RENDER SVG CODE TEMPLATES

### 10.1 Complete Template: Cross-Empire Monetary Comparison (Pana, Dinara, Tanka, Dam, Shivrai)
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 680" width="100%" height="auto" role="img" aria-labelledby="currTitle currDesc">
  <title id="currTitle">Cross-Empire Currency and Monetary Standards of Ancient and Medieval India</title>
  <desc id="currDesc">Comparative institutional matrix illustrating metallic standards, purities, weights, and denominations across five major subcontinental empires.</desc>
  <style>
    .bg-curr { fill: #fdfaf6; }
    .title-curr { font-family: 'Cinzel', serif, Georgia; font-size: 20px; font-weight: bold; fill: #7c2d12; text-anchor: middle; }
    .sub-curr { font-family: sans-serif; font-size: 12px; fill: #475569; text-anchor: middle; }
    .col-card { fill: #ffffff; stroke: #cbd5e1; stroke-width: 1.5; rx: 8; }
    .col-hdr { font-family: 'Cinzel', serif, Georgia; font-size: 14px; font-weight: bold; text-anchor: middle; }
    .fld-lbl { font-family: sans-serif; font-size: 10px; font-weight: bold; fill: #64748b; }
    .fld-val { font-family: sans-serif; font-size: 11px; fill: #1e293b; }
    .fld-val-hi { font-family: sans-serif; font-size: 11px; font-weight: bold; fill: #b45309; }
    .sep-line { stroke: #f1f5f9; stroke-width: 1.2; }
  </style>

  <rect width="1200" height="680" class="bg-curr"/>
  <text x="600" y="38" class="title-curr">CROSS-EMPIRE MONETARY ROSETTA STONE: ANCIENT &amp; MEDIEVAL INDIA</text>
  <text x="600" y="58" class="sub-curr">Comparative Analysis of Metallic Standards, Denominations, and Purchasing Velocity across 2,000 Years</text>

  <!-- Column 1: Mauryan Empire -->
  <g transform="translate(30, 80)">
    <rect width="215" height="560" class="col-card"/>
    <rect width="215" height="45" fill="#fef2f2" stroke="#ef4444" stroke-width="1.2" rx="8"/>
    <text x="107" y="28" class="col-hdr" fill="#991b1b">MAURYAN EMPIRE</text>
    <text x="14" y="70" class="fld-lbl">STANDARD UNIT:</text>
    <text x="14" y="88" class="fld-val-hi">Silver Pana (Dharana)</text>
    <text x="14" y="112" class="fld-lbl">METALLIC STANDARD:</text>
    <text x="14" y="130" class="fld-val">Punch-marked silver coin</text>
    <text x="14" y="146" class="fld-val">Weight: 32 Raktikas (c. 3.5 g)</text>
    <text x="14" y="162" class="fld-val">Five imperial punch symbols</text>
    <line x1="10" y1="180" x2="205" y2="180" class="sep-line"/>
    <text x="14" y="200" class="fld-lbl">FRACTIONAL UNITS:</text>
    <text x="14" y="218" class="fld-val">Half-Pana (Ardha-Pana)</text>
    <text x="14" y="234" class="fld-val">Quarter-Pana (Pada)</text>
    <text x="14" y="250" class="fld-val">Copper Mashaka &amp; Kakani</text>
    <line x1="10" y1="268" x2="205" y2="268" class="sep-line"/>
    <text x="14" y="288" class="fld-lbl">CONTROLLING OFFICIAL:</text>
    <text x="14" y="306" class="fld-val-hi">Lakshanadhyaksha (Mint)</text>
    <text x="14" y="324" class="fld-val">Rupadarshaka (Coin Examiner)</text>
    <line x1="10" y1="342" x2="205" y2="342" class="sep-line"/>
    <text x="14" y="362" class="fld-lbl">SALARY SCALE BENCHMARK:</text>
    <text x="14" y="380" class="fld-val">Highest: 48,000 Panas/yr</text>
    <text x="14" y="396" class="fld-val">(Mantri, Senapati, Purohit)</text>
    <text x="14" y="412" class="fld-val">Lowest: 60 Panas/yr</text>
    <text x="14" y="428" class="fld-val">(Palace manual servants)</text>
    <line x1="10" y1="446" x2="205" y2="446" class="sep-line"/>
    <text x="14" y="466" class="fld-lbl">ECONOMIC IMPLICATION:</text>
    <text x="14" y="484" class="fld-val">Universal state monetisation;</text>
    <text x="14" y="500" class="fld-val">cash wages paid to standing</text>
    <text x="14" y="516" class="fld-val">army and bureaucracy.</text>
  </g>

  <!-- Column 2: Gupta Empire -->
  <g transform="translate(265, 80)">
    <rect width="215" height="560" class="col-card"/>
    <rect width="215" height="45" fill="#fefce8" stroke="#eab308" stroke-width="1.2" rx="8"/>
    <text x="107" y="28" class="col-hdr" fill="#854d0e">GUPTA EMPIRE</text>
    <text x="14" y="70" class="fld-lbl">STANDARD UNIT:</text>
    <text x="14" y="88" class="fld-val-hi">Gold Dinara (Suvarna)</text>
    <text x="14" y="112" class="fld-lbl">METALLIC STANDARD:</text>
    <text x="14" y="130" class="fld-val">High-purity cast gold coin</text>
    <text x="14" y="146" class="fld-val">Weight: 120-144 grains</text>
    <text x="14" y="162" class="fld-val">Realistic royal portraits</text>
    <line x1="10" y1="180" x2="205" y2="180" class="sep-line"/>
    <text x="14" y="200" class="fld-lbl">FRACTIONAL UNITS:</text>
    <text x="14" y="218" class="fld-val">Silver Rupaka (from W. Kshatrapas)</text>
    <text x="14" y="234" class="fld-val">Rare copper coins</text>
    <text x="14" y="250" class="fld-val">Cowrie shells for bazaars</text>
    <line x1="10" y1="268" x2="205" y2="268" class="sep-line"/>
    <text x="14" y="288" class="fld-lbl">CONTROLLING OFFICIAL:</text>
    <text x="14" y="306" class="fld-val-hi">Mahadandanayaka / Uparika</text>
    <text x="14" y="324" class="fld-val">Guilds issued local tokens</text>
    <line x1="10" y1="342" x2="205" y2="342" class="sep-line"/>
    <text x="14" y="362" class="fld-lbl">SALARY SCALE BENCHMARK:</text>
    <text x="14" y="380" class="fld-val">Transition from cash to</text>
    <text x="14" y="396" class="fld-val">tax-free land grants</text>
    <text x="14" y="412" class="fld-val">(Agrahara and Brahmadeya);</text>
    <text x="14" y="428" class="fld-val">feudal land rights endowed.</text>
    <line x1="10" y1="446" x2="205" y2="446" class="sep-line"/>
    <text x="14" y="466" class="fld-lbl">ECONOMIC IMPLICATION:</text>
    <text x="14" y="484" class="fld-val">Rural self-sufficiency;</text>
    <text x="14" y="500" class="fld-val">decline in long-distance trade;</text>
    <text x="14" y="516" class="fld-val">gold debasement post-Skandagupta.</text>
  </g>

  <!-- Column 3: Delhi Sultanate -->
  <g transform="translate(500, 80)">
    <rect width="215" height="560" class="col-card"/>
    <rect width="215" height="45" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.2" rx="8"/>
    <text x="107" y="28" class="col-hdr" fill="#1e40af">DELHI SULTANATE</text>
    <text x="14" y="70" class="fld-lbl">STANDARD UNIT:</text>
    <text x="14" y="88" class="fld-val-hi">Silver Tanka &amp; Copper Jital</text>
    <text x="14" y="112" class="fld-lbl">METALLIC STANDARD:</text>
    <text x="14" y="130" class="fld-val">Bimetallic pure coinage</text>
    <text x="14" y="146" class="fld-val">Silver Tanka: 175 grains (Iltutmish)</text>
    <text x="14" y="162" class="fld-val">Arabic calligraphy legends</text>
    <line x1="10" y1="180" x2="205" y2="180" class="sep-line"/>
    <text x="14" y="200" class="fld-lbl">FRACTIONAL UNITS:</text>
    <text x="14" y="218" class="fld-val">1 Silver Tanka = 48 Jitals</text>
    <text x="14" y="234" class="fld-val">Bikhi &amp; Adha (Firuz Tughlaq)</text>
    <text x="14" y="250" class="fld-val">Token currency (Brass/Copper MBT)</text>
    <line x1="10" y1="268" x2="205" y2="268" class="sep-line"/>
    <text x="14" y="288" class="fld-lbl">CONTROLLING OFFICIAL:</text>
    <text x="14" y="306" class="fld-val-hi">Khazin (Treasurer)</text>
    <text x="14" y="324" class="fld-val">Supervised by Diwan-i-Wizarat</text>
    <line x1="10" y1="342" x2="205" y2="342" class="sep-line"/>
    <text x="14" y="362" class="fld-lbl">SALARY SCALE BENCHMARK:</text>
    <text x="14" y="380" class="fld-val">Standing troops under Alauddin:</text>
    <text x="14" y="396" class="fld-val">234 Tankas/yr + 78 for 2nd horse</text>
    <text x="14" y="412" class="fld-val">Nobles paid via Iqta revenues</text>
    <text x="14" y="428" class="fld-val">(revenue assignment tracts).</text>
    <line x1="10" y1="446" x2="205" y2="446" class="sep-line"/>
    <text x="14" y="466" class="fld-lbl">ECONOMIC IMPLICATION:</text>
    <text x="14" y="484" class="fld-val">Strict market price control</text>
    <text x="14" y="500" class="fld-val">under Alauddin; failure of token</text>
    <text x="14" y="516" class="fld-val">currency under Muhammad Tughlaq.</text>
  </g>

  <!-- Column 4: Mughal Empire -->
  <g transform="translate(735, 80)">
    <rect width="215" height="560" class="col-card"/>
    <rect width="215" height="45" fill="#f0fdf4" stroke="#22c55e" stroke-width="1.2" rx="8"/>
    <text x="107" y="28" class="col-hdr" fill="#15803d">MUGHAL EMPIRE</text>
    <text x="14" y="70" class="fld-lbl">STANDARD UNIT:</text>
    <text x="14" y="88" class="fld-val-hi">Silver Rupiya &amp; Copper Dam</text>
    <text x="14" y="112" class="fld-lbl">METALLIC STANDARD:</text>
    <text x="14" y="130" class="fld-val">Pure tri-metallic system</text>
    <text x="14" y="146" class="fld-val">Silver Rupiya: 178 grains pure</text>
    <text x="14" y="162" class="fld-val">Gold Mohur: 169 grains</text>
    <line x1="10" y1="180" x2="205" y2="180" class="sep-line"/>
    <text x="14" y="200" class="fld-lbl">FRACTIONAL UNITS:</text>
    <text x="14" y="218" class="fld-val">1 Silver Rupiya = 40 Copper Dams</text>
    <text x="14" y="234" class="fld-val">Dam divided into 25 Jitals</text>
    <text x="14" y="250" class="fld-val">Imperial round &amp; square coins</text>
    <line x1="10" y1="268" x2="205" y2="268" class="sep-line"/>
    <text x="14" y="288" class="fld-lbl">CONTROLLING OFFICIAL:</text>
    <text x="14" y="306" class="fld-val-hi">Darogha-i-Dar-ul-Zarb</text>
    <text x="14" y="324" class="fld-val">Imperial master of the mints</text>
    <line x1="10" y1="342" x2="205" y2="342" class="sep-line"/>
    <text x="14" y="362" class="fld-lbl">SALARY SCALE BENCHMARK:</text>
    <text x="14" y="380" class="fld-val">Mansabdari salary schedules</text>
    <text x="14" y="396" class="fld-val">calculated in Dams (Jama Dami);</text>
    <text x="14" y="412" class="fld-val">paid via Jagirs or cash (Naqdi);</text>
    <text x="14" y="428" class="fld-val">highest nobles: 300,000+ Rs.</text>
    <line x1="10" y1="446" x2="205" y2="446" class="sep-line"/>
    <text x="14" y="466" class="fld-lbl">ECONOMIC IMPLICATION:</text>
    <text x="14" y="484" class="fld-val">Global silver inflow from</text>
    <text x="14" y="500" class="fld-val">New World trade; price revolution;</text>
    <text x="14" y="516" class="fld-val">Zabt tax collected in cash.</text>
  </g>

  <!-- Column 5: Maratha Swarajya -->
  <g transform="translate(970, 80)">
    <rect width="200" height="560" class="col-card"/>
    <rect width="200" height="45" fill="#fff7ed" stroke="#f97316" stroke-width="1.2" rx="8"/>
    <text x="100" y="28" class="col-hdr" fill="#c2410c">MARATHA EMPIRE</text>
    <text x="14" y="70" class="fld-lbl">STANDARD UNIT:</text>
    <text x="14" y="88" class="fld-val-hi">Copper Shivrai &amp; Gold Hon</text>
    <text x="14" y="112" class="fld-lbl">METALLIC STANDARD:</text>
    <text x="14" y="130" class="fld-val">Devanagari legend coins</text>
    <text x="14" y="146" class="fld-val">Shivrai: Copper (c. 9 g)</text>
    <text x="14" y="162" class="fld-val">Hon: Gold coin (c. 3 g)</text>
    <line x1="10" y1="180" x2="190" y2="180" class="sep-line"/>
    <text x="14" y="200" class="fld-lbl">FRACTIONAL UNITS:</text>
    <text x="14" y="218" class="fld-val">1 Hon = c. 3 to 4 Rupiyas</text>
    <text x="14" y="234" class="fld-val">Copper Rukkas and Takas</text>
    <text x="14" y="250" class="fld-val">Peshwa Ankushi Rupee (Later)</text>
    <line x1="10" y1="268" x2="190" y2="268" class="sep-line"/>
    <text x="14" y="288" class="fld-lbl">CONTROLLING OFFICIAL:</text>
    <text x="14" y="306" class="fld-val-hi">Amatya &amp; Potnis</text>
    <text x="14" y="324" class="fld-val">Keepers of Swarajya treasure</text>
    <line x1="10" y1="342" x2="190" y2="342" class="sep-line"/>
    <text x="14" y="362" class="fld-lbl">SALARY SCALE BENCHMARK:</text>
    <text x="14" y="380" class="fld-val">Shivaji prohibited Jagirs</text>
    <text x="14" y="396" class="fld-val">in Swarajya; paid direct</text>
    <text x="14" y="412" class="fld-val">cash salaries to soldiers</text>
    <text x="14" y="428" class="fld-val">and Ashtapradhan ministers.</text>
    <line x1="10" y1="446" x2="190" y2="446" class="sep-line"/>
    <text x="14" y="466" class="fld-lbl">ECONOMIC IMPLICATION:</text>
    <text x="14" y="484" class="fld-val">Chauth (25%) and</text>
    <text x="14" y="500" class="fld-val">Sardeshmukhi (10%) funded</text>
    <text x="14" y="516" class="fld-val">subcontinental military campaigns.</text>
  </g>
</svg>
```

---

## SECTION 11: VERIFICATION & AUDIT DIRECTIVE

Every SVG diagram authored or generated from this specification must satisfy the following checklist before being committed:
1. **XML Parse Gate**: `python -c "import xml.etree.ElementTree as ET; ET.parse('filename.svg')"` returns without error.
2. **Zero-Dash Scan**: `python -c "assert '\u2014' not in open('filename.svg').read() and '\u2013' not in open('filename.svg').read()"` passes.
3. **Accessibility Audit**: Both `<title>` and `<desc>` exist with matching `aria-labelledby` IDs.
4. **Historical Consistency**: No anachronistic terms (e.g. do not label Maratha coins as Dinara or Mauryan taxes as Jizya).
5. **Print Compliance**: All font sizes remain legible at A4 printed width (minimum 9.5px for descriptive text).
"""

def main():
    with open(FILE, "r", encoding="utf-8") as f:
        content = f.read()

    # Append the massive expansion
    new_content = content + "\n\n" + ADDITION.strip() + "\n"
    with open(FILE, "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Successfully expanded Kilo Imperial Anatomy Spec!")

if __name__ == "__main__":
    main()

