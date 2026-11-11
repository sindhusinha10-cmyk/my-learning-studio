# -*- coding: utf-8 -*-
"""
Appends Sections 12-16 to MASTER-KILO-IMPERIAL-ANATOMY-SVG-SPEC-1000LOC.md
Ensuring zero em-dashes, zero en-dashes, and 1000+ total LOC.
"""

new_sections = '''
---

## SECTION 12: CROSS-EMPIRE TERRITORIAL ADMINISTRATIVE DIVISIONS MATRIX

### 12.1 Historical Blueprint and Structural Framework
Administrative efficacy in ancient and medieval India depended on tiered territorial devolution. Aspirants frequently confuse jurisdictional tiers between imperial epochs. The following matrix contrasts the five canonical territorial divisions across all major empires.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 680" width="1200" height="680" role="img" aria-labelledby="svg-territorial-title svg-territorial-desc">
  <title id="svg-territorial-title">Cross-Empire Territorial Administrative Hierarchy Matrix</title>
  <desc id="svg-territorial-desc">Comparative tabular flowchart of provincial, district, sub-district, and village administrative units across Mauryan, Gupta, Delhi Sultanate, Mughal, and Maratha empires.</desc>
  <style>
    .mat-title { font: bold 22px 'Palatino Linotype', Georgia, serif; fill: #1e293b; }
    .mat-sub { font: italic 13px Georgia, serif; fill: #475569; }
    .mat-col-hdr { font: bold 13px 'Trebuchet MS', sans-serif; fill: #ffffff; text-anchor: middle; }
    .mat-row-hdr { font: bold 12px 'Trebuchet MS', sans-serif; fill: #0f172a; }
    .mat-tier-lbl { font: bold 11px sans-serif; fill: #64748b; }
    .mat-cell-txt { font: 11px sans-serif; fill: #334155; }
    .mat-cell-bold { font: bold 11px sans-serif; fill: #1e3a8a; }
    .tier-box { rx: 6px; stroke-width: 1px; }
  </style>

  <rect width="1200" height="680" fill="#f8fafc"/>
  <rect x="25" y="20" width="1150" height="52" rx="8" fill="#e2e8f0" stroke="#cbd5e1"/>
  <text x="600" y="44" class="mat-title" text-anchor="middle">SUB-CONTINENTAL TERRITORIAL HIERARCHY COMPARATIVE MATRIX</text>
  <text x="600" y="62" class="mat-sub" text-anchor="middle">Comparative tiers of provincial devolution, fiscal jurisdictions, and local governance officials</text>

  <!-- Headers -->
  <g transform="translate(40, 85)">
    <!-- Column 0: Tier Level -->
    <rect x="0" y="0" width="140" height="38" rx="5" fill="#334155"/>
    <text x="70" y="24" class="mat-col-hdr">JURISDICTION</text>

    <!-- Column 1: Maurya -->
    <rect x="150" y="0" width="190" height="38" rx="5" fill="#854d0e"/>
    <text x="245" y="24" class="mat-col-hdr">MAURYAN EMPIRE</text>

    <!-- Column 2: Gupta -->
    <rect x="350" y="0" width="190" height="38" rx="5" fill="#1e3a8a"/>
    <text x="445" y="24" class="mat-col-hdr">GUPTA EMPIRE</text>

    <!-- Column 3: Delhi Sultanate -->
    <rect x="550" y="0" width="190" height="38" rx="5" fill="#047857"/>
    <text x="645" y="24" class="mat-col-hdr">DELHI SULTANATE</text>

    <!-- Column 4: Mughal Empire -->
    <rect x="750" y="0" width="190" height="38" rx="5" fill="#b91c1c"/>
    <text x="845" y="24" class="mat-col-hdr">MUGHAL EMPIRE</text>

    <!-- Column 5: Maratha Empire -->
    <rect x="950" y="0" width="170" height="38" rx="5" fill="#c2410c"/>
    <text x="1035" y="24" class="mat-col-hdr">MARATHA SWARAJYA</text>
  </g>

  <!-- Row 1: Imperial Center -->
  <g transform="translate(40, 133)">
    <rect x="0" y="0" width="140" height="85" fill="#f1f5f9" stroke="#cbd5e1" class="tier-box"/>
    <text x="12" y="32" class="mat-row-hdr">IMPERIAL APEX</text>
    <text x="12" y="52" class="mat-tier-lbl">Sovereign Realm</text>
    <text x="12" y="68" class="mat-tier-lbl">Central Secretariat</text>

    <!-- Maurya -->
    <rect x="150" y="0" width="190" height="85" fill="#fefce8" stroke="#fef08a" class="tier-box"/>
    <text x="160" y="25" class="mat-cell-bold">Raja / Samrat</text>
    <text x="160" y="43" class="mat-cell-txt">Council: Mantriparishad</text>
    <text x="160" y="60" class="mat-cell-txt">Prime Minister: Mahamantri</text>
    <text x="160" y="75" class="mat-cell-txt">18 Tirthas &amp; 27 Adhyakshas</text>

    <!-- Gupta -->
    <rect x="350" y="0" width="190" height="85" fill="#eff6ff" stroke="#bfdbfe" class="tier-box"/>
    <text x="360" y="25" class="mat-cell-bold">Maharajadhiraja</text>
    <text x="360" y="43" class="mat-cell-txt">Paramabhattaraka title</text>
    <text x="360" y="60" class="mat-cell-txt">Executive: Mahabaladhikrita</text>
    <text x="360" y="75" class="mat-cell-txt">Sandhivigrahika (Foreign Aff.)</text>

    <!-- Sultanate -->
    <rect x="550" y="0" width="190" height="85" fill="#f0fdf4" stroke="#bbf7d0" class="tier-box"/>
    <text x="560" y="25" class="mat-cell-bold">Sultan</text>
    <text x="560" y="43" class="mat-cell-txt">Naib (Regent / Deputy)</text>
    <text x="560" y="60" class="mat-cell-txt">Diwan-i-Wizarat (Finance)</text>
    <text x="560" y="75" class="mat-cell-txt">Diwan-i-Arz (Military)</text>

    <!-- Mughal -->
    <rect x="750" y="0" width="190" height="85" fill="#fef2f2" stroke="#fecaca" class="tier-box"/>
    <text x="760" y="25" class="mat-cell-bold">Badshah / Shahenshah</text>
    <text x="760" y="43" class="mat-cell-txt">Vakil (Imperial Chancellor)</text>
    <text x="760" y="60" class="mat-cell-txt">Wazir / Diwan-i-Ala (Finance)</text>
    <text x="760" y="75" class="mat-cell-txt">Mir Bakshi (Military/Mansab)</text>

    <!-- Maratha -->
    <rect x="950" y="0" width="170" height="85" fill="#fff7ed" stroke="#fed7aa" class="tier-box"/>
    <text x="960" y="25" class="mat-cell-bold">Chhatrapati</text>
    <text x="960" y="43" class="mat-cell-txt">Ashtapradhan Council</text>
    <text x="960" y="60" class="mat-cell-txt">Peshwa (Mukhya Pradhan)</text>
    <text x="960" y="75" class="mat-cell-txt">Amatya (Majumdar)</text>
  </g>

  <!-- Row 2: Province -->
  <g transform="translate(40, 228)">
    <rect x="0" y="0" width="140" height="95" fill="#f1f5f9" stroke="#cbd5e1" class="tier-box"/>
    <text x="12" y="32" class="mat-row-hdr">PROVINCE</text>
    <text x="12" y="52" class="mat-tier-lbl">First Sub-division</text>
    <text x="12" y="70" class="mat-tier-lbl">Viceregal Seat</text>

    <!-- Maurya -->
    <rect x="150" y="0" width="190" height="95" fill="#fefce8" stroke="#fef08a" class="tier-box"/>
    <text x="160" y="23" class="mat-cell-bold">Chakra / Rashtra (5 Units)</text>
    <text x="160" y="40" class="mat-cell-txt">Head: Kumara / Aryaputra</text>
    <text x="160" y="57" class="mat-cell-txt">Assisted by Mahamatras</text>
    <text x="160" y="74" class="mat-cell-txt">Seats: Taxila, Ujjain, Tosali,</text>
    <text x="160" y="89" class="mat-cell-txt">Suvarnagiri, Pataliputra</text>

    <!-- Gupta -->
    <rect x="350" y="0" width="190" height="95" fill="#eff6ff" stroke="#bfdbfe" class="tier-box"/>
    <text x="360" y="23" class="mat-cell-bold">Bhukti (or Desha)</text>
    <text x="360" y="40" class="mat-cell-txt">Head: Uparika / Goptri</text>
    <text x="360" y="57" class="mat-cell-txt">Appointed directly by King</text>
    <text x="360" y="74" class="mat-cell-txt">Eran Inscription mentions</text>
    <text x="360" y="89" class="mat-cell-txt">Uparika administration in MP</text>

    <!-- Sultanate -->
    <rect x="550" y="0" width="190" height="95" fill="#f0fdf4" stroke="#bbf7d0" class="tier-box"/>
    <text x="560" y="23" class="mat-cell-bold">Iqta (Wilayat)</text>
    <text x="560" y="40" class="mat-cell-txt">Head: Muqti / Wali</text>
    <text x="560" y="57" class="mat-cell-txt">Maintained troops from surplus</text>
    <text x="560" y="74" class="mat-cell-txt">Surplus remitted: Fawazil</text>
    <text x="560" y="89" class="mat-cell-txt">Audited by Diwan-i-Wizarat</text>

    <!-- Mughal -->
    <rect x="750" y="0" width="190" height="95" fill="#fef2f2" stroke="#fecaca" class="tier-box"/>
    <text x="760" y="23" class="mat-cell-bold">Subah (12 original to 21)</text>
    <text x="760" y="40" class="mat-cell-txt">Head: Subahdar (Nazim)</text>
    <text x="760" y="57" class="mat-cell-txt">Diwan (Provincial Revenue)</text>
    <text x="760" y="74" class="mat-cell-txt">Bakshi (Provincial Military)</text>
    <text x="760" y="89" class="mat-cell-txt">Dual authority balance</text>

    <!-- Maratha -->
    <rect x="950" y="0" width="170" height="95" fill="#fff7ed" stroke="#fed7aa" class="tier-box"/>
    <text x="960" y="23" class="mat-cell-bold">Prant (Subah)</text>
    <text x="960" y="40" class="mat-cell-txt">Head: Subahdar /</text>
    <text x="960" y="57" class="mat-cell-txt">Mamlardar (Later Peshwas)</text>
    <text x="960" y="74" class="mat-cell-txt">Karkun: Accounts scribe</text>
    <text x="960" y="89" class="mat-cell-txt">Saranjam assignments</text>
  </g>

  <!-- Row 3: District -->
  <g transform="translate(40, 333)">
    <rect x="0" y="0" width="140" height="95" fill="#f1f5f9" stroke="#cbd5e1" class="tier-box"/>
    <text x="12" y="32" class="mat-row-hdr">DISTRICT</text>
    <text x="12" y="52" class="mat-tier-lbl">Intermediate Unit</text>
    <text x="12" y="70" class="mat-tier-lbl">Judicial &amp; Tax Seat</text>

    <!-- Maurya -->
    <rect x="150" y="0" width="190" height="95" fill="#fefce8" stroke="#fef08a" class="tier-box"/>
    <text x="160" y="23" class="mat-cell-bold">Ahara / Vishaya</text>
    <text x="160" y="40" class="mat-cell-txt">Head: Rajuka (Survey/Justice)</text>
    <text x="160" y="57" class="mat-cell-txt">Yukta (Accountant/Subordinate)</text>
    <text x="160" y="74" class="mat-cell-txt">Pradeshika (Executive/Tax)</text>
    <text x="160" y="89" class="mat-cell-txt">Ashokan Major Rock Edict III</text>

    <!-- Gupta -->
    <rect x="350" y="0" width="190" height="95" fill="#eff6ff" stroke="#bfdbfe" class="tier-box"/>
    <text x="360" y="23" class="mat-cell-bold">Vishaya</text>
    <text x="360" y="40" class="mat-cell-txt">Head: Vishayapati</text>
    <text x="360" y="57" class="mat-cell-txt">Adhisthana Board:</text>
    <text x="360" y="74" class="mat-cell-txt">Nagarasresthi, Sarthavaha,</text>
    <text x="360" y="89" class="mat-cell-txt">Prathamakulika, Kayastha</text>

    <!-- Sultanate -->
    <rect x="550" y="0" width="190" height="95" fill="#f0fdf4" stroke="#bbf7d0" class="tier-box"/>
    <text x="560" y="23" class="mat-cell-bold">Shiq</text>
    <text x="560" y="40" class="mat-cell-txt">Head: Shiqdar</text>
    <text x="560" y="57" class="mat-cell-txt">Military &amp; police controller</text>
    <text x="560" y="74" class="mat-cell-txt">Instituted formally under</text>
    <text x="560" y="89" class="mat-cell-txt">Balban and Muhammad Tughlaq</text>

    <!-- Mughal -->
    <rect x="750" y="0" width="190" height="95" fill="#fef2f2" stroke="#fecaca" class="tier-box"/>
    <text x="760" y="23" class="mat-cell-bold">Sarkar</text>
    <text x="760" y="40" class="mat-cell-txt">Faujdar (Law &amp; Order/Troops)</text>
    <text x="760" y="57" class="mat-cell-txt">Amalguzar (Revenue Assessor)</text>
    <text x="760" y="74" class="mat-cell-txt">Kotwal (Urban Policing)</text>
    <text x="760" y="89" class="mat-cell-txt">Qazi (Judicial decrees)</text>

    <!-- Maratha -->
    <rect x="950" y="0" width="170" height="95" fill="#fff7ed" stroke="#fed7aa" class="tier-box"/>
    <text x="960" y="23" class="mat-cell-bold">Tarif / Pargana</text>
    <text x="960" y="40" class="mat-cell-txt">Havaldar / Deshmukh</text>
    <text x="960" y="57" class="mat-cell-txt">Deshpande: Chief Accountant</text>
    <text x="960" y="74" class="mat-cell-txt">Hereditary district gentry</text>
    <text x="960" y="89" class="mat-cell-txt">Maintained militia quotas</text>
  </g>

  <!-- Row 4: Sub-District / Pargana -->
  <g transform="translate(40, 438)">
    <rect x="0" y="0" width="140" height="85" fill="#f1f5f9" stroke="#cbd5e1" class="tier-box"/>
    <text x="12" y="32" class="mat-row-hdr">SUB-DISTRICT</text>
    <text x="12" y="52" class="mat-tier-lbl">Block Level</text>
    <text x="12" y="68" class="mat-tier-lbl">Collection Cluster</text>

    <!-- Maurya -->
    <rect x="150" y="0" width="190" height="85" fill="#fefce8" stroke="#fef08a" class="tier-box"/>
    <text x="160" y="23" class="mat-cell-bold">Sthaniya (800 v.) / Dronamukha</text>
    <text x="160" y="40" class="mat-cell-txt">Karvatika (200 v.) / Samgrahana (10)</text>
    <text x="160" y="57" class="mat-cell-txt">Head: Sthanika (Quarter circle)</text>
    <text x="160" y="74" class="mat-cell-txt">Gopa: In charge of 5 to 10 villages</text>

    <!-- Gupta -->
    <rect x="350" y="0" width="190" height="85" fill="#eff6ff" stroke="#bfdbfe" class="tier-box"/>
    <text x="360" y="23" class="mat-cell-bold">Vithi / Patta</text>
    <text x="360" y="40" class="mat-cell-txt">Head: Ayukta / Vithipalaka</text>
    <text x="360" y="57" class="mat-cell-txt">Cluster of revenue villages</text>
    <text x="360" y="74" class="mat-cell-txt">Local registration of land deeds</text>

    <!-- Sultanate -->
    <rect x="550" y="0" width="190" height="85" fill="#f0fdf4" stroke="#bbf7d0" class="tier-box"/>
    <text x="560" y="23" class="mat-cell-bold">Pargana</text>
    <text x="560" y="40" class="mat-cell-txt">Amil (Revenue Collector)</text>
    <text x="560" y="57" class="mat-cell-txt">Mushrif (Accountant/Auditor)</text>
    <text x="560" y="74" class="mat-cell-txt">Khazandar (Treasury Keeper)</text>

    <!-- Mughal -->
    <rect x="750" y="0" width="190" height="85" fill="#fef2f2" stroke="#fecaca" class="tier-box"/>
    <text x="760" y="23" class="mat-cell-bold">Pargana (Mahal)</text>
    <text x="760" y="40" class="mat-cell-txt">Shiqdar (Executive &amp; Order)</text>
    <text x="760" y="57" class="mat-cell-txt">Amil (Assessment &amp; Tax)</text>
    <text x="760" y="74" class="mat-cell-txt">Qanungo (Hereditary Land Ledger)</text>

    <!-- Maratha -->
    <rect x="950" y="0" width="170" height="85" fill="#fff7ed" stroke="#fed7aa" class="tier-box"/>
    <text x="960" y="23" class="mat-cell-bold">Mahal / Tarif</text>
    <text x="960" y="40" class="mat-cell-txt">Havaldar / Karkun</text>
    <text x="960" y="57" class="mat-cell-txt">Assisted by Kamavisdar</text>
    <text x="960" y="74" class="mat-cell-txt">Short-term lease collectors</text>
  </g>

  <!-- Row 5: Village -->
  <g transform="translate(40, 533)">
    <rect x="0" y="0" width="140" height="85" fill="#f1f5f9" stroke="#cbd5e1" class="tier-box"/>
    <text x="12" y="32" class="mat-row-hdr">VILLAGE BASE</text>
    <text x="12" y="52" class="mat-tier-lbl">Basic Fiscal Unit</text>
    <text x="12" y="68" class="mat-tier-lbl">Communal Autonomy</text>

    <!-- Maurya -->
    <rect x="150" y="0" width="190" height="85" fill="#fefce8" stroke="#fef08a" class="tier-box"/>
    <text x="160" y="23" class="mat-cell-bold">Grama</text>
    <text x="160" y="40" class="mat-cell-txt">Gramika (Village Headman)</text>
    <text x="160" y="57" class="mat-cell-txt">Elected/Nominated by elders</text>
    <text x="160" y="74" class="mat-cell-txt">Grambhojaka: Royal land grantee</text>

    <!-- Gupta -->
    <rect x="350" y="0" width="190" height="85" fill="#eff6ff" stroke="#bfdbfe" class="tier-box"/>
    <text x="360" y="23" class="mat-cell-bold">Grama</text>
    <text x="360" y="40" class="mat-cell-txt">Gramadhyaksha / Gramika</text>
    <text x="360" y="57" class="mat-cell-txt">Panchamandali / Gram Janapada</text>
    <text x="360" y="74" class="mat-cell-txt">Mahattaras (Respected Village Elders)</text>

    <!-- Sultanate -->
    <rect x="550" y="0" width="190" height="85" fill="#f0fdf4" stroke="#bbf7d0" class="tier-box"/>
    <text x="560" y="23" class="mat-cell-bold">Deh / Gaon</text>
    <text x="560" y="40" class="mat-cell-txt">Muqaddam (Headman)</text>
    <text x="560" y="57" class="mat-cell-txt">Patwari (Village Accountant)</text>
    <text x="560" y="74" class="mat-cell-txt">Chaudhari: Revenue mediator</text>

    <!-- Mughal -->
    <rect x="750" y="0" width="190" height="85" fill="#fef2f2" stroke="#fecaca" class="tier-box"/>
    <text x="760" y="23" class="mat-cell-bold">Mauza / Gram</text>
    <text x="760" y="40" class="mat-cell-txt">Muqaddam / Mandal</text>
    <text x="760" y="57" class="mat-cell-txt">Patwari: Maintained Bahi ledger</text>
    <text x="760" y="74" class="mat-cell-txt">Panchayat: Caste &amp; land arbitration</text>

    <!-- Maratha -->
    <rect x="950" y="0" width="170" height="85" fill="#fff7ed" stroke="#fed7aa" class="tier-box"/>
    <text x="960" y="23" class="mat-cell-bold">Gaon / Mauza</text>
    <text x="960" y="40" class="mat-cell-txt">Patil (Hereditary Headman)</text>
    <text x="960" y="57" class="mat-cell-txt">Kulkarni (Accountant/Scribe)</text>
    <text x="960" y="74" class="mat-cell-txt">12 Balutedars (Village artisans)</text>
  </g>

  <!-- Bottom Legend / Note -->
  <rect x="40" y="628" width="1120" height="38" rx="6" fill="#e2e8f0"/>
  <text x="55" y="652" class="mat-cell-bold">Pedagogical Note for MPPSC Mains:</text>
  <text x="250" y="652" class="mat-cell-txt">Patwari and Muqaddam/Patil persisted across 800 years of Sultanate, Mughal, Maratha, and British land settlements.</text>
</svg>
```

---

## SECTION 13: GARHA-MANDLA GONDWANA 52 GARHS REVENUE & DEFENSE BLUEPRINT

### 13.1 Administrative Machinery of Rani Durgavati and Sangram Shah
The Gond Kingdom of Garha-Mandla reached its zenith under Raja Sangram Shah (Aman Das), who consolidated 52 fortified administrative strongholds (Garhs). Under Rani Durgavati, the kingdom established an integrated revenue, hydraulic reservoir, and defense architecture that resisted Mughal incursions until the Battle of Damoh and Narrai Nala (1564).

#### Key Administrative Metrics:
1. **Garh Jurisdiction**: Each Garh was headed by a Garhpati or hereditary Gond chief loyal to the royal seat at Chauragarh or Singorgarh.
2. **Subdivision System**:
   - **Barhot**: Cluster of 84 villages (Chaurasi).
   - **Dadri**: Cluster of 12 villages (Barahgavali).
3. **Hydraulic Reservoirs of Garha**: Rani Durgavati constructed expansive urban and agricultural water bodies in and around Jabalpur (Ranital, Cherital, Adhartal, Madan Mahal Baolis) preventing drought and enabling year-round cavalry and elephant corps support.
4. **Treasury at Chauragarh**: Asaf Khan looted over 100 cooking utensils of pure gold, 1,000 elephants, and vast hoards of uncoined gold bullion and gems upon capturing Chauragarh in 1564 (Akbarnama, Abu'l Fazl).

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620" width="1000" height="620" role="img" aria-labelledby="svg-garha-title svg-garha-desc">
  <title id="svg-garha-title">Garha-Mandla Gondwana 52 Garhs Administrative and Defense Architecture</title>
  <desc id="svg-garha-desc">Architectural flowchart detailing Sangram Shah and Rani Durgavati's 52 Garh territorial organization, Chaurasi village clusters, and hydraulic statecraft.</desc>
  <style>
    .gm-title { font: bold 20px 'Palatino Linotype', serif; fill: #1e293b; }
    .gm-sub { font: italic 12px Georgia, serif; fill: #475569; }
    .gm-card { rx: 8px; stroke-width: 1.5px; }
    .gm-hdr { font: bold 13px 'Trebuchet MS', sans-serif; text-anchor: middle; }
    .gm-lbl { font: bold 11px sans-serif; fill: #1e3a8a; }
    .gm-txt { font: 11px sans-serif; fill: #334155; }
    .gm-bullet { font: bold 12px sans-serif; fill: #991b1b; }
  </style>

  <rect width="1000" height="620" fill="#f8fafc"/>
  <rect x="30" y="15" width="940" height="50" rx="8" fill="#fef3c7" stroke="#f59e0b"/>
  <text x="500" y="38" class="gm-title" text-anchor="middle">GARHA-MANDLA GOND KINGDOM: 52 GARHS ADMINISTRATIVE ARCHITECTURE</text>
  <text x="500" y="54" class="gm-sub" text-anchor="middle">Sovereign Consolidation under Raja Sangram Shah and Rani Durgavati (15th-16th Century CE)</text>

  <!-- Central Apex: Chauragarh & Singorgarh -->
  <g transform="translate(300, 80)">
    <rect width="400" height="95" fill="#fef2f2" stroke="#dc2626" class="gm-card"/>
    <text x="200" y="24" class="gm-hdr" fill="#991b1b">ROYAL SEATS: SINGORGARH &amp; CHAURAGARH</text>
    <text x="20" y="46" class="gm-lbl">Monarch &amp; Prime Minister:</text>
    <text x="20" y="63" class="gm-txt">Rani Durgavati (Regent for Vir Narayan) with PM Adhar Kayastha</text>
    <text x="20" y="80" class="gm-txt">Imperial Treasury, armory, and elephant stables located at Chauragarh</text>
  </g>

  <!-- Connectors -->
  <line x1="500" y1="175" x2="500" y2="210" stroke="#dc2626" stroke-width="2"/>
  <line x1="200" y1="210" x2="800" y2="210" stroke="#dc2626" stroke-width="2"/>
  <line x1="200" y1="210" x2="200" y2="230" stroke="#dc2626" stroke-width="2"/>
  <line x1="500" y1="210" x2="500" y2="230" stroke="#dc2626" stroke-width="2"/>
  <line x1="800" y1="210" x2="800" y2="230" stroke="#dc2626" stroke-width="2"/>

  <!-- Column 1: 52 Garhs Defensive Mesh -->
  <g transform="translate(50, 230)">
    <rect width="280" height="230" fill="#ffffff" stroke="#2563eb" class="gm-card"/>
    <rect width="280" height="32" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1"/>
    <text x="140" y="21" class="gm-hdr" fill="#1d4ed8">52 GARHS DEFENSIVE MESH</text>
    <text x="15" y="55" class="gm-lbl">Territorial Fortresses:</text>
    <text x="15" y="73" class="gm-txt">Garha, Mandla, Singorgarh, Damoh,</text>
    <text x="15" y="90" class="gm-txt">Rahatgarh, Deori, Chauragarh, Kurwai</text>
    <text x="15" y="112" class="gm-lbl">Governing Officer:</text>
    <text x="15" y="130" class="gm-txt">Garhpati (Hereditary Tribal Chieftain)</text>
    <text x="15" y="152" class="gm-lbl">Military Obligation:</text>
    <text x="15" y="170" class="gm-txt">Supplied Gond tribal archers, matchlock</text>
    <text x="15" y="187" class="gm-txt">infantry, and cavalry during warfare</text>
    <text x="15" y="210" class="gm-txt">Autonomous local justice in tribal affairs</text>
  </g>

  <!-- Column 2: Rural Revenue (Barhot & Dadri) -->
  <g transform="translate(360, 230)">
    <rect width="280" height="230" fill="#ffffff" stroke="#059669" class="gm-card"/>
    <rect width="280" height="32" rx="8" fill="#ecfdf5" stroke="#059669" stroke-width="1"/>
    <text x="140" y="21" class="gm-hdr" fill="#047857">BARHOT &amp; DADRI REVENUE UNITS</text>
    <text x="15" y="55" class="gm-lbl">Sub-Garh Groupings:</text>
    <text x="15" y="73" class="gm-txt">Barhot: Administrative circle of 84 villages</text>
    <text x="15" y="90" class="gm-txt">(Chaurasi system inherited from Rajputs)</text>
    <text x="15" y="112" class="gm-lbl">Lower Subdivision:</text>
    <text x="15" y="130" class="gm-txt">Dadri: Sub-circle of 12 villages</text>
    <text x="15" y="147" class="gm-txt">(Barahgavali local council)</text>
    <text x="15" y="169" class="gm-lbl">Fiscal Extraction:</text>
    <text x="15" y="187" class="gm-txt">Grain tax assessed per plough; timber</text>
    <text x="15" y="204" class="gm-txt">tolls; wild elephant capture royalties</text>
  </g>

  <!-- Column 3: Hydraulic Engineering & Talabs -->
  <g transform="translate(670, 230)">
    <rect width="280" height="230" fill="#ffffff" stroke="#7c3aed" class="gm-card"/>
    <rect width="280" height="32" rx="8" fill="#f5f3ff" stroke="#7c3aed" stroke-width="1"/>
    <text x="140" y="21" class="gm-hdr" fill="#6d28d9">HYDRAULIC PUBLIC WORKS</text>
    <text x="15" y="55" class="gm-lbl">Ranital Reservoir:</text>
    <text x="15" y="73" class="gm-txt">Constructed by Rani Durgavati for water</text>
    <text x="15" y="90" class="gm-txt">security in central Garha</text>
    <text x="15" y="112" class="gm-lbl">Cherital &amp; Adhartal:</text>
    <text x="15" y="130" class="gm-txt">Cherital built for maidservant; Adhartal</text>
    <text x="15" y="147" class="gm-txt">named after minister Adhar Kayastha</text>
    <text x="15" y="169" class="gm-lbl">Agricultural Multiplier:</text>
    <text x="15" y="187" class="gm-txt">Interconnected tanks raised water tables,</text>
    <text x="15" y="204" class="gm-txt">ensuring famine resilience across Narmada</text>
  </g>

  <!-- Bottom Synthesis Banner -->
  <rect x="50" y="480" width="900" height="115" rx="8" fill="#f1f5f9" stroke="#cbd5e1"/>
  <text x="70" y="505" class="gm-lbl">EXAM FOCUS: 1564 CE MUGHAL INVASION OF GONDWANA (BATTLE OF DAMOH &amp; NARRAI NALA)</text>
  <text x="70" y="525" class="gm-txt">1. Asaf Khan, Mughal Subahdar of Kara-Manikpur, attacked Garha on Akbar's expansionist directive.</text>
  <text x="70" y="543" class="gm-txt">2. Durgavati deployed her war elephants (notably Sarman) and defeated the initial Mughal vanguard at Damoh.</text>
  <text x="70" y="561" class="gm-txt">3. In the narrow Narrai Nala pass, flooded mountain streams blocked retreat; wounded by arrows, she chose martyrdom (Jauhar/self-sacrifice).</text>
  <text x="70" y="579" class="gm-txt">4. Samadhi located at Barela near Jabalpur; celebrated as an icon of indigenous tribal sovereignty and statecraft.</text>
</svg>
```

---

## SECTION 14: BUNDELA & ORCHHA ARCHITECTURE-INSTITUTIONAL SPECIFICATION

### 14.1 Institutional Dynastic Profile: Rudra Pratap to Chhatrasal
The Bundela Rajputs founded the Orchha principality along the Betwa River in 1531 under Raja Rudra Pratap Singh. Under Bir Singh Ju Deo (1605-1627), close alliance with Mughal Emperor Jahangir brought enormous imperial wealth to Orchha, transforming it into an architectural and administrative marvel. Later, Maharaja Chhatrasal established independent Bundela rule across Panna, assisted by the blessings of Saint Prannath and tactical alliance with Chhatrapati Shivaji.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620" width="1000" height="620" role="img" aria-labelledby="svg-bundela-title svg-bundela-desc">
  <title id="svg-bundela-title">Orchha Bundela Dynastic and Architectural Matrix</title>
  <desc id="svg-bundela-desc">Flowchart and structural matrix of Orchha Bundela rulers, fortified monuments, Betwa river defense, and Chhatrasal's Panna kingdom.</desc>
  <style>
    .bun-title { font: bold 20px 'Palatino Linotype', serif; fill: #1e293b; }
    .bun-sub { font: italic 12px Georgia, serif; fill: #475569; }
    .bun-card { rx: 8px; stroke-width: 1.5px; }
    .bun-hdr { font: bold 13px 'Trebuchet MS', sans-serif; text-anchor: middle; }
    .bun-lbl { font: bold 11px sans-serif; fill: #b45309; }
    .bun-txt { font: 11px sans-serif; fill: #334155; }
  </style>

  <rect width="1000" height="620" fill="#f8fafc"/>
  <rect x="30" y="15" width="940" height="50" rx="8" fill="#ffedd5" stroke="#f97316"/>
  <text x="500" y="38" class="bun-title" text-anchor="middle">BUNDELA DYNASTY OF ORCHHA &amp; PANNA: INSTITUTIONAL &amp; ARCHITECTURAL MATRIX</text>
  <text x="500" y="54" class="bun-sub" text-anchor="middle">Sovereignty along Betwa and Ken Valleys: Fortifications, Temples, and Anti-Mughal Resistance</text>

  <!-- Stage 1: Rudra Pratap -->
  <g transform="translate(40, 80)">
    <rect width="280" height="150" fill="#ffffff" stroke="#ea580c" class="gm-card"/>
    <rect width="280" height="30" rx="8" fill="#fff7ed" stroke="#ea580c" stroke-width="1"/>
    <text x="140" y="20" class="bun-hdr" fill="#c2410c">FOUNDATION: RUDRA PRATAP (1531)</text>
    <text x="15" y="50" class="bun-lbl">Capital Shift:</text>
    <text x="15" y="66" class="bun-txt">Shifted capital from Garhkundar to Orchha</text>
    <text x="15" y="82" class="bun-txt">Strategic island formed by Betwa River loops</text>
    <text x="15" y="102" class="bun-lbl">Geographical Fortress:</text>
    <text x="15" y="118" class="bun-txt">Dense thorny ravines and deep rocky waters</text>
    <text x="15" y="134" class="bun-txt">formed impenetrable natural defense barrier</text>
  </g>

  <!-- Stage 2: Bir Singh Ju Deo -->
  <g transform="translate(360, 80)">
    <rect width="280" height="150" fill="#ffffff" stroke="#2563eb" class="gm-card"/>
    <rect width="280" height="30" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="1"/>
    <text x="140" y="20" class="bun-hdr" fill="#1d4ed8">GOLDEN AGE: BIR SINGH JU DEO (1605-27)</text>
    <text x="15" y="50" class="bun-lbl">Imperial Connection:</text>
    <text x="15" y="66" class="bun-txt">Assassinated Abul Fazl at Antri (1602)</text>
    <text x="15" y="82" class="bun-txt">Patronized by Jahangir; 5,000 Mansab</text>
    <text x="15" y="102" class="bun-lbl">Master Builder:</text>
    <text x="15" y="118" class="bun-txt">Built Jahangir Mahal, Chaturbhuj Temple,</text>
    <text x="15" y="134" class="bun-txt">Jhansi Fort, Datia Palace (Govind Mahal)</text>
  </g>

  <!-- Stage 3: Chhatrasal -->
  <g transform="translate(680, 80)">
    <rect width="280" height="150" fill="#ffffff" stroke="#16a34a" class="gm-card"/>
    <rect width="280" height="30" rx="8" fill="#f0fdf4" stroke="#16a34a" stroke-width="1"/>
    <text x="140" y="20" class="bun-hdr" fill="#15803d">LIBERATION: CHHATRASAL (1649-1731)</text>
    <text x="15" y="50" class="bun-lbl">Panna Kingdom:</text>
    <text x="15" y="66" class="bun-txt">Known as Bundelkhand Kesari; rebelled</text>
    <text x="15" y="82" class="bun-txt">against Aurangzeb's religious orthodoxy</text>
    <text x="15" y="102" class="bun-lbl">Alliance with Peshwa Baji Rao I:</text>
    <text x="15" y="118" class="bun-txt">Defeated Muhammad Khan Bangash (1729);</text>
    <text x="15" y="134" class="bun-txt">bequeathed 1/3 kingdom to Baji Rao I</text>
  </g>

  <!-- Architectural Showcase Grid -->
  <g transform="translate(40, 250)">
    <rect width="920" height="230" fill="#ffffff" stroke="#64748b" class="gm-card"/>
    <rect width="920" height="32" rx="8" fill="#f1f5f9" stroke="#64748b" stroke-width="1"/>
    <text x="460" y="22" class="bun-hdr" fill="#334155">FOUR ARCHITECTURAL MASTERPIECES OF ORCHHA (MPPSC 5-MARKER FOCUS)</text>

    <!-- Monument 1: Jahangir Mahal -->
    <g transform="translate(20, 45)">
      <rect width="205" height="165" fill="#fafafa" stroke="#e2e8f0" rx="6"/>
      <text x="102" y="22" class="bun-lbl" text-anchor="middle">JAHANGIR MAHAL</text>
      <text x="10" y="42" class="bun-txt">Built: 1610 CE by Bir Singh</text>
      <text x="10" y="58" class="bun-txt">Built to welcome Emperor Jahangir</text>
      <text x="10" y="74" class="bun-txt">for a single-night state visit</text>
      <text x="10" y="94" class="bun-lbl">Architecture:</text>
      <text x="10" y="110" class="bun-txt">Synthesis of Rajput and Mughal styles;</text>
      <text x="10" y="126" class="bun-txt">236 rooms around courtyard; stone</text>
      <text x="10" y="142" class="bun-txt">jaali screens and chhatris</text>
    </g>

    <!-- Monument 2: Ram Raja Temple -->
    <g transform="translate(245, 45)">
      <rect width="205" height="165" fill="#fafafa" stroke="#e2e8f0" rx="6"/>
      <text x="102" y="22" class="bun-lbl" text-anchor="middle">RAM RAJA TEMPLE</text>
      <text x="10" y="42" class="bun-txt">Unique: Only temple in India where</text>
      <text x="10" y="58" class="bun-txt">Lord Rama is worshipped as a King</text>
      <text x="10" y="74" class="bun-txt">Receives formal police gun salute</text>
      <text x="10" y="94" class="bun-lbl">Origin Story:</text>
      <text x="10" y="110" class="bun-txt">Rani Ganesh Kunwar brought idol</text>
      <text x="10" y="126" class="bun-txt">from Ayodhya; idol refused to move</text>
      <text x="10" y="142" class="bun-txt">from royal palace kitchen</text>
    </g>

    <!-- Monument 3: Chaturbhuj Temple -->
    <g transform="translate(470, 45)">
      <rect width="205" height="165" fill="#fafafa" stroke="#e2e8f0" rx="6"/>
      <text x="102" y="22" class="bun-lbl" text-anchor="middle">CHATURBHUJ TEMPLE</text>
      <text x="10" y="42" class="bun-txt">Patron: Madhukar Shah &amp; Bir Singh</text>
      <text x="10" y="58" class="bun-txt">Massive cruciform cross plan</text>
      <text x="10" y="74" class="bun-txt">Towering cathedral-like spire</text>
      <text x="10" y="94" class="bun-lbl">Features:</text>
      <text x="10" y="110" class="bun-txt">Originally built for Rama idol;</text>
      <text x="10" y="126" class="bun-txt">now houses Radha-Krishna;</text>
      <text x="10" y="142" class="bun-txt">tallest multi-story vimana in MP</text>
    </g>

    <!-- Monument 4: Orchha Chhatris -->
    <g transform="translate(695, 45)">
      <rect width="205" height="165" fill="#fafafa" stroke="#e2e8f0" rx="6"/>
      <text x="102" y="22" class="bun-lbl" text-anchor="middle">BETWA CENOTAPHS (CHHATRIS)</text>
      <text x="10" y="42" class="bun-txt">14 royal cenotaphs built along</text>
      <text x="10" y="58" class="bun-txt">Kanchan Ghat of River Betwa</text>
      <text x="10" y="74" class="bun-txt">Memorials of Bundela sovereigns</text>
      <text x="10" y="94" class="bun-lbl">Panchayatana Style:</text>
      <text x="10" y="110" class="bun-txt">Elevated plinths, shikharas,</text>
      <text x="10" y="126" class="bun-txt">and domes combining temple</text>
      <text x="10" y="142" class="bun-txt">and tomb architectural elements</text>
    </g>
  </g>

  <!-- Bottom Synthesis Banner -->
  <rect x="40" y="500" width="920" height="95" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="60" y="525" class="bun-lbl">EXAM PITFALL &amp; FACT MATRIX:</text>
  <text x="60" y="545" class="bun-txt">1. Hardaul's Baithak: Prince Hardaul (brother of Jhujhar Singh) poisoned falsely; revered today across Bundelkhand as a folk deity protecting weddings.</text>
  <text x="60" y="565" class="bun-txt">2. Treaty of 1729: Baji Rao I received Kalpi, Sagar, Jhansi, and Sironj from Chhatrasal, creating the Maratha foothold across Central India.</text>
  <text x="60" y="585" class="bun-txt">3. Orchha UNESCO Status: Orchha fort complex included in UNESCO World Heritage Tentative List (2019) under cultural heritage criteria.</text>
</svg>
```

---

## SECTION 15: SCINDIA LASKHAR & MODERNIZED GWALIOR MILITARY ADMINISTRATION

### 15.1 Institutional Innovation: The Europeanized Kampoos of Mahadji Scindia
Mahadji Scindia (1761-1794) transformed the Maratha state following the Third Battle of Panipat (1761). Recognizing the supremacy of disciplined fire-drills and coordinated field artillery over traditional Maratha predatory cavalry warfare, Mahadji hired the Savoyard adventurer General Benoit de Boigne in 1784 to raise and train modernized regular infantry brigades known as "Kamous" or "Campoos".

#### Structural Pillars of the Scindia Military State:
1. **Lashkar (The Camp City)**: Founded by Daulat Rao Scindia in 1810 at the base of Gwalior Fort as a mobile military cantonment (*Lashkar* = Military camp), which evolved into the modern commercial metropolis of Gwalior.
2. **De Boigne's Regular Brigades**:
   - Each brigade comprised 10 battalions of 750 bayonets each.
   - Attached with 50 pieces of heavy and field artillery.
   - Recruited Avadhi Rajputs, Rohillas, and Marathas, officered by French, Savoyard, and Scottish mercenaries.
3. **Gun Foundry of Agra and Gwalior**: Mahadji established state-run cannon foundries and ordnance depots, ending reliance on captured European weaponry.
4. **Regent of Delhi**: Mahadji secured the titles of *Vakil-i-Mutlaq* (Plenipotentiary Regent of the Mughal Empire) and *Amir-ul-Umara* from Mughal Emperor Shah Alam II in 1784, subordinating imperial North India to Gwalior authority.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 620" width="1000" height="620" role="img" aria-labelledby="svg-scindia-title svg-scindia-desc">
  <title id="svg-scindia-title">Scindia Lashkar and Modernized Military Administration Architecture</title>
  <desc id="svg-scindia-desc">Flowchart and structural diagram detailing Mahadji Scindia's regular brigades, Benoit de Boigne's artillery, Lashkar military city, and Gwalior statecraft.</desc>
  <style>
    .sci-title { font: bold 20px 'Palatino Linotype', serif; fill: #1e293b; }
    .sci-sub { font: italic 12px Georgia, serif; fill: #475569; }
    .sci-card { rx: 8px; stroke-width: 1.5px; }
    .sci-hdr { font: bold 13px 'Trebuchet MS', sans-serif; text-anchor: middle; }
    .sci-lbl { font: bold 11px sans-serif; fill: #1e3a8a; }
    .sci-txt { font: 11px sans-serif; fill: #334155; }
  </style>

  <rect width="1000" height="620" fill="#f8fafc"/>
  <rect x="30" y="15" width="940" height="50" rx="8" fill="#dbeafe" stroke="#3b82f6"/>
  <text x="500" y="38" class="sci-title" text-anchor="middle">SCINDIA OF GWALIOR: LASHKAR &amp; WESTERNIZED MILITARY STATECRAFT</text>
  <text x="500" y="54" class="sci-sub" text-anchor="middle">Mahadji Scindia, General Benoit de Boigne, and the Regular Armed Brigades (1761-1818 CE)</text>

  <!-- Apex: Mahadji Scindia -->
  <g transform="translate(300, 80)">
    <rect width="400" height="90" fill="#eff6ff" stroke="#2563eb" class="sci-card"/>
    <text x="200" y="24" class="sci-hdr" fill="#1e40af">MAHADJI SCINDIA &amp; VAKIL-I-MUTLAQ TITLE</text>
    <text x="20" y="46" class="sci-lbl">Imperial Hegemony:</text>
    <text x="20" y="62" class="sci-txt">Restored Shah Alam II to Delhi throne (1771); acquired Vakil-i-Mutlaq</text>
    <text x="20" y="78" class="sci-txt">Transformed Gwalior from Maratha sardarship to paramount Indian power</text>
  </g>

  <!-- Connectors -->
  <line x1="500" y1="170" x2="500" y2="200" stroke="#2563eb" stroke-width="2"/>
  <line x1="180" y1="200" x2="820" y2="200" stroke="#2563eb" stroke-width="2"/>
  <line x1="180" y1="200" x2="180" y2="225" stroke="#2563eb" stroke-width="2"/>
  <line x1="500" y1="200" x2="500" y2="225" stroke="#2563eb" stroke-width="2"/>
  <line x1="820" y1="200" x2="820" y2="225" stroke="#2563eb" stroke-width="2"/>

  <!-- Column 1: Benoit de Boigne Brigades -->
  <g transform="translate(40, 225)">
    <rect width="280" height="245" fill="#ffffff" stroke="#047857" class="sci-card"/>
    <rect width="280" height="32" rx="8" fill="#f0fdf4" stroke="#047857" stroke-width="1"/>
    <text x="140" y="21" class="sci-hdr" fill="#065f46">DE BOIGNE'S REGULAR KAMPOOS</text>
    <text x="15" y="55" class="sci-lbl">Brigade Organization:</text>
    <text x="15" y="72" class="sci-txt">3 Regular Brigades (Campoos) of</text>
    <text x="15" y="89" class="sci-txt">10,000 disciplined troops each</text>
    <text x="15" y="110" class="sci-lbl">Tactical Training:</text>
    <text x="15" y="127" class="sci-txt">European infantry square formation;</text>
    <text x="15" y="144" class="sci-txt">rapid flintlock musket volleys</text>
    <text x="15" y="165" class="sci-lbl">Landmark Victories:</text>
    <text x="15" y="182" class="sci-txt">Battle of Patan (1790) &amp; Merta (1790)</text>
    <text x="15" y="199" class="sci-txt">crushed Rajput cavalry coalitions</text>
    <text x="15" y="222" class="sci-txt">Battle of Lakheri (1793) over Holkar</text>
  </g>

  <!-- Column 2: Ordnance & Gun Foundry -->
  <g transform="translate(360, 225)">
    <rect width="280" height="245" fill="#ffffff" stroke="#b91c1c" class="sci-card"/>
    <rect width="280" height="32" rx="8" fill="#fef2f2" stroke="#b91c1c" stroke-width="1"/>
    <text x="140" y="21" class="sci-hdr" fill="#991b1b">ORDNANCE, ARTILLERY &amp; ARSENALS</text>
    <text x="15" y="55" class="sci-lbl">Agra &amp; Gwalior Foundries:</text>
    <text x="15" y="72" class="sci-txt">Supervised by Pierre Cuillier-Perron</text>
    <text x="15" y="89" class="sci-txt">and European metal casters</text>
    <text x="15" y="110" class="sci-lbl">Artillery Ratio:</text>
    <text x="15" y="127" class="sci-txt">50 bronze and iron guns per brigade;</text>
    <text x="15" y="144" class="sci-txt">standardized calibres and ammunition</text>
    <text x="15" y="165" class="sci-lbl">Technological Parity:</text>
    <text x="15" y="182" class="sci-txt">Scindia artillery surpassed British EIC</text>
    <text x="15" y="199" class="sci-txt">field pieces at Battle of Assaye (1803)</text>
    <text x="15" y="222" class="sci-txt">as attested by Arthur Wellesley</text>
  </g>

  <!-- Column 3: Lashkar City Evolution -->
  <g transform="translate(680, 225)">
    <rect width="280" height="245" fill="#ffffff" stroke="#7c3aed" class="sci-card"/>
    <rect width="280" height="32" rx="8" fill="#f5f3ff" stroke="#7c3aed" stroke-width="1"/>
    <text x="140" y="21" class="sci-hdr" fill="#6d28d9">LASHKAR: CANTONMENT TO CITY</text>
    <text x="15" y="55" class="sci-lbl">Daulat Rao Scindia (1810):</text>
    <text x="15" y="72" class="sci-txt">Pitched permanent military camp</text>
    <text x="15" y="89" class="sci-txt">south of Gwalior Fort (Lashkar)</text>
    <text x="15" y="110" class="sci-lbl">Urban Transformation:</text>
    <text x="15" y="127" class="sci-txt">Evolved from tented garrison into</text>
    <text x="15" y="144" class="sci-txt">grand city with Jayaji Chowk bazaar</text>
    <text x="15" y="165" class="sci-lbl">Jai Vilas Palace (1874):</text>
    <text x="15" y="182" class="sci-txt">Built by Jayajirao Scindia; designed</text>
    <text x="15" y="199" class="sci-txt">by Sir Michael Filose; Tuscan, Italian</text>
    <text x="15" y="222" class="sci-txt">and Corinthian neo-classical order</text>
  </g>

  <!-- Bottom Synthesis Banner -->
  <rect x="40" y="490" width="920" height="105" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="60" y="515" class="sci-lbl">EXAM STRATEGY MATRIX (MPPSC MAINS 5 &amp; 11 MARKER):</text>
  <text x="60" y="535" class="sci-txt">1. Jaidad vs Saranjam: Mahadji funded Kampoos through Jaidad (exclusive land revenue tracts in Doab) avoiding reliance on feudal Pune Peshwa treasuries.</text>
  <text x="60" y="555" class="sci-txt">2. Fatal Flaw: European mercenary officers abandoned Scindia during the Second Anglo-Maratha War (1803) under Lord Lake's proclamation, crippling command hierarchy.</text>
  <text x="60" y="575" class="sci-txt">3. 1857 Stance: Jayajirao Scindia remained loyal to the British, while his Gwalior Contingent troops rebelled and joined Rani Lakshmibai and Tantia Tope.</text>
</svg>
```

---

## SECTION 16: ANCIENT & MEDIEVAL HYDRAULIC STATECRAFT MATRIX

### 16.1 Comparative Matrix: Sudarshana to Bundelkhand Talabs
Hydraulic statecraft was fundamental to sovereignty, agrarian taxation, and legitimacy in ancient and medieval India. The following matrix contrasts six canonical irrigation works frequently tested in MPPSC and State PSC examinations.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 640" width="1100" height="640" role="img" aria-labelledby="svg-hydro-title svg-hydro-desc">
  <title id="svg-hydro-title">Ancient and Medieval Hydraulic Statecraft Comparative Matrix</title>
  <desc id="svg-hydro-desc">Comparative matrix of Sudarshana Lake, Grand Anicut, Kakatiya tank cascades, Firuz Tughlaq canals, and Chandela-Bundela talabs.</desc>
  <style>
    .hyd-title { font: bold 20px 'Palatino Linotype', serif; fill: #0f172a; }
    .hyd-sub { font: italic 12px Georgia, serif; fill: #475569; }
    .hyd-col-hdr { font: bold 12px 'Trebuchet MS', sans-serif; fill: #ffffff; text-anchor: middle; }
    .hyd-row-hdr { font: bold 12px 'Trebuchet MS', sans-serif; fill: #0f172a; }
    .hyd-txt { font: 11px sans-serif; fill: #334155; }
    .hyd-txt-bold { font: bold 11px sans-serif; fill: #1e3a8a; }
  </style>

  <rect width="1100" height="640" fill="#f8fafc"/>
  <rect x="25" y="15" width="1050" height="50" rx="8" fill="#e0f2fe" stroke="#38bdf8"/>
  <text x="550" y="38" class="hyd-title" text-anchor="middle">SUB-CONTINENTAL HYDRAULIC STATECRAFT &amp; WATER HARVESTING MATRIX</text>
  <text x="550" y="54" class="hyd-sub" text-anchor="middle">Sovereign Irrigation Infrastructure: Agrarian Expansion, Drought Proofing, and Epigraphic Records</text>

  <!-- Header -->
  <g transform="translate(35, 80)">
    <rect x="0" y="0" width="180" height="36" rx="5" fill="#0369a1"/>
    <text x="90" y="23" class="hyd-col-hdr">PROJECT &amp; REGION</text>

    <rect x="190" y="0" width="160" height="36" rx="5" fill="#0284c7"/>
    <text x="270" y="23" class="hyd-col-hdr">BUILDER &amp; ERA</text>

    <rect x="360" y="0" width="220" height="36" rx="5" fill="#0284c7"/>
    <text x="470" y="23" class="hyd-col-hdr">ENGINEERING MECHANISM</text>

    <rect x="590" y="0" width="230" height="36" rx="5" fill="#0284c7"/>
    <text x="705" y="23" class="hyd-col-hdr">EPIGRAPHIC / TEXTUAL PROOF</text>

    <rect x="830" y="0" width="200" height="36" rx="5" fill="#0369a1"/>
    <text x="930" y="23" class="hyd-col-hdr">EXAM SIGNIFICANCE</text>
  </g>

  <!-- Row 1: Sudarshana Lake -->
  <g transform="translate(35, 126)">
    <rect x="0" y="0" width="180" height="85" fill="#f0f9ff" stroke="#bae6fd" rx="4"/>
    <text x="12" y="24" class="hyd-txt-bold">SUDARSHANA LAKE</text>
    <text x="12" y="42" class="hyd-txt">Girnar (Junagadh),</text>
    <text x="12" y="58" class="hyd-txt">Kathiawar, Gujarat</text>
    <text x="12" y="74" class="hyd-txt">Longevity: 800 years</text>

    <rect x="190" y="0" width="160" height="85" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="198" y="22" class="hyd-txt-bold">1. Chandragupta Maurya</text>
    <text x="198" y="38" class="hyd-txt">(Pushyagupta Vaishya)</text>
    <text x="198" y="54" class="hyd-txt-bold">2. Ashoka (Tushaspha)</text>
    <text x="198" y="70" class="hyd-txt-bold">3. Rudradaman I (Suvisakha)</text>

    <rect x="360" y="0" width="220" height="85" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="368" y="22" class="hyd-txt">Earthen embankment dam built</text>
    <text x="368" y="38" class="hyd-txt">across Suvarnasikata &amp; Palasini</text>
    <text x="368" y="54" class="hyd-txt">rivers; canal sluices added by</text>
    <text x="368" y="70" class="hyd-txt">Tushaspha; breached &amp; rebuilt.</text>

    <rect x="590" y="0" width="230" height="85" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="598" y="22" class="hyd-txt-bold">Junagadh Rock Inscription of</text>
    <text x="598" y="38" class="hyd-txt-bold">Rudradaman (150 CE)</text>
    <text x="598" y="54" class="hyd-txt">First major chaste Sanskrit epigraph;</text>
    <text x="598" y="70" class="hyd-txt">Skandagupta Junagadh Record (456 CE).</text>

    <rect x="830" y="0" width="200" height="85" fill="#f0f9ff" stroke="#bae6fd" rx="4"/>
    <text x="838" y="22" class="hyd-txt">Rudradaman rebuilt dam</text>
    <text x="838" y="38" class="hyd-txt-bold">without taxing subjects</text>
    <text x="838" y="54" class="hyd-txt">(Apravartita Vishti - no forced</text>
    <text x="838" y="70" class="hyd-txt">labor) from personal purse.</text>
  </g>

  <!-- Row 2: Grand Anicut -->
  <g transform="translate(35, 221)">
    <rect x="0" y="0" width="180" height="75" fill="#f0f9ff" stroke="#bae6fd" rx="4"/>
    <text x="12" y="24" class="hyd-txt-bold">KALLANAI (GRAND ANICUT)</text>
    <text x="12" y="42" class="hyd-txt">Kaveri Delta, Tamil Nadu</text>
    <text x="12" y="60" class="hyd-txt">Oldest operational dam</text>

    <rect x="190" y="0" width="160" height="75" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="198" y="25" class="hyd-txt-bold">Karikala Chola</text>
    <text x="198" y="45" class="hyd-txt">Early Chola King</text>
    <text x="198" y="62" class="hyd-txt">c. 2nd Century CE</text>

    <rect x="360" y="0" width="220" height="75" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="368" y="22" class="hyd-txt">Unhewn stone barrage built across</text>
    <text x="368" y="38" class="hyd-txt">Kaveri to divert floodwaters</text>
    <text x="368" y="54" class="hyd-txt">into Kollidam (Coleroon) for</text>
    <text x="368" y="70" class="hyd-txt">paddy delta irrigation.</text>

    <rect x="590" y="0" width="230" height="75" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="598" y="25" class="hyd-txt-bold">Sangam Literature:</text>
    <text x="598" y="45" class="hyd-txt">Pattinappalai &amp; Porunarattruppadai;</text>
    <text x="598" y="62" class="hyd-txt">later Chola epigraphs.</text>

    <rect x="830" y="0" width="200" height="75" fill="#f0f9ff" stroke="#bae6fd" rx="4"/>
    <text x="838" y="25" class="hyd-txt">Turned Thanjavur into the</text>
    <text x="838" y="45" class="hyd-txt">"Rice Bowl of South India";</text>
    <text x="838" y="62" class="hyd-txt">Sir Arthur Cotton remodeled in 1800s.</text>
  </g>

  <!-- Row 3: Firuz Tughlaq Canals -->
  <g transform="translate(35, 306)">
    <rect x="0" y="0" width="180" height="85" fill="#f0f9ff" stroke="#bae6fd" rx="4"/>
    <text x="12" y="24" class="hyd-txt-bold">DELHI SULTANATE CANALS</text>
    <text x="12" y="42" class="hyd-txt">Yamuna, Sutlej &amp; Ghaggar</text>
    <text x="12" y="58" class="hyd-txt">Hisar-Firoza agricultural</text>
    <text x="12" y="74" class="hyd-txt">oasis expansion</text>

    <rect x="190" y="0" width="160" height="85" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="198" y="24" class="hyd-txt-bold">Firuz Shah Tughlaq</text>
    <text x="198" y="44" class="hyd-txt">(r. 1351-1388 CE)</text>
    <text x="198" y="62" class="hyd-txt">First state-funded canal</text>
    <text x="198" y="78" class="hyd-txt">network builder in North India</text>

    <rect x="360" y="0" width="220" height="85" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="368" y="22" class="hyd-txt">Excavated 5 major canals:</text>
    <text x="368" y="38" class="hyd-txt">1. Yamuna to Hisar (Rajivwah)</text>
    <text x="368" y="54" class="hyd-txt">2. Sutlej to Ghaggar (Ulughkhani)</text>
    <text x="368" y="70" class="hyd-txt">Supplied water to newly founded towns.</text>

    <rect x="590" y="0" width="230" height="85" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="598" y="24" class="hyd-txt-bold">Tarikh-i-Firuz Shahi</text>
    <text x="598" y="44" class="hyd-txt">(Ziauddin Barani &amp; Shams-i</text>
    <text x="598" y="62" class="hyd-txt">Siraj Afif); Fatuhat-i-Firuz</text>
    <text x="598" y="78" class="hyd-txt">Shahi (Autobiography).</text>

    <rect x="830" y="0" width="200" height="85" fill="#f0f9ff" stroke="#bae6fd" rx="4"/>
    <text x="838" y="24" class="hyd-txt-bold">Haqq-i-Sharb (Water Tax):</text>
    <text x="838" y="44" class="hyd-txt">Firuz levied 10% tax on crop</text>
    <text x="838" y="62" class="hyd-txt">yield for canal water use with</text>
    <text x="838" y="78" class="hyd-txt">sanction of Ulema council.</text>
  </g>

  <!-- Row 4: Chandela & Bundela Talabs -->
  <g transform="translate(35, 401)">
    <rect x="0" y="0" width="180" height="85" fill="#f0f9ff" stroke="#bae6fd" rx="4"/>
    <text x="12" y="24" class="hyd-txt-bold">BUNDELKHAND TANK CASCADE</text>
    <text x="12" y="42" class="hyd-txt">Mahoba, Khajuraho,</text>
    <text x="12" y="58" class="hyd-txt">Tikamgarh, Chhatarpur</text>
    <text x="12" y="74" class="hyd-txt">Central India granary</text>

    <rect x="190" y="0" width="160" height="85" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="198" y="22" class="hyd-txt-bold">Chandela Dynasty</text>
    <text x="198" y="38" class="hyd-txt">(Rahila, Kirat, Madanavarman)</text>
    <text x="198" y="54" class="hyd-txt">Later expanded by</text>
    <text x="198" y="70" class="hyd-txt-bold">Bundela Rulers (16th-18th c.)</text>

    <rect x="360" y="0" width="220" height="85" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="368" y="22" class="hyd-txt">Gravity-flow tank cascades:</text>
    <text x="368" y="38" class="hyd-txt">Rahilya Sagar, Kirat Sagar,</text>
    <text x="368" y="54" class="hyd-txt">Madan Sagar, Kalyan Sagar;</text>
    <text x="368" y="70" class="hyd-txt">Granite masonry overflow weirs.</text>

    <rect x="590" y="0" width="230" height="85" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="598" y="24" class="hyd-txt-bold">Prabodhachandrodaya of</text>
    <text x="598" y="44" class="hyd-txt">Krishna Mishra; Chandela copper</text>
    <text x="598" y="62" class="hyd-txt">plates of Mahoba and Nanyaura;</text>
    <text x="598" y="78" class="hyd-txt">Ibn Battuta's travelogue (1335).</text>

    <rect x="830" y="0" width="200" height="85" fill="#f0f9ff" stroke="#bae6fd" rx="4"/>
    <text x="838" y="24" class="hyd-txt">Interconnected tanks recharge</text>
    <text x="838" y="44" class="hyd-txt">granitic aquifer; prevented</text>
    <text x="838" y="62" class="hyd-txt">famine in arid Bundelkhand;</text>
    <text x="838" y="78" class="hyd-txt">model for modern Amrit Sarovar.</text>
  </g>

  <!-- Row 5: Kakatiya Tank Cascades -->
  <g transform="translate(35, 496)">
    <rect x="0" y="0" width="180" height="85" fill="#f0f9ff" stroke="#bae6fd" rx="4"/>
    <text x="12" y="24" class="hyd-txt-bold">KAKATIYA CHERUVU SYSTEM</text>
    <text x="12" y="42" class="hyd-txt">Warangal, Telangana</text>
    <text x="12" y="58" class="hyd-txt">Ramappa &amp; Pakhal Lakes</text>
    <text x="12" y="74" class="hyd-txt">Semi-arid plateau transformation</text>

    <rect x="190" y="0" width="160" height="85" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="198" y="22" class="hyd-txt-bold">Kakatiya Rulers</text>
    <text x="198" y="38" class="hyd-txt">(Ganapati Deva, Rudrama Devi,</text>
    <text x="198" y="54" class="hyd-txt">Prataparudra II; Gen. Recherla</text>
    <text x="198" y="70" class="hyd-txt">Rudra - 12th-13th Century CE)</text>

    <rect x="360" y="0" width="220" height="85" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="368" y="22" class="hyd-txt">Chain of reservoirs (Cheruvus):</text>
    <text x="368" y="38" class="hyd-txt">Overflow from upstream tank feeds</text>
    <text x="368" y="54" class="hyd-txt">downstream lake via gravity contour;</text>
    <text x="368" y="70" class="hyd-txt">zero pump energy expenditure.</text>

    <rect x="590" y="0" width="230" height="85" fill="#ffffff" stroke="#e2e8f0" rx="4"/>
    <text x="598" y="24" class="hyd-txt-bold">Ramappa Temple Inscription</text>
    <text x="598" y="44" class="hyd-txt">(1213 CE); Motupalli Pillar</text>
    <text x="598" y="62" class="hyd-txt">Charter of Ganapati Deva;</text>
    <text x="598" y="78" class="hyd-txt">Pakhal inscription of Kundamba.</text>

    <rect x="830" y="0" width="200" height="85" fill="#f0f9ff" stroke="#bae6fd" rx="4"/>
    <text x="838" y="24" class="hyd-txt">Saptanga linkage: Tank construction</text>
    <text x="838" y="44" class="hyd-txt">viewed as sacred merit (Dharma);</text>
    <text x="838" y="62" class="hyd-txt">modern Mission Kakatiya restored</text>
    <text x="838" y="78" class="hyd-txt">this exact historical chain.</text>
  </g>

  <!-- Bottom Synthesis Banner -->
  <rect x="35" y="591" width="1030" height="38" rx="6" fill="#e2e8f0"/>
  <text x="50" y="614" class="hyd-txt-bold">MPPSC Mains Answer Key Theme:</text>
  <text x="260" y="614" class="hyd-txt">Hydraulic works united royal legitimacy, famine prevention, and state tax yields from Mauryas to Marathas.</text>
</svg>
```
'''

with open('prompts/visual-catalog/MASTER-KILO-IMPERIAL-ANATOMY-SVG-SPEC-1000LOC.md', 'r', encoding='utf-8') as f:
    orig = f.read()

# Verify no dashes in new_sections
assert '\u2014' not in new_sections, "Em-dash in new_sections"
assert '\u2013' not in new_sections, "En-dash in new_sections"

# Insert before Section 11 or append
if '## SECTION 11: VERIFICATION & AUDIT DIRECTIVE' in orig:
    idx = orig.find('## SECTION 11: VERIFICATION & AUDIT DIRECTIVE')
    updated = orig[:idx] + new_sections.strip() + '\n\n---\n\n' + orig[idx:]
else:
    updated = orig + '\n' + new_sections

assert '\u2014' not in updated, "Em-dash in updated"
assert '\u2013' not in updated, "En-dash in updated"

with open('prompts/visual-catalog/MASTER-KILO-IMPERIAL-ANATOMY-SVG-SPEC-1000LOC.md', 'w', encoding='utf-8') as f:
    f.write(updated)

line_count = len(updated.splitlines())
print(f"Successfully updated file! Total lines: {line_count}")

