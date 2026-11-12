import os
import re

OUTPUT_FILE = r"history/prompts/MASTER-HISTORY-DYNASTIES-ADMINISTRATION-SVG-SPEC-1000LOC.md"

def build_full_spec():
    lines = []
    
    # Title & Header
    lines.append("# MASTER BLUEPRINT: ANCIENT & MEDIEVAL KINGDOMS SVG SUITE (ADMINISTRATION, REVENUE, LIVING OF PEOPLE, RIVALRIES)")
    lines.append("")
    lines.append("**Target Volume**: Volume 2: History & Culture of Madhya Pradesh and India")
    lines.append("**Governing Authority**: MPPSC Examination Syllabus (Paper I, Part A) & Master's Degree Academic Benchmark")
    lines.append("**Universal Punctuation Invariant**: Strictly 0 em-dashes (U+2014) and 0 en-dashes (U+2013). Only hyphens, colons, or parentheses.")
    lines.append("**Publication Standard**: Static Semantic HTML5 with Scalable Vector Graphics (SVG), Accessible ARIA Tags, System Fonts, Print-Safe Palette.")
    lines.append("")
    lines.append("---")
    lines.append("")
    
    # Section 1: Pedagogical Framework
    lines.append("## 1. PEDAGOGICAL & TECHNICAL ARCHITECTURAL CHARTER")
    lines.append("")
    lines.append("### 1.1 The Mains & Master's Degree Examination Mandate")
    lines.append("For MPPSC Mains (Paper I, Part A), questions on ancient and medieval dynasties do not merely demand biographical dates of monarchs.")
    lines.append("The commission systematically tests candidates across five distinct institutional pillars:")
    lines.append("1. **Pillar 1: Chronological Dynamics & Lineage**: The geopolitical catalysts of dynastic rise, zenith reigns, administrative reforms, and external or internal collapse mechanisms.")
    lines.append("2. **Pillar 2: Central, Provincial & Local Administration**: The tiered machinery of governance, including imperial ministerial councils (Mantriparishad, Navratnas, Ashtapradhan), administrative hierarchies (Bhukti, Vishaya, Vithi, Grama; or Subah, Sarkar, Pargana, Mauza), and official designations.")
    lines.append("3. **Pillar 3: Fiscal, Land Revenue & Agrarian Structure**: Assessment systems (Batai, Zabti, Dahsala, Kankut, Ghalla-Bakshi), measurement standards (Bigha, Danda, Gaz-i-Ilahi), tax shares (Bhaga, Bali, Kara, Hiranya, Chauth, Sardeshmukhi), coinage and currency standards.")
    lines.append("4. **Pillar 4: Society, Living of People, Guilds & Culture**: Social stratification, varna-jati dynamics, role and autonomy of merchant and craft guilds (Shrenis, Nigamas, Sarthas), women's administrative and religious rights, standard of living of agrarian and artisan classes, state irrigation works, and architectural/literary patronage.")
    lines.append("5. **Pillar 5: Inter-Dynastic Rivalries & Structural Comparisons**: Forensic comparative analysis between rival or successor dynasties (e.g., Paramaras vs Chandelas vs Kalachuris; Mauryas vs Guptas; Mughals vs Marathas; Holkars vs Scindias), highlighting military strategy, institutional borrowings, and ideological divergence.")
    lines.append("")
    lines.append("### 1.2 Mandatory 5-SVG Suite per Kingdom")
    lines.append("Every canonical dynasty covered in the curriculum must possess a dedicated suite of five modular, high-resolution SVG diagrams:")
    lines.append("- **SVG-01: Chronological Dynasty Timeline & Lineage Stepper**")
    lines.append("- **SVG-02: Hierarchical Administrative Pyramid & Institutional Portfolios**")
    lines.append("- **SVG-03: Land Revenue, Fiscal Assessment & Agrarian Flowchart**")
    lines.append("- **SVG-04: Living of the People, Guilds & Socio-Cultural Ecosystem**")
    lines.append("- **SVG-05: Strategic Comparative Matrix & Dynastic Rivalry Diagram**")
    lines.append("")
    lines.append("### 1.3 Technical SVG Invariants")
    lines.append("All vector assets generated under this specification must strictly comply with the following production invariants:")
    lines.append("- **Accessible ARIA Metadata**: Each `<svg>` tag must include `role=\"img\"`, `aria-labelledby=\"[id]-title [id]-desc\"`, followed immediately by `<title id=\"[id]-title\">` and `<desc id=\"[id]-desc\">`.")
    lines.append("- **Responsive ViewBox**: Standard desktop and textbook dimensions: `viewBox=\"0 0 1000 650\"` or `viewBox=\"0 0 1200 800\"` with `preserveAspectRatio=\"xMidYMid meet\"`.")
    lines.append("- **Safe Typography**: Strict reliance on system-safe fonts: `font-family=\"Georgia, Cambria, serif\"` for classical titles and headings; `font-family=\"'Segoe UI', -apple-system, Arial, sans-serif\"` for administrative labels, tables, and statistics.")
    lines.append("- **High-Contrast Academic Color Palette**:")
    lines.append("  * Imperial Indigo / Deep Sapphire: `#0c2340` (Primary headers, borders, key nodes)")
    lines.append("  * Imperial Crimson / Burgundy: `#6a1a24` (Military, crown, royal portfolios)")
    lines.append("  * Antique Gold / Ochre: `#b8860b` and `#d4af37` (Revenue, treasury, gold coinage)")
    lines.append("  * Forest Emerald / Deep Sage: `#1b4332` and `#2d6a4f` (Agrarian, peasantry, village institutions)")
    lines.append("  * Slate Charcoal: `#2c3e50` (Text labels, connecting lines, structural outlines)")
    lines.append("  * Parchment Canvas: `#fcfaf5` and `#f8f6f0` (Background fills, container cards)")
    lines.append("- **Zero-Dash Enforcement**: Zero em-dashes (U+2014) and zero en-dashes (U+2013) in all labels, text elements, title strings, descriptions, and comments.")
    lines.append("")
    lines.append("---")
    lines.append("")

    dynasties_data = [
        {
            "id": "MAURYA",
            "name": "Mauryan Empire & Avanti Rashtra",
            "era": "c. 322 BCE to 185 BCE",
            "capital": "Pataliputra (Imperial Metropolis) and Ujjayini (Viceroyalty of Avanti)",
            "key_rulers": "Chandragupta Maurya (322-298 BCE), Bindusara Amitraghata (298-273 BCE), Ashoka Maurya (268-232 BCE; served 11 years as Viceroy of Ujjayini), Dasharatha (232-224 BCE), Brihadratha (slain by Pushyamitra Sunga 185 BCE)",
            "mp_epigraphs": "Ashoka's 11-year viceroyalty at Ujjayini; marriage to merchant princess Devi of Vidisha; erection of the Great Stupa at Sanchi (Kakanaya); Major Rock Edict at Gujarra (Datia district, explicitly naming 'Devanampiya Piyadasi Ashoka'); Minor Rock Edict at Rupnath (Katni/Jabalpur); Sanchi Schism Pillar Edict.",
            "admin_pyramid": [
                ("Tier 1: Apex Sovereign & Council", "Emperor (Samrat / Rajan) assisted by Mantriparishad (Council of 12 to 20 ministers). High Ministers (Tirthas, 18 total): Mantrin (Prime Minister), Purohita (Chief Priest), Senapati (Commander-in-Chief), Yuvaraja (Crown Prince), Samahartra (Chief Collector General of Revenue), Sannidhatra (Chief Treasury Officer & Storekeeper General), Akshapataladhyaksha (Accountant General). Central Bureaucracy: 27 Adhyakshas (Departmental Directors) including Sitadhyaksha (Crown Lands), Pautavadhyaksha (Weights & Measures), Panyadhyaksha (State Commerce), Navadhyaksha (Shipping & River Ferries)."),
                ("Tier 2: Provincial Viceroyalties (Chakras)", "Five Imperial Provinces: Uttarapatha (Taxila), Avantiratha / Avanti Rashtra (Ujjayini), Dakshinapatha (Suvarnagiri), Prachya (Pataliputra), Kalinga (Tosali). Administered by Kumara or Aryaputra (princes of royal blood) assisted by local councils of Mahamatras."),
                ("Tier 3: District & Urban Machinery", "Provinces divided into Aharas or Vishayas headed by Vishayapatis or Rajukas (judicial and administrative commissioners invested with authority over rural welfare by Ashoka). Urban centers administered by Nagarakas. Megasthenes recorded 6 municipal boards of 5 members each at Pataliputra: Arts/Crafts, Foreigners, Vital Records, Trade/Weights, Manufactured Goods, 10% Sales Tax."),
                ("Tier 4: Rural Subdivisions & Villages", "Sub-districts grouped into Sthanikas (administering 800 villages), Dronamukhas (400 villages), Kharvatikas (200 villages), Samgrahana (10 villages), and Gopas (supervising 5 to 10 villages, maintaining land, livestock, and caste census). Village governed by Gramika assisted by Grama Vriddhas (village council of elders).")
            ],
            "revenue_system": [
                ("Land Categories", "Krushta (ploughed/cultivated), Akrushta (uncultivated/fallow), Sitabhumi (crown estates managed directly by the state through slaves, hired laborers, and prisoners under Sitadhyaksha)."),
                ("Tax Taxonomy", "Bhaga (regular royal share of produce, standard 1/6th, reduced to 1/8th at Lumbini per Rummindei pillar), Bali (customary religious tribute), Kara (periodic tax on property, orchards, and gardens), Hiranya (cash tax levied on commercial crops, cattle breeders, and gold), Visti (compulsory unpaid labor for state infrastructure, roads, and dams), Udakabhaga (water cess ranging from 1/5th to 1/3rd based on irrigation type), Shulka (customs toll of 1/5th to 1/20th on merchandise)."),
                ("Monetary Standard", "Pana (silver coin weighing 3/4th tola, punch-marked with five imperial symbols: sun, six-arm wheel, hill, crescent, tree-in-railing), Ardha-pana (half pana), Pada (quarter pana), Ashtabhaga (eighth pana), Mashaka and Kakani (copper tokens). Supervised by Lakshadhyaksha (Mint Superintendent) and Rupadarshaka (Currency Controller).")
            ],
            "society_culture": [
                ("Social Stratification", "Rigid fourfold varna system supplemented by untouchable groups (Antyajas, Chandalas). Megasthenes observed 7 professional classes (philosophers, cultivators, herdsmen, artisans, soldiers, overseers, counselors). Shrenis (guilds) exercised legislative, judicial, and banking autonomy."),
                ("Peasant Living Standards", "Peasantry resided in nucleated villages. Protected by custom from military violence during wartime. State maintained extensive public granaries for famine relief (Mahasthangarh and Sohgaura bronze plate inscriptions detailing state grain distribution during drought)."),
                ("Women's Status", "Civil rights protected under Arthashastra: Stridhana recognized; divorce (Moksha) permitted upon abandonment or mutual enmity; widows could remarry or retain maintenance. Royal women served as armed bodyguards (Amazonian guards described by Megasthenes)."),
                ("Religion & Architecture", "Third Buddhist Council convened at Pataliputra. Ashokan Dhamma promulgated via Pillar and Rock edicts. Monolithic polished sandstone pillars, lion capitals, Barabar rock-cut caves for Ajivikas, and brick core of Sanchi Stupa.")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Nandas of Magadha (overthrown by Chandragupta with Chanakya's statecraft); Seleucid Empire (Seleucus I Nicator repelled in 305 BCE, ceding eastern satrapies for 500 elephants); Kalinga (annexed in 261 BCE, prompting conversion to Dhamma-vijaya)."),
                ("Comparative Dynamics", "Compared to the subsequent Gupta Empire, the Mauryan state was an intensely centralized, militarized bureaucracy with universal espionage (Gudhapurushas) and direct state monopolies over mining, liquor, and salt, whereas the Gupta state was decentralized, feudalized, and relied on autonomous land grants.")
            ]
        },
        {
            "id": "SUNGA",
            "name": "Sunga Dynasty & Vidisha Cultural Renaissance",
            "era": "c. 185 BCE to 73 BCE",
            "capital": "Pataliputra (Imperial) and Vidisha / Besnagar (Second Imperial Capital)",
            "key_rulers": "Pushyamitra Sunga (185-149 BCE, founder, general who overthrew Brihadratha, performed two Ashvamedha sacrifices recorded in Ayodhya inscription), Agnimitra (hero of Kalidasa's *Malavikagnimitram*, Viceroy of Vidisha), Vasumitra (defeated Indo-Greek cavalry on the banks of the Sindhu river), Bhagabhadra (Vidisha court where Greek ambassador Heliodorus erected Garuda pillar), Devabhuti (murdered by minister Vasudeva Kanva 73 BCE)",
            "mp_epigraphs": "Vidisha / Besnagar Heliodorus Pillar Inscription (recording Heliodorus, son of Dion, ambassador of Indo-Greek King Antialcidas of Taxila, declaring himself a *Bhagavata* and erecting Garuda-dhvaja to Lord Vasudeva); Bharhut Stupa (Satna district) stone railing inscriptions declaring *Suganam Raje* (In the reign of the Sungas); Sanchi Stupa stone railings and toranas enlargement; Vidisha stone sculptures.",
            "admin_pyramid": [
                ("Tier 1: Central Monarchy & Mantriparishad", "Pushyamitra revived the Vedic imperial title Senani (Commander) alongside Rajan. Mantriparishad played an active role in state policy and military mobilization. Traditional Vedic rituals (Ashvamedha, Rajasuya) used to legitimize sovereign authority after the Mauryan Dhamma model."),
                ("Tier 2: Princely Viceroyalties", "Decentralized administration with royal princes (Kumaras) stationing at key frontier capitals: Agnimitra stationed at Vidisha governing the southern territories and conducting campaigns against Vidarbha."),
                ("Tier 3: Feudal & Military Lords", "Growing reliance on hereditary feudal chieftains and feudatories (Samantas) to repel Indo-Greek incursions from the northwest."),
                ("Tier 4: Grama & Guild Councils", "Village administration continued under Gramikas. Merchant guilds at Vidisha gained immense wealth and political influence, directly financing public monuments.")
            ],
            "revenue_system": [
                ("Fiscal Structure", "Continuation of traditional 1/6th agricultural produce tax (Bhaga). Diminished state industrial monopolies compared to the Mauryan era, resulting in greater private merchant initiative."),
                ("Tolls & Mining", "Tolls on internal trade along the Dakshinapatha (trade route connecting Pataliputra to Vidisha, Ujjayini, and Pratishthana). Copper mining and metal craft flourishing at Vidisha."),
                ("Coinage", "Cast copper coins and punch-marked silver coins bearing symbols such as tree-in-railing, elephant, and swastika. Inscribed coins with royal names began circulating in Central India.")
            ],
            "society_culture": [
                ("Brahmanical Revival", "Revival of Vedic sacrificial rites and orthodox Brahmanical social order (Patanjali, author of the *Mahabhashya*, was a contemporary and priest of Pushyamitra's sacrifice). Manu Smriti reached its foundational redaction during this era."),
                ("Artistic Patronage", "Paradoxically, Buddhist monuments flourished spectacularly: the Bharhut Stupa (Satna) was built with exquisite low-relief stone sculptures depicting Jataka tales, Yakshas, and Yakshis; Sanchi Stupa was encased in stone railings with donations from Vidisha ivory carvers (*Dantakaras*)."),
                ("Heliodorus & Vaishnavism", "The Besnagar pillar proves the absorption of foreign Greeks (Yavanas) into Vaishnavism (Bhagavatism), celebrating three immortal virtues: Dama (self-restraint), Tyaga (renunciation), and Apramada (vigilance)."),
                ("Literature", "Kalidasa immortalized the love between Agnimitra and Malavika in *Malavikagnimitram*, capturing the sophisticated court life of Vidisha.")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Indo-Greeks / Bactrians (Demetrius or Menander invaded the Gangetic plains, besieged Madhyamika and Saketa, but were repelled by prince Vasumitra at the Sindhu river); Vidarbha kingdom (annexed by Agnimitra)."),
                ("Comparative Dynamics", "Transition from the state-controlled economy and Dhamma ideology of the Mauryas to a decentralized, culturally vibrant era characterized by private guild funding of stone architecture and the rise of theistic devotionalism (Bhagavatism).")
            ]
        },
        {
            "id": "SATAVAHANA",
            "name": "Satavahanas in Central India & Narmada Basin",
            "era": "c. 1st Century BCE to 3rd Century CE",
            "capital": "Pratishthana / Paithan (Deccan) and Vidisha / Tripuri (Central Indian holdings)",
            "key_rulers": "Simuka (Founder), Satakarni I (performed Ashvamedha, ruler of Dakshinapatha and Malwa), Gautamiputra Satakarni (ruler who crushed Western Kshatrapa Nahapana, restorer of Satavahana glory, styled *Ekabrahmana*), Vashishtiputra Pulumavi, Yajna Sri Satakarni (maritime coins)",
            "mp_epigraphs": "Sanchi Gateway Inscription of Satakarni (recording an endowment by Ananda, foreman of the artisans of King Satakarni); coins of Gautamiputra Satakarni and Satakarni I discovered at Ujjain, Vidisha, Tripuri (Jabalpur), and Eran; Jogalthambi hoard of coins overstruck by Gautamiputra Satakarni.",
            "admin_pyramid": [
                ("Tier 1: Royal Crown & Central Officers", "King assisted by Amatyas and Mahamatras. State administration followed Dharmashastra precepts. Sovereign claimed divine lineage while maintaining religious toleration."),
                ("Tier 2: Feudal Nobles (Maharathis & Mahabhojas)", "Administration strongly marked by feudal titles: Maharathis (hereditary governors commanding armies and issuing land grants) and Mahabhojas (feudal nobility ruling territories around the Narmada and Konkan)."),
                ("Tier 3: Military Districts (Aharas)", "Districts termed Aharas administered by Amatyas. Rural areas under military control governed by Gaulmikas (military commanders of a Gulma contingent: 9 chariots, 9 elephants, 27 horses, 45 foot soldiers) to suppress dacoity."),
                ("Tier 4: Villages & Land Grants", "Pioneered the historic practice of issuing royal land grants (Brahmadeya) with administrative immunity (exempt from royal taxation, entry of police/troops, and judicial fines) to Buddhist monks and Brahmanas.")
            ],
            "revenue_system": [
                ("Fiscal Bases", "Agrarian produce tax (Bhaga) supplemented by maritime and overland trade duties. Flourishing transit trade between coastal ports (Bharuch / Barygaza) and inland market towns (Ujjain, Vidisha, Tagara, Paithan)."),
                ("Taxes", "Customs, ferry tolls, salt monopoly dues, and judicial fines."),
                ("Currency", "Potin (alloy of copper, tin, lead), Lead, and Copper coins. Ship-motif coins struck by Yajna Sri Satakarni reflecting flourishing Indian Ocean trade with the Roman Empire.")
            ],
            "society_culture": [
                ("Matronymics & Women", "Kings proudly bore matronymics (Gautamiputra, Vashishtiputra, Kausikiputra), reflecting high maternal esteem, though succession remained patrilineal. Royal ladies (Queen Nayanika, Gautami Balashri) issued royal grants, performed sacrifices, and held immense public authority."),
                ("Religious Synthesis", "Rulers were staunch Brahmanical Hindus performing Ashvamedha and Gavamayana sacrifices, yet were the most generous patrons of Buddhist chaityas and stupas (Karle, Amaravati, Sanchi)."),
                ("Literature", "King Hala compiled *Gathasaptashati* (700 romantic Prakrit verses in Maharashtri Prakrit), reflecting rustic rural life, love, and festivals along the Godavari and Narmada.")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Western Kshatrapas (Kshaharatas and Kardamakas: long struggle over Malwa, Ujjain, and coastal ports; Nahapana defeated and his coins counter-struck by Gautamiputra; later Rudradaman I defeated Vashishtiputra Satakarni twice but spared him due to marriage alliance)."),
                ("Comparative Dynamics", "The Satavahanas acted as the great cultural and economic bridge between Aryavarta and Dakshinapatha, institutionalizing royal land grants that became the foundation for medieval Indian feudalism.")
            ]
        },
        {
            "id": "GUPTA",
            "name": "Gupta Empire & Malwa Classical Epoch",
            "era": "c. 319 CE to 550 CE",
            "capital": "Pataliputra (Primary Capital) and Ujjayini (Second Imperial Capital under Chandragupta II)",
            "key_rulers": "Chandragupta I (319-335 CE), Samudragupta (335-375 CE, Eran Inscription), Chandragupta II Vikramaditya (375-415 CE, conqueror of Western Kshatrapas), Kumaragupta I (415-455 CE, founder of Nalanda, Mandasor Inscription), Skandagupta (455-467 CE, repelled Hunas, Junagadh rock inscription), Bhanugupta (Eran Inscription 510 CE)",
            "mp_epigraphs": "Ujjayini served as the glittering second imperial capital; Udayagiri Caves (Vidisha) excavated under Chandragupta II (celebrated colossal Varaha panel) and Kumaragupta; Eran (Sagar district) Samudragupta inscription and Bhanugupta pillar inscription (510 CE, earliest epigraphic record of Sati: wife of hero Goparaja); Bagh Caves (Dhar) Buddhist mural frescoes; Mandasor Silk Weavers Inscription (473 CE).",
            "admin_pyramid": [
                ("Tier 1: Imperial Crown & Central Council", "Sovereign styled Paramabhattaraka Maharajadhiraja Chakravartin. High Ministers: Mahapratihara (Lord Chamberlain), Mahadandanayaka (Chief Justice / Military General), Sandhivigrahika (Minister of Peace & War, held by poet Harishena), Mahabaladhikrita (Commander-in-Chief), Dandapashika (Chief of Police). Central offices becoming hereditary."),
                ("Tier 2: Provincial Divisions (Bhuktis)", "Empire divided into Bhuktis (e.g., Tira-bhukti, Pundravardhana-bhukti, Malava-bhukti) governed by Uparikas appointed directly by the Crown."),
                ("Tier 3: District Adhisthana Councils (Vishayas)", "Districts (Vishayas) headed by Vishayapatis. Unique participatory municipal council (Adhisthana) comprising 4 non-official corporate guild leaders: Nagara-shreshthin (Chief Merchant Guild President), Sarthavaha (Chief Caravan Trader), Prathama-kulika (Chief of Artisan Guild), and Prathama-kayastha (Head of Scribes / Civil Bureaucracy)."),
                ("Tier 4: Village Administration", "Village (Grama) governed by Gramika, Gramadhyaksha, or Bhojaka, assisted by village elders council (Panchamandali or Grama-janapada).")
            ],
            "revenue_system": [
                ("Land Tenure", "Widespread transfer of sovereign revenue rights via land grants (Brahmadeya to scholars, Agrahara to temples/monasteries). Land classified as Kshetra (cultivated), Khila (fallow), Aprahata (forest/waste), Gopata-sarah (pasture), Vastu (habitable)."),
                ("Tax Schedule", "Bhaga (standard 1/6th agricultural produce tax), Bhoga (customary royal tribute of fruits, firewood, flowers), Kara (periodic tax on villagers), Bali (compulsory land cess), Udranga (tax on permanent tenants), Uparikara (tax on temporary tenants), Hiranya (gold/cash tax), Halikakara (plough tax), Klipta/Upaklipta (minor tolls)."),
                ("Numismatic Zenith", "Dinaras (exquisite gold coins with weight standard of 120-144 grains, depicting archer, horseman, lion-slayer, lyrist, and Ashvamedha motifs), Rupyakas (silver coins introduced after Chandragupta II conquered the Shakas of Malwa), and copper coins.")
            ],
            "society_culture": [
                ("Castes & Guild Autonomy", "Proliferation of Jatis. Rise of Kayasthas as professional administrative scribes. Chandalas forced to live outside city gates and strike wood when entering towns (Faxian). Shrenis possessed immense power: Mandasor inscription (473 CE) records a guild of silk weavers migrating from Lata (Gujarat) to Dashapura (Mandasor), erecting a magnificent Sun Temple, and pursuing varied careers in astrology, warfare, and sciences."),
                ("Faxian's Testimony", "Faxian (399-414 CE) reported that the people were peaceful, vegetarian, paid light taxes, capital punishment was replaced with fines and amputation for treason, and travelers stayed safely in free rest-houses (Dharmashalas)."),
                ("Golden Age of Literature", "Navratnas of Vikramaditya at Ujjayini: Kalidasa (*Abhijnanashakuntalam*, *Meghaduta*, *Raghuvamsha*), Varahamihira (*Brihatsamhita*, *Panchasiddhantika*), Amarasimha (*Amarakosha*), Dhanvantari (Ayurveda), Aryabhata (mathematics and astronomy, zero and decimal system)."),
                ("Architecture", "Pioneered freestanding stone temple architecture: Temple No. 17 at Sanchi (flat-roofed sanctum with pillared portico), Nachna Kuthara Parvati temple (Panna), Bhumara Shiva temple (Satna), Tigawa Kankali Devi temple (Jabalpur), Udayagiri cave sculptures.")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Western Kshatrapas (Rudrasimha III slain by Chandragupta II, ending three centuries of Shaka rule in Malwa); Hunas (Toramana and Mihirakula invaded central India until defeated by Skandagupta and routed at Sondani near Mandasor by Yashodharman in 528 CE); Vakatakas of Deccan (diplomatic alliance through marriage of Prabhavatigupta to Rudrasena II)."),
                ("Comparative Dynamics", "While the Mauryas built an absolute state with total surveillance and standing armies, the Guptas presided over a decentralized classical renaissance where culture, philosophy, and art flourished, accompanied by the onset of agrarian feudalism and rural self-sufficiency.")
            ]
        },
        {
            "id": "PRATIHARA",
            "name": "Gurjara-Pratiharas of Malwa & Kannauj",
            "era": "c. 730 CE to 1036 CE",
            "capital": "Ujjayini (Initial Capital) and Mahodaya / Kannauj (Imperial Capital)",
            "key_rulers": "Nagabhata I (730-760 CE, hero who routed Arab caliphate armies at the Battle of Rajasthan / Avanti), Vatsaraja (expanded to Gangetic plains, clashed with Dharmapala and Dhruva), Nagabhata II (conquered Kannauj, performed holy Jal-samadhi in Ganga), Mihira Bhoja (836-885 CE, zenith monarch, assumed title *Adivaraha*, restored imperial prestige, Gwalior Inscription), Mahendrapala I (patron of Rajashekhara), Mahipala I (visited by Arab traveler Al-Masudi).",
            "mp_epigraphs": "Gwalior Stone Inscription of Mihira Bhoja (prashasti giving authentic genealogy of the Pratihara dynasty, celebrating Nagabhata I repelling the Mlechchhas / Arabs); Barah Copper Plate (Kannauj/Gwalior); Bateshwar temple complex (Morena district, over 200 sandstone temples built by Pratiharas in Chambal ravines); Teli ka Mandir in Gwalior Fort (rare Dravidian shikhara in North India built under Mihira Bhoja); Ujjain Mahakaleshwar patronage.",
            "admin_pyramid": [
                ("Tier 1: Imperial Crown & Central Council", "Monarch styled Paramabhattaraka Maharajadhiraja Parameshvara. Military aristocracy: Mahapratihara, Mahadandanayaka, Mahasenapati. Rulers maintained legendary cavalry contingents (Al-Masudi and Sulaiman the Merchant noted the Pratihara king possessed the finest cavalry in India, imported from Arabia and Central Asia)."),
                ("Tier 2: Feudal Provinces (Bhuktis & Mandalas)", "Extensive reliance on subordinate Samanta clans: Chandelas of Jejakabhukti, Paramaras of Malwa, Chahamanas of Shakambhari, and Guhilas of Mewar all began their political existence as feudatories of the Gurjara-Pratiharas."),
                ("Tier 3: Districts (Vishayas)", "Administered by Vishayapatis assisted by local Samantas and Rajput clan chiefs."),
                ("Tier 4: Village Administration", "Gramas headed by Gramapatis, with Grama-panchakulas overseeing water rights and temple grants.")
            ],
            "revenue_system": [
                ("Agrarian Revenue", "Standard 1/6th produce tax supplemented by cattle levies and grazing dues (Gochara)."),
                ("Trade & Tolls", "Strategic control over trade arteries linking Gujarat ports to the Gangetic valley. Heavy transit dues (Shulka) on horses, salt, and silk caravans."),
                ("Coinage", "Adivaraha Drammas (silver and bullion coins depicting the boar incarnation Varaha on obverse with legend *Shrimad Adivaraha* on reverse) circulated widely across Northern and Central India.")
            ],
            "society_culture": [
                ("Defense of India", "Arab chronicler Sulaiman (851 CE) wrote: 'This king maintains numerous armies and no other Indian king has so fine a cavalry... He is unfriendly to the Arabs and is the greatest foe of the Islamic faith among Indian kings.' Nagabhata I and Mihira Bhoja acted as the unbreakable defensive shield of Western India against Arab expansion for 200 years."),
                ("Literary Renaissance", "Eminent polymath Rajashekhara was royal preceptor (Guru) of Mahendrapala I and Mahipala, authoring *Karpuramanjari* (in Prakrit), *Kavyamimamsa*, *Bhalabharata*, and *Viddhashalabhanjika*."),
                ("Maha-Maru Architecture", "Pioneered the Maha-Maru style of temple architecture: Bateshwar temple cluster (Morena), Teli ka Mandir (Gwalior Fort), Naresar temples (Gwalior).")
            ],
            "rivalry_comparison": [
                ("Tripartite Struggle", "Two-century Tripartite struggle against the Rashtrakutas of Manyakheta and the Palas of Bengal for absolute control over Kannauj and the fertile Gangetic plain. Although Rashtrakutas (Dhruva, Govinda III, Indra III) repeatedly sacked Kannauj, the Pratiharas retained long-term imperial dominance."),
                ("Collapse Mechanisms", "Decline caused by Indra III's sack of Kannauj (916 CE), followed by rebellions of feudatories (Chandelas and Paramaras declaring independence) and final blows by Mahmud of Ghazni (1018 CE).")
            ]
        },
        {
            "id": "PARAMARA",
            "name": "Paramaras of Malwa (Dhar & Ujjain)",
            "era": "c. 9th Century CE to 1305 CE",
            "capital": "Ujjayini (Early Capital) and Dharanagari / Dhar (Zenith Capital under Raja Bhoj)",
            "key_rulers": "Upendra / Krishnaraja (Founder), Siyaka II / Harsha (sacked Rashtrakuta capital Manyakheta in 972 CE), Vakpati Munja (poet-warrior, defeated Western Chalukya Tailapa II six times before capture), Sindhuraja (hero of Padmagupta's *Navasahasankacharita*), Raja Bhoj (1010-1055 CE, the Polymath Monarch), Jayasimha, Lakshmadeva, Mahlakadeva (slain by Ain-ul-Mulk Multani 1305 CE)",
            "mp_epigraphs": "Dhar Bhojshala / Kamal Maula Mosque (containing inscribed Sanskrit grammatical charts and poetry of Raja Bhoj); Bhojpur (Bhopal) colossal unfinished Shiva temple (Bhojeshwar, housing world's largest monolithic Lingam of 7.5 ft) and Bhojtal earthen cyclopean dams; Mandu military outposts; Udaipur Prashasti (Vidisha district, recording comprehensive Paramara genealogy and Bhoj's victories); Ujjain Mahakaleshwar.",
            "admin_pyramid": [
                ("Tier 1: Central Monarchy & Ministerial Council", "Monarch styled Paramabhattaraka Maharajadhiraja Parameshvara. Council led by Mahapradhana / Mahamatya. Sandhivigrahika handled war and peace. Mahakshapatalika maintained land registers and copper-plate grants. Dharmadhyaksha administered justice and temple trusts. Fort commanders styled Durga-adhikrita."),
                ("Tier 2: Provincial Mandalas", "Territory divided into Mandalas (e.g., Malava Mandala, Upendra Mandala) governed by Mandaleshvaras or Mahasamantadhipatis."),
                ("Tier 3: Districts (Bhogas & Vishayas)", "Subdivided into Vishayas or Bhogas, partitioned into groups of villages termed Patthakas or Ashtadashaka (18 villages) and Chaturashiti (84 villages, root of Chaurasi)."),
                ("Tier 4: Village Administration", "Administered by Pattakila (origin of Patel) assisted by Panchakula (council of 5 village elders) and Grama-mahattaras.")
            ],
            "revenue_system": [
                ("Agrarian Base", "Fertile black cotton soil of Malwa plateau supporting wheat, pulses, and cotton. State built massive reservoirs (Bhojtal, covering 250 sq miles before breach) and Baolis for irrigation."),
                ("Tax Schedule", "Bhagabhogakara (standard 1/6th produce tax), Hiranya (cash tax), Udranga (tax on permanent tenants), Danda (judicial penalties), Shulka (transit tolls), Chauroddharana (police tax for robbery protection), Pattakiladaya (headman's cess)."),
                ("Currency", "Gold and silver coins bearing seated Lakshmi motif; widespread circulation of Gadhaiya Paisa (Indo-Sasanian base silver coins).")
            ],
            "society_culture": [
                ("Intellectual Sanctuary", "Dhar transformed into an all-India university center (Bhojshala). Raja Bhoj authored over 84 treatises across diverse fields: *Samarangana-Sutradhara* (treatise on architecture, urban planning, yantras/automata), *Yukti-Kalpataru* (statecraft, ship-building, gemology), *Sarasvatikanthabharana* (poetics and grammar), *Champuramayana*, *Ayurvedasarvasva*."),
                ("Religious Tolerance", "Shaivism was royal faith, yet Jainism flourished: Bhoj patronized Jain scholars Prabhachandra and Dhanapala (author of *Bhavisayattakaha* and *Tilakamanjari*)."),
                ("Chivalric Rajput Culture", "Agni-kula myth of origin at Mount Abu celebrated by court bards. Chivalric martial code.")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Western Chalukyas of Kalyani (Munja executed by Tailapa II; Someshvara I sacked Dhar); Chandelas of Jejakabhukti; Kalachuris of Chedi (Gangeyadeva and Karna besieged Dhar); Chaulukyas of Gujarat (Bhima I allied with Karna to crush Dhar in 1055 CE leading to Bhoj's death)."),
                ("Comparative Dynamics", "While Chandelas focused on monumental temple building at Khajuraho, Paramaras uniquely combined civil hydraulic engineering (Bhojtal), structural architecture treatises (*Samarangana-Sutradhara*), and state-sponsored scientific institutions.")
            ]
        },
        {
            "id": "CHANDELA",
            "name": "Chandelas of Jejakabhukti (Khajuraho & Mahoba)",
            "era": "c. 9th Century CE to 1309 CE",
            "capital": "Khajuraho (Religious/Cultural Capital), Mahoba (Administrative/Civil Capital), Kalinjar (Military Fortress), Ajaigarh (Hill Fort)",
            "key_rulers": "Nannuka (Founder c. 831 CE), Jayashakti (Jeja) and Vijayashakti (Vija, after whom Jejakabhukti is named), Yashovarman / Lakshavarman (built Lakshmana temple, captured Kalinjar from Pratiharas), Dhanga (built Vishvanatha temple, sovereign freedom), Vidyadhara (1003-1035 CE, zenith ruler, built Kandariya Mahadeva temple, executed Pratihara puppet Rajyapala, successfully defied Mahmud of Ghazni twice at Kalinjar in 1019 and 1022 CE), Parmardideva (defeated by Prithviraj Chauhan 1182 CE; Kalinjar captured by Qutb-ud-din Aibak 1203 CE)",
            "mp_epigraphs": "Khajuraho (Chhatarpur district) UNESCO World Heritage Site with 25 surviving Nagara temples; Kalinjar Fort (Banda/MP border); Ajaigarh Fort (Panna district); Mahoba water reservoirs; Khajuraho stone inscriptions of Dhanga and Yashovarman.",
            "admin_pyramid": [
                ("Tier 1: Sovereign & High Ministers", "Monarch styled Paramabhattaraka Maharajadhiraja Kalinjara-adhipati. Hereditary ministers of exceptional caliber (Prabhasa under Dhanga; Gadadhara). Chief departments: Sandhivigraha (Foreign Affairs), Akshapataladhyaksha (Archives), Senapati, Mahapurohita, Koshadhyaksha."),
                ("Tier 2: Provincial Mandalas & Vishayas", "Kingdom divided into Mandalas (e.g., Jejakabhukti Mandala) and Vishayas. Governed by feudal Ranakas and Thakkuras."),
                ("Tier 3: Fortress Commands", "Fortress governors (Kaledars / Durgadhyakshas) at strategic strongholds: Kalinjar, Ajaigarh, Mahoba, Gwalior."),
                ("Tier 4: Village Administration", "Gramas headed by Gramanis, Grama-mahattaras, and local Panchakula councils managing village tanks.")
            ],
            "revenue_system": [
                ("Bundelkhand Hydraulic Strategy", "Creation of interconnected artificial lakes (Kirat Sagar, Madan Sagar, Rahila Sagar, Vijay Sagar) by bunding hill streams to sustain agriculture in rocky terrain."),
                ("Taxes", "Bhagabhogakara, Hiranya, Danda, Shulka, Charai (pasture dues), and diamond royalties from the ancient Panna diamond mines."),
                ("Currency", "Seated Lakshmi gold coinage revived by Kalachuris was refined by Kirtivarman, Sallakshanavarman, and Madanavarman; copper and base drammas.")
            ],
            "society_culture": [
                ("Khajuraho Nagara Architecture", "Zenith of North Indian Nagara temple architecture: panchayatana ground plans, ardhamandapa, mandapa, mahamandapa, antarala, garbhagriha on elevated jagati terraces. Towering shikharas with clustered urushringas mimicking Mount Kailash. Celebrated sculptural iconography integrating Dharma, Artha, Kama (sensuous mithuna panels), and Moksha."),
                ("Religious Synthesis", "Shaiva (Kandariya Mahadeva, Vishvanatha), Vaishnava (Lakshmana, Chaturbhuj, Varaha), and Jain (Parshvanatha, Adinatha) temples built side-by-side without sectarian conflict."),
                ("Martial Folklore", "Chivalric folk traditions of the Banaphar Rajput heroes Alha and Udal, celebrated in Jagnik's *Alha-Khand* for their 52 heroic battles defending Mahoba against Prithviraj Chauhan.")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Ghaznavids (Mahmud of Ghazni invaded Kalinjar in 1019 and 1022 CE; Vidyadhara refused surrender, resulting in mutual treaties and gift exchanges); Chahamanas of Shakambhari (Prithviraj Chauhan sacked Mahoba in 1182 CE); Delhi Sultanate (Qutb-ud-din Aibak captured Kalinjar in 1203 CE); Paramaras and Kalachuris."),
                ("Comparative Dynamics", "While Paramaras excelled in secular treatises and civil engineering, Chandelas immortalized their civilizational spirit in monumental stone sculpture at Khajuraho and virtually impregnable hilltop fortress architecture at Kalinjar and Ajaigarh.")
            ]
        },
        {
            "id": "KALACHURI",
            "name": "Kalachuris of Tripuri (Chedi / Mahakoshal)",
            "era": "c. 7th Century CE to 13th Century CE",
            "capital": "Tripuri (modern Tewar near Jabalpur, MP)",
            "key_rulers": "Kokalla I (Founder c. 845 CE, marital ties with Rashtrakutas), Yuvarajadeva I (patron of dramatist Rajashekhara, builder of Chausath Yogini Temple at Bhedaghat), Gangeyadeva (1015-1041 CE, assumed title Vikramaditya, struck benchmark Lakshmi gold coinage, conquered Varanasi and Prayag), Lakshmikarna / Karna (1041-1073 CE, the 'Napoleon of Central India', defeated Bhoj, Chandela, and Pala kings; builder of Karna Temple at Amarkantak), Yashahkarna, Vijayasimha",
            "mp_epigraphs": "Tewar / Tripuri archaeological site near Jabalpur; Chausath Yogini Temple at Bhedaghat (circular hypaethral cloister of 81 inscribed schist yoginis overlooking Narmada Marble Rocks); Amarkantak temples; Bilhari stone inscriptions; Gurgi Shiva temple in Rewa.",
            "admin_pyramid": [
                ("Tier 1: Sovereign Court & High Dignitaries", "Monarch styled Trikalingadhipati (Lord of Three Kalingas) and Paramabhattaraka Maharajadhiraja. High Ministers: Mahamatya, Sandhivigrahika, Mahasenapati, Dharmapradhana. Elite advisory council coordinating relations with Deccan powers."),
                ("Tier 2: Mandalas & Vishayas", "Kingdom divided into Mandalas (e.g., Chedi Mandala), subdivided into Vishayas. Governed by Mandaleshvaras or Samantadhipatis."),
                ("Tier 3: Local Divisions (Pattalas)", "Vishayas partitioned into Pattalas or Grama-samuhas."),
                ("Tier 4: Village Administration", "Gramas headed by Gramika and local assemblies (Panchakulas).")
            ],
            "revenue_system": [
                ("Agrarian & Riverine Economy", "Centred on the fertile alluvial basins of Upper Narmada and Son valleys. Extensive control over forest resources, Jabalpur iron ores, and riverine trade routes linking Malwa to the Bay of Bengal."),
                ("Taxes", "Bhaga, Bhoga, Kara, Hiranya, Pravani (commercial tax), Ghatashulka (ferry and river tolls on Narmada)."),
                ("Benchmark Numismatics", "Gangeyadeva's gold coins marked a monumental revival in Indian numismatics: four-armed seated Lakshmi on obverse and Nagari legend *Shrimad-Gangeyadeva* on reverse. This coin type was directly copied by Paramaras, Chandelas, Tomaras, and Gahadavalas.")
            ],
            "society_culture": [
                ("Shaiva Monasticism (Mattamayura)", "Mattamayura Shaiva monastic lineage wielded extraordinary spiritual and political influence, receiving grand land grants and building monastery-complexes (Golaki Matha at Bhedaghat)."),
                ("Dramatic Arts", "Eminent dramatist Rajashekhara spent his mature years at the Tripuri court of Yuvarajadeva I, staging *Viddhashalabhanjika* to commemorate the king's victories, and composing *Kavyamimamsa*."),
                ("Tantric Art", "Chausath Yogini temple at Bhedaghat represents one of India's finest circular hypaethral Tantric shrines, with 81 inscribed statues reflecting late classical sculptural excellence.")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Paramaras of Malwa (perpetual warfare: Gangeyadeva and Karna besieged Dhar); Chandelas of Jejakabhukti (Tripuri and Mahoba vied for Bundelkhand-Baghelkhand supremacy); Rashtrakutas; Palas of Bengal."),
                ("Comparative Dynamics", "Kalachuris distinguished themselves through riverine economic mastery along the Narmada, reintroducing gold currency into North India, and state institutionalization of the Mattamayura monastic orders.")
            ]
        },
        {
            "id": "TOMARA",
            "name": "Tomaras of Gwalior (Gopachal Fortress)",
            "era": "c. 1398 CE to 1518 CE",
            "capital": "Gopachal / Gwalior Fort",
            "key_rulers": "Virasimha Deva (Founder c. 1398 CE, took advantage of Timur's invasion to seize Gwalior), Uddharana Deva, Virama Deva, Dungar Singh (1425-1459 CE, excavated colossal rock-cut Jain Tirthankara colossi in Gwalior Fort cliff walls), Kalyanmalla, Raja Man Singh Tomar (1486-1516 CE, zenith ruler, architect, musician, patron of *Man Kautuhal*, builder of Man Mandir Palace and Gujari Mahal), Vikramaditya Tomar (slain at Panipat 1526 fighting alongside Babur against Ibrahim Lodi / Rana Sanga)",
            "mp_epigraphs": "Gwalior Fort Man Mandir Palace (exquisite Hindu palace architecture with vibrant ceramic tile friezes of ducks, elephants, and peacocks); Gujari Mahal (built by Man Singh for queen Mrignayani, now an archaeological museum); rock-cut Jain colossi on Urwahi and Siddhachal cliffs (57-foot standing Tirthankara figures); Gwalior Mint; *Man Kautuhal* musical manuscripts.",
            "admin_pyramid": [
                ("Tier 1: Sovereign & Royal Court", "Raja assisted by a Prime Minister (Pradhana), military Senapati, and royal preceptors. Man Singh Tomar's court was a cosmopolitan gathering of musicians, poets, and military strategists."),
                ("Tier 2: Fortress Defense System", "Centralized military administration centered on the impregnable Gwalior Fort rock, with specialized commanders for each of the 6 fortified gates (Hathi Pol, Badalgarh Pol, Ganesh Pol, Lakshman Pol, etc.)."),
                ("Tier 3: Feudal Jagirs", "Territory in the Chambal and Gird regions distributed among Tomar Rajput clan chiefs who maintained swift cavalry contingents."),
                ("Tier 4: Village Panchayats", "Local agrarian disputes resolved by village councils; revenue collected by Patels.")
            ],
            "revenue_system": [
                ("Agrarian & Strategic Tolls", "Revenue from Chambal and Sindh river agricultural tracts. Strategic location of Gwalior on the imperial highway connecting Delhi/Agra to the Deccan generated immense transit tolls."),
                ("Taxes", "Agricultural produce tax, transit duties on merchant caravans, iron mining fees from Gwalior hills."),
                ("Currency", "Minted distinctive copper and bullion coins bearing Nagari legends.")
            ],
            "society_culture": [
                ("Music & Gwalior Gharana", "Raja Man Singh Tomar is celebrated as the Father of the Dhrupad revival in Indian classical music. He convened a national assembly of musicians, compiling *Man Kautuhal*, the definitive treatise on musical ragas. His court nurtured legends like Bakshu, Baiju Bawra, and Pandvi, laying the direct institutional foundation for the historic Gwalior Gharana."),
                ("Architecture & Ceramic Art", "Man Mandir Palace combines Hindu corbelled ceilings, intricately carved stone brackets, subterranean summer apartments, and world-famous blue, yellow, and green glazed ceramic tile mosaics that deeply influenced Mughal palace architecture at Agra and Fatehpur Sikri (praised by Babur in *Baburnama* as the finest palace in Hind)."),
                ("Jain Colossi Patronage", "Dungar Singh and Kalyanmalla patronized Digambara Jain poets like Raighu, overseeing the carving of massive rock-cut Jain Tirthankara colossi directly out of the living sandstone cliffs.")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Delhi Sultanate (Sayyids and Lodis: Bahlul Lodi, Sikandar Lodi, and Ibrahim Lodi launched continuous sieges against Gwalior; Man Singh Tomar repelled Sikandar Lodi repeatedly; Ibrahim Lodi finally captured the outer Badalgarh fort in 1518 CE after Man Singh's death); Malwa Sultanate."),
                ("Comparative Dynamics", "Unlike the Delhi Sultans who relied on Persianized Islamic architectural forms, the Tomaras of Gwalior engineered a pure indigenous Hindu-Rajput architectural and musical renaissance that became the direct stylistic ancestor of Mughal imperial design.")
            ]
        },
        {
            "id": "MALWA_SULTANATE",
            "name": "Malwa Sultanate (Mandu / Shadiabad)",
            "era": "1401 CE to 1561 CE",
            "capital": "Dhar (Initial) and Mandu / Shadiabad - City of Joy (Zenith Capital)",
            "key_rulers": "Dilawar Khan Ghuri (Founder 1401 CE, declared independence following Timur's sack of Delhi), Hoshang Shah (Alp Khan, 1405-1435 CE, founder of Hoshangabad, builder of Mandu fortifications and Jami Masjid), Mahmud Khalji I (1436-1469 CE, great conqueror, fought Mewar, Gujarat, and Bahmanis; erected 7-storey victory tower at Mandu), Ghiyas-ud-din Khalji (peaceful reign, Jahaz Mahal, harem of 15,000 women), Nasir-ud-din, Mahmud Khalji II (dominated by Rajput minister Medini Rai), Baz Bahadur (conquered by Akbar's generals 1561 CE; tragic romance with Rani Roopmati)",
            "mp_epigraphs": "Mandu (Dhar district) monumental architectural complex: Jahaz Mahal (Ship Palace between Munj and Kapur tanks), Hindola Mahal (Swinging Palace with sloping walls), Tomb of Hoshang Shah (India's first completely white marble mausoleum, which inspired the architects of the Taj Mahal), Jami Masjid, Ashrafi Mahal, Roopmati's Pavilion overlooking the Narmada valley, Baz Bahadur's Palace; Hoshangabad town.",
            "admin_pyramid": [
                ("Tier 1: Central Sultanate & Wizarat", "Sultan held absolute power assisted by Wazir (Prime Minister), Ariz-i-Mamalik (Minister of War), Amir-i-Dad (Chief Justice), and Sadr-us-Sudur (Ecclesiastical & Charity Head). Medini Rai served as powerful Rajput prime minister under Mahmud II, staffing civil offices with Rajput officers."),
                ("Tier 2: Administrative Shiqs & Sarkars", "Malwa divided into Shiqs and Sarkars (Mandu, Dhar, Ujjain, Sarangpur, Chanderi, Raisen). Administered by Muqtas or Hakims."),
                ("Tier 3: Strategic Fort Commands", "Strong garrisons at border bastions: Chanderi, Gagron, Raisen, Mandsaur."),
                ("Tier 4: Village Administration", "Pargana officials: Amil (revenue collector), Shiqdar (law and order), Qanungo (land records). Village supervised by Muqaddam and Patwari.")
            ],
            "revenue_system": [
                ("Agrarian Assessment", "Measurement of cultivated land and estimation of harvest (Kankut and Batai). Malwa's rich opium, cotton, and grain harvests yielded substantial state revenues."),
                ("Trade & Urban Duties", "Mandu's strategic position overlooking the Narmada crossing generated extensive customs dues (Zakat, Tamgha) on merchant caravans moving between Gujarat ports and Agra."),
                ("Currency", "Struck exquisite gold, silver, and billon coins in square and circular shapes, featuring distinctive calligraphy and titles such as *Al-Wathiq Bi'llah*.")
            ],
            "society_culture": [
                ("Cosmopolitan Culture", "Unique synthesis of Afghan, Turkish, Persian, and indigenous Malwa Hindu cultures. Culinary masterpiece *Nimatnama* (Book of Delights) compiled for Ghiyas-ud-din Khalji, illustrating Persian-style miniature paintings with Indian costumes, recipes, and perfumes."),
                ("Monumental Architecture", "Distinctive Malwa provincial architectural style: robust scale, massive battered (sloping) walls, high plinths, rhythmic pointed arches, colorful turquoise and yellow enameled tile work, and ingenious hydraulic water pavilions."),
                ("Musical & Poetic Legacy", "Baz Bahadur was an accomplished classical singer and composer whose romance with the poetess Rani Roopmati inspired dozens of folk ballads across Central India.")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Mewar (Maharana Kumbha and Mahmud Khalji I fought inconclusive wars; both built victory towers: Kumbha built Vijay Stambha at Chittor, Mahmud built 7-storey victory tower at Mandu); Gujarat Sultanate (Bahadur Shah annexed Mandu in 1531 CE); Sher Shah Suri; Mughal Empire (Akbar sent Adham Khan and Pir Muhammad in 1561 CE, routing Baz Bahadur at the Battle of Sarangpur)."),
                ("Comparative Dynamics", "The Malwa Sultanate transformed Mandu from a military fort into 'Shadiabad' (City of Joy), creating an architectural laboratory of marble domes and water palaces that directly bridged the Delhi Sultanate and Mughal imperial styles.")
            ]
        },
        {
            "id": "GOND",
            "name": "Gond Kingdom of Garha-Mandla",
            "era": "c. 14th Century CE to 1781 CE",
            "capital": "Garha (Jabalpur), Singorgarh (Damoh), Chauragarh (Narsinghpur), and Mandla / Ramnagar",
            "key_rulers": "Yadava Rao (Founder c. 14th Century), Sangram Shah (Aman Das, 1480-1530 CE, zenith state-builder who conquered 52 Garhs, authored Sanskrit treatise *Rasratnamala*, struck gold and silver coins), Dalpat Shah (married Chandela princess Rani Durgavati), Rani Durgavati (Regent 1550-1564 CE, heroically resisted Mughal general Asaf Khan, died in battle at Narrai Nala near Jabalpur), Bir Narayan, Hirde Shah (built Moti Mahal at Ramnagar / Mandla)",
            "mp_epigraphs": "Madan Mahal (Jabalpur); Singorgarh Fort; Chauragarh Fort; Ramnagar Fort palace complex (Mandla) with the celebrated Sanskrit genealogical inscription of 54 Gond rulers; massive tank infrastructure (over 52 large water bodies in Jabalpur like Ranital, Cherital, Adhartal constructed by Rani Durgavati and her ministers).",
            "admin_pyramid": [
                ("Tier 1: Sovereign & Diwan", "King assisted by a Diwan / Prime Minister (e.g., Adhar Kayastha under Rani Durgavati) and Senapati. Central government operated on a clan-based feudal structure."),
                ("Tier 2: The 52 Garhs", "The sovereign territory was divided into 52 Garhs (fortified territorial divisions, e.g., Garha, Mandla, Damoh, Chauragarh, Singorgarh). Each Garh was held by a Gond chieftain or designated feudal vassal."),
                ("Tier 3: Taluqas & Chaurasi", "Each Garh was subdivided into Taluqas or Barhots, each comprising 84 villages (Chaurasi). The Chaurasi was further subdivided into units of 12 villages termed Barhot or Behrot."),
                ("Tier 4: Village Administration", "The village was headed by the Mukaddam or Gaontia, supported by Kotwar (village watchman) and Patwari.")
            ],
            "revenue_system": [
                ("Tribal-Agrarian Synthesis", "Economy powered by settled rice cultivation, forest produce (timber, tendu, lac, wild honey), and breeding of elite war elephants. Abul Fazl records in *Akbarnama* that Garha was so extraordinarily wealthy that when Asaf Khan looted Chauragarh, the spoils included 100 cooking pots of gold coins and untold pearls, gems, and elephants."),
                ("Taxes", "Land revenue collected partly in kind (paddy, grains) and partly in cash. Taxes on forest extraction, mining, cattle grazing (Charai), and tribute from subordinate Gond clan leaders."),
                ("Currency", "Sangram Shah minted gold and silver coins bearing Devanagari legends and Telugu/Kannada script devices, testifying to Deccan cultural and economic exchanges.")
            ],
            "society_culture": [
                ("Social Structure", "Raj-Gonds held political supremacy and intermarried with Rajput royal houses (Sangram Shah secured Chandela princess Durgavati for his son Dalpat Shah). Dhur-Gonds formed the agrarian and military backbone. Tribal customs regarding community forest rights coexisted with Brahmanical court rituals."),
                ("Living Conditions", "Peasantry enjoyed remarkable economic stability under Rani Durgavati's just administration. Abul Fazl notes that farmers paid revenue cheerfully and agriculture flourished due to extensive water harvesting networks."),
                ("Women's Status", "Exemplified by Rani Durgavati, who exercised absolute sovereign, military, and administrative command. She personally rode her battle elephant Sarman into combat against Afghan and Mughal armies, leading cavalry charges."),
                ("Patronage", "Sanskrit learning patronized (Sangram Shah's *Rasratnamala*), alongside tribal oral epic traditions (*Pardhan* bards singing Gond genealogies).")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Malwa Sultanate (Baz Bahadur defeated by Rani Durgavati); Mughal Empire (Akbar dispatched Asaf Khan in 1564 CE; heroic battle of Narrai Nala where Durgavati stabbed herself rather than face captivity); Bundelas; Maratha Peshwas and Bhonsles of Nagpur (who eventually annexed Garha-Mandla in 1781 CE)."),
                ("Comparative Dynamics", "Unlike the classical Brahmanical kingdoms, Garha-Mandla represents an extraordinarily successful model of an indigenous tribal state incorporating Sanskrit bureaucratic statecraft while maintaining clan autonomy through the 52 Garhs and Chaurasi territorial hierarchy.")
            ]
        },
        {
            "id": "BUNDELA",
            "name": "Bundela Dynasty of Orchha & Panna",
            "era": "c. 1501 CE to 1948 CE",
            "capital": "Garhkundar (Early Capital), Orchha on Betwa (Capital from 1531 CE), Panna (Capital of Maharaja Chhatrasal)",
            "key_rulers": "Rudra Pratap Singh (Founder of Orchha, 1501-1531 CE), Bharti Chand, Madhukar Shah (defied Akbar), Ram Shah, Bir Singh Deo (1605-1627 CE, golden age architect, ally of Jahangir, assassin of Abul Fazl), Jujhar Singh (rebelled against Shah Jahan), Champat Rai Bundela (rebelled against Aurangzeb), Maharaja Chhatrasal (1649-1731 CE, the 'Chhatrapati of Bundelkhand', allied with Shivaji Maharaj, founded Panna kingdom, repelled Mughal forces, patron of Swami Prannath, adopted Peshwa Baji Rao I).",
            "mp_epigraphs": "Bundelkhand heartland. Orchha (Niwari district) architectural ensemble: Jahangir Mahal, Raj Mahal, Ram Raja Temple (only temple in India where Lord Rama is worshipped as a reigning King with police guard of honor), Chaturbhuj Temple, Chhatris on the Betwa river; Panna diamond mines; Datia Palace (Govind Palace built by Bir Singh Deo).",
            "admin_pyramid": [
                ("Tier 1: Sovereign Court & Divine Legitimacy", "Sovereign ruled as Diwan of Lord Rama (in Orchha, Rama was the real king, monarch was his chief earthly steward). Council of nobles included Diwan, Bakshi (military paymaster), Faujdar, and Kiledar. Under Bir Singh Deo, administration synthesized Bundela clan traditions with Mughal Mansabdari efficiency."),
                ("Tier 2: Feudal Jagirs & Thikanas", "Territory organized into Jagirs and Thikanas distributed among Bundela clan chieftains. Strong network of hill forts (Datia, Orchha, Dhamoni, Jhansi fort originally built by Bir Singh Deo)."),
                ("Tier 3: Parganas & Amils", "Parganas headed by Amils managing revenue and law enforcement."),
                ("Tier 4: Village Administration", "Villages governed by Mukhiyas / Patels, village Panchayats resolved customary disputes.")
            ],
            "revenue_system": [
                ("Mixed Economy", "Mixed revenue system based on irrigated farming, river tolls along the Betwa, forest timber, and stone quarrying. Under Chhatrasal, Panna diamond mines yielded enormous wealth that funded his military campaigns against the Mughals."),
                ("Taxes", "Mal-o-Jihat (regular land revenue), Sair-Jihat (taxes on trade and markets), Diamond royalty (Panna mine leases), and Chauth / transit cess on caravans."),
                ("Currency", "Minted regional copper and silver coins; Mughal silver rupees circulated widely due to imperial Mansabdari ties.")
            ],
            "society_culture": [
                ("Martial Ethos & Literature", "Proud Bundela Rajput martial aristocracy. Keshavdas, the pioneer poet of Riti-Kavya (author of *Rasikpriya*, *Ramchandrika*, *Kavipriya*), was the court poet of Orchha under Indrajit Singh and Bir Singh Deo."),
                ("Architecture & Cooling", "Remarkable urban architecture with sophisticated natural air-cooling, water pavilions, and jali screens. Communities relied on stepwells and river barrages."),
                ("Religious Synthesis", "Ram Raja cult at Orchha established a unique civil-religious culture. In Panna, Swami Prannath established the Pranami Sampradaya advocating universal monotheism and harmony between Hindu and Islamic scriptures, deeply influencing Maharaja Chhatrasal."),
                ("Painting", "Bundela mural painting school flourished at Orchha and Datia palaces, depicting scenes from the Ramayana, Bhagavata Purana, and court pageantry.")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Mughal Empire (frequent rebellions: Madhukar Shah fought Akbar; Jujhar Singh fought Shah Jahan; Chhatrasal waged prolonged guerrilla warfare against Aurangzeb for 50 years); Maratha Peshwas (initially rivals, transformed into blood brothers when Chhatrasal adopted Peshwa Baji Rao I as his third son after Baji Rao rescued him from Muhammad Khan Bangash in 1729 CE)."),
                ("Comparative Dynamics", "Compared to the Rajput states of Rajasthan, the Bundelas were geographically closer to the imperial Mughal capital of Agra, making their political maneuvering (Bir Singh Deo's alliance with Jahangir; Chhatrasal's guerrilla resistance and subsequent Maratha alliance) exceptionally dynamic and critical to Central Indian autonomy.")
            ]
        },
        {
            "id": "BAGHELA",
            "name": "Baghelas of Rewa & Bandhavgarh",
            "era": "c. 13th Century CE to 1948 CE",
            "capital": "Bandhavgarh Fort (Early Capital) and Rewa (Capital from 1597 CE under Vikramaditya)",
            "key_rulers": "Vyaghra Deva (Founder c. 13th Century), Bhaidachandra, Ramchandra Singh Baghela (1555-1592 CE, patron of musical genius Tansen before Akbar summoned him to Agra; surrendered Bandhavgarh to Akbar), Vikramaditya Baghela (founded Rewa capital 1597), Amar Singh, Raghuraj Singh (1857 era, patron of Hindi literature), Gulab Singh, Martand Singh (last Maharaja, captured world's first white tiger Mohan in 1951)",
            "mp_epigraphs": "Bandhavgarh Fort (Umaria district, ancient hill fort mentioned in Shiva Purana, featuring 35-foot reclining Shesh Shaiya Vishnu statue and ancient Brahmi cave inscriptions); Rewa Fort and Palace; Govindgarh Palace and Lake; Venkat Bhavan; white tiger breeding sanctuary.",
            "admin_pyramid": [
                ("Tier 1: Sovereign & Royal Diwan", "Maharaja assisted by Diwan / Prime Minister and council of Baghela Sardars. Strong ties with the Mughal imperial court following Ramchandra's submission to Akbar."),
                ("Tier 2: Feudal Ilaqas & Pawais", "Baghelkhand partitioned into hereditary Pawais (estates granted to younger sons and clan nobility) such as Sohawal, Kothi, and Nagod."),
                ("Tier 3: Pargana Machinery", "Tahsildars and Amils managing rural revenue collection."),
                ("Tier 4: Village Panchayats", "Traditional village heads (Gaontias) managing village disputes and commons.")
            ],
            "revenue_system": [
                ("Forest & Mineral Wealth", "Centred on the fertile plains of Rewa and the dense Sal forests of Bandhavgarh. Revenue derived from agriculture (rice, oilseeds), timber, lac, and tolls on trade between the Gangetic valley and Chota Nagpur."),
                ("Taxes", "Agricultural produce tax, forest grazing tax, transit tolls."),
                ("Currency", "Circulated imperial Mughal rupees, Suri coinage, and local Baghela silver/copper tokens.")
            ],
            "society_culture": [
                ("Patronage of Tansen", "Maharaja Ramchandra Singh Baghela was an exceptional patron of music and literature. He recognized the genius of Tansen (Ramtanu Pandey), who served as the jewel of the Rewa court before Emperor Akbar requested him for the imperial Navratnas at Agra."),
                ("Hindi Literature", "Maharaja Raghuraj Singh was a prolific Hindi poet and scholar who composed *Ram Swayamvar*, making Rewa a sanctuary for Braj Bhasha and Awadhi literature."),
                ("Wildlife & White Tigers", "Rewa gained global fame as the birthplace of the rare white tiger (*Panthera tigris*). In 1951, Maharaja Martand Singh captured the male white tiger cub named Mohan in the forests of Govindgarh, establishing the ancestral bloodline for all captive white tigers in the world.")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Mughal Empire (Akbar dispatched Asaf Khan and later Zain Khan Koka to besiege Bandhavgarh for over eight months until Ramchandra surrendered); Bundelas of Panna; Kalachuri successors."),
                ("Comparative Dynamics", "While Bundelas engaged in perpetual armed rebellion against the Mughals, the Baghelas adopted a pragmatic diplomatic alignment with Agra and Delhi, preserving their territorial integrity across Rewa and Bandhavgarh for over seven centuries.")
            ]
        },
        {
            "id": "HOLKAR",
            "name": "Holkar Dynasty of Indore & Maheshwar",
            "era": "1731 CE to 1948 CE",
            "capital": "Indore (Early & Later Capital) and Maheshwar on Narmada (Administrative & Spiritual Capital under Ahilyabai Holkar 1767-1795 CE)",
            "key_rulers": "Malhar Rao Holkar I (Founder, architect of Maratha supremacy in North India, received Malwa Sanad 1732, veteran of Panipat 1761), Khande Rao (husband of Ahilyabai, killed at Kumbher 1754), Male Rao, Punyashloka Rajmata Ahilyabai Holkar (1767-1795 CE, celebrated administrator, justice-giver, and builder), Tukoji Rao Holkar I (military commander under Ahilyabai), Yashwant Rao Holkar I (the 'Napoleon of India', defeated Scindia and British forces, signed Treaty of Rajghat 1805), Malhar Rao Holkar III (Treaty of Mandsaur 1818 after Battle of Mahidpur), Shivaji Rao Holkar, Tukoji Rao Holkar III, Yashwant Rao Holkar II.",
            "mp_epigraphs": "Indore-Malwa heartland. Maheshwar Fort and palace complex overlooking Ahilya Ghat on Narmada; Rajwada (7-storey royal palace in Indore); establishment of the world-famous Maheshwari handloom sari industry by Ahilyabai (inviting master weavers from Surat, Varanasi, and Hyderabad); nation-wide reconstruction of Hindu temples destroyed in previous eras (Kashi Vishwanath in Varanasi, Somnath in Gujarat, Grishneshwar, Gaya Vishnupad, Kedarnath, Ujjain Mahakaleshwar, Trimbakeshwar).",
            "admin_pyramid": [
                ("Tier 1: Sovereign & Executive Separation", "Ahilyabai instituted a revolutionary separation of powers: she retained civil, judicial, legislative, and revenue administration under her personal charge at Maheshwar, while appointing Tukoji Rao Holkar I as the supreme commander of military affairs (Subahdar). Daily public Durbar where every citizen, regardless of caste or wealth, could present petitions directly to the queen. Prime Minister / Diwan and Fadnavis kept meticulous civil rolls."),
                ("Tier 2: Provincial Subahs & Parganas", "Malwa territories divided into Parganas and Subahs, administered by Kamavisdars. Strict audit of revenue collection prevented extortion."),
                ("Tier 3: Military Garrisons & Police", "Chauthai and police garrisons headed by Kotwals; border forts supervised by Kiledars."),
                ("Tier 4: Village Administration", "Village Panchayats had full judicial authority over civil disputes. Village led by Patel, aided by Patwari and Chaugula.")
            ],
            "revenue_system": [
                ("Dual-Treasury Principle", "Deeply compassionate yet rigorous fiscal governance. Ahilyabai separated the State Treasury (Khasgi / Crown Estate) from the Holkar State Public Treasury (Daulat). She used the immense wealth of her personal Khasgi estate exclusively for public charities, temple restorations, roads, wells, and ghats across India, refusing to spend public tax revenue on personal or religious projects."),
                ("Fiscal Moderation & Tribal Integration", "Land revenue fixed moderately based on soil quality. Remissions granted during crop failure or drought. Peasant property rights were inviolable: state could not confiscate land for state debts. Forest tribes (Bhils and Gonds) were integrated into the fiscal system by granting them collection rights over transit fees (Bhildi / tax on mountain passes) in exchange for protecting trade caravans from robbery."),
                ("Currency", "Ahilyabai minted silver and copper coins bearing the iconic emblems of a Bilva leaf (Bel Patra), Shivalinga, and seated Nandi bull, with the royal signature of *Shri Shankara*.")
            ],
            "society_culture": [
                ("Social Welfare & Widow Rights", "Remarkable social harmony. Tribal communities (Bhils, Gonds, Korkus) were transformed from bandits into respected highway guardians through land grants and honorable state service. Women enjoyed unparalleled legal protection: Ahilyabai abolished the customary confiscation of property belonging to childless widows, allowing them to adopt heirs and retain their deceased husbands' wealth."),
                ("Commercial Prosperity", "Era of extraordinary peace and commercial prosperity (described by Sir John Malcolm as 'the purest and most peaceful reign recorded in Indian history'). Merchants, bankers, and artisans flocked to Indore and Maheshwar."),
                ("Maheshwari Handlooms", "Ahilyabai personally designed the first geometric borders of Maheshwari saris, transforming Maheshwar into an enduring national textile hub."),
                ("Impartial Justice", "Renowned for legendary impartiality: Ahilyabai did not spare even her own family members from punishment when found guilty of legal infractions.")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "Scindias of Gwalior (intense commercial and military rivalry between Holkars and Scindias for dominance over Poona Peshwa court and North India; culminated in Battle of Ujjain 1801 and Battle of Hadapsar 1802 where Yashwant Rao Holkar defeated combined Scindia-Peshwa armies); British East India Company (Treaty of Mandsaur 1818 after Battle of Mahidpur stripped territories)."),
                ("Comparative Dynamics", "Compared to Mahadji Scindia who focused heavily on European military modernization and imperial Delhi politics, Ahilyabai Holkar focused on ethical governance, domestic industrialization (Maheshwari handloom), tribal integration, and pan-Indian cultural reconstruction.")
            ]
        },
        {
            "id": "SCINDIA",
            "name": "Scindia Dynasty of Gwalior & Ujjain",
            "era": "1731 CE to 1948 CE",
            "capital": "Ujjain (Initial Capital until 1810 CE) and Gwalior / Lashkar (Imperial Capital from 1810 CE under Daulat Rao Scindia)",
            "key_rulers": "Ranoji Scindia (Founder, commander under Peshwa Baji Rao I, established headquarters at Ujjain, restored Mahakaleshwar temple), Jayappa Scindia, Dattaji Scindia ('Bachenge toh aur ladenge' at Shukratal / Barari Ghat 1760), Jankoji Scindia, Mahadji Scindia (1761-1794 CE, the Great Regent, resurrected Maratha power after Panipat, created Europeanized infantry battalions under Benoît de Boigne, escorted Mughal Emperor Shah Alam II back to Delhi in 1771, became Regent of the Mughal Empire / Vakil-i-Mutlaq, defeated British at Wadgaon 1779, signed Treaty of Salbai 1782), Daulat Rao Scindia (shifted capital to Lashkar / Gwalior 1810, fought Second Anglo-Maratha War 1803), Jankoji Rao II, Jayaji Rao Scindia (reign during 1857 Revolt, built Jai Vilas Palace), Madhav Rao Scindia I (modernized Gwalior infrastructure, railways, and Tigra Dam), Jiwaji Rao Scindia (last ruling Maharaja, Rajpramukh of Madhya Bharat 1948).",
            "mp_epigraphs": "Gwalior and Malwa. Gwalior Fort (the 'Pearl among Fortresses in India'); Jai Vilas Palace (400-room Italianate palace featuring the world's largest crystal chandeliers and silver electric dining train); Moti Mahal (administrative headquarters); Tigra Dam on Sank river (engineered by Sir M. Visvesvaraya for Madhav Rao Scindia); Scindia Gwalior Light Railway; Ujjain Mahakaleshwar temple reconstruction.",
            "admin_pyramid": [
                ("Tier 1: Sovereign & Vakil-i-Mutlaq", "Mahadji Scindia operated as the de facto master of Northern India holding the supreme Mughal title of *Vakil-i-Mutlaq* (Plenipotentiary Regent) on behalf of the Peshwa. Administration organized into modern military bureaus (Jinsi / artillery, Fauj / regular infantry) and traditional Maratha civil offices: Diwan (Chief Minister), Bakshi (Army Paymaster), Chitnis (Chief Secretary), and Munshi (Foreign Secretary)."),
                ("Tier 2: Provincial Subahs", "Territories divided into Subahs (Gwalior, Malwa, Sheopur, Isagarh). Governed by Subahdars."),
                ("Tier 3: The Europeanized Standing Army (Lashkar)", "The Camp (Lashkar) was itself a mobile capital city of 100,000 people. French general Benoît de Boigne raised the 'Campoo' (Brigades of Regular Infantry trained on French lines, equipped with flintlock muskets, uniform uniforms, and mobile field artillery cast at Gwalior and Agra foundries)."),
                ("Tier 4: Village Administration", "Parganas headed by Kamavisdars. Village administration managed by Patels and Patwaris maintaining Chittha land books.")
            ],
            "revenue_system": [
                ("Fiscal Structure", "Robust fiscal machinery designed to fund a massive standing army. Revenue assessed on the basis of detailed village land registers (Chittha)."),
                ("Taxes", "Regular land revenue (Ain), Chauth (1/4th) and Sardeshmukhi (1/10th) from tributary states in Rajasthan and the Doab, transit duties (Sayar), excise, and salt taxes."),
                ("Currency", "Minted the famous Gwalior silver Rupee (often bearing the sun symbol or cobra symbol) and copper Gwalior Paisa.")
            ],
            "society_culture": [
                ("Military Aristocracy & Music", "Cosmopolitan military-court aristocracy blending Maratha customs, Mughal etiquette, and European military science. Gwalior became a leading sanctuary for classical Hindustani music: Gwalior Gharana (oldest Khayal gharana, patronized by the Scindias, home of Tansen's lineage and Ustad Nathu Khan, Ustad Hafiz Ali Khan)."),
                ("Industrial Modernization", "Lashkar grew into a prosperous industrial and trading metropolis. Madhav Rao Scindia I introduced the Gwalior Light Railway, established banks, cotton textile mills (J.C. Mills), and irrigation networks."),
                ("Public Irrigation", "Under Madhav Rao I, Gwalior state allocated 30% of state revenue to public works, building irrigation reservoirs (Tigra, Pagara, Kaketo) and pioneering free primary education."),
                ("Religious Patronage", "Patronized both Hindu temples (rebuilt Mahakaleshwar at Ujjain) and Sufi shrines (Urs of Sheikh Ghaus at Gwalior).")
            ],
            "rivalry_comparison": [
                ("Historical Rivals", "British East India Company (First Anglo-Maratha War: Mahadji dictated Treaty of Salbai 1782; Second Anglo-Maratha War: Daulat Rao defeated at Assaye and Laswari 1803, signing Treaty of Surji-Arjungaon); Holkars of Indore (perpetual struggle for hegemony); Afghans (Rohillas: Ghulam Qadir captured and executed by Mahadji for blinding Shah Alam II)."),
                ("Comparative Dynamics", "Unlike the traditional cavalry forces of the Peshwa or Holkars, Mahadji Scindia was the first Indian prince to understand the supremacy of disciplined Europeanized infantry and mobile artillery, making Gwalior the military superpower of 18th-century North India.")
            ]
        }
    ]

    # Generate Detailed Section for each Dynasty
    for idx, d in enumerate(dynasties_data, 1):
        lines.append(f"## {idx+1}. {d['name'].upper()} FORENSIC SPECIFICATION")
        lines.append("")
        lines.append(f"**Historical Era & Span**: {d['era']}")
        lines.append(f"**Imperial & Regional Capitals**: {d['capital']}")
        lines.append(f"**Canonical Sovereign Lineage**: {d['key_rulers']}")
        lines.append(f"**Madhya Pradesh Archaeological & Epigraphic Footprint**: {d['mp_epigraphs']}")
        lines.append("")
        
        # SVG 01: Timeline
        lines.append(f"### {idx+1}.1 SVG-01: Chronological Dynasty Timeline & Lineage Stepper")
        lines.append(f"- **Filename Target**: `history/assets/svg/dynasties/{d['id'].lower()}-01-timeline-lineage.svg`")
        lines.append(f"- **Canvas Architecture**: Horizontal 5-phase timeline stepper (`viewBox=\"0 0 1000 650\"`).")
        lines.append(f"- **Phase 1: Emergence & Dynasty Foundation**: Geopolitical catalyst, founder, early conquests.")
        lines.append(f"- **Phase 2: Administrative Consolidation**: Bureaucratic establishment, provincial organization.")
        lines.append(f"- **Phase 3: Imperial Zenith**: Climax of territorial expansion, monumental architecture, literary patronage.")
        lines.append(f"- **Phase 4: External Invasions & Succession Strain**: Geopolitical rivals, internal rebellions, military crises.")
        lines.append(f"- **Phase 5: Collapse & Successor Regimes**: Structural causes of decline, transition to successor states.")
        lines.append(f"- **Exam Trap Callouts**: Key dates, epigraphs, and ruler titles specifically tested in MPPSC Prelims and Mains 5-markers.")
        lines.append("")
        
        # SVG 02: Administration Pyramid
        lines.append(f"### {idx+1}.2 SVG-02: Hierarchical Administrative Pyramid & Institutional Portfolios")
        lines.append(f"- **Filename Target**: `history/assets/svg/dynasties/{d['id'].lower()}-02-administration-pyramid.svg`")
        lines.append(f"- **Canvas Architecture**: 4-tier vertical pyramid / flow matrix (`viewBox=\"0 0 1000 650\"`).")
        for tier_title, tier_desc in d["admin_pyramid"]:
            lines.append(f"- **{tier_title}**:")
            lines.append(f"  {tier_desc}")
        lines.append("")
        
        # SVG 03: Revenue System
        lines.append(f"### {idx+1}.3 SVG-03: Land Revenue, Fiscal Assessment & Agrarian Flowchart")
        lines.append(f"- **Filename Target**: `history/assets/svg/dynasties/{d['id'].lower()}-03-revenue-taxation.svg`")
        lines.append(f"- **Canvas Architecture**: Sankey-style input-output agrarian revenue flowchart (`viewBox=\"0 0 1000 650\"`).")
        for rev_title, rev_desc in d["revenue_system"]:
            lines.append(f"- **{rev_title}**:")
            lines.append(f"  {rev_desc}")
        lines.append("")
        
        # SVG 04: Society & Culture
        lines.append(f"### {idx+1}.4 SVG-04: Living of the People, Guilds & Socio-Cultural Ecosystem")
        lines.append(f"- **Filename Target**: `history/assets/svg/dynasties/{d['id'].lower()}-04-society-living-people.svg`")
        lines.append(f"- **Canvas Architecture**: 4-quadrant balance scorecard / radial mindmap (`viewBox=\"0 0 1000 650\"`).")
        for soc_title, soc_desc in d["society_culture"]:
            lines.append(f"- **{soc_title}**:")
            lines.append(f"  {soc_desc}")
        lines.append("")
        
        # SVG 05: Rivalries & Comparison
        lines.append(f"### {idx+1}.5 SVG-05: Strategic Comparative Matrix & Dynastic Rivalry Flowchart")
        lines.append(f"- **Filename Target**: `history/assets/svg/dynasties/{d['id'].lower()}-05-rivalries-comparison.svg`")
        lines.append(f"- **Canvas Architecture**: Side-by-side comparative table & confrontation flow (`viewBox=\"0 0 1000 650\"`).")
        for riv_title, riv_desc in d["rivalry_comparison"]:
            lines.append(f"- **{riv_title}**:")
            lines.append(f"  {riv_desc}")
        lines.append("")
        lines.append("---")
        lines.append("")

    # Section 15: Detailed XML Scaffolding & Component Templates
    lines.append("## 15. TECHNICAL SVG MARKUP SPECIFICATIONS & CODE TEMPLATES")
    lines.append("")
    lines.append("### 15.1 Template 1: Administrative Pyramid Architecture (viewBox 0 0 1000 650)")
    lines.append("```xml")
    lines.append("<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 1000 650\" width=\"100%\" height=\"auto\" role=\"img\" aria-labelledby=\"admin-pyr-title admin-pyr-desc\">")
    lines.append("  <title id=\"admin-pyr-title\">Administrative Hierarchy and Institutional Portfolios</title>")
    lines.append("  <desc id=\"admin-pyr-desc\">Four-tier administrative hierarchy illustrating central ministerial council, provincial viceroyalties, district machinery, and grassroots village governance.</desc>")
    lines.append("  <defs>")
    lines.append("    <linearGradient id=\"apexGrad\" x1=\"0%\" y1=\"0%\" x2=\"100%\" y2=\"100%\">")
    lines.append("      <stop offset=\"0%\" stop-color=\"#6a1a24\" />")
    lines.append("      <stop offset=\"100%\" stop-color=\"#3d0c13\" />")
    lines.append("    </linearGradient>")
    lines.append("    <linearGradient id=\"provGrad\" x1=\"0%\" y1=\"0%\" x2=\"100%\" y2=\"100%\">")
    lines.append("      <stop offset=\"0%\" stop-color=\"#0c2340\" />")
    lines.append("      <stop offset=\"100%\" stop-color=\"#1d3557\" />")
    lines.append("    </linearGradient>")
    lines.append("    <linearGradient id=\"distGrad\" x1=\"0%\" y1=\"0%\" x2=\"100%\" y2=\"100%\">")
    lines.append("      <stop offset=\"0%\" stop-color=\"#2c3e50\" />")
    lines.append("      <stop offset=\"100%\" stop-color=\"#34495e\" />")
    lines.append("    </linearGradient>")
    lines.append("    <linearGradient id=\"villGrad\" x1=\"0%\" y1=\"0%\" x2=\"100%\" y2=\"100%\">")
    lines.append("      <stop offset=\"0%\" stop-color=\"#1b4332\" />")
    lines.append("      <stop offset=\"100%\" stop-color=\"#2d6a4f\" />")
    lines.append("    </linearGradient>")
    lines.append("  </defs>")
    lines.append("  <!-- Canvas Background -->")
    lines.append("  <rect width=\"1000\" height=\"650\" fill=\"#fcfaf5\" stroke=\"#e2d9cc\" stroke-width=\"2\" rx=\"8\" />")
    lines.append("  <!-- Header Banner -->")
    lines.append("  <rect x=\"30\" y=\"25\" width=\"940\" height=\"60\" fill=\"#0c2340\" rx=\"6\" />")
    lines.append("  <text x=\"50\" y=\"62\" font-family=\"Georgia, Cambria, serif\" font-size=\"22\" font-weight=\"bold\" fill=\"#ffffff\">IMPERIAL ADMINISTRATIVE HIERARCHY</text>")
    lines.append("  <!-- Tier 1: Apex Sovereign -->")
    lines.append("  <rect x=\"250\" y=\"110\" width=\"500\" height=\"95\" fill=\"url(#apexGrad)\" stroke=\"#b8860b\" stroke-width=\"2\" rx=\"6\" />")
    lines.append("  <text x=\"500\" y=\"140\" font-family=\"Georgia, Cambria, serif\" font-size=\"16\" font-weight=\"bold\" fill=\"#d4af37\" text-anchor=\"middle\">TIER 1: APEX SOVEREIGN &amp; MINISTERIAL COUNCIL</text>")
    lines.append("  <text x=\"500\" y=\"165\" font-family=\"'Segoe UI', Arial, sans-serif\" font-size=\"12\" fill=\"#ffffff\" text-anchor=\"middle\">Monarch / Samrat assisted by Mantriparishad &amp; High Tirthas</text>")
    lines.append("  <text x=\"500\" y=\"185\" font-family=\"'Segoe UI', Arial, sans-serif\" font-size=\"11\" fill=\"#f0e6d2\" text-anchor=\"middle\">Prime Minister, Commander-in-Chief, Chief Treasurer, Accountant General</text>")
    lines.append("  <!-- Tier 2: Provincial Divisions -->")
    lines.append("  <rect x=\"180\" y=\"230\" width=\"640\" height=\"95\" fill=\"url(#provGrad)\" stroke=\"#457b9d\" stroke-width=\"1.5\" rx=\"6\" />")
    lines.append("  <text x=\"500\" y=\"260\" font-family=\"Georgia, Cambria, serif\" font-size=\"16\" font-weight=\"bold\" fill=\"#a8dadc\" text-anchor=\"middle\">TIER 2: PROVINCIAL VICEROYALTIES (CHAKRAS / BHUKTIS)</text>")
    lines.append("  <text x=\"500\" y=\"285\" font-family=\"'Segoe UI', Arial, sans-serif\" font-size=\"12\" fill=\"#ffffff\" text-anchor=\"middle\">Imperial Princes (Kumaras / Aryaputras) or Uparikas</text>")
    lines.append("  <text x=\"500\" y=\"305\" font-family=\"'Segoe UI', Arial, sans-serif\" font-size=\"11\" fill=\"#f1faee\" text-anchor=\"middle\">Regional capitals, autonomous provincial councils, military border commands</text>")
    lines.append("  <!-- Tier 3: District Machinery -->")
    lines.append("  <rect x=\"110\" y=\"350\" width=\"780\" height=\"95\" fill=\"url(#distGrad)\" stroke=\"#7f8c8d\" stroke-width=\"1.5\" rx=\"6\" />")
    lines.append("  <text x=\"500\" y=\"380\" font-family=\"Georgia, Cambria, serif\" font-size=\"16\" font-weight=\"bold\" fill=\"#ecf0f1\" text-anchor=\"middle\">TIER 3: DISTRICT MACHINERY (VISHAYAS / A कोशिका / SARKARS)</text>")
    lines.append("  <text x=\"500\" y=\"405\" font-family=\"'Segoe UI', Arial, sans-serif\" font-size=\"12\" fill=\"#ffffff\" text-anchor=\"middle\">Vishayapatis / Rajukas with Corporate Adhisthana Municipal Councils</text>")
    lines.append("  <text x=\"500\" y=\"425\" font-family=\"'Segoe UI', Arial, sans-serif\" font-size=\"11\" fill=\"#bdc3c7\" text-anchor=\"middle\">Guild Presidents, Caravan Chiefs, Artisan Leaders, Chief Scribes</text>")
    lines.append("  <!-- Tier 4: Grassroots Village Governance -->")
    lines.append("  <rect x=\"40\" y=\"470\" width=\"920\" height=\"110\" fill=\"url(#villGrad)\" stroke=\"#52b788\" stroke-width=\"1.5\" rx=\"6\" />")
    lines.append("  <text x=\"500\" y=\"500\" font-family=\"Georgia, Cambria, serif\" font-size=\"16\" font-weight=\"bold\" fill=\"#d8f3dc\" text-anchor=\"middle\">TIER 4: GRASSROOTS VILLAGE &amp; LOCAL COUNCILS (GRAMA / MAUZA)</text>")
    lines.append("  <text x=\"500\" y=\"525\" font-family=\"'Segoe UI', Arial, sans-serif\" font-size=\"12\" fill=\"#ffffff\" text-anchor=\"middle\">Gramika / Patel / Mukaddam assisted by Village Council of Elders (Panchakula / Panchamandali)</text>")
    lines.append("  <text x=\"500\" y=\"545\" font-family=\"'Segoe UI', Arial, sans-serif\" font-size=\"11\" fill=\"#b7e4c7\" text-anchor=\"middle\">Land record keepers (Patwari / Gopa), village watchmen (Kotwar), water dispute committees</text>")
    lines.append("  <!-- Connecting Stepper Lines -->")
    lines.append("  <line x1=\"500\" y1=\"205\" x2=\"500\" y2=\"230\" stroke=\"#b8860b\" stroke-width=\"2\" stroke-dasharray=\"4,4\" />")
    lines.append("  <line x1=\"500\" y1=\"325\" x2=\"500\" y2=\"350\" stroke=\"#457b9d\" stroke-width=\"2\" stroke-dasharray=\"4,4\" />")
    lines.append("  <line x1=\"500\" y1=\"445\" x2=\"500\" y2=\"470\" stroke=\"#52b788\" stroke-width=\"2\" stroke-dasharray=\"4,4\" />")
    lines.append("  <!-- Footer Note -->")
    lines.append("  <text x=\"500\" y=\"620\" font-family=\"'Segoe UI', Arial, sans-serif\" font-size=\"10\" fill=\"#7f8c8d\" text-anchor=\"middle\">Certified Academic Architecture: MPPSC Mains Paper I Part A Standard. Zero em-dashes and zero en-dashes verified.</text>")
    lines.append("</svg>")
    lines.append("```")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 16: Master Implementation Ledger & Verification Matrix
    lines.append("## 16. MASTER IMPLEMENTATION LEDGER & VERIFICATION MATRIX")
    lines.append("")
    lines.append("| Dynasty ID | Dynasty Name | Historical Era | SVG-01 Timeline | SVG-02 Admin | SVG-03 Revenue | SVG-04 Society | SVG-05 Rivalry | MP Context Anchor |")
    lines.append("|---|---|---|---|---|---|---|---|---|")
    for d in dynasties_data:
        did = d['id'].lower()
        lines.append(f"| `{d['id']}` | {d['name']} | {d['era']} | `{did}-01` | `{did}-02` | `{did}-03` | `{did}-04` | `{did}-05` | {d['capital']} |")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 17: Multi-Agent Dispatch Instructions
    lines.append("## 17. MULTI-AGENT TASK ASSIGNMENT DIRECTIVES")
    lines.append("")
    lines.append("### 17.1 Chief History Architect & SVG Implementor (Arena 74dbb66f / Antigravity)")
    lines.append("- **Direct Target**: Render all 65 standalone SVG files according to this specification into `history/assets/svg/dynasties/`.")
    lines.append("- **Verification Commands**:")
    lines.append("  * `python history/work/tests/test_history_acceptance.py` (Must PASS 28/28 modules).")
    lines.append("  * `python tools/nodash.py` (Must scan 0 dash codepoints).")
    lines.append("- **Quality Standards**: Strict adherence to the 0 em-dash / 0 en-dash rule, full ARIA metadata, print-safe colors, responsive viewBox.")
    lines.append("")
    lines.append("### 17.2 Researcher (Chief Fact & Story Validator)")
    lines.append("- **Task**: Cross-verify every Sanskrit, Prakrit, and Persian administrative title, revenue term, and epigraphic citation against primary authorities.")
    lines.append("- **Source Hierarchy**: Upinder Singh, R.S. Sharma, Satish Chandra, and MP Hindi Granth Academy textbooks.")
    lines.append("")
    lines.append("### 17.3 Auditor 2 (Visual & Forensic Auditor)")
    lines.append("- **Task**: Audit SVG accessibility, typography scaling at 600px print width, and factual consistency in comparative matrices.")
    lines.append("")

    return "\n".join(lines)

def main():
    content = build_full_spec()
    
    # Check dashes
    if "\u2014" in content or "\u2013" in content:
        raise ValueError("Em-dash or en-dash detected!")
        
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(content)
        
    line_count = len(content.splitlines())
    print(f"Generated {OUTPUT_FILE} with {line_count} lines. Strictly 0 em/en dashes.")

if __name__ == "__main__":
    main()
