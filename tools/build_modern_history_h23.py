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

H23_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 520" width="1000" height="520" role="img" aria-labelledby="svg-ina-title svg-ina-desc">
  <title id="svg-ina-title">Subhas Chandra Bose and the INA Freedom Epic (1939-1946)</title>
  <desc id="svg-ina-desc">Architectural map charting Tripuri crisis, escape to East Asia, Arzi Hukumat, Imphal campaign, Red Fort trials, and the 1946 Naval Mutiny.</desc>
  <style>
    .cat-title { font-family: Arial, sans-serif; font-weight: bold; font-size: 15px; fill: #FFFFFF; }
    .box-hdr { font-family: Arial, sans-serif; font-size: 13px; font-weight: bold; fill: #0F172A; }
    .box-body { font-family: Arial, sans-serif; font-size: 11px; fill: #334155; }
    .main-hdr { font-family: Arial, sans-serif; font-weight: bold; font-size: 19px; fill: #854D0E; text-anchor: middle; }
  </style>

  <rect width="1000" height="520" fill="#F8FAFC" rx="10" />
  <text x="500" y="34" class="main-hdr">SUBHAS CHANDRA BOSE, THE INA &amp; THE FINAL ANTI-COLONIAL SURGE</text>

  <!-- Political Rupture Column -->
  <g transform="translate(30, 55)">
    <rect width="295" height="280" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2" />
    <rect width="295" height="38" rx="8" fill="#2563EB" />
    <text x="147" y="24" class="cat-title" text-anchor="middle">TRIPURI TO THE ESCAPE</text>

    <rect x="12" y="50" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="20" y="68" class="box-hdr">Tripuri Session (1939, MP)</text>
    <text x="20" y="86" class="box-body">Bose defeated Pattabhi Sitaramayya</text>
    <text x="20" y="102" class="box-body">Govind Ballabh Pant resolution impasse</text>

    <rect x="12" y="124" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="20" y="142" class="box-hdr">Forward Bloc (May 1939)</text>
    <text x="20" y="160" class="box-body">Founded inside Congress; radical left alliance</text>
    <text x="20" y="176" class="box-body">Holwell Monument removal agitation</text>

    <rect x="12" y="198" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="20" y="216" class="box-hdr">The Great Escape (1941)</text>
    <text x="20" y="234" class="box-body">Escaped house arrest as Ziauddin</text>
    <text x="20" y="250" class="box-body">Kabul -> Moscow -> Berlin (Free India Centre)</text>
  </g>

  <!-- Armed Struggle Column -->
  <g transform="translate(352, 55)">
    <rect width="295" height="280" rx="8" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2" />
    <rect width="295" height="38" rx="8" fill="#D97706" />
    <text x="147" y="24" class="cat-title" text-anchor="middle">AZAD HIND FAUJ (INA)</text>

    <rect x="12" y="50" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="20" y="68" class="box-hdr">Arzi Hukumat-e-Azad Hind</text>
    <text x="20" y="86" class="box-body">Singapore (21 Oct 1943); recognized by 9 states</text>
    <text x="20" y="102" class="box-body">'Chalo Dilli'; 'Give me blood, I will give you freedom'</text>

    <rect x="12" y="124" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="20" y="142" class="box-hdr">Rani of Jhansi Regiment</text>
    <text x="20" y="160" class="box-body">Captain Lakshmi Sahgal; all-female combat unit</text>
    <text x="20" y="176" class="box-body">Integrated combat arms, signals, nurses</text>

    <rect x="12" y="198" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="20" y="216" class="box-hdr">Imphal &amp; Kohima Thrust (1944)</text>
    <text x="20" y="234" class="box-body">Subhas Brigade hoisted Tricolor at Moirang</text>
    <text x="20" y="250" class="box-body">Monsoon retreat due to supply line collapse</text>
  </g>

  <!-- Final Surge Column -->
  <g transform="translate(675, 55)">
    <rect width="295" height="280" rx="8" fill="#FEE2E2" stroke="#EF4444" stroke-width="2" />
    <rect width="295" height="38" rx="8" fill="#DC2626" />
    <text x="147" y="24" class="cat-title" text-anchor="middle">POST-WAR REVERBERATIONS</text>

    <rect x="12" y="50" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FCA5A5" />
    <text x="20" y="68" class="box-hdr">Red Fort Trials (Nov 1945)</text>
    <text x="20" y="86" class="box-body">Prem Sahgal, Gurbaksh Dhillon, Shah Nawaz</text>
    <text x="20" y="102" class="box-body">Joint trial united all religious communities</text>

    <rect x="12" y="124" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FCA5A5" />
    <text x="20" y="142" class="box-hdr">Defense Committee</text>
    <text x="20" y="160" class="box-body">Bhulabhai Desai, Tej Bahadur Sapru, Nehru</text>
    <text x="20" y="176" class="box-body">Wauchope commute: sentences remitted</text>

    <rect x="12" y="198" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FCA5A5" />
    <text x="20" y="216" class="box-hdr">RIN Mutiny (Feb 1946)</text>
    <text x="20" y="234" class="box-body">HMIS Talwar ratings struck against racism</text>
    <text x="20" y="250" class="box-body">B.C. Dutt; final military nail in the Raj</text>
  </g>

  <!-- Timeline Banner -->
  <g transform="translate(30, 355)">
    <rect width="940" height="140" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2" />
    <rect width="940" height="30" rx="8" fill="#475569" />
    <text x="470" y="20" class="cat-title" text-anchor="middle">THE FINAL COLLAPSE OF COLONIAL HEGEMONY (1945-1946)</text>

    <text x="25" y="55" class="box-hdr">November 1945: The Red Fort Sensation</text>
    <text x="25" y="70" class="box-body">- Nationwide strikes, police firings in Calcutta, Bombay, and Delhi demanding immediate unconditional release of INA heroes.</text>

    <text x="25" y="95" class="box-hdr">18-23 February 1946: Royal Indian Navy (RIN) Revolt</text>
    <text x="25" y="110" class="box-body">- 20,000 ratings across 78 ships revolted; hoisted Congress, League, and Communist flags; surrendered on Patel's mediation.</text>

    <text x="500" y="55" class="box-hdr">Attlee's Historic Declaration</text>
    <text x="500" y="70" class="box-body">- British PM Clement Attlee conceded that the loyalty of the Indian Armed Forces had vanished, making British rule impossible.</text>

    <text x="500" y="95" class="box-hdr">March 1946: Cabinet Mission Dispatched</text>
    <text x="500" y="110" class="box-body">- Pethick-Lawrence, Stafford Cripps, and A.V. Alexander arrived in India to negotiate transfer of power.</text>
  </g>
</svg>"""

H23_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H23: Modern India - Subhas Chandra Bose, the INA and the Final Surge</title>
{STYLE_BLOCK}
</head>
<body>
<div class="container">
<header>
<p class="kicker">Volume 2 · Modern India · Module H23</p>
<h1>Subhas Chandra Bose, the INA and the Final Surge</h1>
<p>Between the political turbulence of the Tripuri Congress of 1939 in Madhya Pradesh and the Royal Indian Navy Mutiny of 1946, Netaji Subhas Chandra Bose and the Indian National Army unleashed a geopolitical and military offensive that shattered the loyalty of colonial armed forces and accelerated British departure.</p>
</header>

<section class="station" id="h23-s1">
<p class="station-id">Station H23-S1 · Ideological Rift: Tripuri Crisis (1939, MP) and Forward Bloc</p>
<h2>1. Ideological Rift: Tripuri Crisis (1939, MP) and Forward Bloc</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Growing ideological divergence between Subhas Chandra Bose's radical anti-imperialism and Mahatma Gandhi's moderate leadership regarding the approach to the imminent Second World War.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Having served as Congress President at Haripura (1938), <b>Subhas Chandra Bose</b> contested for re-election at the <b>52nd Congress Session at Tripuri (near Jabalpur, Madhya Pradesh)</b> in January 1939. Gandhi sponsored Dr. Bhogaraju Pattabhi Sitaramayya. Bose won decisively by 1,580 votes against Sitaramayya's 1,377 votes. Gandhi publicly declared: <i>'Pattabhi's defeat is my defeat'</i>. At the Tripuri session in March 1939, Govind Ballabh Pant moved a contentious resolution binding the President to nominate the Congress Working Committee strictly in accordance with Gandhi's wishes. When Gandhi declined to recommend names, an organizational deadlock ensued. Refusing to function as a titular puppet, Bose resigned from the Congress presidency on 29 April 1939 at the Calcutta AICC meeting. Dr. Rajendra Prasad was elected President in his place. On 3 May 1939, Bose founded the <b>Forward Bloc</b> within the Indian National Congress to consolidate left-wing anti-imperialist forces.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Bose broke decisively with constitutional restraint, resolving to exploit Britain's wartime vulnerabilities by mobilizing international alliances and armed struggle abroad.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The historic 1939 Congress Session was held at Tripuri (near Jabalpur in Madhya Pradesh). Note that Dr. Rajendra Prasad (not Pattabhi Sitaramayya) succeeded Bose following his resignation.</p>
</div>
</section>

<section class="station" id="h23-s2">
<p class="station-id">Station H23-S2 · The Great Escape and Bose in Europe (1941-1943)</p>
<h2>2. The Great Escape and Bose in Europe (1941-1943)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Bose's detention under house arrest in Calcutta following his anti-war Holwell Monument removal agitation, preventing him from active anti-colonial organizing during World War II.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>In the daring <b>'Great Escape'</b> on the night of 16-17 January 1941, Bose slipped out of his Elgin Road residence disguised as an insurance agent named 'Muhammad Ziauddin'. Assisted by his nephew Sisir Bose and revolutionary Bhagat Ram Talwar, he traveled by train to Peshawar, crossed the rugged tribal frontier into Afghanistan, and secured an Italian passport under the name 'Orlando Mazzotta'. Flying from Moscow, he reached Berlin in April 1941. In Germany, Bose met Adolf Hitler, established the <b>Free India Centre</b> in Berlin, and founded the <b>Free India Legion</b> (comprising 4,500 Indian soldiers captured in North Africa). Here, he was first addressed as <b>'Netaji'</b>, and the salutation <b>'Jai Hind'</b> was coined by Zain-ul-Abideen Hasan. Recognizing that Europe offered limited military utility for an invasion of India, Bose undertook an epic 90-day underwater voyage in February 1943 aboard the German submarine U-180, transferring off Madagascar to the Japanese submarine I-29, arriving at Tokyo in May 1943.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Transferred the theater of Indian armed struggle to Southeast Asia, where hundreds of thousands of Indian expatriates and POWs awaited leadership.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The original idea of the Indian National Army was conceived by General Mohan Singh with Japanese Major Iwaichi Fujiwara in Malaya (1942), not by Subhas Chandra Bose. Bose took over the command from veteran revolutionary Rash Behari Bose in July 1943.</p>
</div>
</section>

<div class="svg-wrap">
{H23_SVG}
</div>

<section class="station" id="h23-s3">
<p class="station-id">Station H23-S3 · Indian National Army and Arzi Hukumat-e-Azad Hind</p>
<h2>3. Indian National Army and Arzi Hukumat-e-Azad Hind</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The fall of Singapore to Japanese forces in February 1942, placing 45,000 British-Indian soldiers into prisoner-of-war camps, ready to take up arms for their motherland's liberation.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Veteran revolutionary <b>Rash Behari Bose</b> convened the Bangkok Conference (June 1942) establishing the Indian Independence League. On 2 July 1943, Subhas Chandra Bose arrived at Singapore. On 4 July, Rash Behari Bose formally transferred leadership of the League and the <b>Indian National Army (Azad Hind Fauj)</b> to Netaji. On <b>21 October 1943</b> at Cathay Cinema hall, Singapore, Netaji proclaimed the <b>Arzi Hukumat-e-Azad Hind</b> (Provisional Government of Free India). It was officially recognized by nine sovereign nations (including Japan, Germany, Italy, and Burma). Netaji gave the historic battle cries: <b>'Chalo Dilli'</b> (On to Delhi) and <b>'Give me blood, and I shall give you freedom'</b>. The INA battalions were named after national icons: Gandhi Brigade, Nehru Brigade, Maulana Azad Brigade, and Subhas Brigade. Netaji established the legendary <b>Rani of Jhansi Regiment</b>, an all-female combat brigade commanded by <b>Captain Lakshmi Sahgal</b> (nee Swaminathan). Japan handed over the Andaman and Nicobar Islands to the Provisional Government, which Netaji rechristened as <b>Shaheed Dweep</b> and <b>Swaraj Dweep</b> in December 1943.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Created a sovereign, internationally recognized Indian government with its own national bank, currency, postal stamps, military code, and armed forces fighting for immediate national liberation.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Remember that Andaman Island was renamed <i>Shaheed Dweep</i> (Martyr Island) and Nicobar Island was renamed <i>Swaraj Dweep</i> (Self-Rule Island) by Netaji on 30 December 1943.</p>
</div>
</section>

<section class="station" id="h23-s4">
<p class="station-id">Station H23-S4 · Imphal-Kohima Campaigns and the Retreat</p>
<h2>4. Imphal-Kohima Campaigns and the Retreat</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The operational imperative to break through the Indo-Burma frontier, seize British military supply bases in Assam, and spark a nationwide civilian uprising across eastern India.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>In March 1944, the INA alongside the Japanese 15th Army launched Operation U-Go across the Chindwin River. The Subhas Brigade commanded by <b>Colonel Shaukat Malik</b> advanced into Manipur. On <b>14 April 1944</b>, Colonel Malik hoisted the National Tricolor at <b>Moirang</b> (Manipur), establishing the first liberated Indian administrative headquarters on the mainland. Concurrently, INA troops advanced to Kohima (Nagaland). However, the offensive was crippled by multiple logistical catastrophes:
(1) Sudden torrential monsoon rains in May-June transformed mountain tracks into impassable quagmires, severing supply lines.
(2) Total Allied air supremacy under Lord Louis Mountbatten and air supply of besieged British forces at Imphal.
(3) Japanese withdrawal of air cover and acute starvation and malaria among INA ranks.
Netaji ordered a heroic strategic retreat back to Burma. Following Japan's surrender in August 1945, Netaji reportedly died in a plane crash at Taihoku airfield, Taiwan on 18 August 1945.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Though militarily thrown back at Imphal, the heroism of the INA electrified the Indian public, transforming captured INA soldiers into supreme national martyrs.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The INA hoisted the National Flag on Indian mainland soil at Moirang, Manipur on 14 April 1944 under Colonel Shaukat Malik.</p>
</div>
</section>

<section class="station" id="h23-s5">
<p class="station-id">Station H23-S5 · INA Trials at Red Fort and Popular Mass Explosion (1945-1946)</p>
<h2>5. INA Trials at Red Fort and Popular Mass Explosion (1945-1946)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The colonial government's colossal political blunder of staging public court-martials of captured INA officers inside Delhi's Red Fort on charges of treason and waging war against the King-Emperor.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>In November 1945, the British chose three senior INA officers for a joint trial: <b>Major General Shah Nawaz Khan</b> (Muslim), <b>Colonel Prem Kumar Sahgal</b> (Hindu), and <b>Colonel Gurbaksh Singh Dhillon</b> (Sikh). By putting a Hindu, Muslim, and Sikh on trial together, the colonial authorities inadvertently created an irresistible symbol of composite Indian national unity. The country exploded in protest:
- The Congress formed the <b>INA Defence Committee</b>, with distinguished legal luminaries including <b>Bhulabhai Desai</b>, <b>Sir Tej Bahadur Sapru</b>, <b>K.N. Katju</b>, and <b>Jawaharlal Nehru</b> (who donned his barrister's gown after 25 years) arguing the defense case at the Red Fort.
- Massive street demonstrations erupted in Calcutta, Bombay, Lahore, and Karachi; municipal employees, students, and railwaymen struck work.
- Although the military tribunal found the officers guilty, Commander-in-Chief General Claude Auchinleck was forced to commute and remit their sentences in January 1946 due to overwhelming fear of total military mutiny.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The INA trials dismantled the colonial illusion of criminal treason, proving that Indian armed forces personnel regarded British authority as illegitimate.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Bhulabhai Desai was the lead defense counsel in the Red Fort trials; Jawaharlal Nehru and Tej Bahadur Sapru joined the team, but Desai delivered the masterful closing constitutional argument.</p>
</div>
</section>

<section class="station" id="h23-s6">
<p class="station-id">Station H23-S6 · The Royal Indian Navy (RIN) Mutiny of February 1946</p>
<h2>6. The Royal Indian Navy (RIN) Mutiny of February 1946</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Racial discrimination, abusive British officers, unpalatable food, and the arrest of naval rating <b>B.C. Dutt</b> for painting 'Quit India' slogans on the hull of HMIS Talwar.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>On <b>18 February 1946</b>, 1,100 naval ratings of the signal training ship <b>HMIS Talwar</b> at Bombay launched a hunger strike. The rebellion spread instantaneously to 78 ships, 20 shore establishments, and 20,000 ratings across Bombay, Karachi, Madras, and Calcutta. The ratings elected a <b>Naval Central Strike Committee</b> headed by <b>M.S. Khan</b> and Madan Singh. They replaced British naval ensigns with the tied-together flags of the Congress, Muslim League, and Communist Party. In Bombay, hundreds of thousands of textile workers and citizens joined the ratings; British troops opened fire on street crowds, killing over 250 protestors. Sympathy strikes broke out in the Royal Indian Air Force (RIAF) camps at Bombay, Karachi, and Ambala, and the Indian Signal Corps at Jabalpur (Madhya Pradesh). On <b>23 February 1946</b>, realizing the international geopolitical context, <b>Sardar Vallabhbhai Patel</b> and <b>M.A. Jinnah</b> intervened, persuading the Strike Committee to surrender, assuring them that national parties would prevent victimization. The ratings surrendered, issuing their proud final statement: <i>'We surrender to India, not to Britain'</i>.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The RIN Mutiny was the final fatal blow to British imperial rule. British Prime Minister Clement Attlee realized that the coercive pillar of the Raj - the native armed forces - had collapsed, announcing the dispatch of the Cabinet Mission on 19 February 1946.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The RIN strike began on HMIS Talwar on 18 February 1946; note that the Indian Signal Corps at Jabalpur (MP) also mutinied in sympathy.</p>
</div>
</section>

<section class="mains">
<h3>MPPSC Mains Answer Engineering: Bose, INA & The Final Surge</h3>

<p><b>3-Marker: Tripuri Congress Session (1939)</b></p>
<p>Held in March 1939 at Tripuri near Jabalpur, Madhya Pradesh. Subhas Chandra Bose defeated Gandhi's preferred candidate Dr. Pattabhi Sitaramayya for the presidency. Following the divisive Pant Resolution and differences with Gandhi, Bose resigned to found the Forward Bloc on 3 May 1939.</p>

<p><b>5-Marker: Examine the impact of the INA Trials and the RIN Mutiny on the British decision to leave India.</b></p>
<ul>
<li><b>Unprecedented Popular Mobilization:</b> The joint Red Fort trial of Sahgal, Dhillon, and Khan (Hindu, Sikh, Muslim) unified all religious communities, sparking nationwide street protests and municipal strikes.</li>
<li><b>Collapse of Military Loyalty:</b> The RIN Mutiny (18 February 1946) involving 20,000 ratings across 78 naval vessels and RIAF strikes proved that Indian soldiers would no longer fire on their fellow countrymen.</li>
<li><b>Loss of Coercive Apparatus:</b> British colonial rule relied fundamentally on the native army and police; once this coercive pillar collapsed, maintaining imperial governance became impossible.</li>
<li><b>Immediate Imperial Surrender:</b> British Prime Minister Clement Attlee dispatched the Cabinet Mission in March 1946 to negotiate an orderly transfer of power.</li>
</ul>

<p><b>11-Marker: Critically evaluate the contribution of Netaji Subhas Chandra Bose and the Azad Hind Fauj (INA) to India's freedom struggle.</b></p>
<p><b>Structure Blueprint:</b></p>
<ul>
<li><b>Introduction:</b> Subhas Chandra Bose and the INA opened an international military front against British imperialism during World War II, providing the decisive kinetic catalyst that accelerated the final collapse of the British Raj.</li>
<li><b>Geopolitical Statecraft & Military Strategy:</b>
  - <i>Exploiting International Crisis:</i> Transferred the anti-colonial struggle abroad through the Free India Centre in Berlin and the Provisional Government of Free India (Arzi Hukumat-e-Azad Hind) in Singapore (1943).
  - <i>Military Offensive:</i> Deployed 40,000 INA soldiers across the Burma-Manipur border; hoisted the National Tricolor at Moirang (Manipur) on 14 April 1944.
  - <i>Progressive Inclusivity:</i> Pioneered the Rani of Jhansi Regiment under Captain Lakshmi Sahgal, setting a historic precedent of female combat participation.</li>
<li><b>Shattering Imperial Ideological Foundations:</b>
  - Replaced colonial racial and caste divisions with pure patriotic secularism (exemplified by the triumvirate of Sahgal, Dhillon, and Khan).
  - Coined universal national symbols: the greeting 'Jai Hind', the national slogan 'Chalo Dilli', and Rabindranath Tagore's 'Jana Gana Mana' as the national anthem.</li>
<li><b>Post-War Reverberations & The Final Catalyst:</b>
  - The Red Fort trials created an explosive wave of anti-colonial fury across India.
  - Directly inspired the Royal Indian Navy (RIN) Mutiny of February 1946 and sympathetic mutinies in the Air Force and Jabalpur Signal Corps.
  - Compelled British PM Clement Attlee to acknowledge that Netaji's INA and the resulting destruction of loyalty within the Indian armed forces was the chief factor compelling Britain's withdrawal.</li>
<li><b>Conclusion:</b> Netaji Subhas Chandra Bose transformed the Indian independence movement from an internal domestic protest into a heroic sovereign military campaign, leaving an indelible imprint on the armed forces and patriotic ethos of modern India.</li>
</ul>
</section>
</div>
</body>
</html>
"""

with open("history/book/src/23-subhas-bose-ina-final-surge.html", "w", encoding="utf-8") as f:
    f.write(H23_HTML)

print("H23 written successfully!")

