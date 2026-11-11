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

H21_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 520" width="1000" height="520" role="img" aria-labelledby="svg-rev-title svg-rev-desc">
  <title id="svg-rev-title">Two Waves of Indian Revolutionary Movements (1902-1935)</title>
  <desc id="svg-rev-desc">Structural matrix illustrating Phase I militant underground networks and Phase II socialist ideological transformation under HSRA and Chittagong.</desc>
  <style>
    .cat-title { font-family: Arial, sans-serif; font-weight: bold; font-size: 15px; fill: #FFFFFF; }
    .box-hdr { font-family: Arial, sans-serif; font-size: 13px; font-weight: bold; fill: #0F172A; }
    .box-body { font-family: Arial, sans-serif; font-size: 11px; fill: #334155; }
    .main-hdr { font-family: Arial, sans-serif; font-weight: bold; font-size: 19px; fill: #854D0E; text-anchor: middle; }
  </style>

  <rect width="1000" height="520" fill="#F8FAFC" rx="10" />
  <text x="500" y="34" class="main-hdr">CHRONOLOGICAL &amp; IDEOLOGICAL MATRIX: REVOLUTIONARY STRUGGLE</text>

  <!-- Phase 1 Column -->
  <g transform="translate(30, 55)">
    <rect width="450" height="280" rx="8" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2" />
    <rect width="450" height="38" rx="8" fill="#D97706" />
    <text x="225" y="24" class="cat-title" text-anchor="middle">PHASE I: INDIVIDUAL HEROISM &amp; ASSASSINATIONS (1902-1917)</text>

    <rect x="15" y="50" width="420" height="65" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="25" y="68" class="box-hdr">Maharashtra Epicenter</text>
    <text x="25" y="86" class="box-body">Chapekar Brothers (Damodar &amp; Balkrishna): Assassinated Plague Commissioner Rand (1897)</text>
    <text x="25" y="102" class="box-body">V.D. Savarkar: Mitra Mela (1899) and Abhinav Bharat Society (1904)</text>

    <rect x="15" y="125" width="420" height="65" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="25" y="143" class="box-hdr">Bengal Epicenter</text>
    <text x="25" y="161" class="box-body">Anushilan Samiti (P. Mitra, Barindra Ghosh); Yugantar weekly newspaper</text>
    <text x="25" y="177" class="box-body">Alipore Bomb Case (1908): Khudiram Bose and Prafulla Chaki attempted Kingsford</text>

    <rect x="15" y="200" width="420" height="65" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="25" y="218" class="box-hdr">International Outposts</text>
    <text x="25" y="236" class="box-body">India House, London (Shyamji Krishna Varma; Madan Lal Dhingra shot Curzon Wyllie 1909)</text>
    <text x="25" y="252" class="box-body">Ghadar Party, San Francisco (1913): Lala Har Dayal, Sohan Singh Bhakna, Kartar Singh Sarabha</text>
  </g>

  <!-- Phase 2 Column -->
  <g transform="translate(520, 55)">
    <rect width="450" height="280" rx="8" fill="#FEE2E2" stroke="#EF4444" stroke-width="2" />
    <rect width="450" height="38" rx="8" fill="#DC2626" />
    <text x="225" y="24" class="cat-title" text-anchor="middle">PHASE II: MASS SOCIALIST REVOLUTION &amp; ARMED DIRECT ACTION (1922-1935)</text>

    <rect x="15" y="50" width="420" height="65" rx="5" fill="#FFFFFF" stroke="#FCA5A5" />
    <text x="25" y="68" class="box-hdr">HRA to HSRA Transformation</text>
    <text x="25" y="86" class="box-body">HRA (Kanpur 1924): Ram Prasad Bismil, Ashfaqulla Khan, Sachindra Sanyal; Kakori (1925)</text>
    <text x="25" y="102" class="box-body">HSRA (Delhi 1928): Bhagat Singh, Chandrashekhar Azad adopted Marxist-Socialist manifesto</text>

    <rect x="15" y="125" width="420" height="65" rx="5" fill="#FFFFFF" stroke="#FCA5A5" />
    <text x="25" y="143" class="box-hdr">Direct Political Defiance</text>
    <text x="25" y="161" class="box-body">Saunders Assassination (Lahore 1928) avenging Lala Lajpat Rai's death from lathi blows</text>
    <text x="25" y="177" class="box-body">Central Assembly Bombing (8 April 1929): Bhagat Singh and Batukeshwar Dutt; 'Inquilab Zindabad'</text>

    <rect x="15" y="200" width="420" height="65" rx="5" fill="#FFFFFF" stroke="#FCA5A5" />
    <text x="25" y="218" class="box-hdr">Chittagong Armoury Raid (1930)</text>
    <text x="25" y="236" class="box-body">Masterda Surya Sen and Indian Republican Army; captured British armouries (18 April 1930)</text>
    <text x="25" y="252" class="box-body">Pritilata Waddedar (Pahartali Club raid); Kalpana Datta; Suniti Choudhury and Santi Ghosh</text>
  </g>

  <!-- MP and Martyrdom Bottom Banner -->
  <g transform="translate(30, 355)">
    <rect width="940" height="140" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2" />
    <rect width="940" height="30" rx="8" fill="#475569" />
    <text x="470" y="20" class="cat-title" text-anchor="middle">MADHYA PRADESH CONNECTIONS &amp; SUPREME MARTYRDOMS</text>

    <text x="25" y="55" class="box-hdr">Chandrashekhar Azad (1906-1931)</text>
    <text x="25" y="70" class="box-body">- Born at Bhavra (now Chandra Shekhar Azad Nagar, Alirajpur district, Madhya Pradesh).</text>
    <text x="25" y="86" class="box-body">- Commanded HSRA; lived undercover near Orchha (Jhansi); attained martyrdom at Alfred Park, Allahabad (27 Feb 1931).</text>

    <text x="500" y="55" class="box-hdr">Lahore Martyrdom (23 March 1931)</text>
    <text x="500" y="70" class="box-body">- Bhagat Singh, Shivaram Rajguru, and Sukhdev Thapar executed in Lahore Central Jail; celebrated as Shaheed Diwas.</text>
    <text x="500" y="86" class="box-body">- Jatin Das attained martyrdom after historic 63-day hunger strike in Lahore Jail demanding political prisoner rights.</text>
  </g>
</svg>"""

H21_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H21: Modern India - Revolutionary Movements for Indian Independence</title>
{STYLE_BLOCK}
</head>
<body>
<div class="container">
<header>
<p class="kicker">Volume 2 · Modern India · Module H21</p>
<h1>Revolutionary Movements for Indian Independence</h1>
<p>Parallel to constitutional and mass Gandhian agitations ran the heroic current of Indian revolutionary nationalism, wherein courageous youth staked their lives in secret underground organizations to dismantle the terror of British colonial rule and establish a free, socialist democratic republic.</p>
</header>

<section class="station" id="h21-s1">
<p class="station-id">Station H21-S1 · First Phase in Bengal and Maharashtra (1902-1917)</p>
<h2>1. First Phase in Bengal and Maharashtra (1902-1917)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The disillusionment caused by the collapse of the Swadeshi Movement following the Surat Split (1907), severe colonial police brutalities, and lack of an active political outlet for patriotic youth.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>(1) <b>Maharashtra</b>: In 1897, the <b>Chapekar Brothers</b> (Damodar and Balkrishna) assassinated Walter Charles Rand, the tyrannical Plague Commissioner of Pune. In 1899, <b>Vinayak Damodar Savarkar</b> and his brother Ganesh Savarkar founded the <i>Mitra Mela</i> in Nashik, which expanded into the secret revolutionary society <b>Abhinav Bharat</b> in 1904. In 1909, Anant Laxman Kanhere shot dead Nashik District Magistrate A.M.T. Jackson.
(2) <b>Bengal</b>: The <b>Anushilan Samiti</b> was established in 1902 by Pramathanath Mitra (P. Mitra), Jatindranath Banerjee, and Barindra Kumar Ghosh. In 1906, Barindra Ghosh and Bhupendranath Datta started the weekly revolutionary journal <i>Yugantar</i>. On 30 April 1908 at Muzaffarpur, <b>Khudiram Bose</b> (aged 18) and <b>Prafulla Chaki</b> threw a bomb at the carriage of tyrannical Magistrate Kingsford; Prafulla shot himself, while Khudiram was hanged on 11 August 1908. The incident led to the famous <b>Alipore Bomb Conspiracy Case</b>, where Aurobindo Ghosh was brilliantly defended and acquitted by Chittaranjan Das.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Struck psychological fear into the colonial administrative hierarchy, inspiring an entire generation of Indian youth with fearless commitment to armed resistance.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Khudiram Bose threw the bomb at Muzaffarpur (Bihar), but the resulting trial was held as the Alipore Conspiracy Case in Calcutta.</p>
</div>
</section>

<section class="station" id="h21-s2">
<p class="station-id">Station H21-S2 · Revolutionary Activities Abroad: Ghadar and Komagata Maru</p>
<h2>2. Revolutionary Activities Abroad: Ghadar and Komagata Maru</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Colonial police surveillance in India forced revolutionaries to establish overseas safe havens in London, Paris, Berlin, and San Francisco to secure modern weapons and finance.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>(1) <b>London and Paris</b>: Shyamji Krishna Varma established <b>India House</b> and the Indian Home Rule Society in London (1905), alongside his journal <i>The Indian Sociologist</i>. In July 1909, <b>Madan Lal Dhingra</b> assassinated Sir William Hutt Curzon Wyllie. <b>Bhikaji Rustom Cama</b> ('Mother of the Indian Revolution') unfurled the first design of the Indian national flag at the International Socialist Congress in Stuttgart, Germany in August 1907.
(2) <b>Ghadar Movement (USA & Canada)</b>: Founded on 1 November 1913 at San Francisco as the Pacific Coast Hindustan Association by <b>Lala Har Dayal</b>, <b>Sohan Singh Bhakna</b> (President), <b>Kartar Singh Sarabha</b>, and Kashiram. Their weekly paper <i>The Ghadar</i> proclaimed the motto: <i>'Wanted Brave Soldiers to Stir up Rebellion in India'</i>.
(3) <b>Komagata Maru Incident (1914)</b>: A Japanese steamship chartered by Gurdit Singh carrying 376 Indian passengers was turned back from Vancouver due to discriminatory Canadian immigration laws. Upon returning to Budge Budge (Calcutta) in September 1914, police opened fire, killing 20 passengers and triggering widespread armed revolts organized by Rash Behari Bose and Sachin Sanyal.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Internationalized the Indian freedom struggle across Europe and North America, forging links with global anti-imperialist networks.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Sohan Singh Bhakna was the founding President of the Ghadar Party, while Lala Har Dayal served as its General Secretary and ideological chief.</p>
</div>
</section>

<div class="svg-wrap">
{H21_SVG}
</div>

<section class="station" id="h21-s3">
<p class="station-id">Station H21-S3 · Inter-War Transformation: HRA and Kakori Action (1925)</p>
<h2>3. Inter-War Transformation: HRA and Kakori Action (1925)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The abrupt withdrawal of the Non-Cooperation Movement in February 1922 left thousands of young nationalists thoroughly demoralized and questioning the efficacy of Gandhian non-violence.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>In October 1924 at Kanpur, young revolutionaries led by <b>Ram Prasad Bismil</b>, <b>Sachindra Nath Sanyal</b> (author of <i>Bandi Jeevan</i>), <b>Jogesh Chandra Chatterjee</b>, and <b>Chandrashekhar Azad</b> founded the <b>Hindustan Republican Association (HRA)</b>. Their constitution envisioned an organized armed revolution to overthrow British rule and establish the 'Federal Republic of the United States of India'. To procure modern firearms and ammunition, HRA planned the daring <b>Kakori Train Action</b>. On <b>9 August 1925</b>, ten revolutionaries led by Ram Prasad Bismil, Ashfaqulla Khan, Rajendra Lahiri, and Chandrashekhar Azad stopped the 8-Down passenger train near Kakori (near Lucknow) and seized the British railway government treasury chest. The colonial government arrested dozens. Following a lengthy trial, four leaders were hanged in December 1927: Ram Prasad Bismil (Gorakhpur Jail), Ashfaqulla Khan (Faizabad Jail), Roshan Singh (Naini Jail, Allahabad), and Rajendra Lahiri (Gonda Jail). Sachindra Sanyal was sentenced to life imprisonment in the Cellular Jail (Andamans).</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The supreme sacrifice of Bismil and Ashfaqulla Khan became legendary, demonstrating sublime Hindu-Muslim revolutionary solidarity and inspiring the second wave of revolutionaries under Bhagat Singh.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Ashfaqulla Khan was the first Muslim revolutionary to be hanged for conspiracy against British rule in the 20th-century national struggle. Chandrashekhar Azad was present at Kakori but evaded arrest.</p>
</div>
</section>

<section class="station" id="h21-s4">
<p class="station-id">Station H21-S4 · HSRA and Bhagat Singh: Ideological Evolution to Socialism</p>
<h2>4. HSRA and Bhagat Singh: Ideological Evolution to Socialism</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The brutal lathi-charge in Lahore on 30 October 1928 led by British Police Superintendent J.A. Scott against an anti-Simon Commission procession, resulting in the death of revered nationalist leader Lala Lajpat Rai on 17 November 1928.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>In September 1928 at Feroz Shah Kotla, Delhi, the HRA was reorganized as the <b>Hindustan Socialist Republican Association (HSRA)</b> under the ideological guidance of <b>Bhagat Singh</b> and commander-in-chief <b>Chandrashekhar Azad</b>, explicitly committing the movement to Marxist-socialist liberation: ending the exploitation of man by man.
(1) <b>Saunders Assassination (17 December 1928)</b>: To avenge Lala Lajpat Rai's death, Bhagat Singh, Shivaram Rajguru, and Sukhdev shot dead Assistant Police Superintendent J.P. Saunders outside Lahore police headquarters; Chandrashekhar Azad covered their escape, shooting Head Constable Chanan Singh.
(2) <b>Central Assembly Bombing (8 April 1929)</b>: To protest the repressive Public Safety Bill and Trade Disputes Bill, Bhagat Singh and <b>Batukeshwar Dutt</b> threw two low-intensity, non-lethal smoke bombs into the empty benches of the Central Legislative Assembly in Delhi. They showered leaflets quoting French anarchist Valliant: <i>'It takes a loud voice to make the deaf hear'</i>, and raised the historic slogan: <b>'Inquilab Zindabad'</b> (Long Live the Revolution). They deliberately did not flee, choosing trial to transform colonial courtrooms into platforms of revolutionary propaganda.
(3) <b>Historic Hunger Strike</b>: In Lahore Central Jail, Bhagat Singh and comrades undertook a fast demanding equal rights for political prisoners. <b>Jatin Das</b> attained martyrdom on 13 September 1929 after an epic 63-day hunger strike.
(4) <b>Martyrdom</b>: In the Lahore Conspiracy Case, Bhagat Singh, Sukhdev, and Rajguru were sentenced to death. They were secretly hanged on the evening of <b>23 March 1931</b> in Lahore Central Jail, their bodies surreptitiously cremated on the banks of the Sutlej at Hussainiwala.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Bhagat Singh's intellectual writings (including his seminal essay <i>Why I am an Atheist</i>) permanently transformed Indian revolutionary nationalism from romantic terrorism into a disciplined socialist ideological framework.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Bhagat Singh and Batukeshwar Dutt threw bombs into the Central Legislative Assembly; Batukeshwar Dutt was NOT hanged, but sentenced to transportation for life in the Andamans. Only Bhagat Singh, Rajguru, and Sukhdev were executed on 23 March 1931.</p>
</div>
</section>

<section class="station" id="h21-s5">
<p class="station-id">Station H21-S5 · Surya Sen and the Chittagong Armoury Raid (1930)</p>
<h2>5. Surya Sen and the Chittagong Armoury Raid (1930)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The desire to shatter the myth of British imperial invincibility by executing a synchronized military seizure of an entire colonial district.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>In Chittagong (now Bangladesh), schoolteacher <b>Surya Sen</b> (affectionately called <b>'Masterda'</b>) organized the Chittagong branch of the Indian Republican Army. On the night of <b>18 April 1930</b>, sixty-five young revolutionaries executed a coordinated raid: they captured the Police Armoury, cut telegraph and telephone wires, derailed the railway line, and seized the Auxiliary Forces armoury. Surya Sen hoisted the National Tricolor, took the salute, and proclaimed a <b>Provisional Revolutionary Government</b>. Facing overwhelming British counter-attacks, the revolutionaries retreated to the <b>Jalalabad Hills</b>, fighting a pitched battle on 22 April 1930 against British troops armed with machine guns, where 12 revolutionaries attained martyrdom.
<b>Prominent Women Revolutionaries:</b>
- <b>Pritilata Waddedar</b> led an armed attack on the European Club at Pahartali on 23 September 1932; wounded, she consumed potassium cyanide to avoid colonial capture.
- <b>Kalpana Datta</b> fought alongside Surya Sen, was arrested, and sentenced to life transportation.
- Schoolgirls <b>Santi Ghosh</b> and <b>Suniti Choudhury</b> shot dead Comilla District Magistrate C.G.B. Stevens in December 1931.
- <b>Bina Das</b> fired at Bengal Governor Stanley Jackson at point-blank range during the Calcutta University Convocation in February 1932.
Surya Sen was betrayed, arrested in February 1933, subjected to brutal torture, and hanged on 12 January 1934.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>The Chittagong uprising proved that determined Indian youths could seize state apparatus and wage conventional positional warfare against colonial troops, setting a glorious precedent of armed mass courage.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The Chittagong Armoury Raid occurred on 18 April 1930, coinciding with Mahatma Gandhi's Civil Disobedience Movement, demonstrating the complementary intensity of non-violent and armed struggles.</p>
</div>
</section>

<section class="station" id="h21-s6">
<p class="station-id">Station H21-S6 · Central India and Chandrashekhar Azad (Bhavra, MP)</p>
<h2>6. Central India and Chandrashekhar Azad (Bhavra, MP)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The relentless pursuit by British CID detectives across northern India forced HSRA leadership to seek operational underground redoubts in the rugged forests and princely domains of Bundelkhand and Malwa.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p><b>Chandrashekhar Azad</b> was born on <b>23 July 1906 at Bhavra village</b> (now named Chandra Shekhar Azad Nagar, in Alirajpur district, Madhya Pradesh). During the Non-Cooperation Movement at age 15 in Varanasi, he was arrested; when asked by the magistrate, he famously answered: <i>Name: Azad (Free); Father's Name: Swatantrata (Independence); Residence: Jail</i>. Following the Kakori trials, Azad operated undercover for years in the ravines of the Satar River near <b>Orchha (Tikamgarh, MP)</b>, living under the guise of 'Pandit Harishankar Brahmachari' at a forest hut, training HSRA cadres in shooting and bomb-making. He maintained secret contacts across Bhopal, Gwalior, and Jabalpur. On <b>27 February 1931</b>, betrayed by an informer at <b>Alfred Park, Allahabad</b>, Azad was surrounded by armed police under Superintendent J.R.H. Nott-Bower. He fought a heroic solitary gun battle for thirty minutes with his Colt pistol, killing three policemen and injuring Nott-Bower. True to his vow that he would never be taken alive by the British, Azad fired his final remaining bullet into his own right temple, attaining eternal martyrdom as a free man.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Azad's invincible resolve and ultimate sacrifice in Madhya Pradesh and Allahabad made him an immortal symbol of Indian fearless resistance.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Azad was born in Bhavra, Alirajpur district (formerly Jhabua district), Madhya Pradesh. Note that his operational underground camp was near the Satar river in Orchha (Bundelkhand).</p>
</div>
</section>

<section class="mains">
<h3>MPPSC Mains Answer Engineering: Revolutionary Movements for Independence</h3>

<p><b>3-Marker: Hindustan Socialist Republican Association (HSRA)</b></p>
<p>Formed in September 1928 at Feroz Shah Kotla, Delhi, by Bhagat Singh, Chandrashekhar Azad, and Sukhdev by transforming the earlier HRA. It adopted Marxist-socialist principles, aiming to overthrow British rule and eradicate capitalist exploitation through organized mass revolution.</p>

<p><b>5-Marker: Describe Chandrashekhar Azad's life, his Madhya Pradesh roots, and his contribution to the national movement.</b></p>
<ul>
<li><b>Birth and Early Life:</b> Born on 23 July 1906 at Bhavra village (Alirajpur district, MP); joined the Non-Cooperation Movement at age 15 in Varanasi, proudly declaring his name as 'Azad'.</li>
<li><b>Organizational Leadership:</b> Co-founded HRA (1924); participated in the Kakori Train Action (1925); reorganized HSRA at Delhi (1928) as Commander-in-Chief.</li>
<li><b>Madhya Pradesh Underground Base:</b> Lived undercover near Orchha (Tikamgarh district) as 'Pandit Harishankar Brahmachari', training cadres in firearms and bomb manufacturing.</li>
<li><b>Supreme Martyrdom:</b> Surrounded by police at Alfred Park, Allahabad on 27 February 1931, fought valiantly alone, and fulfilled his sacred pledge never to be captured alive by shooting himself with his final bullet.</li>
</ul>

<p><b>11-Marker: Analyze the ideological and tactical evolution of Indian revolutionary movements from romantic heroism to scientific socialism between 1900 and 1935.</b></p>
<p><b>Structure Blueprint:</b></p>
<ul>
<li><b>Introduction:</b> The revolutionary trajectory in India was not an irrational sequence of violent outbursts, but an intensely intellectual, evolutionary journey moving from individual retaliatory assassinations to a mature, organized socialist ideology.</li>
<li><b>First Phase (1900-1917): Romantic Heroism & Retribution:</b>
  - <i>Inspiration:</i> Russian Narodniks, Italian Carbonari, and Irish Sinn Fein; focused on assassinating unpopular British despots (Rand, Curzon Wyllie, Kingsford).
  - <i>Ideology:</i> Deeply fused with Hindu religious symbolism (Kali oaths in Anushilan Samiti, Gita recitations, Shivaji utsavs).
  - <i>Limitations:</i> Lacked a mass socio-economic program and failed to attract minority communities, operating purely as elite conspiratorial cells.</li>
<li><b>Inter-War Transition & The Turning Point (1922-1925):</b>
  - Frustration with the abrupt suspension of Non-Cooperation redirected energy toward underground mobilization.
  - Formation of HRA (1924) and Kakori Action (1925); Sachindra Sanyal's <i>Bandi Jeevan</i> articulated an all-India federal republic.</li>
<li><b>Second Phase (1928-1935): Scientific Socialism & Mass Consciousness:</b>
  - <i>Addition of 'Socialist':</i> In September 1928, HSRA under Bhagat Singh formally incorporated socialism, influenced by the Russian Bolshevik Revolution.
  - <i>Redefining Revolution:</i> In court statements and his treatise <i>Why I am an Atheist</i>, Bhagat Singh clarified: 'Revolution does not mean mere bomb and pistol, but the change of the established order of things based on injustice.'
  - <i>Targeting Ideology, Not Individuals:</i> The Central Assembly bomb (8 April 1929) was intentionally non-lethal, designed to awaken public consciousness against anti-labor statutes.
  - <i>Gender Inclusion:</i> Mass involvement of women warriors like Pritilata Waddedar, Kalpana Datta, Bina Das, and Durga Bhabhi.</li>
<li><b>Conclusion:</b> By transitioning from individual terror to scientific socialism, the revolutionaries provided the freedom struggle with ideological clarity, radicalized the Indian National Congress toward the declaration of Purna Swaraj (1929) and Karachi Economic Resolutions (1931), and left an indelible legacy of egalitarian democracy.</li>
</ul>
</section>
</div>
</body>
</html>
"""

with open("history/book/src/21-revolutionary-movements.html", "w", encoding="utf-8") as f:
    f.write(H21_HTML)

print("H21 written successfully!")

