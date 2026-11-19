# QUARANTINED SCRIPT - DO NOT EXECUTE
# This script has been retired and permanently blocked from execution
# or writing to any canonical book files.
raise RuntimeError("QUARANTINED: Execution blocked. This script is retired.")

import os
import xml.etree.ElementTree as ET

# Shared CSS styles from H01-H15
STYLE_BLOCK = """
<style>
body { font-family: "DejaVu Sans", Arial, Helvetica, sans-serif; color: #1F2937; line-height: 1.6; margin: 0; padding: 0; background: #FFFFFF; }
.container { max-width: 739px; margin: 0 auto; padding: 24px 16px; }
header { border-bottom: 3px solid #854D0E; padding-bottom: 16px; margin-bottom: 24px; }
h1 { font-size: 1.6rem; color: #854D0E; margin: 0 0 6px; }
.kicker { font-family: Arial, Helvetica, sans-serif; font-size: 0.8rem; letter-spacing: 0.12em; text-transform: uppercase; color: #6B7280; margin: 0 0 10px; }
h2 { font-size: 1.25rem; color: #854D0E; margin: 24px 0 10px; border-left: 5px solid #854D0E; padding-left: 12px; }
h3 { font-size: 1.05rem; color: #374151; margin: 18px 0 8px; }
p { margin: 0 0 12px; text-align: justify; }
.station { background: #FEFCE8; border: 1px solid #FEF08A; border-radius: 10px; padding: 18px 20px; margin-bottom: 24px; page-break-inside: avoid; }
.station-id { font-family: Arial, Helvetica, sans-serif; font-size: 0.8rem; font-weight: 700; color: #854D0E; text-transform: uppercase; letter-spacing: 0.08em; margin: 0 0 8px; }
.phase { margin: 10px 0; padding: 8px 12px; border-radius: 6px; }
.phase-trigger { background: #FEE2E2; border-left: 4px solid #EF4444; }
.phase-mech { background: #FEF3C7; border-left: 4px solid #F59E0B; }
.phase-outcome { background: #DCFCE7; border-left: 4px solid #10B981; }
.phase-trap { background: #EFF6FF; border-left: 4px solid #3B82F6; }
.phase-label { font-family: Arial, Helvetica, sans-serif; font-size: 0.75rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 4px; }
.trigger-label { color: #B91C1C; }
.mech-label { color: #B45309; }
.outcome-label { color: #047857; }
.trap-label { color: #1D4ED8; }
.svg-wrap { margin: 18px 0; border: 1px solid #E2E8F0; border-radius: 10px; background: #FFFFFF; padding: 8px; page-break-inside: avoid; }
svg { display: block; width: 100%; height: auto; }
table { width: 100%; border-collapse: collapse; margin: 14px 0; font-size: 0.88rem; page-break-inside: avoid; }
th, td { border: 1px solid #CBD5E1; padding: 8px 10px; text-align: left; vertical-align: top; }
th { background: #854D0E; color: #FFFFFF; font-family: Arial, Helvetica, sans-serif; font-size: 0.82rem; }
.mains { background: #FFFBEB; border: 1px solid #FDE68A; border-radius: 10px; padding: 18px 20px; margin: 22px 0; page-break-inside: avoid; }
.mains h3 { color: #92400E; margin-top: 0; }
@media print {
  body { background: #FFFFFF; color: #000000; }
  .station { border: 1px solid #666666; background: #FFFFFF; }
  th { background: #000000; color: #FFFFFF; }
}
</style>
"""

# H16 Content
H16_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 580" width="1000" height="580" role="img" aria-labelledby="svg-annex-title svg-annex-desc">
  <title id="svg-annex-title">British Colonial Instruments of Annexation</title>
  <desc id="svg-annex-desc">Comparative flowchart of Subsidiary Alliance under Wellesley and Doctrine of Lapse under Dalhousie with territorial timelines.</desc>
  <style>
    .box-title { font-family: Arial, sans-serif; font-weight: bold; font-size: 16px; fill: #FFFFFF; }
    .box-sub { font-family: Arial, sans-serif; font-size: 13px; fill: #1E293B; }
    .node-title { font-family: Arial, sans-serif; font-size: 14px; font-weight: bold; fill: #0F172A; }
    .node-text { font-family: Arial, sans-serif; font-size: 12px; fill: #334155; }
    .arrow { stroke: #475569; stroke-width: 2; fill: none; marker-end: url(#arrowhead); }
    .header-text { font-family: Arial, sans-serif; font-weight: bold; font-size: 20px; fill: #854D0E; text-anchor: middle; }
  </style>
  <defs>
    <marker id="arrowhead" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">
      <polygon points="0 0, 8 3, 0 6" fill="#475569" />
    </marker>
  </defs>

  <rect width="1000" height="580" fill="#F8FAFC" rx="12" />
  <text x="500" y="38" class="header-text">BRITISH HEGEMONIC INSTRUMENTS: DUAL ENCIRCLEMENT MECHANISM</text>

  <!-- Subsidiary Alliance Pillar -->
  <g transform="translate(40, 65)">
    <rect width="430" height="480" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2" />
    <rect width="430" height="42" rx="8" fill="#1D4ED8" />
    <text x="215" y="27" class="box-title" text-anchor="middle">SUBSIDIARY ALLIANCE (Lord Wellesley, 1798)</text>

    <!-- Sub-mechanism 1 -->
    <rect x="20" y="60" width="390" height="75" rx="6" fill="#FFFFFF" stroke="#93C5FD" />
    <text x="35" y="82" class="node-title">1. Military and Diplomatic Enclosure</text>
    <text x="35" y="102" class="node-text">- Stationing of British subsidiary contingent at state expense</text>
    <text x="35" y="120" class="node-text">- Surrender of external foreign policy; expulsion of Europeans</text>

    <!-- Sub-mechanism 2 -->
    <rect x="20" y="150" width="390" height="75" rx="6" fill="#FFFFFF" stroke="#93C5FD" />
    <text x="35" y="172" class="node-title">2. Fiscal and Political Subjugation</text>
    <text x="35" y="192" class="node-text">- Permanent British Resident at court supervising civil governance</text>
    <text x="35" y="210" class="node-text">- Cession of resource-rich territories for troop maintenance</text>

    <!-- Annexation Timeline -->
    <rect x="20" y="240" width="390" height="210" rx="6" fill="#DBEAFE" stroke="#60A5FA" />
    <text x="35" y="265" class="node-title">Key Signatories and Chronology:</text>
    <text x="35" y="290" class="node-text">1. Hyderabad (1798, 1800) : First to accept alliance</text>
    <text x="35" y="315" class="node-text">2. Mysore (1799) : Following fall of Seringapatam</text>
    <text x="35" y="340" class="node-text">3. Tanjore (1799) and Awadh (1801) : Ceded Rohilkhand</text>
    <text x="35" y="365" class="node-text">4. Peshwa Baji Rao II (1802, Treaty of Bassein)</text>
    <text x="35" y="390" class="node-text">5. Bhonsle of Berar (1803) and Scindia of Gwalior (1804)</text>
    <text x="35" y="415" class="node-text">6. Holkar of Indore (1818, Treaty of Mandsaur)</text>
  </g>

  <!-- Doctrine of Lapse Pillar -->
  <g transform="translate(530, 65)">
    <rect width="430" height="480" rx="8" fill="#FEF2F2" stroke="#EF4444" stroke-width="2" />
    <rect width="430" height="42" rx="8" fill="#B91C1C" />
    <text x="215" y="27" class="box-title" text-anchor="middle">DOCTRINE OF LAPSE (Lord Dalhousie, 1848)</text>

    <!-- Sub-mechanism 1 -->
    <rect x="20" y="60" width="390" height="75" rx="6" fill="#FFFFFF" stroke="#FCA5A5" />
    <text x="35" y="82" class="node-title">1. Abolition of Traditional Adoption Rights</text>
    <text x="35" y="102" class="node-text">- Dependent states created by British denied right to adopt heir</text>
    <text x="35" y="120" class="node-text">- Absence of natural male heir leads to direct lapse to Paramountcy</text>

    <!-- Sub-mechanism 2 -->
    <rect x="20" y="150" width="390" height="75" rx="6" fill="#FFFFFF" stroke="#FCA5A5" />
    <text x="35" y="172" class="node-title">2. Abolition of Imperial Titles and Pensions</text>
    <text x="35" y="192" class="node-text">- Nana Saheb denied pension of Peshwa Baji Rao II</text>
    <text x="35" y="210" class="node-text">- Titular titles of Carnatic and Tanjore rulers terminated</text>

    <!-- Annexation Timeline -->
    <rect x="20" y="240" width="390" height="210" rx="6" fill="#FEE2E2" stroke="#F87171" />
    <text x="35" y="265" class="node-title">Chronology of Annexations:</text>
    <text x="35" y="290" class="node-text">1. Satara (1848) : First state annexed under Lapse</text>
    <text x="35" y="315" class="node-text">2. Jaitpur (Bundelkhand, MP) and Sambalpur (1849)</text>
    <text x="35" y="340" class="node-text">3. Baghat (1850) and Udaipur (1852) [Later restored]</text>
    <text x="35" y="365" class="node-text">4. Jhansi (1853) : Rani Lakshmibai's adopted son denied</text>
    <text x="35" y="390" class="node-text">5. Nagpur (1854) : Bhonsle territories absorbed into CP</text>
    <text x="35" y="415" class="node-text">6. Awadh (1856) : Annexed on Maladministration (Outram)</text>
  </g>
</svg>"""

H16_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H16: Modern India - Advent of Europeans and British Territorial Expansion</title>
{STYLE_BLOCK}
</head>
<body>
<div class="container">
<header>
<p class="kicker">Volume 2 · Modern India · Module H16</p>
<h1>Advent of Europeans and British Territorial Expansion</h1>
<p>Between the landing of Vasco da Gama at Calicut in 1498 and the annexation of Awadh in 1856, the Indian subcontinent underwent a profound transformation from a decentralized multi-state commercial system into a consolidated colonial empire governed by the English East India Company.</p>
</header>

<section class="station" id="h16-s1">
<p class="station-id">Station H16-S1 · Early European Mercantile Factories (1498-1740)</p>
<h2>1. Early European Mercantile Factories (1498-1740)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The fall of Constantinople in 1453 to the Ottoman Empire closed ancient overland commercial routes across the Levant. European mercantile powers initiated oceanic voyages to establish direct maritime contact with the pepper and spice markets of the Malabar coast.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>The Portuguese crown instituted the <i>Estado da India</i>, executing the Blue Water Policy under Francisco de Almeida and military chokepoint conquest under Afonso de Albuquerque (conquest of Goa in 1510). They maintained maritime hegemony via the <i>Cartaz</i> naval pass system. The Dutch <i>Vereenigde Oostindische Compagnie</i> (VOC, 1602) established factories at Pulicat and Surat, focusing on Coromandel textiles. The English East India Company (chartered 31 December 1600) sent Captain William Hawkins (1608) and Sir Thomas Roe (1615) to Jahangir's Mughal court, securing imperial farmans for permanent factories at Surat (1613), Madras (Fort St. George, 1644), Bombay (1668), and Calcutta (Fort William, 1700). The French <i>Compagnie des Indes Orientales</i> (1664) established Pondicherry under Francois Martin in 1674.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Traditional Indian oceanic merchants were subordinated to armed European factory networks. Coastal ports replaced inland administrative capitals as primary commercial hubs, setting up inter-European armed rivalry on Indian soil.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Do not confuse the first temporary British trading post (Masulipatnam, 1611) with their first permanent fortified factory (Surat, 1613). Note also that Portuguese headquarters moved from Cochin to Goa in 1530 under Nino da Cunha.</p>
</div>
</section>

<section class="station" id="h16-s2">
<p class="station-id">Station H16-S2 · Anglo-French Carnatic Wars (1746-1763)</p>
<h2>2. Anglo-French Carnatic Wars (1746-1763)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The War of the Austrian Succession (1740-1748) and the Seven Years' War (1756-1763) in Europe triggered direct military conflict between French Governor-General Joseph Francois Dupleix and the British Presidency of Madras in the Carnatic region.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>The First Carnatic War (1746-1748) demonstrated European tactical supremacy at the Battle of St. Thome (Adyar, 1746), where a small disciplined French force routed Nawab Anwaruddin's large cavalry; concluded with the Treaty of Aix-la-Chapelle. The Second Carnatic War (1749-1754) saw Dupleix and Robert Clive engage in proxy succession warfare across Hyderabad (Muzaffar Jung vs Nasir Jung) and Arcot (Chanda Sahib vs Muhammad Ali). Clive's daring Siege of Arcot (1751) turned the tide, leading to Dupleix's recall under the Treaty of Pondicherry (1754). In the Third Carnatic War (1758-1763), Count de Lally's offensive was shattered by Sir Eyre Coote at the decisive Battle of Wandiwash (22 January 1760), leading to the fall of Pondicherry and the Treaty of Paris (1763).</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>French political and military ambition in India was completely eliminated. The French retained only unfortified commercial enclaves (Pondicherry, Karaikal, Mahe, Chandernagore), leaving the British East India Company without European rivals in South Asia.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Dupleix was not defeated by British military superiority alone, but by the financial negligence and commercial apathy of the French government, which failed to fund his native subsidiary troop innovations.</p>
</div>
</section>

<div class="svg-wrap">
{H16_SVG}
</div>

<section class="station" id="h16-s3">
<p class="station-id">Station H16-S3 · Subjugation of Bengal: Plassey to Buxar (1757-1765)</p>
<h2>3. Subjugation of Bengal: Plassey to Buxar (1757-1765)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Nawab Siraj-ud-Daulah's objection to unpermitted British fortifications at Fort William, gross abuse of duty-free trade permits (Dastak) granted by Farrukhsiyar's Farman of 1717, and the controversial Black Hole tragedy of June 1756.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>At the Battle of Plassey (23 June 1757), Robert Clive orchestrated an internal coup with Bengal commander Mir Jafar, financier Jagat Seth (Mahtab Chand), Rai Durlabh, and Omichand. Siraj was betrayed, captured, and executed. Mir Jafar was installed as a puppet ruler, followed by Mir Qasim (1760). Mir Qasim shifted his capital to Munger, established modern firearms foundries, and abolished internal duties to place Indian merchants on equal footing. When the British resisted, Mir Qasim formed a grand northern alliance with Nawab Shuja-ud-Daulah of Awadh and Mughal Emperor Shah Alam II. At the pitched Battle of Buxar (22 October 1764), British Major Hector Munro decisively defeated the combined imperial alliance. Robert Clive returned to negotiate the landmark Treaty of Allahabad (August 1765).</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The Company acquired the imperial Diwani (revenue collecting authority) over Bengal, Bihar, and Orissa in exchange for an annual tribute of 26 lakh rupees to Shah Alam II. Clive instituted the exploitative Dual Government of Bengal (1765-1772), transferring fiscal extraction to the Company while leaving law and order with the puppet Nawab, culminating in the catastrophic Bengal Famine of 1770.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Plassey was a skirmish won through treason and pre-arranged political conspiracy; Buxar was a genuine military battle demonstrating British artillery and infantry superiority against the combined forces of northern India.</p>
</div>
</section>

<section class="station" id="h16-s4">
<p class="station-id">Station H16-S4 · Anglo-Mysore and Anglo-Maratha Wars</p>
<h2>4. Anglo-Mysore and Anglo-Maratha Wars</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The emergence of modernized indigenous military states: Hyder Ali and Tipu Sultan in Mysore with French connections, and the post-Panipat resurgence of the Maratha Confederacy across Central and Western India.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>In the Four Anglo-Mysore Wars (1767-1799), Hyder Ali defeated the British in the First War (Treaty of Madras, 1769). The Second War (1780-1784) ended with the Treaty of Mangalore. In the Third War (1790-1792), Lord Cornwallis besieged Seringapatam, forcing Tipu to surrender half his territory under the Treaty of Seringapatam. In the Fourth War (1799), Lord Wellesley stormed Seringapatam; Tipu died fighting at the water gate on 4 May 1799. Mysore was placed under the child maharaja Krishnaraja Wodeyar III under a Subsidiary Alliance. Across the Three Anglo-Maratha Wars (1775-1818), the First ended with Mahadji Scindia negotiating the Treaty of Salbai (1782). The Second War (1803-1805) followed Peshwa Baji Rao II signing the Treaty of Bassein (1802), defeating Scindia and Bhonsle at Assaye and Laswari. In the Third War (1817-1818), Lord Hastings eliminated the Pindaris, crushed the Peshwa, Holkar, and Appa Sahib Bhonsle, and abolished the office of Peshwa.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Complete elimination of the two most formidable indigenous military obstacles. The Peshwa was exiled to Bithoor on a pension, and British paramountcy was established across the Deccan and Central India.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Remember that the Treaty of Mandsaur (6 January 1818) ended the Third Anglo-Maratha War for the Holkars of Indore, ceding all territories south of the Satpura range to the British and accepting a subsidiary force.</p>
</div>
</section>

<section class="station" id="h16-s5">
<p class="station-id">Station H16-S5 · Instruments of Annexation: Subsidiary Alliance and Doctrine of Lapse</p>
<h2>5. Instruments of Annexation: Subsidiary Alliance and Doctrine of Lapse</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Lord Wellesley's determination to exclude French influence during the Napoleonic era, combined with Lord Dalhousie's aggressive imperial drive to expand British commercial markets and territorial revenues.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Under Wellesley's Subsidiary Alliance (1798), native rulers surrendered their foreign diplomacy, dismissed non-British Europeans, accepted a permanent British Resident at their court, and maintained a British subsidiary contingent either through cash subsidies or by ceding territory. Under Dalhousie's Doctrine of Lapse (1848), the East India Company denied the traditional Hindu right of adoption to rulers of dependent states without natural male heirs, claiming the state lapsed automatically to the British Crown. Satara was annexed in 1848, followed by Jaitpur (MP) and Sambalpur (1849), Baghat (1850), Udaipur (1852), Jhansi (1853), and Nagpur (1854). In 1856, Awadh was annexed under the pretext of chronic maladministration based on the Outram Report.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Dozens of ancient royal houses were dispossessed, native military personnel were demobilized into economic destitution, and widespread resentment was sown among nobility and peasants alike, creating the explosive combustible material for the Great Revolt of 1857.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Awadh was NOT annexed under the Doctrine of Lapse because Nawab Wajid Ali Shah had natural male heirs. It was annexed purely on grounds of alleged misgovernance under the Outram Report.</p>
</div>
</section>

<section class="mains">
<h3>MPPSC Mains Answer Engineering: Advent of Europeans & British Expansion</h3>

<p><b>3-Marker: Treaty of Allahabad (1765)</b></p>
<p>Signed in August 1765 by Robert Clive with Mughal Emperor Shah Alam II and Shuja-ud-Daulah of Awadh following the Battle of Buxar. It granted the East India Company the Diwani rights (civil revenue administration) over Bengal, Bihar, and Orissa in exchange for an annual imperial tribute of 26 lakh rupees, formally inaugurating Company rule in India.</p>

<p><b>5-Marker: Examine the working and consequences of the Subsidiary Alliance system.</b></p>
<ul>
<li><b>Introduction:</b> Formulated by Lord Wellesley in 1798 to extend British paramountcy without direct military annexation and eliminate French influence.</li>
<li><b>Core Terms:</b> Allied rulers surrendered foreign relations, disbanded their standing army, accommodated a British subsidiary force paid from state revenues or ceded tracts, and accepted a British Resident.</li>
<li><b>Sequencing:</b> Accepted by Hyderabad (1798), Mysore (1799), Tanjore (1799), Awadh (1801), and Peshwa Baji Rao II (1802).</li>
<li><b>Impact:</b> Demobilized native armies, ruined state finances through exorbitant military subsidies, destroyed administrative initiative, and reduced rulers to powerless puppets.</li>
</ul>

<p><b>11-Marker: Discuss the factors that led to the success of the British East India Company over indigenous Indian powers and European rivals.</b></p>
<p><b>Structure Blueprint:</b></p>
<ul>
<li><b>Naval Supremacy and Logistics:</b> The British Royal Navy maintained uninterrupted communication and supply lines between London, Calcutta, and Bombay, whereas the French and Portuguese lacked consistent maritime support from home.</li>
<li><b>Financial Stability and Credit:</b> The English East India Company was a wealthy private joint-stock enterprise supported by the Bank of England and British capital markets. It paid regular salaries to troops and maintained continuous revenue extraction, unlike indigenous kingdoms dependent on seasonal land tax.</li>
<li><b>Military Discipline and Superior Technology:</b> Regular drill, flintlock muskets, horse artillery, and strict military hierarchy allowed small British-led sepoy contingents to defeat large feudal cavalry armies.</li>
<li><b>Diplomatic Stratagems and Indigenous Disunity:</b> The British adroitly exploited internal rivalries between Marathas, Mysore, and the Nizam, using instruments like the Subsidiary Alliance and subsidiary treaties to isolate and eliminate rivals sequentially.</li>
<li><b>Conclusion:</b> Superior economic organization, maritime power, unified civil-military administration, and astute diplomatic exploitation of fragmented Indian polities enabled a commercial joint-stock firm to subjugate the entire subcontinent.</li>
</ul>
</section>
</div>
</body>
</html>
"""

with open("history/book/src/16-advent-europeans-expansion.html", "w", encoding="utf-8") as f:
    f.write(H16_HTML)

print("H16 written successfully!")

