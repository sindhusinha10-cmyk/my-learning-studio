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

H18_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 520" width="1000" height="520" role="img" aria-labelledby="svg-reform-title svg-reform-desc">
  <title id="svg-reform-title">Nineteenth-Century Indian Socio-Religious Reform Currents</title>
  <desc id="svg-reform-desc">Taxonomic breakdown of Reformist, Revivalist, and Subaltern Anti-Caste streams across British India.</desc>
  <style>
    .cat-title { font-family: Arial, sans-serif; font-weight: bold; font-size: 15px; fill: #FFFFFF; }
    .box-hdr { font-family: Arial, sans-serif; font-size: 13px; font-weight: bold; fill: #0F172A; }
    .box-body { font-family: Arial, sans-serif; font-size: 11px; fill: #334155; }
    .main-hdr { font-family: Arial, sans-serif; font-weight: bold; font-size: 19px; fill: #854D0E; text-anchor: middle; }
  </style>

  <rect width="1000" height="520" fill="#F8FAFC" rx="10" />
  <text x="500" y="34" class="main-hdr">19TH CENTURY SOCIO-RELIGIOUS REFORM CURRENTS &amp; STATUTORY MILESTONES</text>

  <!-- Reformist Stream -->
  <g transform="translate(30, 55)">
    <rect width="295" height="280" rx="8" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2" />
    <rect width="295" height="38" rx="8" fill="#2563EB" />
    <text x="147" y="24" class="cat-title" text-anchor="middle">REFORMIST CURRENTS</text>

    <rect x="12" y="50" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="20" y="68" class="box-hdr">Brahmo Samaj (1828)</text>
    <text x="20" y="86" class="box-body">Raja Ram Mohan Roy; Debendranath Tagore</text>
    <text x="20" y="102" class="box-body">Rational monotheism, anti-Sati, anti-idolatry</text>

    <rect x="12" y="124" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="20" y="142" class="box-hdr">Prarthana Samaj (1867)</text>
    <text x="20" y="160" class="box-body">Atmaram Pandurang; M.G. Ranade</text>
    <text x="20" y="176" class="box-body">Inter-dining, inter-caste marriage, widow uplift</text>

    <rect x="12" y="198" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#BFDBFE" />
    <text x="20" y="216" class="box-hdr">Aligarh Movement (1875)</text>
    <text x="20" y="234" class="box-body">Sir Syed Ahmad Khan; MAO College</text>
    <text x="20" y="250" class="box-body">Scientific temper, Western education for Muslims</text>
  </g>

  <!-- Revivalist Stream -->
  <g transform="translate(352, 55)">
    <rect width="295" height="280" rx="8" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2" />
    <rect width="295" height="38" rx="8" fill="#D97706" />
    <text x="147" y="24" class="cat-title" text-anchor="middle">REVIVALIST CURRENTS</text>

    <rect x="12" y="50" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="20" y="68" class="box-hdr">Arya Samaj (1875)</text>
    <text x="20" y="86" class="box-body">Swami Dayananda Saraswati (Satyarth Prakash)</text>
    <text x="20" y="102" class="box-body">'Go Back to the Vedas', Shuddhi, DAV colleges</text>

    <rect x="12" y="124" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="20" y="142" class="box-hdr">Ramakrishna Mission (1897)</text>
    <text x="20" y="160" class="box-body">Swami Vivekananda (Chicago 1893)</text>
    <text x="20" y="176" class="box-body">Neo-Vedanta, practical service, universalism</text>

    <rect x="12" y="198" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#FDE68A" />
    <text x="20" y="216" class="box-hdr">Deoband Movement (1866)</text>
    <text x="20" y="234" class="box-body">Muhammad Qasim Nanautavi, Rashid Gangohi</text>
    <text x="20" y="250" class="box-body">Orthodox revival, anti-British nationalist spirit</text>
  </g>

  <!-- Subaltern Anti-Caste Stream -->
  <g transform="translate(675, 55)">
    <rect width="295" height="280" rx="8" fill="#DCFCE7" stroke="#10B981" stroke-width="2" />
    <rect width="295" height="38" rx="8" fill="#059669" />
    <text x="147" y="24" class="cat-title" text-anchor="middle">SUBALTERN / ANTI-CASTE</text>

    <rect x="12" y="50" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#A7F3D0" />
    <text x="20" y="68" class="box-hdr">Satyashodhak Samaj (1873)</text>
    <text x="20" y="86" class="box-body">Jyotirao Phule (Gulamgiri, 1873)</text>
    <text x="20" y="102" class="box-body">Anti-Brahmanical hegemony, female education</text>

    <rect x="12" y="124" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#A7F3D0" />
    <text x="20" y="142" class="box-hdr">SNDP Yogam (1903)</text>
    <text x="20" y="160" class="box-body">Sri Narayana Guru (Aruvippuram, 1888)</text>
    <text x="20" y="176" class="box-body">'One Caste, One Religion, One God for Man'</text>

    <rect x="12" y="198" width="271" height="66" rx="5" fill="#FFFFFF" stroke="#A7F3D0" />
    <text x="20" y="216" class="box-hdr">Self-Respect Movement (1925)</text>
    <text x="20" y="234" class="box-body">E.V. Ramasamy Periyar</text>
    <text x="20" y="250" class="box-body">Rationalism, priestless weddings, Dalit dignity</text>
  </g>

  <!-- Statutory Timeline Banner -->
  <g transform="translate(30, 355)">
    <rect width="940" height="140" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2" />
    <rect width="940" height="30" rx="8" fill="#475569" />
    <text x="470" y="20" class="cat-title" text-anchor="middle">KEY COLONIAL SOCIAL REFORM STATUTES</text>

    <text x="25" y="55" class="box-hdr">1829: Sati Abolition Act (Regulation XVII)</text>
    <text x="25" y="70" class="box-body">- Lord William Bentinck with Raja Ram Mohan Roy; declared Sati illegal and punishable as culpable homicide.</text>

    <text x="25" y="95" class="box-hdr">1856: Hindu Widows' Remarriage Act (Act XV)</text>
    <text x="25" y="110" class="box-body">- Lord Canning, champion Ishwar Chandra Vidyasagar; legalized Hindu widow remarriage and legitimized offspring.</text>

    <text x="500" y="55" class="box-hdr">1891: Age of Consent Act</text>
    <text x="500" y="70" class="box-body">- Raised female consent age from 10 to 12 years; spearheaded by Behramji Malabari; opposed by B.G. Tilak.</text>

    <text x="500" y="95" class="box-hdr">1929: Child Marriage Restraint Act (Sarda Act)</text>
    <text x="500" y="110" class="box-body">- Sponsored by Harbilas Sarda; fixed minimum marriage age at 14 years for females and 18 years for males.</text>
  </g>
</svg>"""

H18_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>H18: Modern India - Socio-Religious Reform Movements</title>
{STYLE_BLOCK}
</head>
<body>
<div class="container">
<header>
<p class="kicker">Volume 2 · Modern India · Module H18</p>
<h1>Socio-Religious Reform Movements</h1>
<p>The nineteenth century witnessed a cultural awakening across India, where intellectuals, scholars, and grassroots reformers interrogated ossified customs, caste hierarchies, and gender oppressions to construct a rational, modern, and self-respecting national consciousness.</p>
</header>

<section class="station" id="h18-s1">
<p class="station-id">Station H18-S1 · Bengal Renaissance and Raja Ram Mohan Roy (Brahmo Samaj)</p>
<h2>1. Bengal Renaissance and Raja Ram Mohan Roy (Brahmo Samaj)</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The encounter between Western Enlightenment rationalism and decadent orthodox practices, particularly the cruel rite of Sati, idol worship, polytheism, and the tyranny of the priestly class.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Raja Ram Mohan Roy (hailed as the 'Father of Modern India' and 'Morning Star of the Indian Renaissance') authored <i>Tuhfat-ul-Muwahhiddin</i> (A Gift to Monotheists, 1803) in Persian, asserting universal monotheism. In 1814 he founded the <b>Atmiya Sabha</b> in Calcutta to conduct philosophical discussions. In August 1828, he established the <b>Brahmo Sabha</b>, which evolved into the <b>Brahmo Samaj</b>. Roy mobilized scriptural evidence from the Upanishads to prove that Sati was not sanctioned by authentic Hindu canon, collaborating with Governor-General Lord William Bentinck to enact the historic <b>Sati Abolition Regulation XVII of 1829</b>. Roy also founded the <i>Sambad Kaumudi</i> (Bengali) and <i>Mirat-ul-Akhbar</i> (Persian), advocating freedom of the press. Following Roy's demise in Bristol in 1833, the Samaj was revitalized by <b>Debendranath Tagore</b> (founder of Tattvabodhini Sabha in 1839). Later, ideological rifts between Tagore's traditionalism and Keshab Chandra Sen's radical internationalism caused splits: the Brahmo Samaj of India (1866 under Sen) and Adi Brahmo Samaj (under Tagore); Sen's group later split into the Sadharan Brahmo Samaj (1878 under Anand Mohan Bose and Sivanath Sastri) when Sen married his underage daughter to the Maharaja of Cooch Behar.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Brahmo Samaj laid the intellectual foundations of modern Indian social reform, pioneering women's education, anti-caste discourse, and the scientific re-examination of religious literature.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Do not confuse the Brahmo Samaj splits: Adi Brahmo Samaj remained with Debendranath Tagore; the Brahmo Samaj of India was formed by Keshab Chandra Sen; the Sadharan Brahmo Samaj broke away from Sen in 1878 over child marriage hypocrisy.</p>
</div>
</section>

<section class="station" id="h18-s2">
<p class="station-id">Station H18-S2 · Dayananda Saraswati and the Arya Samaj Movement</p>
<h2>2. Dayananda Saraswati and the Arya Samaj Movement</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>Aggressive Christian missionary proselytization in North India, combined with internal ossification of Hinduism into ritualistic idol worship and birth-based caste rigidity.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Swami Dayananda Saraswati (born Mool Shankar in Kathiawar, Gujarat) studied the Vedas under the blind sage Swami Virjananda at Mathura. In 1875, he founded the <b>Arya Samaj</b> at Bombay (headquarters shifted to Lahore in 1877). He published his magnum opus, <i>Satyarth Prakash</i> (The Light of Truth, 1875), raising the militant clarion call: <b>'Go Back to the Vedas'</b>. Dayananda rejected Puranic polytheism, idol worship, priestcraft, animal sacrifice, child marriage, and the birth-based caste hierarchy, advocating instead the Vedic merit-based <i>Varna</i> system. He instituted the <b>Shuddhi Movement</b> to reconvert individuals who had embraced Islam or Christianity back to Vedic fold. Following his demise in 1883, the Samaj split over education and dietary philosophy: the College Party (Lala Lajpat Rai and Lala Hansraj) championed Western scientific education through Dayanand Anglo-Vedic (DAV) Colleges, while the Gurukul Party (Swami Shraddhanand) advocated orthodox Vedic education and vegetarianism, establishing Gurukul Kangri at Haridwar in 1902.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Arya Samaj generated immense cultural self-confidence, promoted mass literacy, and nurtured militant nationalist leaders like Lala Lajpat Rai, prompting British authorities to dub it a 'political movement in religious garb'.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Dayananda rejected the Puranas and Epics as uninspired human additions; he recognized ONLY the four Vedic Samhitas as infallible revelation.</p>
</div>
</section>

<div class="svg-wrap">
{H18_SVG}
</div>

<section class="station" id="h18-s3">
<p class="station-id">Station H18-S3 · Ramakrishna Paramahamsa and Swami Vivekananda</p>
<h2>3. Ramakrishna Paramahamsa and Swami Vivekananda</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The danger of Westernized Indian youth becoming culturally rootless and alienated through uncritical mimicry of European materialistic skepticism.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Sri Ramakrishna Paramahamsa (priest at Dakshineswar temple, Calcutta) practiced spiritual disciplines across Hinduism, Islam, and Christianity, concluding that all faiths lead to the same divine reality (<i>Jato Mat, Tato Path</i>). His chief disciple, Narendranath Datta (<b>Swami Vivekananda</b>), bridged mystical experience with rigorous social action. In September 1893, Vivekananda electrified the <b>World's Parliament of Religions in Chicago</b> with his universal opening address: 'Sisters and Brothers of America'. In 1897, Vivekananda established the <b>Ramakrishna Mission</b> at Belur Math, articulating the gospel of <b>Practical Vedanta</b>: <i>'Service to Man is Service to God'</i> (<i>Jiva is Shiva</i>). He castigated untouchability and kitchen-religion, declaring: 'I do not believe in a God who cannot give bread to the starving stomach in this world, yet promises eternal bliss in heaven'.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Neo-Vedanta instilled profound national dignity and moral courage across Indian youth, serving as the spiritual bedrock of the emerging Indian freedom struggle.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>The Ramakrishna Math was founded in 1886 at Baranagar; the Ramakrishna Mission (focused on philanthropic and educational social work) was formally established by Vivekananda in May 1897.</p>
</div>
</section>

<section class="station" id="h18-s4">
<p class="station-id">Station H18-S4 · Western India and Subaltern Reforms: Jyotirao Phule</p>
<h2>4. Western India and Subaltern Reforms: Jyotirao Phule</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The oppressive socio-economic and religious hegemony of upper-caste elites over Shudras and Ati-Shudras in the Bombay Presidency under the legacy of Peshwa Brahminical orthodoxy.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Mahatma <b>Jyotirao Govindrao Phule</b> founded the <b>Satyashodhak Samaj</b> (Truth Seekers' Society) in Pune on 24 September 1873. He and his wife <b>Savitribai Phule</b> pioneered female and lower-caste education by establishing the first indigenous girls' school at Bhide Wada, Pune in 1848. Phule authored the scathing radical treatise <i>Gulamgiri</i> (Slavery, 1873), dedicating it to the abolitionist movement of the United States. He exposed Brahminical religious hegemony, advocated priestless weddings, opened his private water well to untouchables, and founded the Balhatya Pratibandhak Griha (Infanticide Prevention Home) for unwed mothers. In South India, <b>Sri Narayana Guru</b> established the SNDP Yogam (1903) following his historic consecrated Shiva lingam at Aruvippuram (1888), raising the motto: <i>'One Caste, One Religion, One God for Man'</i>. Later, <b>E.V. Ramasamy Periyar</b> launched the radical <b>Self-Respect Movement</b> (1925) in Tamil Nadu, repudiating the Manusmriti and caste titles.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Democratization of social reform beyond urban elite discussions, forging a powerful grassroots anti-caste movement that culminated in Dr. B.R. Ambedkar's emancipatory campaigns.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Phule's critique was not anti-religious but anti-priestly and anti-monopoly. He replaced traditional religious rites with secular moral oaths before the universal creator (<i>Nirmik</i>).</p>
</div>
</section>

<section class="station" id="h18-s5">
<p class="station-id">Station H18-S5 · Islamic Reform Movements: Aligarh Movement</p>
<h2>5. Islamic Reform Movements: Aligarh Movement</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The post-1857 marginalization of Indian Muslims, who were viewed with colonial suspicion, suffered from severe educational lag, and fell behind in competitive public employment.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p><b>Sir Syed Ahmad Khan</b> pioneered the modernist <b>Aligarh Movement</b>. In his journal <i>Tahzib-ul-Akhlaq</i> (Reform of Morals, 1870), he advocated the reconciliation of Islamic theology with modern science, criticizing Purdah, polygamy, and religious dogma. In 1875, he established the <b>Muhammadan Anglo-Oriental (MAO) College</b> at Aligarh (which became Aligarh Muslim University in 1920) on the model of Oxford and Cambridge universities. He argued that Indian Muslims must first master modern Western sciences and English to secure government employment and economic parity before entering politics, advising Muslims to remain aloof from the Indian National Congress. Conversely, the orthodox <b>Deoband Movement</b> (founded in 1866 by Muhammad Qasim Nanautavi and Rashid Ahmad Gangohi at Saharanpur) focused on Islamic revivalism and issued fatwas against Sir Syed's pro-British loyalist stance, actively supporting the Congress's nationalist struggle.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Aligarh fostered a modern educated Muslim professional class, but its political insulation ultimately provided ideological ground for the later All India Muslim League (1906).</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Do not confuse the modernist, pro-British Aligarh Movement with the orthodox, anti-British Deoband School. Deoband welcomed the formation of the Indian National Congress in 1885.</p>
</div>
</section>

<section class="station" id="h18-s6">
<p class="station-id">Station H18-S6 · Social Reform Legislation and Women's Emancipation Matrix</p>
<h2>6. Social Reform Legislation and Women's Emancipation Matrix</h2>
<div class="phase phase-trigger">
<p class="phase-label trigger-label">Trigger</p>
<p>The severe vulnerability of Indian women subjected to female infanticide, child marriage, Sati, enforced widowhood, and complete denial of property and educational rights.</p>
</div>
<div class="phase phase-mech">
<p class="phase-label mech-label">Mechanism</p>
<p>Systematic social reform lobbying compelled the colonial state to enact landmark statutes:
(1) <b>Sati Regulation XVII of 1829</b>: Passed by Lord William Bentinck at the behest of Raja Ram Mohan Roy, declaring Sati illegal and punishable as murder.
(2) <b>Hindu Widows' Remarriage Act (Act XV of 1856)</b>: Enacted by Lord Canning following tireless single-handed petitions by <b>Ishwar Chandra Vidyasagar</b>, who cited Vedic texts to prove widow remarriage was legitimate. Vidyasagar also established over 35 model schools for girls in Bengal.
(3) <b>Native Marriage Act (Act III of 1872)</b>: Legalized inter-caste marriages and prohibited child marriage for Brahmo members, though limited in civil jurisdiction.
(4) <b>Age of Consent Act of 1891</b>: Raised the age of consent for girls from 10 to 12 years; spearheaded by Parsi reformer <b>Behramji Malabari</b> following the tragic death of child-bride Phulmoni Dasi; fiercely opposed by Bal Gangadhar Tilak as foreign intrusion into Hindu family life.
(5) <b>Child Marriage Restraint Act (Sarda Act of 1929)</b>: Formulated by Harbilas Sarda, fixing the minimum age of marriage at 14 for girls and 18 for boys across British India.</p>
</div>
<div class="phase phase-outcome">
<p class="phase-label outcome-label">Outcome</p>
<p>Statutory protection for women, establishing the foundational legal precedents that later culminated in the Hindu Code Bills of post-independence India.</p>
</div>
<div class="phase phase-trap">
<p class="phase-label trap-label">Exam Trap</p>
<p>Tilak did not oppose women's welfare in the Age of Consent Act 1891 out of misogyny, but on the political nationalist principle that an alien colonial government had no moral right to legislate on domestic Indian religious customs.</p>
</div>
</section>

<section class="mains">
<h3>MPPSC Mains Answer Engineering: Socio-Religious Reform Movements</h3>

<p><b>3-Marker: Ishwar Chandra Vidyasagar</b></p>
<p>Pioneering 19th-century educator and social reformer of the Bengal Renaissance; Principal of Sanskrit College. Mobilized scriptural evidence to secure passage of the Hindu Widows' Remarriage Act (Act XV of 1856). Established over 35 schools for female education and modernized the Bengali alphabet.</p>

<p><b>5-Marker: Differentiate between Reformist and Revivalist socio-religious movements.</b></p>
<ul>
<li><b>Reformist Movements:</b> Responded to modern Western ideas of rationalism, humanism, and scientific inquiry; sought to reform traditional customs without completely rejecting modern influences (e.g. Brahmo Samaj under Raja Ram Mohan Roy, Prarthana Samaj, and Aligarh Movement).</li>
<li><b>Revivalist Movements:</b> Responded to foreign ideological dominance by seeking inspiration in ancient pristine religious heritage; believed authentic pristine scriptures contained all necessary truths and sought to purify society by reviving original Vedic or Islamic codes (e.g. Arya Samaj under Swami Dayananda Saraswati with 'Go Back to the Vedas', and the Deoband Movement).</li>
<li><b>Synthesis:</b> Both streams challenged superstition, idol worship, and caste decadence, revitalizing Indian national self-confidence.</li>
</ul>

<p><b>11-Marker: Evaluate the contribution of nineteenth-century socio-religious reform movements to the growth of national consciousness and women's emancipation in India.</b></p>
<p><b>Structure Blueprint:</b></p>
<ul>
<li><b>Introduction:</b> The socio-religious reform movements of the 19th century were the intellectual and moral crucible of modern India, attacking social inequalities and laying the ideological foundation of anti-colonial national unity.</li>
<li><b>Demolition of Social Evils and Women's Emancipation:</b>
  - Abolition of Sati (1829) by Bentinck and Roy; legalization of Widow Remarriage (1856) through Vidyasagar's campaigns.
  - Pioneering female literacy: Savitribai and Jyotirao Phule's schools in Pune (1848); Vidyasagar's Bethune College leadership; Arya Samaj Kanya Gurukuls.
  - Progressive age of marriage legislation: Age of Consent Act (1891) and Sarda Act (1929).</li>
<li><b>Catalyst for National Consciousness:</b>
  - Cultural self-respect and psychological decolonization: Swami Dayananda's 'Go Back to the Vedas' and Swami Vivekananda's Chicago Address (1893) destroyed colonial myths of Indian cultural inferiority.
  - Subaltern democratization: Phule's Satyashodhak Samaj and Sri Narayana Guru challenged Brahminical monopolies, asserting human equality as an inseparable dimension of true freedom.
  - Cross-regional networking: The reform movements created all-India intellectual networks (Prarthana Samaj in Maharashtra, Brahmo Samaj in Bengal, Arya Samaj in Punjab) that preceded formal political organizations like the INC.</li>
<li><b>Limitations and Internal Contradictions:</b>
  - Predominantly urban and middle-class upper-caste orientation; limited immediate penetration into rural agrarian masses.
  - Revivalist tendencies occasionally contributed to communal alienation (e.g., Shuddhi and Cow Protection movements hardening Hindu-Muslim divides).</li>
<li><b>Conclusion:</b> By fostering rational inquiry, restoring national self-worth, and challenging the subjugation of women and lower castes, the 19th-century reformers laid the indispensable moral and democratic foundations of the Indian national freedom movement.</li>
</ul>
</section>
</div>
</body>
</html>
"""

with open("history/book/src/18-socio-religious-reform-movements.html", "w", encoding="utf-8") as f:
    f.write(H18_HTML)

print("H18 written successfully!")

