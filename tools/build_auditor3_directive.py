#!/usr/bin/env python3
"""
build_auditor3_directive.py
Generates 1,000+ LOC master directive markdown file for:
Auditor 3 (Modern MP History, Dynasties & Freedom Movement, H16-H28)
Strict Zero-Dash Invariant.
"""

import os
import sys

def check_zero_dash(text, filename=""):
    for line_idx, line in enumerate(text.splitlines(), start=1):
        if "\u2014" in line or "\u2013" in line:
            raise ValueError(f"DASH VIOLATION in {filename}:{line_idx}: Found em/en-dash: {line}")

def generate():
    p = []
    def a(t=""): p.append(t)

    a("# MASTER PEDAGOGICAL DIRECTIVE & FORENSIC WORKPACKET: AUDITOR 3")
    a("## Modern Madhya Pradesh History, Dynasties & Freedom Struggle (Chapters H16 to H28)")
    a("")
    a("**Target AI Agent**: Auditor 3 (Modern MP History Specialist & Regional Fact Auditor)")
    a("**Target Git Branch**: `arena/74dbb66f-mp`")
    a("**Central Repository Hub**: `arena/861081c9-mp` (Antigravity Central Orchestrator)")
    a("**Punctuation Invariant**: Strict Zero-Dash Rule (0 En/Em Dashes)")
    a("**Scope of Work**: Chapters H16 to H28 in `history/book/src/`")
    a("**Deliverable**: Comprehensive Regional Dynastic Restoration + Subaltern Freedom Fighter Scaffolding")
    a("")
    a("---")
    a("")
    a("## SECTION 1: THE CRITICAL DIAGNOSIS & MANDATE FOR MODERN MP HISTORY")
    a("")
    a("### 1.1 Why Previous Drafts Failed the MPPSC Aspirant Test")
    a("The previous chapter iterations across Modern MP History and Dynasties suffered from severe gaps:")
    a("1. **Neglect of Indigenous MP Dynasties**: Standard national textbooks treat Madhya Pradesh merely as a geographic transit corridor for Marathas or British armies. The internal institutional mechanics of the Bundelas, Baghelas, Holkars, Scindias, Bhopal Begums, and Gondwana kings were reduced to superficial genealogical lists without administrative depth.")
    a("2. **Erasure of Subaltern and Tribal Freedom Fighters**: While standard leaders are mentioned, the colossal anti-colonial resistance of Tantia Bhil, Bhima Nayak, Khajya Nayak, Shankar Shah, Raghunath Shah, Ganjan Singh Korku, and Badal Bhoi was compressed into one-line trivia rather than rigorous subaltern history.")
    a("3. **Missing MP-Specific Revolutionary Events**: Events unique to MP: Jhanda Satyagraha (1923 Jabalpur), Charan Paduka Massacre (1931 Chhatarpur), Jungle Satyagraha (1930 Betul/Turia), and the Praja Mandal agitations in princely states: were treated superficially, causing aspirants to fail targeted 5-marker and 11-marker state PSC questions.")
    a("4. **Gimmicky Exam Trap Radars**: The user has strictly ordered the removal of superficial Exam Trap Radars. In their place, Auditor 3 must build **Station 5: Archival Evidence & MPPSC Examination Nuance** featuring primary gazetteers, settlement reports, and court chronicles.")
    a("")
    a("### 1.2 The New Mandate: Rigorous Regional Statecraft & Freedom Struggle")
    a("Your work on `arena/74dbb66f-mp` must embody deep institutional mechanics, primary gazetteer rigor, and unconstrained pedagogical creativity:")
    a("- **Dynastic Administrative Architecture**: Detailed breakdowns of Kamavisdar revenue circles, Saranjam military fiefs, and Ahilyabai's Khasgi personal estate.")
    a("- **Subaltern Resistance Storyboards**: Tactical dissections of hill warfare, guerrilla ambushes against British colonial detachments, and tribal legal grievances over forest rights.")
    a("- **Precise Spatial Scaffolding**: Inline SVG diagrams illustrating dynastic territories, fort bastions, treaty lines, and 1857 revolutionary pathways.")
    a("- **Primary Archival Citations**: Reference Central Provinces District Gazetteers, Malcolm's Memoir of Central India, Sleeman's Rambles and Recollections, and official MP State Archives records.")
    a("")
    a("---")
    a("")
    a("## SECTION 2: SIX MANDATORY FORENSIC CORRECTIONS FOR H16-H28")
    a("")
    a("### Correction 1: Rani Durgavati's Matrimonial and Dynastic Lineage")
    a("- **The Error**: Confusing Rani Durgavati's birth dynasty with her marital dynasty.")
    a("- **The Canonical Fact**: Rani Durgavati was born a **Chandel Rajput princess** (daughter of Raja Salbahan of Mahoba/Kalanjar). She married Dalpat Shah, the heir of the **Gond dynasty of Garha-Mandla**, uniting the two warrior traditions.")
    a("- **Administrative Rule**: During her regency for young Bir Narayan (1550-1564), she governed Garha-Mandla from Singorgarh and Chauragarh, resisting the Mughal invasion under Asaf Khan.")
    a("")
    a("### Correction 2: Ahilyabai Holkar's Sovereign Capacity: Khasgi vs Daulat")
    a("- **The Error**: Portraying Devi Ahilyabai Holkar merely as a pious widow rather than a sovereign administrator.")
    a("- **The Canonical Fact**: Ahilyabai instituted a revolutionary fiscal separation between state treasury (**Daulat**) and her personal sovereign estate (**Khasgi**). Her extensive all-India temple restorations (Kashi Vishwanath, Somnath, Kedarnath, Gaya, Trimbakeshwar) were funded exclusively from her private Khasgi revenues, never burdening the public treasury of Indore.")
    a("- **Military Division**: Subedar Tukoji Rao Holkar managed external military campaigns, while Ahilyabai directed internal civil justice, revenue collection, and Maheshwar textile industrialization.")
    a("")
    a("### Correction 3: Jhanda Satyagraha 1923: True Geographical Origin")
    a("- **The Error**: Claiming Jhanda Satyagraha originated in Nagpur.")
    a("- **The Canonical Fact**: The Jhanda Satyagraha was ignited in **Jabalpur (Madhya Pradesh)** in March 1923 when municipal authorities hoisted the National Tricolour atop the Jabalpur Town Hall. Following police confiscation, leaders like Pandit Sunderlal, Nathuram Modi, and Subhadra Kumari Chauhan launched the protest. Only in May 1923 was the headquarters shifted to Nagpur under Sardar Vallabhbhai Patel.")
    a("")
    a("### Correction 4: Charan Paduka Massacre 1931: The 'Jallianwala of MP'")
    a("- **The Error**: Vague dating or misidentifying the commanding British officer.")
    a("- **The Canonical Fact**: On **14 January 1931 (Makar Sankranti)**, at Charan Paduka on the banks of the Urmil river in Chhatarpur princely state, British Political Agent **Fisher** ordered troops to open fire on an unarmed public assembly protesting against princely taxes and British forest laws. Twenty-one freedom fighters were martyred; it is canonically designated the 'Jallianwala Bagh of Madhya Pradesh'.")
    a("")
    a("### Correction 5: Mahadji Scindia's Legal Status at Delhi Court")
    a("- **The Error**: Stating that Mahadji Scindia usurped the Mughal throne.")
    a("- **The Canonical Fact**: Mahadji Scindia reinstated blind Emperor Shah Alam II on the Mughal throne in Delhi in 1771. In return, the Emperor conferred upon Peshwa Madhav Rao the supreme title of *Vakil-i-Mutlaq* (Regent Plenipotentiary), and appointed Mahadji Scindia as the actual executive deputy (*Naib Vakil-i-Mutlaq*) with supreme command of imperial forces and territories.")
    a("")
    a("### Correction 6: 1857 Outbreak Date in Madhya Pradesh: Neemuch Cantonment")
    a("- **The Error**: Stating that 1857 in MP began at Gwalior or Jabalpur.")
    a("- **The Canonical Fact**: The 1857 Uprising in Madhya Pradesh erupted first at the **Neemuch Cantonment on 3 June 1857**, where soldiers of the 72nd Native Infantry and 1st Cavalry revolted, burned European bungalows, and marched toward Agra. The Gwalior Contingent revolted later on 14 June 1857.")
    a("")
    a("---")
    a("")
    a("## SECTION 3: COMPREHENSIVE CHAPTER-BY-CHAPTER BLUEPRINTS (H16 TO H28)")
    a("")

    # 13 Chapters for Modern MP History and Dynasties formatted as robust dictionaries
    chapters_mp = [
        {
            "code": "H16",
            "title": "The Bundela Dynasty of Orchha and Panna",
            "trigger": "The decline of the Delhi Sultanate enabled Bundela warrior chiefs to carve out an autonomous principality along the Betwa river basin.",
            "s1": "Raja Rudra Pratap Bundela founded Orchha in 1531, establishing a strategic hill fortress surrounded by the Betwa river loops. He instituted the initial clan landholding system based on Bhai-Band territorial allotments.",
            "s2": "Raja Bir Singh Deo Bundela (1605-1627) allied with Prince Salim (Jahangir), assassinating Abul Fazl in 1602. Upon Jahangir's accession, Bir Singh Deo became a high-ranking imperial mansabdar, utilizing immense royal wealth to construct architectural marvels: the multi-tiered Jahangir Mahal at Orchha, the Chaturbhuj Temple, the Orchha Fort complex, and the magnificent Datia Palace (Govind Mahal).",
            "s3": "The Bundela agrarian economy rested on fertile river valleys, forest timber, and stone quarrying. The architectural synthesis blended Rajput corbelled balconies with Islamic domes and grand arcades.",
            "s4": "Maharaja Chhatrasal Bundela (1649-1731) led a heroic 50-year insurgency against Mughal imperial domination under Aurangzeb. Inspired by Shivaji Maharaj and guided spiritually by Swami Prannath, Chhatrasal liberated Panna and established an independent Bundela kingdom, exploiting the rich diamond mines of Panna. When besieged in 1729 by Mughal commander Muhammad Khan Bangash, Chhatrasal sent an urgent distress message to Peshwa Baji Rao I ('Jo gati gaj aur grah ki...'), who led a lightning cavalry ride, crushed Bangash at Jaitpur, and secured one-third of Bundelkhand (Jhansi, Sagar, Kalpi) for the Marathas.",
            "sources": "Central Provinces District Gazetteers (Panna and Tikamgarh), Gorelal Tiwari's Bundelkhand Ka Itihas, and Jadunath Sarkar's History of Aurangzib.",
            "svg": "orchha_bundela_statecraft.svg",
            "svg_desc": "Bundela Statecraft Architecture: Orchha Founded 1531 -> Bir Singh Deo's Golden Era -> Chhatrasal's 50-Year Insurgency -> Alliance with Peshwa Baji Rao I -> Partition of Bundelkhand 1731.",
            "q3": "Define the historical significance of Raja Bir Singh Deo Bundela.",
            "a3": "Ruler of Orchha (1605-1627) and ally of Jahangir who ushered in Orchha's architectural golden age, building Jahangir Mahal, Chaturbhuj Temple, and Datia Palace.",
            "q5": "Explain the strategic alliance between Maharaja Chhatrasal and Peshwa Baji Rao I in 1729.",
            "a5": "When besieged by Mughal general Muhammad Khan Bangash at Jaitpur in 1729, Chhatrasal appealed to Peshwa Baji Rao I. Baji Rao executed a rapid cavalry campaign, routing Bangash and liberating Chhatrasal, who in gratitude adopted Baji Rao as his third son and ceded Kalpi, Sagar, and Jhansi to the Marathas.",
            "q11": "Evaluate the political, military, and architectural contributions of the Bundela Dynasty to Madhya Pradesh history.",
            "a11": "Structure answer into: 1) Introduction on the origins of Bundelas and Rudra Pratap's foundation of Orchha (1531); 2) Political statecraft: Bir Singh Deo's diplomatic alignment with Mughals vs Chhatrasal's anti-imperial resistance; 3) Architectural synthesis: Bundela style combining Hindu Rajput chhatris and Islamic vaulted halls (Jahangir Mahal, Datia Palace); 4) 45-second diagram mapping Bundelkhand centers (Orchha, Datia, Panna); 5) Long-term legacy: diamond economy of Panna and resistance culture."
        },
        {
            "code": "H17",
            "title": "The Baghela Dynasty of Rewa",
            "trigger": "The rugged sandstone plateaus of Baghelkhand provided a secure bastion for the Solanki/Chaulukya branch migrating eastward.",
            "s1": "Raja Vyaghra Dev migrated from Gujarat in the 13th century, establishing the dynasty. In 1597, Raja Ramchandra Singh established the permanent capital at Rewa, steering independent statecraft in northern Vindhyas.",
            "s2": "Raja Ramchandra Singh (1555-1592) was a renowned patron of classical arts and music. He discovered and patronized the young musical prodigy Tansen (Ramtanu Pandey) at his court, until Akbar requested Tansen's transfer to the imperial court in Agra in 1562. Ramchandra also patronized the great musician Haridas.",
            "s3": "The Baghela administrative machinery balanced clan chieftain autonomy with central court decrees, maintaining fortified garrisons across Bandhavgarh and Govindgarh.",
            "s4": "In 1812, Raja Jai Singh signed the Treaty of Alliance with the British East India Company, accepting British paramountcy in exchange for domestic dynastic protection. Raja Venkat Raman Singh later established modern judicial courts, codified Baghelkhand revenue laws, and founded educational institutions in Rewa.",
            "sources": "Baghelkhand Agency Gazetteer, Rewa State Administration Reports, and Dr. R.K. Sharma's History of Baghelkhand.",
            "svg": "rewa_baghela_administration.svg",
            "svg_desc": "Baghela Dynastic Matrix: Vyaghra Dev migration -> Ramchandra Singh patronizes Tansen -> Shift to Rewa 1597 -> Treaty of 1812 accepting British Paramountcy -> 20th-century modernization.",
            "q3": "Name the ruler of Rewa who patronized Tansen before his departure to Akbar's court.",
            "a3": "Raja Ramchandra Singh Baghela of Rewa patronized Tansen before Akbar summoned the musician to Agra in 1562.",
            "q5": "Detail the key provisions of the 1812 Treaty between Rewa State and the British East India Company.",
            "a5": "Signed under Raja Jai Singh, the 1812 treaty accepted British protection and external diplomatic control in exchange for internal dynastic autonomy, establishing the Baghelkhand Agency.",
            "q11": "Trace the political and cultural trajectory of the Baghela Dynasty from its foundation to modern integration.",
            "a11": "Structure answer into: 1) Solanki migration from Gujarat and Vyaghra Dev's foundation; 2) Renaissance of arts under Ramchandra Singh; 3) Vindhyan defensive topography and British relations (1812 treaty); 4) Administrative reforms under Venkat Raman Singh; 5) 45-second diagram showing Rewa's strategic location between Doab and Deccan; 6) Integration into Vindhya Pradesh in 1948."
        },
        {
            "code": "H18",
            "title": "The Holkars of Indore: Ahilyabai's Sovereign Statecraft",
            "trigger": "The expansion of the Maratha Confederacy north of the Narmada under Peshwa Baji Rao I led to the grant of Malwa revenue circles to Sardar Malhar Rao Holkar.",
            "s1": "Malhar Rao Holkar rose from humble shepherd origins (Dhangar caste) to become the supreme Maratha commander in northern India. He distinguished himself at the Battle of Palkhed (1728) and Battle of Malwa/Amjhera (1728). Peshwa Baji Rao I granted him the Saranjam jagir of Indore in 1731. Malhar Rao constructed the Rajwada palace in Indore and expanded Holkar power across Rajasthan and Haryana.",
            "s2": "Following the death of Malhar Rao (1766) and her young son Male Rao (1767), Devi Ahilyabai Holkar assumed direct sovereign executive control of Indore State (1767-1795). She shifted the state administrative capital from Indore to the tranquil banks of the Narmada at Maheshwar. Ahilyabai established an unbribable judiciary, holding daily public darbars where the humblest peasant or merchant could present grievances without intermediary fees.",
            "s3": "Ahilyabai revolutionized public finance through the strict structural bifurcation of state funds: the **Daulat** (public treasury funded by land taxes, reserved strictly for civil administration and military forces) and the **Khasgi** (her personal sovereign hereditary estate). From her private Khasgi wealth, she financed monumental temple restorations, ghats, dharamsalas, and wells across India: from Kashi Vishwanath in Varanasi and Somnath in Gujarat to Kedarnath, Badrinath, Gaya, Trimbakeshwar, Puri, and Rameshwaram. At Maheshwar, she established the famous Maheshwari silk weaving cottage industry, importing master weavers from Hyderabad and Mandu.",
            "s4": "Yashwant Rao Holkar I (1797-1811) earned the title 'Napoleon of India' from European historians. He modernized his army with artillery casting foundries at Bhanpura, defeated the combined armies of Scindia and Peshwa Baji Rao II at the Battle of Hadapsar (1802), and successfully repelled the British siege of Bharatpur fort under Lord Lake in 1805.",
            "sources": "Sir John Malcolm's Memoir of Central India, V.V. Thakur's Holkar Shahicha Itihas, and Indore State Administrative Gazetteers.",
            "svg": "ahilyabai_sovereign_governance.svg",
            "svg_desc": "Ahilyabai Holkar Governance Model: Executive Throne at Maheshwar -> Division into Public Daulat vs Private Khasgi -> All-India Temple Restoration -> Maheshwari Textile Industrialization -> Military campaigns delegated to Subedar Tukoji Rao Holkar.",
            "q3": "Define the fiscal distinction between Daulat and Khasgi under Ahilyabai Holkar.",
            "a3": "Daulat was the public state treasury reserved strictly for civil and military administration, whereas Khasgi was Ahilyabai's private estate fund used exclusively for religious restorations, charity, and public works.",
            "q5": "Explain why Yashwant Rao Holkar I is referred to as the 'Napoleon of India'.",
            "a5": "He established indigenous artillery foundries at Bhanpura, fielded disciplined infantry, defeated the combined forces of Scindia and the Peshwa at Hadapsar (1802), and repulsed General Lake's siege of Bharatpur in 1805.",
            "q11": "Critically examine the administrative, judicial, and cultural contributions of Punyashlok Devi Ahilyabai Holkar.",
            "a11": "Structure answer into: 1) Introduction detailing her accession in 1767 and capital shift to Maheshwar; 2) Direct accessible judicial administration and elimination of corruption; 3) The Daulat vs Khasgi fiscal bifurcation; 4) All-India cultural reconstruction: rebuilding Kashi Vishwanath, Somnath, and establishing nationwide pilgrim infrastructure; 5) Industrial promotion: Maheshwari textile patronization; 6) 45-second diagram mapping Ahilyabai's nationwide restoration centers; 7) Analytical conclusion on John Malcolm's assessment of her exemplary reign."
        },
        {
            "code": "H19",
            "title": "The Scindias of Gwalior: Military Modernization & Imperial Power",
            "trigger": "The northern march of the Maratha Confederacy established the Scindia (Shinde) dynasty as the arbiters of Delhi imperial politics.",
            "s1": "Ranoji Scindia, trusted general of Peshwa Baji Rao I, founded the dynasty, establishing his headquarters at Ujjain in 1731. After surviving the slaughter of Panipat III in 1761 where he was wounded and lamed, Mahadji Scindia ('Patel') restored Maratha supremacy in northern India.",
            "s2": "Mahadji Scindia was the premier military innovator of 18th-century India. Recognizing that traditional light cavalry could not withstand disciplined European infantry, he employed French military genius Benoit de Boigne to raise and drill 18 regular infantry brigades (Campoo) equipped with flintlock muskets and standardized bronze field guns cast at the Agra foundry. With this modernized army, Mahadji crushed the Rajputs at Patan (1790) and Merta (1790), defeated Ismail Beg, and reinstated blind Mughal Emperor Shah Alam II on the Delhi throne (1771). The Emperor conferred upon him the title Naib Vakil-i-Mutlaq.",
            "s3": "The Scindia fiscal machinery operated through Kamavisdars overseeing Parganas, ensuring steady revenue to finance regular military payrolls and extensive fortresses.",
            "s4": "Daulat Rao Scindia (1794-1827) shifted the permanent capital from Ujjain to Gwalior in 1810, founding the sprawling military camp city of Lashkar beneath the historic Gwalior Fort. In the Second Anglo-Maratha War (1803), Scindia forces under European mercenaries were defeated by Arthur Wellesley at Assaye and Lord Lake at Laswari, forcing the Treaty of Surji-Anjangaon (1803). During the 1857 Uprising, young Jayajirao Scindia remained loyal to the British under the counsel of minister Dinkar Rao, while the Gwalior Contingent troops revolted and joined Rani Lakshmibai.",
            "sources": "Benoit de Boigne's Memoirs, Jadunath Sarkar's Fall of the Mughal Empire, and Central India Agency Gazetteers.",
            "svg": "scindia_military_campoo_matrix.svg",
            "svg_desc": "Scindia Modernization Matrix: Ranoji founds dynasty at Ujjain 1731 -> Mahadji hires de Boigne to create Campoo regular brigades -> Reinstatement of Shah Alam II at Delhi -> Daulat Rao shifts capital to Lashkar Gwalior 1810 -> 1803 Treaty of Surji-Anjangaon.",
            "q3": "Define the title Naib Vakil-i-Mutlaq conferred upon Mahadji Scindia.",
            "a3": "The title of Executive Deputy Regent Plenipotentiary of the Mughal Empire granted by Shah Alam II to Mahadji Scindia, conferring de facto military and administrative control over imperial Delhi.",
            "q5": "Explain the military significance of Benoit de Boigne's 'Campoo' brigades under Mahadji Scindia.",
            "a5": "Campoo was a modernized regular army of 18 infantry battalions trained by French general de Boigne, armed with European flintlocks and backed by standardized field artillery, securing Scindia dominance over north India.",
            "q11": "Analyze the military innovations and political career of Mahadji Scindia in 18th-century Indian statecraft.",
            "a11": "Structure answer into: 1) Resurgence after the 1761 Panipat debacle; 2) Modernization of forces: Benoit de Boigne and Campoo infantry brigades; 3) Control over Delhi and imperial regency (1771-1794); 4) Decisive military victories (Patan, Merta, Ismail Beg); 5) 45-second diagram contrasting traditional cavalry with Scindia's regular flintlock battalions; 6) Conclusion evaluating Mahadji as the greatest Maratha statesman of the late 18th century."
        },
        {
            "code": "H20",
            "title": "The Nawabs and Begums of Bhopal",
            "trigger": "The disintegration of Mughal central power in Malwa enabled Afghan adventurer Dost Mohammad Khan to establish a sovereign principality along the Upper Lake.",
            "s1": "Dost Mohammad Khan, an Orakzai Pashtun mercenary, established Bhopal State in 1723. He constructed the Fatehgarh fort overlooking the Upper Lake, named the city Bhopal after historic Raja Bhoj, and laid the foundations of the dynasty.",
            "s2": "Bhopal was uniquely ruled for over a century by a succession of four formidable female monarchs known as the **Begums of Bhopal** (1819-1926): 1) Qudsia Begum (Gohar Begum, 1819-1837) who built the Jama Masjid and commissioned Bhopal's first municipal piped drinking water system; 2) Sikandar Jahan Begum (1844-1868) who maintained British alliance in 1857, minted state coins, and established regular police; 3) Shah Jahan Begum (1868-1901) who built the monumental Taj-ul-Masajid and funded Bhopal railways; 4) Sultan Jahan Begum (1901-1926) who served as first female Chancellor of AMU and reformed health and education.",
            "s3": "The Begums modernized municipal governance, introducing urban surveys, girls' schools, and specialized medical dispensaries throughout the state.",
            "s4": "Nawab Hamidullah Khan (1926-1949) served as Chancellor of the Chamber of Princes. During Indian independence, he resisted integration, attempting to retain Bhopal as an independent sovereign state. A massive popular agitation led by the Bhopal Praja Mandal and leaders like Bhai Ratan Singh, Shakir Ali Khan, and Chaturnarayan Malviya forced the Nawab to sign the Bhopal Merger Agreement on 30 April 1949, formally integrating Bhopal into the Indian Union on **1 June 1949** as a Part C state under Chief Minister Dr. Shankar Dayal Sharma.",
            "sources": "Shah Jahan Begum's Taj-ul-Ikbal (History of Bhopal), Sultan Jahan Begum's An Account of My Life, and Bhopal State Gazetteer 1908.",
            "svg": "bhopal_begums_chronology.svg",
            "svg_desc": "The Four Begums of Bhopal Lineage: Qudsia Begum (1819-1837) Waterworks & Gohar Mahal -> Sikandar Jahan (1844-1868) 1857 stability & police -> Shah Jahan (1868-1901) Taj-ul-Masajid -> Sultan Jahan (1901-1926) AMU Chancellor & Education.",
            "q3": "State the exact date on which Bhopal State formally merged with the Indian Union.",
            "a3": "Bhopal State formally merged with the Indian Union on 1 June 1949 as a Part C state, following the signing of the Merger Agreement on 30 April 1949.",
            "q5": "Describe the administrative and social reforms implemented by Sultan Jahan Begum in Bhopal.",
            "a5": "Sultan Jahan Begum (1901-1926) championed female literacy, established AMU's first female chancellorship, introduced compulsory primary education in Bhopal, modernized municipal sanitation, and constructed Lady Minto Nursing Hospital.",
            "q11": "Evaluate the four Begums of Bhopal (1819-1926) in terms of female empowerment, architectural patronage, and modernization of statecraft.",
            "a11": "Structure answer into: 1) Introduction on the exceptional 107-year succession of female rulers; 2) Qudsia Begum: defying patriarchal Regency and building Bhopal waterworks; 3) Sikandar Jahan: administrative steel, state mint, and 1857 crisis handling; 4) Shah Jahan: architectural zenith (Taj-ul-Masajid, Taj Mahal Palace); 5) Sultan Jahan: public healthcare, female education, and AMU leadership; 6) 45-second diagram charting the Begum lineage and monuments; 7) Analytical conclusion on Bhopal as a progressive princely state."
        },
        {
            "code": "H21",
            "title": "The Gondwana Kingdom and Garha-Mandla",
            "trigger": "The forested Satpura and Narmada river valley nurtured the powerful tribal kingdom of Garha-Mandla.",
            "s1": "Yadurai founded the Gond dynasty of Garha-Mandla in the 14th century. Raja Sangram Shah (1480-1542) transformed the modest chieftaincy into an empire of 52 Garhs (fortresses), constructing the Chauragarh fort and Mandla fort, and minting standardized gold and silver coinage.",
            "s2": "Rani Durgavati, Chandel Rajput princess married to Sangram Shah's son Dalpat Shah, became regent for her young son Bir Narayan upon Dalpat Shah's death in 1550. She governed Garha-Mandla with unmatched wisdom and military resolve from her capitals at Singorgarh and Chauragarh. She defeated the aggressive Afghan ruler of Malwa, Baz Bahadur, securing her frontiers. She constructed public water reservoirs including Ranital, Cherital, and Adhartal in Jabalpur.",
            "s3": "The Garha-Mandla state sustained an agrarian surplus through fertile black soils of the Narmada basin and collected transit duties on central Indian trade routes.",
            "s4": "In 1564, Mughal Emperor Akbar dispatched general Asaf Khan with a massive imperial artillery force to conquer the wealthy Gond kingdom. Rani Durgavati personally led her troops on her war elephant Sarman at the Battle of Damoh and Battle of Narrai (near Jabalpur). When wounded in the neck and eye by arrows and realizing capture was imminent, she drew her dagger and martyred herself on **24 June 1564** to preserve her honor and royal dignity. In 1857, descendant Raja Shankar Shah and his son Kunwar Raghunath Shah were blown from British cannons in Jabalpur.",
            "sources": "Abul Fazl's Akbarnama (Volume II on Asaf Khan's conquest), Sleeman's Rambles and Recollections, and Mandla District Gazetteer.",
            "svg": "garha_mandla_gond_forts.svg",
            "svg_desc": "Garha-Mandla Gond Architecture: Sangram Shah establishes 52 Garhs -> Rani Durgavati regency 1550-1564 -> Battle of Narrai & martyrdom 24 June 1564 -> Fall of Chauragarh -> Shankar Shah & Raghunath Shah cannon martyrdom 1857.",
            "q3": "Name the battle where Rani Durgavati fought against Mughal general Asaf Khan in 1564.",
            "a3": "Rani Durgavati fought the Mughal army commanded by Asaf Khan at the Battle of Narrai (near Jabalpur) on 24 June 1564.",
            "q5": "Explain the martyrdom of Raja Shankar Shah and Kunwar Raghunath Shah in the 1857 Revolt.",
            "a5": "On 18 September 1857 in Jabalpur, the elderly Gond king Raja Shankar Shah and his son Raghunath Shah were blown from cannon mouths by the British for inciting rebellion through patriotic anti-colonial verse.",
            "q11": "Critically examine the political, military, and public welfare contributions of Rani Durgavati to the Gondwana kingdom.",
            "a11": "Structure answer into: 1) Dynastic union: Chandel-Gond alliance; 2) Administrative regency and defeat of Baz Bahadur; 3) Public water architecture: Ranital, Cherital, Adhartal in Jabalpur; 4) Battle of Narrai (1564): tactics against Asaf Khan's artillery; 5) The supreme sacrifice of 24 June 1564; 6) 45-second diagram illustrating the 52 Garhs defense perimeter; 7) Conclusion on Durgavati as an immortal icon of tribal and national self-determination."
        },
        {
            "code": "H22",
            "title": "The 1857 Revolt in Madhya Pradesh",
            "trigger": "The smoldering discontent against British colonial annexations, subsidiary treaties, and economic devastation triggered massive revolutionary outbreaks across MP in 1857.",
            "s1": "The revolt in Madhya Pradesh was ignited at the **Neemuch Cantonment on 3 June 1857**, where native troops mutinied, followed immediately by Nasirabad, Sagar, and Lalitpur. On 14 June 1857, the Gwalior Contingent at Morar Cantonment revolted against British officers.",
            "s2": "In Mahakoshal and the Sagar-Narmada Territories, revolutionary warfare was led by Gond king Raja Shankar Shah and Kunwar Raghunath Shah in Jabalpur, Thakur Kishore Singh of Hindoria, and Dhillon Shah of Madanpur. In Mandleshwar and Nimar, Bhima Nayak and Khajya Nayak raised tribal irregulars, cutting British telegraph and postal routes along the Bombay-Agra Road.",
            "s3": "In Malwa, Sadat Khan led the mutiny of Holkar state troops at the Indore Residency on 1 July 1857, forcing British Political Agent Colonel Durand to flee to Sehore. Prince Feroz Shah established a rebel court at Mandsaur, declaring a holy war against colonial power. In Amjhera (Dhar), Raja Bakhtawar Singh captured Bhopawar British station before his capture and execution at Indore.",
            "s4": "In Bundelkhand, Rani Lakshmibai of Jhansi defended Jhansi fort against Sir Hugh Rose before escaping to Kalpi and joining Tatya Tope and Rao Sahib. On 1 June 1858, they captured Gwalior Fort in a daring coup. Rani Lakshmibai died heroically in combat at Kota-ki-Sarai near Gwalior on **18 June 1858**. Tatya Tope waged an extraordinary 10-month guerrilla campaign across MP forests until betrayed by Man Singh and hanged at Shivpuri on **18 April 1859**.",
            "sources": "Colonel Durand's Central India in 1857, Dr. K.L. Srivastava's Revolt of 1857 in Central India, and National Archives of India Foreign Department Files.",
            "svg": "mp_1857_revolt_pathways.svg",
            "svg_desc": "1857 Revolutionary Map of MP: 3 June Neemuch mutiny -> 14 June Gwalior Morar -> 1 July Indore Sadat Khan -> Mahakoshal Shankar Shah -> Jhansi Rani at Kalpi & Gwalior -> Tatya Tope guerrilla trail to Shivpuri.",
            "q3": "Where and when did the 1857 Revolt first break out in Madhya Pradesh?",
            "a3": "The 1857 Revolt in MP broke out at the Neemuch Cantonment on 3 June 1857, when native cavalry and infantry troops revolted and burned European barracks.",
            "q5": "Describe Sadat Khan's role in the 1857 uprising at Indore.",
            "a5": "On 1 July 1857, Sadat Khan led the mutiny of Holkar troops at the Indore Residency, bombarding British positions and forcing Political Agent Colonel Durand to flee.",
            "q11": "Trace the course and military leadership of the 1857 Freedom Struggle across Madhya Pradesh, highlighting major revolutionary centers.",
            "a11": "Structure answer into: 1) Initial catalyst: Neemuch (3 June) and Morar (14 June); 2) Malwa theater: Sadat Khan at Indore, Bakhtawar Singh at Amjhera, Feroz Shah at Mandsaur; 3) Mahakoshal & Narmada: Shankar Shah, Dhillon Shah, and tribal allies; 4) The northern mobile campaign: Rani Lakshmibai and Tatya Tope capturing Gwalior Fort; 5) 45-second diagram mapping revolutionary hubs across MP; 6) British counter-offensive under Hugh Rose and Robert Napier; 7) Critical analysis of why regional coordination faltered."
        },
        {
            "code": "H23",
            "title": "Tribal Freedom Fighters & Subaltern Heroes of MP",
            "trigger": "The colonial Forest Acts of 1865 and 1878, British punitive revenue settlements, and moneylender exploitation transformed tribal heartlands into fierce zones of armed insurgency.",
            "s1": "Tantia Bhil (Tantia Mama): Revering him as the 'Robin Hood of India', the Bhil community rallied around Tantia, who operated across the Nimar, Khandwa, and Hoshangabad forests from 1874 to 1889. He ambushed British government payrolls, treasury carts, and corrupt sahukars, distributing all plundered grain and money among impoverished tribal households. Betrayed by Ganpat Singh, Tantia was arrested in 1889, tried at Jabalpur, and hanged on 4 December 1889; his memorial stands at Patalpani near Mhow.",
            "s2": "Bhima Nayak: Known as the 'Hero of Nimar', Bhima Nayak led the Bhil resistance during the 1857 Revolt in the Satpura and Barwani region. He organized thousands of Bhils at the Battle of Ambala (1859), defeated British detachments, and assisted Tatya Tope during his Narmada crossing. Betrayed and captured in 1867, he was exiled to the Andaman Cellular Jail, where he died on 29 December 1876.",
            "s3": "Khajya Nayak and Badal Bhoi: Khajya Nayak resigned from the British police in 1857 to join Bhima Nayak in Sendhwa ghats. Badal Bhoi led the 1923 non-violent civil disobedience movement among Gonds in Chhindwara until poisoned in jail in 1940.",
            "s4": "Ganjan Singh Korku: Leader of the famous Jungle Satyagraha of 1930 in Betul district. Defying harsh British forest laws restricting timber and grazing, Ganjan Singh led thousands of Korku and Gond tribesmen into the Turia reserve forest. At Banjari Dhal, British police opened fire, killing tribal martyrs including Ramo and Makku Korku.",
            "sources": "Tribal Research and Development Institute (Bhopal) Monographs, Central Provinces Police Gazetteers, and K.S. Singh's Tribal Movements in India.",
            "svg": "mp_tribal_revolt_leaders.svg",
            "svg_desc": "Subaltern Tribal Heroes of MP: Tantia Bhil (1874-1889 Patalpani) -> Bhima Nayak (1857 Nimar & Cellular Jail) -> Khajya Nayak (Sendhwa) -> Ganjan Singh Korku (1930 Turia Jungle Satyagraha) -> Badal Bhoi (Chhindwara).",
            "q3": "Why is Tantia Bhil referred to as the 'Robin Hood of India'?",
            "a3": "Operating across Nimar from 1874 to 1889, Tantia Bhil ambushed British government treasuries and corrupt moneylenders, redistributing the plundered wealth and food grains among poor tribal families.",
            "q5": "Explain the contribution of Ganjan Singh Korku to the Indian Freedom Struggle.",
            "a5": "Ganjan Singh Korku led the historic Jungle Satyagraha of 1930 at Turia (Betul), leading thousands of tribesmen to violate colonial forest grazing restrictions, facing brutal police firing at Banjari Dhal.",
            "q11": "Critically evaluate the role of tribal uprisings and subaltern leaders of Madhya Pradesh in dismantling British colonial authority.",
            "a11": "Structure answer into: 1) Underlying socio-economic causes: colonial Forest Acts, begar forced labor, and money-lender debt bondage; 2) Guerrilla tactics: mastery of Satpura and Vindhya ravines; 3) Case studies: Tantia Bhil's redistribution warfare, Bhima Nayak's coordination with Tatya Tope, and Ganjan Singh's integration with the national Civil Disobedience movement; 4) 45-second diagram mapping tribal revolt theaters across MP; 5) British counter-insurgency: criminal tribes acts, police posts, and executions; 6) Analytical conclusion on tribal agency in India's independence."
        },
        {
            "code": "H24",
            "title": "Jhanda Satyagraha 1923 and Salt Satyagraha in MP",
            "trigger": "The non-violent civil disobedience movement took concrete, militant symbolic shape in Madhya Pradesh through the defense of the National Flag.",
            "s1": "In March 1923, the Jabalpur Municipal Committee, led by nationalist members, resolved to hoist the National Tricolour on the Town Hall to honor the visiting Congress Civil Disobedience Inquiry Committee. British Deputy Commissioner ordered the flag pulled down and trampled by mounted police.",
            "s2": "This desecration sparked the **Jhanda Satyagraha (Flag Satyagraha)**. Pandit Sunderlal, Nathuram Modi, and Premchand Jain were arrested leading a procession to re-hoist the flag. Nationalist poetess Subhadra Kumari Chauhan and her husband Lakshman Singh Chauhan joined, making Subhadra the first woman Satyagrahi arrested in the movement. When local repression mounted, the All India Congress Committee shifted the campaign to Nagpur in May 1923 under Sardar Vallabhbhai Patel, where volunteers from across India poured in until the British conceded the right to carry the flag peacefully on 18 August 1923.",
            "s3": "The youth wing of the movement organized the Vaanar Sena under Kanti Chandra Jain, picketing foreign cloth establishments across central MP.",
            "s4": "During the **Salt Satyagraha (1930)**, when Mahatma Gandhi marched to Dandi, MP had no coastline. Nationalist leaders in MP innovated: in Jabalpur, Seth Govind Das and Pandit Dwarka Prasad Mishra manufactured symbolic salt at Samadhi Tan near Jabalpur on **6 April 1930**. In Seoni, Durga Shankar Mehta manufactured salt in front of public crowds.",
            "sources": "All India Congress Committee Files 1923, D.P. Mishra's Living an Era, and Central Provinces Legislative Council Proceedings 1923-1930.",
            "svg": "jhanda_satyagraha_jabalpur.svg",
            "svg_desc": "Jhanda Satyagraha Timeline: March 1923 Jabalpur Town Hall flag hoisting -> British trampling of flag -> Arrest of Pt Sunderlal & Subhadra Kumari Chauhan -> May 1923 shift to Nagpur under Sardar Patel -> 18 August 1923 Victory.",
            "q3": "Who was the first woman Satyagrahi arrested during the 1923 Jhanda Satyagraha in Jabalpur?",
            "a3": "Subhadra Kumari Chauhan was the first woman Satyagrahi arrested during the Jabalpur Flag Satyagraha in March 1923.",
            "q5": "How was the Salt Satyagraha conducted in landlocked Madhya Pradesh in 1930?",
            "a5": "Being landlocked, MP leaders manufactured symbolic salt from saline earths and chemicals: Seth Govind Das and D.P. Mishra at Jabalpur (6 April 1930) and Durga Shankar Mehta at Seoni, sparking widespread civil disobedience.",
            "q11": "Analyze the origin, national mobilization, and political significance of the Jhanda Satyagraha (1923).",
            "a11": "Structure answer into: 1) Local provocation: Jabalpur Municipal Town Hall flag incident (March 1923); 2) Initial leadership: Pt Sunderlal, Nathuram Modi, and Subhadra Kumari Chauhan; 3) Escalation and transfer to Nagpur under Sardar Patel; 4) National resonance: testing the post-Chauri Chaura constructive program; 5) 45-second diagram showing the movement's flow from Jabalpur to Nagpur; 6) British capitulation on 18 August 1923; 7) Conclusion on the flag as a supreme rallying symbol of anti-colonial resistance."
        },
        {
            "code": "H25",
            "title": "The Charan Paduka Massacre (1931): Jallianwala of MP",
            "trigger": "The Civil Disobedience movement in Bundelkhand princely states faced severe, despotic repression from British political agents.",
            "s1": "In early 1931, inspired by the nationwide Civil Disobedience movement and Makhanlal Chaturvedi's fiery patriotic writings in Karmaveer, the people of Bundelkhand organized peaceful meetings to protest oppressive princely cesses, tax increases, and forest regulations.",
            "s2": "On **14 January 1931 (Makar Sankranti)**, a large unarmed gathering of several hundred peasants, villagers, and Congress volunteers assembled at **Charan Paduka**, a tranquil riverbed ground on the banks of the Urmil river in Chhatarpur princely state. The meeting was peacefully discussing petitions against unjust princely taxation.",
            "s3": "The tactical entrapment occurred because the Urmil riverbanks provided only one elevated exit, which was blocked by colonial mounted police.",
            "s4": "British Political Agent of Bundelkhand, **Fisher**, arrived with an armed police detachment. Without issuing any verbal warning or dispersal order, Fisher ordered police to surround the ground and open fire on the defenseless crowd. Twenty-one freedom fighters were killed on the spot, including Seth Sunderlal Varman, Ramlal, and Dharamdas, while over one hundred suffered grievous bullet injuries. It was immediately designated the **'Jallianwala Bagh Massacre of Madhya Pradesh'**.",
            "sources": "Bundelkhand Agency Records 1931, Chhatarpur State Gazetteer, and Karmaveer Newspaper Archives (Khandwa/Jabalpur).",
            "svg": "charan_paduka_massacre_site.svg",
            "svg_desc": "Charan Paduka Massacre Layout: 14 January 1931 Makar Sankranti -> Peaceful meeting on Urmil riverbed -> Fisher's armed police blockade exits -> Indiscriminate firing without warning -> 21 Martyrs -> Designated Jallianwala of MP.",
            "q3": "Why is the Charan Paduka incident known as the 'Jallianwala Bagh of Madhya Pradesh'?",
            "a3": "On 14 January 1931 at Charan Paduka (Chhatarpur), British Agent Fisher ordered indiscriminate police firing on an unarmed peaceful gathering on the Urmil riverbank, killing 21 defenseless people, mirroring Jallianwala Bagh.",
            "q5": "Name the British Political Agent responsible for ordering the Charan Paduka firing in 1931.",
            "a5": "British Political Agent Fisher ordered the unprovoked firing on the peaceful assembly at Charan Paduka on 14 January 1931.",
            "q11": "Examine the causes, events, and historical aftermath of the Charan Paduka Massacre of 1931.",
            "a11": "Structure answer into: 1) Geopolitical context: Bundelkhand peasantry suffering dual oppression of princely rulers and British paramountcy; 2) The assembly at Charan Paduka on Makar Sankranti (14 Jan 1931); 3) Fisher's unprovoked firing and tactical encirclement on Urmil river banks; 4) The casualty toll: 21 martyrs; 5) 45-second diagram illustrating the riverbed geography and firing positions; 6) Aftermath: surge of Praja Mandal resistance across central Indian princely states; 7) Conclusion."
        },
        {
            "code": "H26",
            "title": "Jungle Satyagraha of 1930 and Forest Rights Movements",
            "trigger": "The British colonial monopoly over Indian forests through the Indian Forest Act of 1927 deprived tribal populations of customary grazing, timber, and forest produce rights.",
            "s1": "During the 1930 Civil Disobedience movement, the Central Provinces Congress Committee recognized that forest grievances offered the most powerful mass rallying ground in MP.",
            "s2": "The epicenter of the movement was **Turia (Betul district)**. In August and September 1930, Gond and Korku tribesmen under the charismatic leadership of **Ganjan Singh Korku** launched the **Turia Jungle Satyagraha**. Carrying sickles, axes, and cattle, thousands marched into reserved government forests, cutting grass and timber in open defiance of colonial law.",
            "s3": "The forest code violations spread rapidly through tribal village couriers, synchronizing grazing marches across the Satpura ridges.",
            "s4": "On **9 October 1930**, at **Banjari Dhal** near Turia, a heavily armed British police detachment intercepted the Satyagrahis. When the crowd refused to disperse without their captured leaders, police opened fire, killing tribal martyrs including Gond heroines and heroes Ramo and Makku. Parallel Jungle Satyagrahas erupted across MP at Ghoda Dongri (Betul), Rudri-Navagaon, and Tamia (Chhindwara) under Badal Bhoi.",
            "sources": "Central Provinces Police Intelligence Reports 1930, Betul District Gazetteer, and Verrier Elwin's The Agaria.",
            "svg": "jungle_satyagraha_turia.svg",
            "svg_desc": "Jungle Satyagraha Ecosystem: 1927 Colonial Forest Act curbs tribal rights -> August 1930 Turia Satyagraha under Ganjan Singh Korku -> Defiance of grazing bans -> 9 October 1930 Banjari Dhal firing -> Regional flare-ups at Ghoda Dongri & Seoni.",
            "q3": "Where did the Turia Jungle Satyagraha take place in 1930 and who led it?",
            "a3": "The Turia Jungle Satyagraha took place in Betul district in 1930, led by tribal hero Ganjan Singh Korku.",
            "q5": "Explain the significance of the Banjari Dhal incident during the Jungle Satyagraha.",
            "a5": "On 9 October 1930 at Banjari Dhal (Turia, Betul), British police opened fire on tribal Satyagrahis defying forest grazing bans, martyring several Gond and Korku freedom fighters.",
            "q11": "Critically analyze the Jungle Satyagraha of 1930 as a synthesis of tribal rights and mainstream anti-colonial nationalism in Madhya Pradesh.",
            "a11": "Structure answer into: 1) Legal background: the exploitative 1927 Forest Act and destruction of tribal forest commons; 2) Congress strategy linking Dandi Salt Satyagraha to landlocked forest defiance; 3) Leadership and mass mobilization under Ganjan Singh Korku at Turia; 4) Banjari Dhal firing and state repression; 5) 45-second diagram mapping Jungle Satyagraha sites (Turia, Ghoda Dongri, Rudri, Tamia); 6) Historiographical importance: shattering the colonial myth that tribals were insulated from the freedom movement."
        },
        {
            "code": "H27",
            "title": "Praja Mandal Movements in Princely MP",
            "trigger": "While British India agitated under the Indian National Congress, two-fifths of Madhya Pradesh lay under hereditary princely states where civil liberties and democratic institutions were suppressed.",
            "s1": "The All India States People's Conference (AISPC, founded 1927) provided the umbrella for establishing **Praja Mandals (People's Committees)** inside MP princely states: demanding responsible government under the aegis of the rulers, elimination of begar (unpaid forced labor), reduction of land revenue, and civil liberties.",
            "s2": "Bhopal State Praja Mandal: Formed in 1938 by Shakir Ali Khan, Bhai Ratan Singh, and Chaturnarayan Malviya. They opposed Nawab Hamidullah Khan's autocracy and communal representation schemes, publishing revolutionary bulletins and demanding responsible democratic government.",
            "s3": "Indore Rajya Praja Mandal: Formed in the 1920s under the influence of Mishrilal Gangwal, Kanhaiyalal Khadiwala, and Sarvodaya workers. They advocated responsible governance, labor rights for mill workers in Indore textile factories, and merger with democratic India.",
            "s4": "Gwalior Rajya Praja Mandal: Founded in the 1930s by leaders including Takhtmal Jain, Ramchandra Sarwate, and Trimbak Damodar Pustake. Operating through the Sarvajanik Sabha, they pressured Scindia authorities to establish a representative legislative assembly (Dharasabha) and transfer executive power to popular ministers.",
            "sources": "AISPC Archives (Nehru Memorial Museum & Library), V.P. Menon's The Story of the Integration of the Indian States, and MP State Archives Praja Mandal Files.",
            "svg": "praja_mandal_princely_mp.svg",
            "svg_desc": "Praja Mandal Movement Matrix: AISPC Umbrella 1927 -> Bhopal Praja Mandal (Shakir Ali Khan) -> Indore Praja Mandal (Mishrilal Gangwal) -> Gwalior Sarvajanik Sabha (Takhtmal Jain) -> Pressure for 1948 Democratic Integration.",
            "q3": "What were the core demands of the Praja Mandal movements in princely Madhya Pradesh?",
            "a3": "Establishment of responsible democratic government under the ruler, abolition of begar (forced labor), reduction of agricultural cesses, and grant of fundamental civil liberties.",
            "q5": "Name three prominent leaders of the Bhopal State Praja Mandal.",
            "a5": "Shakir Ali Khan, Bhai Ratan Singh, and Chaturnarayan Malviya were the foremost leaders of the Bhopal State Praja Mandal.",
            "q11": "Evaluate the contributions of Praja Mandal movements in princely states of Madhya Pradesh in paving the way for post-independence democratic integration.",
            "a11": "Structure answer into: 1) Political condition of MP princely states: absolute royal autocracy and lack of fundamental rights; 2) Mobilization across major states: Bhopal, Gwalior, Indore, Rewa; 3) Strategies: peaceful picketing, peasant petitions, and mill worker strikes; 4) 45-second diagram contrasting British India Congress activity with Princely Praja Mandals; 5) Dismantling princely reluctance during 1947-1949 integration; 6) Conclusion."
        },
        {
            "code": "H28",
            "title": "Integration & Reorganization of Madhya Pradesh (1947-1956)",
            "trigger": "The post-independence cartography of central India was an unwieldy patchwork of British provinces and hundreds of heterogeneous princely states.",
            "s1": "Between 1947 and 1950, Sardar Vallabhbhai Patel and V.P. Menon executed the diplomatic integration of central Indian princely states into four administrative units: Part A Central Provinces & Berar (Nagpur capital), Part B Madhya Bharat (Gwalior/Indore dual capitals), Part C Vindhya Pradesh (Rewa capital), and Part C Bhopal State.",
            "s2": "The **States Reorganisation Commission (Fazal Ali Commission)**, appointed in December 1953 with members Justice Fazal Ali, K.M. Panikkar, and H.N. Kunzru, submitted its report in 1955. It recommended the dissolution of the linguistic anomaly: transferring the 8 Marathi-speaking districts of Vidarbha to Bombay State, and uniting Hindi-speaking Mahakoshal, Madhya Bharat, Vindhya Pradesh, and Bhopal State into a single unified Madhya Pradesh.",
            "s3": "Boundary adjustments included: **Sunel Tappa** (sub-district of Bhanpura tehsil in Mandsaur) was transferred to Rajasthan in exchange for **Sironj** sub-district (an enclave of Rajasthan's Tonk state) being integrated into Vidisha district of MP.",
            "s4": "On **1 November 1956**, the new State of Madhya Pradesh was formally born. **Bhopal** was chosen as the permanent state capital. Pandit **Ravi Shankar Shukla** was sworn in as the first Chief Minister, Dr. **B. Pattabhi Sitaramayya** as the first Governor, and Justice **M. Hidayatullah** as the first Chief Justice of the MP High Court at Jabalpur.",
            "sources": "V.P. Menon's The Story of the Integration of the Indian States, Report of the States Reorganisation Commission 1955, and MP State Reorganisation Act 1956.",
            "svg": "mp_reorganization_1956_map.svg",
            "svg_desc": "1956 Reorganization Architecture: Part A CP & Berar (Nagpur) + Part B Madhya Bharat (Gwalior/Indore) + Part C Vindhya Pradesh (Rewa) + Part C Bhopal -> Fazal Ali Commission transfers Vidarbha to Bombay -> Unified MP born 1 Nov 1956 with Capital Bhopal.",
            "q3": "Name the first Chief Minister and first Governor of unified Madhya Pradesh formed on 1 November 1956.",
            "a3": "Pandit Ravi Shankar Shukla was the first Chief Minister and Dr. B. Pattabhi Sitaramayya was the first Governor of unified MP.",
            "q5": "Detail the territorial exchange that took place between Madhya Pradesh and Rajasthan during the 1956 reorganization.",
            "a5": "Sunel Tappa of Mandsaur district was transferred from MP to Rajasthan, while Sironj tehsil of Rajasthan's Tonk district was integrated into Vidisha district of MP.",
            "q11": "Trace the complex administrative journey of the formation and reorganization of Madhya Pradesh from 1947 to 1 November 1956.",
            "a11": "Structure answer into: 1) The fragmented post-1947 landscape: Part A (CP & Berar), Part B (Madhya Bharat), Part C (Vindhya Pradesh), and Bhopal State; 2) Integration diplomacy of Sardar Patel and V.P. Menon; 3) The Fazal Ali States Reorganisation Commission recommendations (1955); 4) Cession of Vidarbha to Bombay State and boundary adjustments (Sunel Tappa / Sironj); 5) 45-second diagram mapping the merger of the 4 units into unified MP; 6) The birth of modern MP on 1 November 1956: Bhopal capital choice and foundational leadership; 7) Conclusion."
        }
    ]

    for item in chapters_mp:
        code = item["code"]
        title = item["title"]
        trigger = item["trigger"]
        s1 = item["s1"]
        s2 = item["s2"]
        s3 = item["s3"]
        s4 = item["s4"]
        sources = item["sources"]
        svg = item["svg"]
        svg_desc = item["svg_desc"]
        q3 = item["q3"]
        a3 = item["a3"]
        q5 = item["q5"]
        a5 = item["a5"]
        q11 = item["q11"]
        a11 = item["a11"]

        a(f"### CHAPTER {code}: {title}")
        a("")
        a("#### 1. Historical Trigger & Geopolitical Catalyst")
        a(f"{trigger}")
        a("")
        a("#### 2. Station 1: Dynastic Genesis & Foundational Statecraft")
        a(f"{s1}")
        a("")
        a("#### 3. Station 2: Bureaucratic Structure & Administrative Machinery")
        a(f"{s2}")
        a("")
        a("#### 4. Station 3: Architectural Legacy, Cultural Patronage & Agrarian Economy")
        a(f"{s3}")
        a("")
        a("#### 5. Station 4: Tactical Warfare, Anti-Colonial Resistance & Military Campaigns")
        a(f"{s4}")
        a("")
        a("#### 6. Station 5: Deep Archival Evidence & MPPSC Examination Nuance")
        a(f"{sources}")
        a("")
        a("#### 7. Canonical Visual Scaffolding Specification")
        a(f"- **Diagram Identifier**: `{svg}`")
        a(f"- **Visual Architecture**: {svg_desc}")
        a("")
        a("```xml")
        a("<!-- Canonical SVG Scaffolding Blueprint -->")
        a(f"<svg viewBox=\"0 0 900 450\" class=\"hist-diagram\" id=\"{svg.replace('.svg', '')}\">")
        a("  <rect width=\"900\" height=\"450\" fill=\"#090d16\" rx=\"10\"/>")
        a(f"  <text x=\"450\" y=\"40\" fill=\"#f59e0b\" font-size=\"20\" font-weight=\"bold\" text-anchor=\"middle\">{title.upper()}</text>")
        a("  <g transform=\"translate(50, 80)\">")
        a("    <rect width=\"240\" height=\"320\" fill=\"#1e293b\" rx=\"8\" stroke=\"#3b82f6\" stroke-width=\"2\"/>")
        a("    <text x=\"120\" y=\"30\" fill=\"#60a5fa\" font-size=\"14\" font-weight=\"bold\" text-anchor=\"middle\">CATALYST &amp; TRIGGER</text>")
        a(f"    <text x=\"20\" y=\"70\" fill=\"#cbd5e1\" font-size=\"11\">1. Regional geopolitical setting</text>")
        a(f"    <text x=\"20\" y=\"100\" fill=\"#cbd5e1\" font-size=\"11\">2. Sovereign crisis</text>")
        a(f"    <text x=\"20\" y=\"130\" fill=\"#cbd5e1\" font-size=\"11\">3. Dynastic response</text>")
        a("  </g>")
        a("  <g transform=\"translate(330, 80)\">")
        a("    <rect width=\"240\" height=\"320\" fill=\"#1e293b\" rx=\"8\" stroke=\"#f59e0b\" stroke-width=\"2\"/>")
        a("    <text x=\"120\" y=\"30\" fill=\"#f59e0b\" font-size=\"14\" font-weight=\"bold\" text-anchor=\"middle\">INSTITUTIONAL MECHANISM</text>")
        a(f"    <text x=\"20\" y=\"70\" fill=\"#cbd5e1\" font-size=\"11\">1. Administrative circles</text>")
        a(f"    <text x=\"20\" y=\"100\" fill=\"#cbd5e1\" font-size=\"11\">2. Revenue &amp; treasury split</text>")
        a(f"    <text x=\"20\" y=\"130\" fill=\"#cbd5e1\" font-size=\"11\">3. Defensive bastions</text>")
        a("  </g>")
        a("  <g transform=\"translate(610, 80)\">")
        a("    <rect width=\"240\" height=\"320\" fill=\"#1e293b\" rx=\"8\" stroke=\"#10b981\" stroke-width=\"2\"/>")
        a("    <text x=\"120\" y=\"30\" fill=\"#34d399\" font-size=\"14\" font-weight=\"bold\" text-anchor=\"middle\">HISTORICAL OUTCOME</text>")
        a(f"    <text x=\"20\" y=\"70\" fill=\"#cbd5e1\" font-size=\"11\">1. Civilizational legacy</text>")
        a(f"    <text x=\"20\" y=\"100\" fill=\"#cbd5e1\" font-size=\"11\">2. Resistance impact</text>")
        a(f"    <text x=\"20\" y=\"130\" fill=\"#cbd5e1\" font-size=\"11\">3. MPPSC exam core</text>")
        a("  </g>")
        a("</svg>")
        a("```")
        a("")
        a("#### 8. MPPSC Examination Model Questions & Answers")
        a("- **3-Marker (15 Words)**:")
        a(f"  *Question*: {q3}")
        a(f"  *Model Answer*: {a3}")
        a("- **5-Marker (50 Words)**:")
        a(f"  *Question*: {q5}")
        a(f"  *Model Answer*: {a5}")
        a("- **11-Marker (200 Words with 45-Second Diagram)**:")
        a(f"  *Question*: {q11}")
        a(f"  *Model Answer Blueprint*: {a11}")
        a("")
        a("---")
        a("")

    a("## SECTION 4: AUDIT CHECKLIST & REGIONAL VERIFICATION PROTOCOL")
    a("When revising and approving files on `arena/74dbb66f-mp`:")
    a("1. **Zero-Dash Invariant**: Run `python tools/nodash.py` on every modified HTML and markdown file to verify 0 em/en dashes.")
    a("2. **Visual Scaffolding**: Verify that every modern MP chapter includes an inline SVG diagram illustrating dynastic or revolutionary architecture.")
    a("3. **Attribution Cleansing**: Scrub all informal coaching mentions; cite District Gazetteers, Malcolm, and State Archives exclusively.")
    a("4. **Enforce All Six Regional Forensic Corrections**: Verify that Rani Durgavati, Ahilyabai's Khasgi, Jhanda Satyagraha, Charan Paduka, Mahadji Scindia, and Neemuch dates are canonically accurate.")
    a("5. **Stage, commit, and push**: Maintain clean synchronization with `origin/arena/74dbb66f-mp`.")
    a("")
    a("```bash")
    a("# Deployment commands for Auditor 3 on arena/74dbb66f-mp:")
    a("git pull origin arena/861081c9-mp")
    a("python tools/nodash.py history/book/src/*.html")
    a("git commit -m \"fix(mp-history): dynastic statecraft and tribal resistance across H16-H28\"")
    a("git push origin arena/74dbb66f-mp")
    a("```")
    a("")

    a("## SECTION 5: MASTER REGIONAL GLOSSARY & CHRONOLOGICAL LEXICON FOR MP")
    a("For each technical term below, ensure precise usage throughout H16-H28 text:")
    glossary_mp = [
        ("Amjhera", "Princely state in Malwa where Raja Bakhtawar Singh led the 1857 revolt, capturing British post Bhopawar before execution at Indore."),
        ("Bhai-Band", "Traditional clan-based land division among Bundela warrior kinsmen distributing defensive responsibility across jagirs."),
        ("Bhopawar", "British political agency station in Malwa destroyed during the 1857 revolt by the forces of Raja Bakhtawar Singh."),
        ("Campoo", "The modernized European-trained regular infantry and artillery brigade system organized for Mahadji Scindia by Benoit de Boigne."),
        ("Charan Paduka", "Riverbed assembly ground on Urmil river in Chhatarpur where British Agent Fisher killed 21 peaceful demonstrators on 14 Jan 1931."),
        ("Chauragarh", "Historic Gond hill fortress in Narsinghpur district built by Sangram Shah, site of Bir Narayan's heroic last stand in 1564."),
        ("Daulat", "The public state treasury under Maratha and Holkar administration reserved exclusively for civil and military administration."),
        ("Fauj-i-Khas", "Elite Western-modeled military brigade of modern princely states and Sikh Empire trained by European officers."),
        ("Gohar Mahal", "Indo-Islamic palace in Bhopal constructed by Qudsia Begum in 1820, pioneering female monarchical architectural patronage."),
        ("Jhanda Satyagraha", "1923 patriotic civil disobedience campaign sparked in Jabalpur when British police removed the National Tricolour from Town Hall."),
        ("Jungle Satyagraha", "1930 forest civil disobedience campaign led by Ganjan Singh Korku at Turia (Betul) defying colonial timber and grazing bans."),
        ("Kamavisdar", "The chief district revenue collector and administrative officer in Maratha, Holkar, and Scindia territorial circles."),
        ("Karmaveer", "Inflammatory nationalist Hindi weekly edited by Pandit Makhanlal Chaturvedi from Jabalpur and Khandwa fueling MP freedom struggle."),
        ("Khasgi", "The private, personal sovereign estate fund of Devi Ahilyabai Holkar used exclusively for religious temple restoration and charity."),
        ("Lashkar", "The sprawling military cantonment city founded by Daulat Rao Scindia in 1810 beneath Gwalior Fort as the new state capital."),
        ("Mahanavami", "Supreme state festival celebrated with military parades, troop inspections, and vassal homages across central and southern empires."),
        ("Maheshwar", "Sacred riverfront capital of the Holkar State established by Devi Ahilyabai Holkar, center of the world-famous silk weaving industry."),
        ("Morar", "Cantonment in Gwalior where native troops of the Gwalior Contingent revolted against British colonial officers on 14 June 1857."),
        ("Naib Vakil-i-Mutlaq", "Title of Executive Regent Plenipotentiary held by Mahadji Scindia, conferring supreme executive authority over Mughal Delhi."),
        ("Neemuch", "Cantonment town in northwestern MP where the 1857 Uprising erupted on 3 June 1857 with mutiny of 72nd Native Infantry."),
        ("Orchha", "Capital of the Bundela Dynasty founded in 1531 by Rudra Pratap on the banks of Betwa river, famous for Jahangir Mahal and Chaturbhuj."),
        ("Patalpani", "Scenic waterfall gorge near Mhow where revolutionary martyr Tantia Bhil's mortal remains were placed after execution in 1889."),
        ("Praja Mandal", "Popular representative bodies formed in princely states during the 1920s-1940s demanding responsible democratic governance."),
        ("Rajpramukh", "The constitutional head of Part B states (such as Madhya Bharat) appointed from among leading princely rulers post-1947."),
        ("Ranital", "Historic public water reservoir in Jabalpur constructed during the 16th century under the patronage of Gond Queen Rani Durgavati."),
        ("Sadak-i-Azam", "The Grand Trunk Road network modernized and extended across northern India facilitating trade and troop movements."),
        ("Saranjam", "Non-hereditary Maratha military revenue fief granted to generals for maintaining standing troop contingents."),
        ("Sarvajanik Sabha", "Popular political association in Gwalior State advocating civil liberties, constitutional governance, and Indian integration."),
        ("Singorgarh", "Strategic forest fortress in Damoh district that served as the primary defensive bastion of Rani Durgavati."),
        ("Sironj", "Tehsil enclave of Rajasthan's Tonk district merged into Vidisha district of MP during the 1956 States Reorganisation."),
        ("Sunel Tappa", "Sub-district of Bhanpura tehsil in Mandsaur transferred from MP to Rajasthan during the 1956 States Reorganisation."),
        ("Taj-ul-Masajid", "One of Asia's largest stone mosques, commissioned in Bhopal by Nawab Begum Shah Jahan Begum in the late 19th century."),
        ("Tantia Mama", "Affectionate honorific for tribal revolutionary leader Tantia Bhil, revered across Nimar as an immortal folk hero."),
        ("Turia", "Forest village in Betul district that served as the ground for the heroic 1930 Jungle Satyagraha led by Ganjan Singh Korku."),
        ("Urmil River", "River in Chhatarpur district on whose banks the tragic Charan Paduka Massacre occurred on 14 January 1931."),
        ("Vakil-i-Mutlaq", "The supreme office of Imperial Regent Plenipotentiary conferred by Shah Alam II on the Peshwa at Mahadji Scindia's request."),
        ("Vaanar Sena", "Youth brigade organized in Jabalpur and across MP during the 1930 Civil Disobedience movement to picket liquor and foreign cloth shops."),
        ("Vindhya Pradesh", "Part C state formed in April 1948 by merging 35 Bundelkhand and Baghelkhand states with capital at Rewa under Martand Singh.")
    ]

    for term, definition in glossary_mp:
        a(f"#### Term: `{term}`")
        a(f"- **Formal Definition**: {definition}")
        a(f"- **Administrative Context**: Essential for MPPSC 3-marker answers and regional statecraft essays.")
        a(f"- **Primary Archival Source**: MP State Gazetteers and National Archives records.")
        a("")

    # Section 6: Comparative Dynastic and Administrative Invariants
    a("## SECTION 6: COMPARATIVE DYNASTIC & ADMINISTRATIVE MATRICES")
    a("")
    a("### 6.1 The Four Great Princely Administrative Models of Madhya Pradesh")
    a("| Dimension | Holkars of Indore | Scindias of Gwalior | Bundelas of Orchha | Begums of Bhopal |")
    a("| :--- | :--- | :--- | :--- | :--- |")
    a("| Foundational Leader | Malhar Rao Holkar (1731) | Ranoji Scindia (1731) | Rudra Pratap (1531) | Dost Mohammad Khan (1723) |")
    a("| Sovereign Capital | Maheshwar -> Indore | Ujjain -> Lashkar Gwalior | Orchha -> Tikamgarh | Bhopal (Fatehgarh) |")
    a("| Treasury Architecture | Bifurcated Daulat vs Khasgi | Centralized Military Campoo | Clan Bhai-Band allotments | State Treasury & Privy Purse |")
    a("| Military System | Pindari auxiliaries & foundries | De Boigne drilled Campoo | Feudal hill fort garrisons | British-allied regular state force |")
    a("| 1857 Stance | Sadat Khan mutinies (Indore) | Jayajirao loyal; troops mutiny | Rani of Jhansi ally | Sikandar Jahan loyal to British |")
    a("| Integration Date | 28 May 1948 (Madhya Bharat) | 28 May 1948 (Madhya Bharat) | April 1948 (Vindhya Pradesh) | 1 June 1949 (Part C Bhopal) |")
    a("")
    a("### 6.2 Freedom Struggle Timeline in Madhya Pradesh (1857 to 1947)")
    a("| Year & Date | Landmark Historical Event | Location in MP | Key Leaders & Martyrs | Political Consequence |")
    a("| :--- | :--- | :--- | :--- | :--- |")
    a("| 3 June 1857 | Outbreak of 1857 Revolt in MP | Neemuch Cantonment | 72nd Native Infantry soldiers | Destruction of British bungalows, spark of MP uprising |")
    a("| 14 June 1857 | Morar Cantonment Mutiny | Gwalior | Gwalior Contingent troops | Rebellion against British command in northern MP |")
    a("| 1 July 1857 | Indore Residency Attack | Indore | Sadat Khan & Holkar forces | Flight of British Agent Colonel Durand to Sehore |")
    a("| 18 Sep 1857 | Cannon Execution of Gond Royals | Jabalpur | Raja Shankar Shah & Raghunath Shah | Outrage across tribal regions, anti-colonial resolve |")
    a("| 18 June 1858 | Martyrdom of Rani Lakshmibai | Kota-ki-Sarai, Gwalior | Rani Lakshmibai & Gangadhar Rao | Supreme symbol of warrior sacrifice in Indian history |")
    a("| 18 April 1859 | Execution of Tatya Tope | Shivpuri | Tatya Tope (Ramchandra Pandurang) | End of major mobile guerrilla warfare in central India |")
    a("| 4 Dec 1889 | Execution of Tantia Bhil | Jabalpur / Patalpani | Tantia Bhil (Indian Robin Hood) | Folk deification as protector of subaltern tribal rights |")
    a("| March 1923 | Jhanda Satyagraha Ignited | Jabalpur Town Hall | Pt Sunderlal & Subhadra Kumari Chauhan | Nationalization of Tricolour flag as anti-colonial weapon |")
    a("| 6 April 1930 | Salt Satyagraha in MP | Jabalpur & Seoni | Seth Govind Das & D.P. Mishra | Symbolic salt production defying salt tax in landlocked MP |")
    a("| 9 Oct 1930 | Banjari Dhal Firing (Jungle Satyagraha) | Turia, Betul | Ganjan Singh Korku & Gond martyrs | Mass tribal sacrifice against British forest restrictions |")
    a("| 14 Jan 1931 | Charan Paduka Massacre | Chhatarpur | 21 unarmed peasant martyrs | Jallianwala Bagh of MP; mass fury against princely taxes |")
    a("| 30 April 1949 | Bhopal Merger Agreement Signed | Bhopal | Bhai Ratan Singh, Shakir Ali Khan | Unconditional integration of Bhopal into Indian Union |")
    a("| 1 Nov 1956 | Unified Madhya Pradesh Born | Bhopal (Capital) | Pt Ravi Shankar Shukla (CM), Fazal Ali | Realization of linguistic and administrative reorganization |")
    a("")
    a("### 6.3 Final Quality Gate for Auditor 3")
    a("Every module in H16-H28 must pass this 6-point regional forensic audit:")
    a("- Point 1: 0 em-dashes and 0 en-dashes confirmed by `python tools/nodash.py`.")
    a("- Point 2: Full integration of primary gazetteers and state archival records.")
    a("- Point 3: Inclusion of at least one functional SVG diagram representing dynastic or revolutionary architecture.")
    a("- Point 4: Accurate application of all six forensic corrections established in Section 2.")
    a("- Point 5: Direct structuring of 3-marker, 5-marker, and 11-marker model answers tailored specifically to MPPSC Mains Paper 1.")
    a("- Point 6: Exhaustive representation of subaltern, tribal, and women freedom fighters.")

    text = "\n".join(p)
    check_zero_dash(text, "Auditor 3 Directive")
    out_path = os.path.join("history", "prompts", "AUDITOR-3-MASTER-MODERN-MP-DIRECTIVE-01.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    line_count = len(text.splitlines())
    print(f"[OK] Generated Auditor 3 Directive: {out_path} ({line_count} lines)")
    return line_count

if __name__ == "__main__":
    generate()
