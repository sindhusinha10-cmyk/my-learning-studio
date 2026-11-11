import os
import xml.etree.ElementTree as ET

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

H22_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 520" width="1000" height="520" role="img" aria-labelledby="svg-peasant-title svg-peasant-desc">
  <title id="svg-peasant-title">Subaltern Resonances: Peasant, Tribal and Working Class Matrix</title>
  <desc id="svg-peasant-desc">Comprehensive matrix comparing agrarian uprisings, tribal rebellions, Madhya Pradesh forest satyagrahas, and trade union formations.</desc>
  <style>
    .cat-title { font-family: Arial, sans-serif; font-weight: bold; font-size: 15px; fill: #FFFFFF; }
    .box-hdr { font-family: Arial, sans-serif; font-size: 13px; font-weight: bold; fill: #0F172A; }
    .box-body { font-family: Arial, sans-serif; font-size: 11px; fill: #334155; }
    .main-hdr { font-family: Arial, sans-serif; font-weight: bold; font-size: 19px; fill: #854D0E; text-anchor: middle; }
  </style>

  <rect width="1000" height="520" fill="#F8FAFC" rx="10" />
  <text x="500" y="34" class="main-hdr">SUBALTERN RESISTANCE: PEASANT, TRIBAL &amp; LABOR PILLARS</text>

  <!-- Peasant Agitations Pillar -->
  <g transform="translate(30, 55)">
    <rect width="295" height="280" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2" />
    <rect width="295" height="38" rx="8" fill="#2563EB" />
    <text x="147" y="24" class="cat-title" text-anchor="middle">PEASANT STRUGGLES</text>

    <rect x="12" y="50" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="20" y="68" class="box-hdr">Indigo Revolt (1859-60)</text>
    <text x="20" y="86" class="box-body">Bengal; Digambar &amp; Bishnu Biswas</text>
    <text x="20" y="102" class="box-body">Dinamitra, Nil Darpan; Indigo Commission</text>

    <rect x="12" y="124" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="20" y="142" class="box-hdr">Bardoli Satyagraha (1928)</text>
    <text x="20" y="160" class="box-body">Gujarat; Vallabhbhai Patel ('Sardar' title)</text>
    <text x="20" y="176" class="box-body">Anti-22% land tax hike; Broomfield inquiry</text>

    <rect x="12" y="198" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="20" y="216" class="box-hdr">All India Kisan Sabha (1936)</text>
    <text x="20" y="234" class="box-body">Lucknow; Swami Sahjanand Saraswati</text>
    <text x="20" y="250" class="box-body">N.G. Ranga; Kisan Bulletin; Tebhaga (1946)</text>
  </g>

  <!-- National Tribal Revolts Pillar -->
  <g transform="translate(352, 55)">
    <rect width="295" height="280" rx="8" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2" />
    <rect width="295" height="38" rx="8" fill="#D97706" />
    <text x="147" y="24" class="cat-title" text-anchor="middle">NATIONAL TRIBAL REVOLTS</text>

    <rect x="12" y="50" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="20" y="68" class="box-hdr">Santhal Hul (1855-56)</text>
    <text x="20" y="86" class="box-body">Rajmahal Hills; Sidhu and Kanhu Murmu</text>
    <text x="20" y="102" class="box-body">Against Diku moneylenders; Damin-i-Koh</text>

    <rect x="12" y="124" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="20" y="142" class="box-hdr">Munda Ulgulan (1899-1900)</text>
    <text x="20" y="160" class="box-body">Chotanagpur; Bhagwan Birsa Munda</text>
    <text x="20" y="176" class="box-body">Restoration of Khuntkatti joint land rights</text>

    <rect x="12" y="198" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="20" y="216" class="box-hdr">Rampa Rebellion (1922-24)</text>
    <text x="20" y="234" class="box-body">Andhra; Alluri Sitarama Raju</text>
    <text x="20" y="250" class="box-body">Guerrilla war against 1882 Madras Forest Act</text>
  </g>

  <!-- MP Tribal & Forest Satyagraha Pillar -->
  <g transform="translate(675, 55)">
    <rect width="295" height="280" rx="8" fill="#DCFCE7" stroke="#10B981" stroke-width="2" />
    <rect width="295" height="38" rx="8" fill="#059669" />
    <text x="147" y="24" class="cat-title" text-anchor="middle">MP FOREST SATYAGRAHAS</text>

    <rect x="12" y="50" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#A7F3D0" />
    <text x="20" y="68" class="box-hdr">Turia Forest Satyagraha (1930)</text>
    <text x="20" y="86" class="box-body">Seoni district; Muka Lohar &amp; Durgashankar</text>
    <text x="20" y="102" class="box-body">Police firing killed Gona, Resso, Mudde bai</text>

    <rect x="12" y="124" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#A7F3D0" />
    <text x="20" y="142" class="box-hdr">Ghoda-Dongri Satyagraha (1930)</text>
    <text x="20" y="160" class="box-body">Betul district; Ganjan Singh Korku</text>
    <text x="20" y="176" class="box-body">Gond &amp; Korku defiance of colonial timber ban</text>

    <rect x="12" y="198" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#A7F3D0" />
    <text x="20" y="216" class="box-hdr">Charan Paduka Massacre (1931)</text>
    <text x="20" y="234" class="box-body">Chhatarpur; Fisher opened fire (14 Jan 1931)</text>
    <text x="20" y="250" class="box-body">Known as 'Jallianwala Bagh of MP'</text>
  </g>

  <!-- Trade Union & Labor Banner -->
  <g transform="translate(30, 355)">
    <rect width="940" height="140" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2" />
    <rect width="940" height="30" rx="8" fill="#475569" />
    <text x="470" y="20" class="cat-title" text-anchor="middle">WORKING CLASS ORGANIZATIONS &amp; TRADE UNION MILESTONES</text>

    <text x="25" y="55" class="box-hdr">1920: All India Trade Union Congress (AITUC)</text>
    <text x="25" y="70" class="box-body">- Founded in Bombay; presided over by Lala Lajpat Rai; N.M. Joshi served as founding General Secretary.</text>

    <text x="25" y="95" class="box-hdr">1926: Indian Trade Unions Act (Act XVI)</text>
    <text x="25" y="110" class="box-body">- Provided formal legal recognition and civil/criminal immunity to registered trade unions for bona fide trade disputes.</text>

    <text x="500" y="55" class="box-hdr">1928: Bombay Textile General Strike</text>
    <text x="500" y="70" class="box-body">- Led by Girni Kamgar Union (Red Flag); immobilized 150,000 workers for six months against wage reductions.</text>

    <text x="500" y="95" class="box-hdr">1929: Meerut Conspiracy Case</text>
    <text x="500" y="110" class="box-body">- British arrested 31 prominent labor leaders (including British communists Philip Spratt and Ben Bradley).</text>
  </g>
</svg>"""

H22_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H22: Modern India - Peasant, Tribal and Working Class Movements</title>
{STYLE_BLOCK}
</head>
<body>
<div class="container">
<header>
<p class="kicker">Volume 2 · Modern India · Module H22</p>
<h1>Peasant, Tribal and Working Class Movements</h1>
<p>Beyond mainstream nationalist politics, the subaltern classes of India - peasants, indigenous tribal communities, and industrial factory workers - mounted relentless armed and organized struggles against colonial exploitation, oppressive zamindari landlordism, and capitalist wage extraction.</p>
</header>

<section class="station" id="h22-s1">
<p class="station-id">Station H22-S1 · Early Agrarian Revolts: Indigo, Pabna, and Deccan Riots</p>
<h2>1. Early Agrarian Revolts: Indigo, Pabna, and Deccan Riots</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Coercive colonial commercialization of agriculture, extortionate cash crop contracts enforced through physical torture, and unchecked usury by village moneylenders backed by colonial civil courts.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>(1) <b>Indigo Revolt (Nil Bidroha, Bengal, 1859-1860)</b>: Led by <b>Digambar Biswas</b> and <b>Bishnu Biswas</b> of Nadia district. Ryots took collective oaths refusing to take advance contracts (<i>Dadon</i>) or sow indigo, repulsing armed planters' retainers (<i>Lathiyals</i>). Intelligentsia supported the ryots: Harish Chandra Mukherjee championed them in <i>The Hindoo Patriot</i>, and Dinabandhu Mitra authored the dramatic play <i>Nil Darpan</i> (translated into English by Michael Madhusudan Dutt and published by Rev. James Long). The government appointed the Indigo Commission (1860), which declared indigo cultivation non-remunerative, bringing the planter regime in Bengal to an end.
(2) <b>Pabna Agrarian Unrest (East Bengal, 1873-1876)</b>: Peasants formed the Pabna Agrarian League to resist illegal rent hikes (<i>Abwabs</i>) by zamindars; operated legally through rent strikes and court litigation, declaring they were 'Queen's ryots'. Led to the enactment of the Bengal Tenancy Act of 1885.
(3) <b>Deccan Riots (Maharashtra, 1875)</b>: Peasants in Pune and Ahmednagar revolted against Marwari and Gujarati moneylenders (<i>Sowkars</i>) who expropriated peasant lands under inflated mortgage debts. Rioters publicly burned debt bonds and mortgage deeds. Resulted in the <b>Deccan Agriculturists' Relief Act of 1879</b>.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Established the capacity of Indian peasants to organize non-sectarian collective resistance, forcing the colonial state to grant statutory tenancy safeguards.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The Indigo Revolt occurred immediately after the 1857 Revolt in 1859-1860; it was completely non-violent in its core method (rent-strikes and legal resistance) and succeeded through cross-class solidarity with Calcutta intellectuals.</p>
</div>
</section>

<section class="station" id="h22-s2">
<p class="station-id">Station H22-S2 · Twentieth-Century Peasant Agitations: Kisan Sabhas to Tebhaga</p>
<h2>2. Twentieth-Century Peasant Agitations: Kisan Sabhas to Tebhaga</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The Great Depression (1929) causing a 50 percent collapse in agricultural commodity prices while land rents and debt burdens remained fixed at peak levels.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>(1) <b>Kisan Sabha Movement</b>: UP Kisan Sabha formed in 1918 by Gauri Shankar Mishra and Indra Narayan Dwivedi; Baba Ramchandra organized Oudh peasants against Bedakhli (eviction). In 1921, <b>Madari Pasi</b> led the radical <b>Eka Movement</b> (Unity Movement) in northern UP.
(2) <b>Bardoli Satyagraha (1928)</b>: Peasants of Bardoli taluk (Gujarat) protested an arbitrary 22 percent land tax hike. <b>Vallabhbhai Patel</b> organized total tax refusal; women of Bardoli conferred upon him the title <b>'Sardar'</b>. The Maxwell-Broomfield Commission reduced the hike to 6.03 percent.
(3) <b>All India Kisan Sabha (AIKS)</b>: Founded at Lucknow in April 1936 with <b>Swami Sahjanand Saraswati</b> as President and <b>N.G. Ranga</b> as General Secretary; published the <i>Kisan Manifesto</i> demanding abolition of Zamindari.
(4) <b>Tebhaga Movement (Bengal, 1946-1947)</b>: Sharecroppers (<i>Bargadars</i>) mobilized by the Bengal Provincial Kisan Sabha demanded two-thirds (<i>Tebhaga</i>) share of produce instead of half, based on the Floud Commission report.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Transformed peasant struggles into an organized national political force, compelling the post-independence Indian state to abolish intermediary Zamindari estates.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The AIKS was founded at the Lucknow Congress session in April 1936. Swami Sahjanand Saraswati was the President, and N.G. Ranga was the General Secretary.</p>
</div>
</section>

<div class="svg-wrap">
{H22_SVG}
</div>

<section class="station" id="h22-s3">
<p class="station-id">Station H22-S3 · Tribal Resistance in Eastern India: Santhal Hul and Munda Ulgulan</p>
<h2>3. Tribal Resistance in Eastern India: Santhal Hul and Munda Ulgulan</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Infiltration of outsiders (<i>Dikus</i>: moneylenders, traders, British revenue contractors) into autonomous tribal homelands, commercial logging, and imposition of bonded labor (<i>Begar</i>).</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>(1) <b>Santhal Hul (1855-1856)</b>: Centered in the <i>Damin-i-Koh</i> tract of the Rajmahal Hills. Brothers <b>Sidhu and Kanhu Murmu</b> (alongside Chand and Bhairav) rallied 30,000 Santhals declaring divine mandate to establish an independent Santhal Raj. They attacked moneylenders' homes, police stations, and railway lines using traditional bows and arrows. Over 15,000 Santhals were slaughtered by British troops under Major Burroughs. The rebellion forced the creation of the separate <b>Santhal Parganas</b> district under Regulation XXXVII of 1855, prohibiting non-tribal land transfer.
(2) <b>Munda Ulgulan (The Great Tumult, 1899-1900)</b>: In Chotanagpur, <b>Birsa Munda</b> ('Dharti Aba' - Father of the Earth) organized the Mundas against the erosion of their traditional <i>Khuntkatti</i> (joint communal landholding) system by Christian missionaries and Thikadars. Birsa proclaimed Munda sovereignty, directing attacks on British police stations and contractors. Arrested in February 1900, he died of cholera in Ranchi Jail on 9 June 1900 at age 25. The revolt resulted in the historic <b>Chotanagpur Tenancy Act (CNTA) of 1908</b>, legalizing Khuntkatti rights and outlawing bonded labor.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Secured special statutory territorial governance and tenancy protections for indigenous tribal populations, preserving community forest rights.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Remember that the Santhal Hul occurred in 1855-1856, just two years prior to the 1857 Revolt, proving that deep popular armed uprisings preceded the sepoy outbreak.</p>
</div>
</section>

<section class="station" id="h22-s4">
<p class="station-id">Station H22-S4 · Tribal Resistance in Central India & MP: Bhil and Gond Revolts</p>
<h2>4. Tribal Resistance in Central India & MP: Bhil and Gond Revolts</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>British annexation of Khandesh and Malwa following the Third Anglo-Maratha War (1818), destroying traditional forest barter rights and disarming tribal warrior clans.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>(1) <b>Bhil Revolts (1818-1831)</b>: Bhils in Khandesh, Nimar, and Dhar waged continuous guerrilla warfare under leaders like <b>Chil Nayak</b> and <b>Hiriya Bhil</b>. In 1825, British officer Captain Outram raised the Bhil Corps, combining pacification with recruitment.
(2) <b>Bhima Nayak (Hero of Nimar)</b>: Mobilized thousands of Bhils during 1857 in Barwani and Nimar, ambushing British military convoys. Captured in 1867, he was deported to the Cellular Jail in Port Blair where he attained martyrdom.
(3) <b>Tantia Bhil ('Robin Hood of Nimar')</b>: Fought colonial authorities for twelve years (1878-1889) across Khandwa, Hoshangabad, and Dhar, seizing treasury shipments to distribute food grains and wealth to starving tribal families; executed at Jabalpur Jail on 4 December 1889.
(4) <b>Gond Dynasty Revolts</b>: Shankar Shah and Raghunath Shah at Garha-Mandla (1857), who sacrificed their lives to resist British subjugation of their ancestral Gond kingdom.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Central Indian tribal leaders established an enduring legacy of anti-colonial resistance, deeply revered in Madhya Pradesh folk history.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Tantia Bhil was executed on 4 December 1889 at Jabalpur. 4 December is commemorated annually by the Government of Madhya Pradesh as Tantia Mama Martyrdom Day.</p>
</div>
</section>

<section class="station" id="h22-s5">
<p class="station-id">Station H22-S5 · Forest Satyagrahas of Madhya Pradesh: Turia and Ghoda-Dongri (1930)</p>
<h2>5. Forest Satyagrahas of Madhya Pradesh: Turia and Ghoda-Dongri (1930)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The draconian Indian Forest Act of 1927, which criminalized traditional tribal grazing, bamboo collection, and fuel gathering in state-reserved forests.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>During the Civil Disobedience Movement in 1930, the Congress and tribal leadership in Central Provinces organized <b>Jungle Satyagraha</b> (Forest Satyagrahas):
(1) <b>Turia Jungle Satyagraha (Seoni, 1930)</b>: Under the leadership of <b>Muka Lohar</b> and Durga Shankar Mehta, thousands of tribal peasants entered reserved government forests on 9 October 1930 to cut grass peacefully. British police under Deputy Commissioner open fired without warning. Tribal women <b>Gona Bai</b>, <b>Resso Bai</b>, and <b>Mudde Bai</b> attained martyrdom on the spot.
(2) <b>Ghoda-Dongri Jungle Satyagraha (Betul, 1930)</b>: Gond and Korku tribals led by <b>Ganjan Singh Korku</b> assembled at Ghoda-Dongri, carrying bamboo axes and grass sickles, surrounding colonial timber depots and defying forest guard monopolies.
(3) <b>Charan Paduka Massacre (Chhatarpur, 14 January 1931)</b>: On Makar Sankranti, a peaceful public gathering against princely taxes and British rule at Charan Paduka ground on the Urmil River was surrounded by British Political Agent Fisher, who ordered firing on unarmed crowds, killing 21 persons. This tragedy is known as the <b>'Jallianwala Bagh of Madhya Pradesh'</b>.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Forest satyagrahas integrated Madhya Pradesh's indigenous tribal populations into the mainstream national freedom movement with immense moral courage.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Charan Paduka is known specifically as the 'Jallianwala Bagh of Madhya Pradesh'. It occurred on 14 January 1931 in Chhatarpur district on the banks of the Urmil river under orders of Agent Fisher.</p>
</div>
</section>

<section class="station" id="h22-s6">
<p class="station-id">Station H22-S6 · Rise of the Working Class and Trade Unionism (AITUC)</p>
<h2>6. Rise of the Working Class and Trade Unionism (AITUC)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Inhumane working conditions, 14-hour work shifts, child labor, and extreme wage exploitation in British-owned cotton mills, jute factories, railways, and coal mines.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>(1) <b>Pioneering Labor Welfare</b>: <b>Sorabji Shapurji Bengalee</b> and <b>Narayan Meghaji Lokhande</b> (hailed as the 'Father of Indian Trade Union Movement'; founded Bombay Mill-Hands Association in 1890 and the paper <i>Deenbandhu</i>). Led to the <b>Indian Factory Acts of 1881 and 1891</b>.
(2) <b>Foundation of AITUC (1920)</b>: On 31 October 1920 in Bombay, the <b>All India Trade Union Congress (AITUC)</b> was established with <b>Lala Lajpat Rai</b> as its first President and <b>N.M. Joshi</b> as General Secretary. Lajpat Rai declared: <i>'Imperialism and militarism are the twin children of capitalism'</i>.
(3) <b>Indian Trade Unions Act 1926</b>: Provided formal legal registration and civil immunity for registered unions.
(4) <b>Militant Strike Waves (1928-1929)</b>: The communist-led <b>Girni Kamgar Union</b> organized a six-month general strike of 150,000 Bombay textile workers. Alarmed by growing Marxist influence, the colonial government arrested 31 frontline trade union leaders in the <b>Meerut Conspiracy Case (1929-1933)</b>, including S.A. Dange, Muzaffar Ahmad, P.C. Joshi, and British communists Philip Spratt and Ben Bradley.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Organized the industrial proletariat as a conscious revolutionary class, forcing statutory labor protections and influencing the socialist commitments of independent India.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>N.M. Lokhande founded the Bombay Mill-Hands Association (1890), but it was a welfare association rather than a modern registered trade union. The first modern registered union was the Madras Labour Union (1918) founded by B.P. Wadia.</p>
</div>
</section>

<section class="mains">
<h3>MPPSC Mains Answer Engineering: Peasant, Tribal & Labor Movements</h3>

<p><b>3-Marker: Charan Paduka Massacre (1931)</b></p>
<p>Occurred on 14 January 1931 (Makar Sankranti) at Charan Paduka on the banks of the Urmil river in Chhatarpur district, Madhya Pradesh. British Political Agent Fisher ordered troops to fire upon a peaceful assembly protesting tax extortions, killing 21 persons; universally known as the 'Jallianwala Bagh of Madhya Pradesh'.</p>

<p><b>5-Marker: Describe the Jungle Satyagrahas of Madhya Pradesh during the Civil Disobedience Movement (1930).</b></p>
<ul>
<li><b>Context:</b> Launched in 1930 in response to Mahatma Gandhi's Civil Disobedience Movement, directed against the oppressive Indian Forest Act of 1927 that curtailed tribal grazing and timber rights.</li>
<li><b>Turia Forest Satyagraha (Seoni):</b> Led by Muka Lohar and Durga Shankar Mehta; on 9 October 1930, police fired upon unarmed tribal protestors, resulting in the martyrdom of Gona Bai, Resso Bai, and Mudde Bai.</li>
<li><b>Ghoda-Dongri Satyagraha (Betul):</b> Led by Ganjan Singh Korku; mobilized thousands of Gond and Korku tribals who stormed colonial timber reserves and harvested forest grass in open defiance of state prohibitions.</li>
<li><b>Historical Significance:</b> Successfully fused tribal economic demands with national anti-colonial struggle, demonstrating mass bravery in central India.</li>
</ul>

<p><b>11-Marker: Analyze the characteristics, leadership, and significance of tribal uprisings against British colonial rule, with special reference to Madhya Pradesh.</b></p>
<p><b>Structure Blueprint:</b></p>
<ul>
<li><b>Introduction:</b> Tribal uprisings constituted one of the most militant, continuous, and bloody streams of anti-colonial resistance in India, fighting to protect indigenous sovereignty, forest ecosystems, and cultural integrity against British expansion.</li>
<li><b>Distinctive Characteristics of Tribal Resistance:</b>
  - <i>Anti-Diku Character:</i> Targeted not only British officials, but also moneylenders, traders, and revenue contractors who expropriated ancestral lands.
  - <i>Messianic and Millenarian Leadership:</i> Leaders like Birsa Munda and Sidhu-Kanhu claimed divine authority to establish righteous self-rule.
  - <i>Asymmetric Warfare:</i> Resisted modern British firearms using traditional weapons (bows, arrows, spears, axes) through intimate knowledge of rugged terrain.</li>
<li><b>Major National Manifestations:</b>
  - Santhal Hul (1855-1856): Mass armed uprising leading to the creation of Santhal Parganas district.
  - Munda Ulgulan (1899-1900): Led by Birsa Munda; culminated in the Chotanagpur Tenancy Act 1908 protecting communal Khuntkatti rights.</li>
<li><b>Epicenters of Tribal Struggle in Madhya Pradesh:</b>
  - <i>Bhil Resistance:</i> Prolonged warfare under Chil Nayak, Tantia Bhil ('Robin Hood of Nimar', executed 1889), and Bhima Nayak across Nimar and Malwa.
  - <i>Gond Royal Insurrection:</i> Martyrdom of Shankar Shah and Raghunath Shah at Jabalpur in 1857.
  - <i>Forest Satyagrahas of 1930:</i> Turia (Seoni) under Muka Lohar and Ghoda-Dongri (Betul) under Ganjan Singh Korku during Civil Disobedience.</li>
<li><b>Conclusion:</b> Tribal movements were neither primitive nor reactionary; they were legitimate defenses of ecological sovereignty and human dignity that enriched the Indian national freedom movement and established the ethical foundation for tribal rights in modern constitutional India.</li>
</ul>
</section>
</div>
</body>
</html>
"""

with open("history/book/src/22-peasant-tribal-trade-union.html", "w", encoding="utf-8") as f:
    f.write(H22_HTML)

print("H22 written successfully!")

