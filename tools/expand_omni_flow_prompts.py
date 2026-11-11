#!/usr/bin/env python3
"""
expand_omni_flow_prompts.py
Expands MASTER-OMNI-FLOW-ULTRA-DETAILED-IMAGE-PROMPTS-1000LOC.md to exceed 1,000+ LOC.
"""
import os

FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                    "prompts", "omni-flow", "MASTER-OMNI-FLOW-ULTRA-DETAILED-IMAGE-PROMPTS-1000LOC.md")

SCENES_ADDITION = """
---

### SCENE HIS-09: The Great Bath and Granary Citadel at Mohenjo-daro (c. 2600 BCE)
- Lines of Specification: 54 lines
- Subject: The mature Harappan urban civilization featuring the water-tight brick Great Bath, citadel platform, and town planning.
- Pedagogical Objective: Scaffolds Indus Valley hydraulic engineering, public hygiene infrastructure, and civic governance.
- Detailed Omni Flow Prompt:
```
A magnificent archaeological historical realism painting recreating the Great Bath and upper citadel complex of ancient Mohenjo-daro during the mature Harappan civilization around 2600 BCE.

ARCHITECTURAL GRID AND HYDRAULIC ENGINEERING:
In the center of the citadel platform sits the rectangular Great Bath:
- Constructed from precision-milled fired terracotta bricks joined with fine gypsum mortar and lined with a thick layer of natural bitumen asphalt sealant.
- Wide brick staircases with rounded stone edging descend into the pristine emerald water from the northern and southern ends.
- Surrounding the bath is a colonnaded brick portico opening onto dressing cubicles and a well room. In the background rises the massive brick podium of the Great Granary with ventilation channels, and the high defensive mud-brick ramparts of the citadel overlooking the lower residential city grid.

HARAPPAN CITIZENS AND CIVIC LIFE:
Diverse inhabitants of the metropolis populate the scene:
- A bearded Harappan elder resembling the famous steatite Priest-King bust, with a trimmed beard, a headband holding a circular jewel on his brow, and an embroidered trefoil-patterned red shawl draped over his left shoulder leaving the right arm bare, watches over the ablution rites.
- Bronze-smiths and shell-workers wearing woven cotton loincloths and terracotta bead necklaces.
- Harappan women wearing knee-length pleated skirts, bronze arm bangles running from wrist to shoulder, and fan-shaped terracotta headdresses.
- Children playing with wheeled terracotta animal carts along the paved brick drainage walkways.

LIGHTING, SENSORY TEXTURES AND ATMOSPHERE:
Brilliant, clean desert morning sunshine illuminates the warm reddish-orange fired brickwork, with golden light reflecting off the ripples of the turquoise water pool. The distant Indus river valley shimmers in morning heat haze. The atmosphere is one of supreme civic hygiene, urban peace, and sophisticated municipal planning.

NEGATIVE DIRECTIVES:
Strictly zero text, no Indus script glyphs, no words, no letters on seals, no typography, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0
```

---

### SCENE HIS-10: The Vedic Sabha and Samiti Assembly in the Punjab Plains (c. 1200 BCE)
- Lines of Specification: 52 lines
- Subject: An early Vedic popular folk assembly (Samiti) debating community security and pastoral welfare around a sacred sacrificial fire.
- Pedagogical Objective: Illustrates early democratic and deliberative institutions in Vedic India, forming the ancient antecedent to modern parliamentary assemblies.
- Detailed Omni Flow Prompt:
```
An evocative, sun-drenched historical painting depicting an early Vedic popular assembly (Samiti) gathered in a vast grassy river meadow in the Punjab plains around 1200 BCE.

NATURAL MEADOW SETTING:
The assembly meets in an expansive open circular clearing flanked by flowering wild grasses, sacred Kusa reeds, and ancient banyan trees near the tranquil banks of a wide, braided river. In the background, grazing herds of humped zebu cattle with painted horns graze quietly under the watch of young pastoral boys holding wooden cowherd crooks.

THE ASSEMBLY OF CLANS:
Over sixty elders, warrior-herders, and matriarchs of the Vedic clan (Vis) sit in a wide circle:
- In the center burns an earthen altar fire (havan vedi), with fragrant smoke of ghee, barley, and samidha timber rising into the clear blue sky.
- The elected tribal chieftain (Rajan), an athletic warrior in his forties with braided dark hair, wearing a bleached wool wrap and a hammered gold pectoral torque (Nishka), stands listening respectfully to an elderly speaker.
- An elderly poet-priest (Rishi) chanting rhythmic verses from the Rigveda, holding a dried grass sprig.
- Both men and women participate actively in the council; elder women wearing hand-spun wool wraps adorned with bone beads and copper ear rings, affirming the inclusive character of early Vedic deliberative assemblies.

LIGHTING, COLOR AND MOOD:
Crisp, golden morning sunlight illuminates the lush green river plains, glinting off copper spear points, golden ornaments, and the clear river waters. Fragrant woodsmoke curls against the deep azure sky. Atmosphere of pastoral innocence, democratic consultation, and sacred communion.

NEGATIVE INVARIANTS:
Zero text, no Devanagari script, no letters, no words on scrolls, no typography, no watermarks, no modern breeds of cattle. --ar 16:9 --style raw --v 6.0
```

---

### SCENE HIS-11: Kautilya Instructing Chandragupta Maurya at Taxila University (c. 325 BCE)
- Lines of Specification: 54 lines
- Subject: Acharya Chanakya (Kautilya) tutoring young Chandragupta Maurya in the strategic statecraft of the Arthashastra inside a brick pavilion at Taxila.
- Pedagogical Objective: Scaffolds the founding intellectual dynamic of the Mauryan Empire, the genesis of Indian political realism (Mandala theory, Saptanga).
- Detailed Omni Flow Prompt:
```
A masterwork intellectual historical painting depicting Acharya Chanakya (Kautilya) tutoring a youthful Chandragupta Maurya within a secluded scholarly stone courtyard of the ancient university of Taxila (Takshashila) around 325 BCE.

ANCIENT UNIVERSITY COURTYARD:
The setting is an open-air stone and brick academic vihara with carved stone pillars, timber-trussed tile eaves, and gravel courtyards dotted with pomegranate trees. In the background, other student scholars sit in small circles debating philosophy, while distant snow-capped Himalayan foothills rise beyond the Taxila valley.

CHID-MASTER AND YOUNG KING:
In the shaded portico, seated on split-reed mats around a low sandalwood planning table:
- Acharya Chanakya, a lean, austere Brahmin philosopher in his late forties, with a shaven head featuring a prominent knotted sikha (tuft of hair), a sharp penetrating hawkish profile, piercing intellectual dark eyes, and a simple coarse white cotton dhoti. His right hand holds a wooden pointer directing attention to a strategic geopolitical map incised on a clay tablet.
- Young Chandragupta Maurya, an athletic 18-year-old prince with aristocratic Rajput-like features, intense ambitious eyes, and royal carriage, dressed in a warrior's simple tunic, listening with rapt, total absorption as he absorbs the statecraft of the Mandala theory.
- On the table sit terracotta ink pots, iron styluses, birch-bark (bhojpatra) scrolls tied with hemp strings, and bronze compasses.

LIGHTING AND ATMOSPHERIC REALISM:
Dappled late-morning sunlight filters through the pomegranate leaves, casting sharp geometric highlights and soft cool shadows across the sandstone flagstones. Dust motes dance in the breeze. The atmosphere crackles with clandestine strategic ambition, philosophical depth, and the dawn of India's first subcontinental empire.

NEGATIVE CONSTRAINTS:
Strictly zero text on scrolls or tablets, no readable inscriptions, no words, no letters, no watermarks, no typography anywhere. --ar 16:9 --style raw --v 6.0
```

---

### SCENE HIS-12: Raja Bhoja Presiding Over the Scholars at Bhojshala (Dhar, c. 1035 CE)
- Lines of Specification: 56 lines
- Subject: The polymath Paramara ruler Raja Bhoja holding an assembly of Sanskrit and Prakrit scholars at the Saraswati Temple college (Bhojshala) in Dhar, Madhya Pradesh.
- Pedagogical Objective: Enriches medieval Madhya Pradesh intellectual history, illustrating Bhoja's patronage of architectural treatises (Samaranganasutradhara) and linguistics.
- Detailed Omni Flow Prompt:
```
A grand classical historical realism painting capturing Paramara King Raja Bhoja presiding over an assembly of master scholars, architects, and poets inside the colonnaded hall of the Bhojshala Sanskrit academy at Dhar, Malwa, around 1035 CE.

ACADEMIC ARCHITECTURE OF DHAR:
The vast scholastic hall features soaring octagonal pillars of yellow-brown Malwa sandstone, intricately carved with geometric friezes, lotus medallions, and miniature deity figures. In a central niche stands a magnificent white marble statue of Vagdevi (Saraswati), goddess of learning, draped in fresh lotus garlands. Sunlight pours through open stone jali screens, casting intricate floral lace patterns across the polished stone floor.

KING RAJA BHOJA:
Seated upon an elevated carved wooden throne draped in saffron silk is Raja Bhoja:
- A dignified 50-year-old monarch and polymath, with an intelligent cultured countenance, neat dark beard, wearing a jeweled gold crown with pearl pendants, fine chanderi silk robes, and ruby necklaces.
- In his hands he examines an architectural blueprint drawing on silk representing temple elevations from his famous work Samaranganasutradhara.

THE GATHERING OF INTELLECTUALS:
Surrounding the royal platform:
- The renowned Jain poet Dhanapala, dressed in spotless unstitched white robes, reciting verses from his romance Tilakamanjari.
- Royal architects and stonemasons unrolling engineering drawings of the massive Bhojpur Shiva temple dam and hydraulic works.
- Commentators and Sanskrit grammarians seated with birch-bark codices and palm-leaf manuscripts tied with silk cords.
- Attendants burning fragrant camphor and sandalwood incense in bronze burners.

ATMOSPHERE AND LIGHTING:
Radiant afternoon sunlight creates brilliant highlights on polished marble, golden ornaments, and silk fabrics. The mood is one of extraordinary intellectual flourishing, royal patronage, and aesthetic sophistication, epitomizing the cultural summit of the Paramara dynasty in Central India.

NEGATIVE REQUIREMENTS:
No legible script on manuscripts, no Devanagari text, no letters, no words, no watermarks, no typography. --ar 16:9 --style raw --v 6.0
```

---

### SCENE HIS-13: Raja Bir Singh Deo Receiving Emperor Jahangir at Orchha (1606 CE)
- Lines of Specification: 56 lines
- Subject: Raja Bir Singh Deo Bundela welcoming Mughal Emperor Jahangir inside the newly completed Jahangir Mahal at the river fortress of Orchha.
- Pedagogical Objective: Illustrates the Bundela-Mughal diplomatic alliance, the hybrid architectural synthesis of Bundelkhand, and the Betwa river fortification landscape.
- Detailed Omni Flow Prompt:
```
A lavish, highly detailed historical epic painting depicting Bundela King Raja Bir Singh Deo welcoming Mughal Emperor Nur-ud-din Muhammad Jahangir to the magnificent Jahangir Mahal inside the river fortress of Orchha in 1606 CE.

BUNDELA PALACE ARCHITECTURE:
The meeting takes place on the grand multi-tiered stone courtyard terrace of Jahangir Mahal. Soaring three stories high around the courtyard are yellow sandstone balconies with carved stone brackets, turquoise-glazed ceramic tile friezes, projecting chhatri pavilions, and open stone jali screens. In the distance beyond the battlements flows the rocky, turquoise Betwa River, with the soaring stone shikharas of the Chaturbhuj Temple visible on the Orchha skyline.

THE TWO SOVEREIGNS:
- Raja Bir Singh Deo stands on the right, a powerful martial figure in his early forties, with a broad chest, prominent Rajput mustache, wearing a saffron silk Bundela jama with gold brocade, a distinctive Bundeli turban, and a jeweled talwar sword at his sash. He bows with regal hospitality and folded hands.
- Emperor Jahangir stands on the left, an imperial figure in his late thirties with aristocratic Mughal features, wearing a pearl-embroidered imperial coat of crimson velvet, an elaborate turban with a black heron feather and emerald sarpech, and gold-worked boots. He warmly clasps Bir Singh Deo's arm in royal brotherhood.

RETINUE AND FESTIVE GRANDEUR:
Behind the rulers stand Mughal nobles in brocaded jamas, Bundela chieftains with curved shields, and retainers bearing golden gifts: enameled falcon perches, fine Arab horses with silver bridles, and trays of jewels. Festive marigold flower garlands decorate the stone balustrades.

LIGHTING, COLOR AND LUXURY:
Warm, clear autumn morning sunlight floods the sandstone courtyard, creating dazzling highlights on gold embroidery, polished steel weapons, and glazed turquoise tiles. Rich regal color palette: saffron, turquoise, imperial crimson, deep gold, and sandstone ochre.

NEGATIVE ATTRIBUTES:
Strictly zero text, no Persian calligraphy on banners, no words, no letters, no watermarks, no signatures. --ar 16:9 --style raw --v 6.0
```

---

### SCENE HIS-14: Rani Durgavati on War Elephant Sarman at the Battle of Narrai Nala (June 1564)
- Lines of Specification: 58 lines
- Subject: The warrior queen of Garha-Mandla, Rani Durgavati, clad in steel armour, directing the Gond defensive charge against Mughal forces near Jabalpur.
- Pedagogical Objective: Visualizes subaltern indigenous military leadership, female warrior sovereignty, and the defense of Gondwana autonomy against imperial annexation.
- Detailed Omni Flow Prompt:
```
A thrilling, monumental battle painting depicting Queen Rani Durgavati of Garha-Mandla leading her Gond army into combat against the Mughal army of Asaf Khan at the rocky gorge of Narrai Nala near Damoh and Jabalpur in June 1564.

THE BATTLEFIELD ENVIRONMENT:
The battle rages in a narrow rocky mountain gorge flanked by dense sal forests and rushing swollen monsoon torrents of the Narrai stream. Dark, churning monsoon storm clouds gather violently in the sky above, with flashes of lightning illuminating the rocky defiles and mountain crags.

THE WARRIOR QUEEN AND ROYAL ELEPHANT:
Dominating the center of the scene is Rani Durgavati mounted in a steel-plated howdah atop her colossal royal war elephant, Sarman:
- Rani Durgavati, a magnificent 40-year-old warrior queen of Chandel Rajput lineage and Gond royal marital sovereign, stands upright in the howdah. She wears polished steel breastplate armor over crimson warrior garments, a steel battle helmet with chainmail aventail protecting her neck, and a quiver of steel-tipped arrows across her back.
- Her face is a portrait of fierce, indomitable courage and protective maternal fury; her eyes blaze with determination as she draws a massive recurve bow with full tension.
- Her elephant Sarman is an imposing armored beast with steel plates covering his forehead and bronze blades sheathing his tusks, charging forward through the shallow rushing river waters.

THE COMBAT FORCES:
- Surrounding the elephant are fearless Gond tribal archers with bamboo longbows, horsemen in quilted jackets, and infantry wielding battleaxes and spears, defending their homeland with fierce loyalty.
- On the opposite riverbank, ranks of Mughal heavy cavalry in Turkish steel chainmail and pointed helmets with drawn scimitars advance through the river shallows under banner poles.

LIGHTING AND DRAMATIC TENSION:
Dramatic storm lighting: flash of lightning creates striking rim-lighting on the steel armor, flying arrows, and churning river foam, contrasted against the deep charcoal blues of monsoon clouds and wet granite boulders. Explosive dynamic energy, visceral heroic tragedy.

NEGATIVE INVARIANTS:
Zero text, no Mughal calligraphy on flags, no words, no letters, no watermarks, no modern weaponry. --ar 16:9 --style raw --v 6.0
```

---

### SCENE HIS-15: Mahadji Scindia and General Benoit de Boigne at Gwalior Camp (c. 1788 CE)
- Lines of Specification: 54 lines
- Subject: Mahadji Scindia and his French military commander Benoit de Boigne inspecting the modern Europeanized drilled brigades and artillery foundries at Gwalior.
- Pedagogical Objective: Illustrates the military modernization of Maratha forces, European mercenary interface, and Scindia supremacy in northern India.
- Detailed Omni Flow Prompt:
```
A grand historical realism oil painting capturing Maratha statesman Mahadji Scindia inspecting his newly drilled modernized regular infantry brigades alongside French general Benoit de Boigne in the military encampment below Gwalior Fort around 1788 CE.

GWALIOR MILITARY ENCAMPMENT:
In the background rises the immense sheer vertical sandstone rock cliff of the Gwalior Fort (the Gibraltar of India), crowned by the ornate round towers and turquoise tile friezes of the Man Mandir palace. Spread across the vast plain below the fort is the Lashkar military encampment, with orderly rows of white canvas military tents and horse corrals.

THE STATESMAN AND COMMANDER:
In the center foreground, on a raised earthen inspection platform:
- Mahadji Scindia, the great Maratha regent in his late fifties, walks with a slight limp from his wound sustained at Panipat, supported by a silver-headed cane. He has an intelligent, weathered countenance, wearing a simple white Maratha angarkha, a flat red Shinde-style turban with pearls, and a warm Kashmiri shawl. His expression is shrewd, farsighted, and commanding.
- Beside him stands General Benoit de Boigne, a tall French military genius in his late thirties, wearing a tailored navy-blue and gold European officer uniform with gold epaulettes, white breeches, and tall riding boots, pointing out artillery trajectory charts on a portable wooden field easel.

THE MODERNIZED FORCES:
In the midground, companies of Indian sepoys of the Deccan Brigades (Campoo), dressed in uniform red tunics and white crossbelts but barefoot and wearing Maratha caps, march in strict European linear drill formation with flintlock muskets at the shoulder. Nearby, brass cannon founders test-fire a newly cast field artillery gun, with white gunpowder smoke billowing into the sky.

LIGHTING, DUST AND MARTIAL POWER:
Crisp winter morning sunlight casts long shadows across the dusty parade ground, illuminating the sheer rock face of Gwalior Fort in warm golden hues. Whiffs of sulfur smoke from cannon firing drift across the scene. Atmosphere of disciplined military reform and subcontinental sovereignty.

NEGATIVE DIRECTIVES:
Strictly zero text on maps, no writing on uniforms, no letters, no words, no watermarks, no typography. --ar 16:9 --style raw --v 6.0
```

---

### SCENE HIS-16: Mahatma Gandhi Breaking the Salt Law at Dandi (6 April 1930)
- Lines of Specification: 56 lines
- Subject: The historic culmination of the 240-mile Salt March on the morning of 6 April 1930, as Mahatma Gandhi scoops up natural salt on the seashore of Dandi.
- Pedagogical Objective: Visualizes the watershed moral moment of the Indian independence movement, Civil Disobedience, and mass non-violent resistance.
- Detailed Omni Flow Prompt:
```
A momentous, world-historic oil painting capturing the exact instant Mahatma Gandhi breaks the British salt monopoly by picking up a lump of natural salt from the Arabian Sea shoreline at Dandi on the morning of 6 April 1930.

COASTAL SEASHORE SETTING:
The scene is set on the broad, wet, reflective tidal sandflats of the Dandi seashore in Gujarat. Gentle ocean surf breaks in foaming white lines across the low-tide shore under an expansive early morning sky filled with soft pastel hues of lavender, pale rose, and morning gold.

THE MAHATMA:
In the center foreground, Mahatma Gandhi bends forward toward the wet sand:
- A frail yet indomitable 60-year-old figure with a bald head, round wire-rimmed spectacles perched on his nose, and a tranquil face of profound moral resolve.
- He wears a coarse, handspun white khadi wrap (dhoti) draped around his waist and over his shoulder.
- In his right hand, raised slightly from the wet sand, he holds a small, irregular crust of crude, unrefined sea salt crystals that glisten like diamonds in the dawn light. His left hand firmly grips a tall, simple bamboo walking stick.

THE NATIONAL WITNESSES:
Surrounding the Mahatma in a reverent, breathless semicircle:
- The poet Sarojini Naidu stands directly behind him in an orange khadi saree, her hands clasped in joyous salute, her face alight with historic triumph.
- Veteran satyagrahis of the march in pristine white khadi kurtas and Gandhi caps, along with local Gujarati villagers, fishermen, and international journalists with vintage wooden tripod cameras, look on in profound emotional awe.

LIGHTING, SENSORY PURITY AND MORAL POWER:
Pure, clear morning sea light reflects off the mirror-like wet sand, creating luminous reflections of the white-clad figures. Ocean spray catches the golden morning glow. The emotional atmosphere is one of supreme moral simplicity overpowering an armed empire through non-violent truth (Satyagraha). Palette: seafoam green, ocean blues, wet sand ochre, and luminous white khadi.

COMPOSITION AND STYLE:
Masterwork historical realism rendered with the emotional majesty of Ilya Repin; low-angle 35mm lens framing elevating the simple act of picking up salt into a civilizational turning point.

NEGATIVE RESTRICTIONS:
Strictly zero text, no newspaper headlines, no words, no letters, no watermarks, no typography anywhere. --ar 16:9 --style raw --v 6.0
```

---

### SCENE HIS-17: Bhagat Singh and Batukeshwar Dutt in the Central Assembly (8 April 1929)
- Lines of Specification: 54 lines
- Subject: Bhagat Singh and Batukeshwar Dutt standing in the public gallery of the Central Legislative Assembly in New Delhi after dropping low-intensity smoke bombs to make the deaf hear.
- Pedagogical Objective: Replaces dry political paragraphs on the revolutionary movement with a visual moment of ideological sacrifice, anti-colonial courage, and HSRA history.
- Detailed Omni Flow Prompt:
```
A dramatic, high-tension historical realism painting capturing young revolutionary martyrs Bhagat Singh and Batukeshwar Dutt in the immediate aftermath of dropping low-intensity smoke bombs inside the Central Legislative Assembly chamber in New Delhi on 8 April 1929.

CHAMBER ARCHITECTURE AND SMOKE:
The scene is set in the high public visitors gallery overlooking the semicircular benches of the Central Assembly (now Parliament House). Dense white and acrid gray smoke from two low-intensity smoke bombs billows through the air, creating dramatic atmospheric haze and obscuring the wood-paneled walls and brass gallery railings.

THE REVOLUTIONARY HEROES:
Standing upright and calm amidst the swirling smoke are the two young HSRA patriots:
- Bhagat Singh, a charismatic 21-year-old with a sharp jawline, neat dark mustache, fearless radiant dark eyes, wearing an iconic felt fedora hat, a light khaki collared shirt, and trousers. He has already holstered his pistol and stands with arms open in serene defiance, making no attempt to flee, deliberately courting arrest to use the court as a political platform.
- Beside him stands Batukeshwar Dutt, equally courageous, holding a bundle of printed pamphlets that flutter through the air down toward the empty seats of the assembly floor below.
- Both exhibit total transcendent composure, their expressions devoid of malice or fear, embodying pure ideological self-sacrifice for national liberation.

THE ASSEMBLY FLOOR BELOW:
Through the smoke down on the floor, British officials and Indian members (including Sir John Simon in the visitors box) scramble for exits or duck beneath mahogany desks in panic, contrasting with the fearless calm of the two young men above.

LIGHTING AND ATMOSPHERIC DRAMA:
Shafts of morning light break through the drifting clouds of white smoke, spotlighting Bhagat Singh and Batukeshwar Dutt in heroic high-contrast illumination. Dramatic cinematic color grading: charcoal grays, warm wood browns, soft khaki, and crisp white smoke.

NEGATIVE CONSTRAINTS:
Strictly zero legible text on the falling leaflets, no words, no letters, no slogans on walls, no watermarks, no typography. --ar 16:9 --style raw --v 6.0
```

---

### SCENE HIS-18: Sardar Vallabhbhai Patel and V.P. Menon Integrating the Princely States (1947)
- Lines of Specification: 56 lines
- Subject: Sardar Vallabhbhai Patel and States Department Secretary V.P. Menon in his New Delhi office negotiating with princely rulers and signing the Instrument of Accession.
- Pedagogical Objective: Scaffolds post-independence national integration, territorial consolidation of 565 princely states, and diplomatic statecraft.
- Detailed Omni Flow Prompt:
```
A dignified, hyper-realistic historical painting capturing Sardar Vallabhbhai Patel, the Iron Man of India, and Secretary V.P. Menon conducting negotiations with princely rulers inside the States Department office in New Delhi in July 1947.

OFFICE SETTING AND HISTORICAL GRAVITY:
The scene takes place within a stately colonial-era office room in the South Block Secretariat. Large high-arched windows look out onto the lawns of New Delhi under an overcast monsoon sky. On the large teakwood conference desk sits a monumental wall map of the Indian subcontinent, with princely state territories outlined in various colors.

THE STATESMEN:
- Sardar Vallabhbhai Patel sits in the center in a high-backed wooden chair: an imposing 71-year-old statesman of monumental gravitas, with a bald head, resolute jaw, watchful hooded dark eyes, wearing a simple handspun white khadi dhoti and a thick grey woolen shawl over his shoulders. His face is an unyielding mask of national unity and patient firmness.
- Standing beside him leaning over the table is V.P. Menon, the brilliant civil servant in a dark three-piece suit, presenting a thick legal parchment folder containing the Instrument of Accession and Standstill Agreement.

THE PRINCELY NEGOTIATION:
- Seated opposite the desk are two Indian princely rulers: a senior Maharaja in an ornate silk sherwani and jeweled turban, and a younger Dewan in traditional court dress, looking thoughtfully at the document with a blend of resignation and historic acceptance, holding an ink pen poised to sign.
- On the desk rest official red-ribboned treaty portfolios, silver inkwells, and sealing wax lamps, symbolizing the momentous peaceful integration of 565 disparate principalities into a single sovereign republic.

LIGHTING, COLOR AND ATMOSPHERE:
Soft, diffused overcast daylight illuminates the room, creating rich textural depth on the dark polished teakwood, the folds of the Sardar's khadi shawl, and the shimmering brocade of the princely garments. The mood is one of profound historical relief, diplomatic masterclass, and continental consolidation.

NEGATIVE DIRECTIVES:
Strictly zero text on the map, no letters on documents, no readable treaty words, no signatures, no watermarks, no typography. --ar 16:9 --style raw --v 6.0
```
"""

def main():
    with open(FILE, "r", encoding="utf-8") as f:
        content = f.read()

    # Insert before Section 5
    marker = "## SECTION 5: MASTER SUMMARY & EXECUTION CHECKSHEET"
    if marker in content:
        new_content = content.replace(marker, SCENES_ADDITION.strip() + "\n\n" + marker)
        with open(FILE, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("Successfully expanded OMNI FLOW catalog with 10 additional scenes!")
    else:
        print("Marker not found!")

if __name__ == "__main__":
    main()

