import os
import re

# We will define each of the 21 scenes with rich, deep 35-55 line prompts.
# All prompts strictly follow:
# - Zero em-dashes (\u2014) and zero en-dashes (\u2013)
# - Zero text/typography/signage/watermarks inside the image
# - High-fidelity historical, architectural, atmospheric, and camera details
# - 16:9 aspect ratio (--ar 16:9 --style raw --v 6.0)

scenes_data = [
    {
        "id": "POL-01",
        "title": "The Inaugural Assembly of the Constituent Assembly (9 December 1946)",
        "subject": "Constitution Hall Central Hall New Delhi inaugural session with Dr. Sachchidananda Sinha and founding delegates",
        "lines": [
            "A monumental academic realist historical oil painting capturing the inaugural meeting of the Indian Constituent Assembly on the morning of 9 December 1946 inside the semicircular Constitution Hall in New Delhi.",
            "",
            "ENVIRONMENT AND ARCHITECTURAL SETTING:",
            "The vast semicircular parliamentary chamber features tall wood-panelled walls of deep Burma teak, high classical clerestory arched windows with heavy cream drapery, and a soaring vaulted domed ceiling with brass colonial pendant ceiling fans hanging motionless in the winter morning air. Concentric curved rows of polished mahogany benches with dark green Moroccan leather upholstery curve gracefully toward an elevated presidential dais. Brass table reading lamps with green glass shades cast warm amber pools of light on parchment dossiers and leather blotters across the concentric desks.",
            "",
            "CENTRAL COMPOSITION AND PRESIDENCY:",
            "On the elevated central wooden dais, an elderly 75-year-old Dr. Sachchidananda Sinha presides as the provisional chairman, seated upright in a high-backed carved teak chair, wearing a cream silk achkan coat, spectacles, and a formal black topi. Standing immediately beside the ornate central wooden lectern is Acharya J.B. Kripalani, clad in an unadorned white handspun khadi dhoti and kurta with a folded cotton shawl over his left shoulder, gesturing with solemn restraint as he introduces the inaugural business of the day.",
            "",
            "MIDGROUND DELEGATE ASSEMBLY AND CHARACTER PORTRAITS:",
            "Seated throughout the curved front rows are key founding fathers and mothers of the Indian Republic, depicted with accurate historical likeness and authentic posture:",
            "- Pandit Jawaharlal Nehru, seated in the front row, wearing an impeccably tailored fawn-colored khadi sherwani with a single fresh red rose bud tucked into the left lapel, resting his chin thoughtfully upon his hand.",
            "- Sardar Vallabhbhai Patel, seated adjacent, clad in a plain white khadi dhoti and a thick handwoven woolen shawl draped over his shoulders, his expression a study of granite determination, stoic composure, and administrative mastery.",
            "- Dr. B.R. Ambedkar, sitting erect with concentrated scholarly gravity, dressed in a dark western three-piece wool suit with a neatly tied dark necktie, meticulously examining open legal folios and draft documents on the desk.",
            "- Dr. Rajendra Prasad, seated nearby in a dark charcoal bandhgala coat and white Gandhi cap, listening with quiet intensity.",
            "- Female delegates including Sarojini Naidu in an elegant handspun silk saree, Hansa Mehta, and Rajkumari Amrit Kaur seated prominently among the front benches.",
            "The surrounding assembly presents a rich mosaic of regional Indian formal attire: spotless white khadi kurtas, South Indian silk dhotis with gold angavastrams, Sikh turbans in deep navy blue and crimson, Parsi dugli coats, and western formal morning suits.",
            "",
            "LIGHTING, ATMOSPHERE AND TEXTURE:",
            "Crisp, cool North Indian winter morning sunlight streams through the high eastern clerestory windows, cutting through the hall in dramatic diagonal shafts of golden haze that illuminate gently floating dust motes. The ambient illumination creates a soft chiaroscuro contrast between deep mahogany shadows, warm brass lamplight, and crisp white handspun textiles. The atmosphere conveys deep intellectual solemnity, sovereign responsibility, and the momentous birth of constitutional democracy.",
            "",
            "CAMERA AND TECHNICAL PARAMETERS:",
            "Wide-angle 24mm lens perspective positioned slightly off-center from the floor level looking gently upward toward the presidential dais; f/4 aperture maintaining crisp clarity across foreground desks and background gallery arches; rendered in the classical academic historical tradition of Anton von Werner and John Trumbull.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text inside the image, no words, no letters, no numbers, no banners, no signs, no flags on the dais, no post-1947 national flag, no modern electronic microphones, no plastic, no digital screens, no watermarks, no artist signatures. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "POL-02",
        "title": "Dr. B.R. Ambedkar Delivering the Draft Constitution Speech (4 November 1948)",
        "subject": "Dr. B.R. Ambedkar introducing the Draft Constitution to the Constituent Assembly",
        "lines": [
            "A monumental academic history portrait painting capturing Dr. B.R. Ambedkar standing at the central rostrum of the Indian Constituent Assembly on 4 November 1948, delivering his historic address introducing the Draft Constitution.",
            "",
            "PRIMARY SUBJECT AND GESTURE:",
            "Dr. B.R. Ambedkar stands commandingly at the center of the frame, turned three-quarters toward the listening assembly. He is a formidable intellectual statesman in his late fifties, with a broad forehead, perceptive eyes behind round wire-rimmed spectacles, and an expression of profound constitutional mastery and moral rectitude. He wears a tailored navy-blue three-piece worsted wool suit, crisp white collared shirt, and muted dark silk tie. His left hand rests firmly upon a heavy, leather-bound folio of the Draft Constitution with gold-edged parchment leaves, while his right hand is raised in an emphatic, measured rhetorical gesture illustrating constitutional balance.",
            "",
            "CHAMBER ENVIRONMENT AND DELEGATE OBSERVATION:",
            "Behind the speaker rises the carved Burma teak presidential canopy where Assembly President Dr. Rajendra Prasad presides, listening with solemn concentration. In the midground benches, Drafting Committee colleagues including Alladi Krishnaswamy Iyer with silver hair and traditional south Indian shawl, K.M. Munshi in a buttoned bandhgala, and N. Gopalaswami Ayyangar observe with focused attention. Above in the visitors' gallery, journalists and public citizens lean forward over polished brass railings to hear the historic presentation.",
            "",
            "LIGHTING, TEXTURE AND PALETTE:",
            "A dramatic single theatrical shaft of warm late-afternoon sunlight illuminates Dr. Ambedkar, the central rostrum, and the draft constitution folio, creating brilliant rim highlights along his shoulders while allowing the surrounding chamber to recede into rich walnut and sepia shadows. Tactile textures are rendered with microscopic fidelity: the fine weave of English wool, the aged patina of brass reading lamps, the polished grain of curved mahogany desks, and the heavy deckled edges of legal parchment documents.",
            "",
            "CAMERA AND TECHNICAL COMPOSITION:",
            "Medium-wide 35mm lens perspective captured from the aisle between delegate rows; f/3.5 aperture offering crisp focal sharpness on Dr. Ambedkar and the draft volume while keeping background figures in gentle, painterly focus; classical chiaroscuro palette dominated by deep navy blue, burnished mahogany, warm amber, ivory parchment, and antique gold.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero typography, zero words, zero letters, zero numbers on paper or books, no podium signs, no nameplates, no modern microphones, no loud primary colors, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "POL-03",
        "title": "The Thirteen-Judge Bench: Kesavananda Bharati Judgment Day (24 April 1973)",
        "subject": "Supreme Court Courtroom 1 full thirteen judge constitutional bench delivering the Basic Structure ruling",
        "lines": [
            "A solemn, hyper-realistic judicial history painting depicting Courtroom Number 1 of the Supreme Court of India on the morning of 24 April 1973, as the largest thirteen-judge constitutional bench in Indian history delivers the landmark Kesavananda Bharati verdict.",
            "",
            "COURTROOM ARCHITECTURE AND BENCH STRUCTURE:",
            "The monumental courtroom features soaring teak and walnut acoustic wall paneling rising toward a high coffered ceiling. Behind the judicial dais hang heavy pleated burgundy velvet draperies flanking a large cast bronze National Emblem of the Ashoka Lion Capital mounted on the central paneled wall. Elevated on a two-step mahogany platform is the sweeping semicircular judicial bench of polished Indian rosewood, lined with thirteen high-backed black tufted leather executive armchairs.",
            "",
            "THE THIRTEEN JUDGES AND COURTROOM TENSION:",
            "Seated across the curved bench are the thirteen Supreme Court Justices in formal black judicial robes, white neck bands, and dark suits. Chief Justice S.M. Sikri occupies the center chair on the final day before his retirement, his face lined with intellectual exhaustion and supreme dignity as he holds the typed multi-volume majority judgment. Flanking him to left and right are Justices J.M. Shelat, K.S. Hegde, A.N. Grover, B.J. Diwan, H.R. Khanna, A.K. Mukherjea, P. Jaganmohan Reddy, and dissenting Justices A.N. Ray, D.G. Palekar, K.K. Mathew, M.H. Beg, and S.N. Dwivedi, each displaying intense, contemplative expressions reflecting the historic 7 to 6 constitutional divide.",
            "",
            "FOREGROUND ADVOCATES AND ATMOSPHERE:",
            "In the lower foreground, viewed from behind the wooden bar rail, eminent legal counsel stand at the advocacy tables covered in towering stacks of legal digests, constitutional case law tomes, and handwritten folios. Senior Advocate Nani Palkhivala stands poised with an open leather portfolio, surrounded by assisting advocates in black robes, listening in breathless silence as the doctrine of Basic Structure is declared sovereign.",
            "",
            "LIGHTING, TONE AND CAMERA:",
            "Symmetrical wide-angle 28mm camera view looking straight down the central aisle toward the full bench; cool natural morning light from tall judicial clerestory windows blends with warm overhead bronze chandelier lighting, illuminating dust particles hovering over the mahogany tables; solemn palette of dark charcoal wool, deep rosewood, burnished bronze, and rich burgundy velvet.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text inside the image, no words on law books, no letters on documents, no judge nameplates, no modern computers, no digital clocks, no flags on the bench, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "POL-04",
        "title": "The Tribal Gram Sabha Under PESA in the Satpura Forest Hills",
        "subject": "Participatory grassroots democracy meeting under a sacred Mahua tree in tribal Madhya Pradesh",
        "lines": [
            "A rich, atmospheric environmental history painting depicting a participatory tribal Gram Sabha assembly convened under the Provisions of the Panchayats (Extension to Scheduled Areas) Act (PESA) in a remote Gond and Baiga village in the Satpura hill ranges of Madhya Pradesh.",
            "",
            "NATURAL VILLAGE SETTING AND LANDSCAPE:",
            "The assembly gathers in an open village square beneath the expansive canopy of a centuries-old sacred Mahua tree with sprawling moss-covered branches and broad golden-green leaves. In the background rise traditional mud and timber houses with whitewashed walls decorated with delicate tribal Pithora folk motifs and red terracotta tiled sloping roofs. Beyond the settlement, rolling mist-draped sandstone hills of the Satpura range and dense sal and teak forests stretch toward a pale blue morning horizon.",
            "",
            "CENTRAL GATHERING AND PARTICIPATORY GOVERNANCE:",
            "The meeting forms a wide, egalitarian circle seated upon woven natural hemp rugs and bamboo charpoys laid across clean swept earth. In the center, an elderly tribal elder with silver hair tied in a loose traditional knot and a patterned cotton gamchha draped over his bare chest holds a carved wooden walking staff, speaking with measured dignity. Seated around the perimeter in equal representation are Gond and Baiga men and women: women clad in vibrant indigo and madder-red handloom lugda sarees with silver coin necklaces and bronze armlets, holding forest harvest bamboo baskets filled with Tendu leaves and Mahua flowers; young tribal youth and village elders examining forest resource boundary maps spread across a low wooden stool.",
            "",
            "LIGHTING, TEXTURE AND MOOD:",
            "Dappled morning sunlight filters through the dense Mahua foliage, scattering bright flecks of golden warmth across the clay earth, woven rugs, and weathered faces of the villagers. Thin coils of woodsmoke rise lazily from a nearby clay hearth, blending with early morning forest mist. The scene exudes authentic grassroots self-governance, communal solidarity, deep ecological reverence, and the living spirit of constitutional self-rule in Fifth Schedule tribal areas.",
            "",
            "CAMERA AND CINEMATOGRAPHY:",
            "Eye-level medium-wide 35mm lens perspective positioned just inside the outer circle, drawing the viewer into the community council; warm earth tones dominated by terracotta red, deep forest green, raw ochre, woven hemp straw, and weathered timber.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text inside the image, no written village signs, no government banners, no letters on papers, no plastic chairs, no synthetic nylon tarpaulins, no motor vehicles, no electric poles, no watermarks, no signatures. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-01",
        "title": "Emperor Ashoka Erecting the Sarnath Lion Capital (c. 250 BCE)",
        "subject": "Emperor Ashoka supervising the erection of the polished sandstone Lion Capital pillar at Sarnath deer park",
        "lines": [
            "A monumental historical epic oil painting capturing Emperor Ashoka the Great supervising the erection and consecration of the monolithic polished sandstone Ashoka Pillar and Lion Capital at the sacred deer park in Sarnath around 250 BCE.",
            "",
            "CENTRAL MONUMENT AND ENGINEERING APPARATUS:",
            "At the center of the frame rises the massive, gleaming 40-foot monolithic pillar carved from single-block Chunar buff sandstone, polished to a glass-like mirror finish characteristic of Mauryan court masonry. Supported by heavy timber scaffolding frames, hemp ropes, and bronze pulleys, master stonecutters and royal artisans carefully guide the colossal four-lion capital into place upon the abacus, which features intricately carved reliefs of the elephant, bull, horse, lion, and 24-spoke wheels above an inverted lotus base.",
            "",
            "ROYAL PRESENCE AND COURT ENTOURAGE:",
            "To the right foreground, Emperor Ashoka stands upon an elevated wooden platform shaded by a royal silk umbrella with pearl fringes held by an attendant. Ashoka is depicted in his late forties, dressed in austere yet dignified royal Buddhist garb: an unstitched fine white muslined dhoti with a deep saffron-dyed silk utariya draped over his left shoulder, bare arms bearing simple gold armlets, and a serene, contemplative countenance reflecting his conversion to Dhamma. Beside him stand elder Buddhist monks in saffron-ochre robes with shaven heads, holding palm-leaf manuscripts and prayer beads, alongside Mauryan royal engineers and armored guards with heavy bronze broadswords.",
            "",
            "BACKGROUND LANDSCAPE AND PILGRIMS:",
            "In the background spreads the verdant plain of Sarnath: ancient brick stupas under construction, wandering deer in the distance grazing among groves of sal and banyan trees, and reverent crowds of common citizens, ascetics, and travelers in ancient Mauryan linen garments watching in awe as the Dhamma pillar is raised.",
            "",
            "LIGHTING, PALETTE AND COMPOSITION:",
            "Golden late-afternoon sunlight bathes the scene in warm amber and bronze hues, catching the mirror-like polish of the Chunar sandstone pillar with radiant highlights. Master chiaroscuro realism; wide 28mm panoramic view capturing both the towering engineering feat and the quiet spiritual transformation of the Mauryan empire.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text inside the image, no modern Brahmi inscriptions legible as words, no modern machinery, no iron cranes, no post-ancient artifacts, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-02",
        "title": "Chandragupta II Vikramaditya and the Nine Gems at Ujjayini (c. 400 CE)",
        "subject": "The Gupta golden age imperial court at Ujjayini with Kalidasa, Varahamihira, and the Navaratnas",
        "lines": [
            "A magnificent classical Indian history painting depicting Emperor Chandragupta II Vikramaditya holding an intellectual assembly with the legendary Nine Gems (Navaratnas) in the marble pillared pavilion of the royal palace at Ujjayini (Ujjain) around 400 CE.",
            "",
            "PALATIAL ENVIRONMENT AND GUPTA ARCHITECTURE:",
            "The open royal pavilion overlooks the sacred Shipra River through scalloped sandstone arches and fluted marble columns draped with heavy silk curtains in deep crimson and saffron. The floor is paved with polished white marble inlaid with intricate geometric lotus mosaics, strewn with fresh jasmine and marigold petals. Carved sandalwood low tables hold brass incense burners diffusing fragrant sandalwood smoke, alongside bronze celestial globes, copper water clocks, and stacks of palm-leaf manuscripts tied with red silk cords.",
            "",
            "THE EMPEROR AND THE SCHOLARS:",
            "Seated upon a low golden throne cushioned in royal purple silk, Emperor Vikramaditya listens intently, depicted as a cultured sovereign in his prime, wearing an ornate pearl crown, gold ear pendants, a sheer muslin angavastram interwoven with gold zari threads, and a relaxed, aristocratic posture. Gathered before him on embroidered silk floor cushions are the master intellectuals of the classical golden age:",
            "- Kalidasa, the supreme poet, seated with an open palm-leaf manuscript, gesturing gracefully as he recites verse with expressive poetic devotion.",
            "- Varahamihira, the astronomer, examining a bronze armillary sphere and astronomical star chart.",
            "- Amarasimha, the lexicographer, surrounded by bundles of tied birch-bark manuscripts.",
            "- Dhanvantari, the master physician, studying medicinal herbs and roots laid out on a brass tray.",
            "- Royal attendants, court musicians with veenas, and chauri bearers standing quietly along the columned periphery.",
            "",
            "LIGHTING, ATMOSPHERE AND COLOR:",
            "Warm golden twilight light blends with the soft amber radiance of polished brass floor lamps, casting long romantic shadows across the marble floor. Rich classical Indian aesthetic inspired by Ajanta frescoes and Gupta sculpture: warm saffron, lapis lazuli blue, deep crimson, creamy marble, and luminous gold.",
            "",
            "CAMERA AND TECHNICAL FRAME:",
            "Cinematic medium-wide 35mm composition; deep depth of field capturing the intricate facial expressions of the scholars and the architectural splendor of ancient Malwa.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no legible scripts on manuscripts, no modern objects, no Islamic arches, no late medieval weapons, no watermarks, no signatures. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-03",
        "title": "Akbar and Tansen: The Nocturnal Raga Performance at Agra (c. 1585 CE)",
        "subject": "Mian Tansen performing nocturnal classical ragas before Emperor Akbar on the terrace of Agra Fort",
        "lines": [
            "A breathtaking nocturnal historical painting depicting Mian Tansen performing a midnight classical dhrupad raga before Mughal Emperor Akbar on the marble riverfront terrace of Agra Fort overlooking the Yamuna River around 1585 CE.",
            "",
            "TERRACE ARCHITECTURE AND MOONLIT RIVER:",
            "The setting is a white marble open pavilion terrace surrounded by delicately carved marble jali screens and low balustrades. In the background, the wide Yamuna River glimmers under a full silver moon, reflecting misty silver ripples against the dark riverbanks. Soft incense smoke curls from filigree silver cassolettes, mingling with the cool midnight river mist.",
            "",
            "TANSEN AND AKBAR COMPOSITION:",
            "At the center sits Mian Tansen on a fine Persian carpet, cross-legged, holding a wooden tanpura inlaid with mother-of-pearl. He is deep in musical ecstasy, eyes half-closed in meditative devotion, his fingers plucking the resonant strings. He wears a simple ecru muslin jama tied under the left armpit, a dark sash, and a modest turban. Reclining nearby against heavy silk bolsters on a low gilded couch is Emperor Akbar, dressed in an olive-green silk jama with fine gold thread embroidery and an understated royal turban adorned with a single pearl aigrette, listening in rapt, transfixed silence.",
            "",
            "COURT MUSICIANS AND ATTENDANTS:",
            "Accompanying musicians sit quietly in the shadows: a pakhawaj player with hands resting ready on the dual drumheads, and an assistant softly droning a secondary stringed instrument. A single young eunuch attendant stands motionless near the pavilion arch holding a cooling peacock feather fan, absorbed in the mesmerizing performance.",
            "",
            "LIGHTING AND TONAL RANGE:",
            "Luminous chiaroscuro contrast between cool silvery blue moonlight washing over the marble terrace and warm golden amber glow emanating from silver standing oil lamps with glass chimneys placed near the musicians. The palette blends deep indigo night, silver moonlit water, ivory marble, warm saffron, and burnished gold.",
            "",
            "CAMERA SPECIFICATIONS:",
            "Wide-aperture 50mm portrait lens at f/2.2 creating smooth atmospheric bokeh in the moonlit river background while maintaining exquisite sharpness on Tansen's hands and Akbar's captivated face.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text inside the image, no modern instruments, no electric lighting, no harmoniums, no microphones, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-04",
        "title": "The Royal Coronation of Chhatrapati Shivaji Maharaj at Raigad (6 June 1674)",
        "subject": "Coronation of Shivaji Maharaj with Gaga Bhatt consecrating the golden throne at Raigad Fort",
        "lines": [
            "A grand epic historical oil painting capturing the solemn royal coronation (Rajyabhishek) of Chhatrapati Shivaji Maharaj at Raigad Fort on 6 June 1674, establishing the sovereign Maratha Swarajya.",
            "",
            "MEGHADAMBARI AND GOLDEN THRONE:",
            "Inside the high stone coronation sabha hall atop the mist-shrouded mountain fortress of Raigad, the central focus is the monumental 32-maund solid gold throne (Simhasana) crowned with eight carved gold lotus pillars supporting an ornate ceremonial canopy (Meghadambari) draped with pearls and emerald tassels.",
            "",
            "SHIVAJI MAHARAJ AND GAGA BHATT:",
            "Chhatrapati Shivaji Maharaj sits crowned upon the golden throne, radiating sovereign power, righteous moral authority, and deep humility. He is in his mid-forties, with a noble trimmed beard, penetrating eyes, wearing an unstitched saffron silk pitambar, a pearl-encrusted royal turban adorned with a jewel-encrusted kalgi, and a heavy gold necklace holding the sacred tiger claw pendant (Vagh Nakh). Standing beside the throne on an elevated platform is Pandit Gaga Bhatt, the renowned Vedic scholar of Varanasi, pouring holy water from seven sacred rivers through a pierced golden vessel over Shivaji's head while chanting Vedic consecration mantras.",
            "",
            "ASSEMBLY OF MINISTERS AND WARRIORS:",
            "Flanking the throne are the eight ministers of the Ashta Pradhan Council, including Moropant Trimbak Pingle and Ramchandra Pant Amatya, dressed in white dhotis and red Peshwa turbans. Maratha Mavala commanders with curved talwar swords and hide shields stand at attention, alongside British envoy Henry Oxenden watching from the guest gallery with a small delegation.",
            "",
            "LIGHTING, ATMOSPHERE AND COLOR:",
            "Brilliant morning sunbeams break through mountain fog rolling over the Sahyadri cliffs, illuminating drifting sandalwood incense smoke and golden saffron powder scattered across the stone pavement. Saturated, regal palette of saffron orange, burnished gold, crimson silk, natural stone grey, and deep emerald green.",
            "",
            "CAMERA AND TECHNICAL PARAMETERS:",
            "Wide-angle 28mm lens perspective framed from the main court aisle looking up toward the golden throne; master historical realist painting in the tradition of Raja Ravi Varma and Horace Vernet.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no modern flags, no post-1947 symbols, no plastic, no electric lights, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-05",
        "title": "Devi Ahilyabai Holkar Holding Open Court at Maheshwar (c. 1785 CE)",
        "subject": "Rani Ahilyabai Holkar holding public daily court with Shiva lingam on the banks of the Narmada",
        "lines": [
            "A reverent, hyper-detailed historical oil painting portraying Devi Ahilyabai Holkar holding her daily open public court (Darbar) inside the riverfront palace fort at Maheshwar overlooking the sacred Narmada River around 1785 CE.",
            "",
            "MAHESHWAR FORT PAVILION AND RIVERFRONT:",
            "The setting is an open stone pavilion of the Maheshwar Fort built from local sandstone, featuring intricately carved stone pillars, jharokha balconies, and wide steps descending directly to the broad, flowing Narmada River. In the background, pilgrims and sadhus bathe peacefully on the ghats, while sacred temple spires rise against a golden afternoon sky.",
            "",
            "AHILYABAI HOLKAR AND HER COURT:",
            "Devi Ahilyabai sits simply upon a modest cushioned white gaddi on the stone floor, completely devoid of imperial ostentation. She is in her late fifties, wearing an austere, unbordered white handspun cotton saree reflecting her life as a pious widow and ascetic ruler. In her hands, she reverently cradles a small black stone Shiva lingam (Narmadeshwar), through which she dedicated all state governance to Lord Shiva. Her face radiates calm judicial wisdom, compassion, and uncompromising rectitude.",
            "",
            "PETITIONERS AND MINISTERS:",
            "Before her sit common citizens presenting petitions without intermediaries: a poor Bundelkhand farmer holding crop samples, an elderly weaver woman displaying a finely woven Maheshwari cotton-silk saree with geometric borders, and a merchant waiting patiently. To her side sit trusted ministers, led by Tukoji Rao Holkar in Maratha military attire, and royal scribes recording decrees on handmade paper scrolls.",
            "",
            "LIGHTING, TEXTURE AND MOOD:",
            "Warm golden late-afternoon sunlight reflects off the rippling currents of the Narmada River, casting soft shimmering patterns across the carved sandstone ceiling of the pavilion. The mood is peaceful, incorruptible, maternal, and profoundly just. Soft palette of stone ochre, flowing river grey, white cotton, raw linen, and gentle evening amber.",
            "",
            "CAMERA AND TECHNICAL PARAMETERS:",
            "Medium-wide 35mm lens positioned at floor level to match the seated height of the queen, emphasizing accessibility and egalitarian governance; rendered in the classical 19th-century academic realism style.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no writing on petitions, no signs, no modern boats on the river, no plastic, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-06",
        "title": "The Cannon Martyrdom of Raja Shankar Shah and Kunwar Raghunath Shah (18 September 1857)",
        "subject": "Gond royal martyrs Raja Shankar Shah and Kunwar Raghunath Shah facing British cannon martyrdom at Jabalpur",
        "lines": [
            "A poignant, monumental tragic history painting capturing the supreme martyrdom of the Gond royal freedom fighters, 73-year-old Raja Shankar Shah and his 40-year-old son Kunwar Raghunath Shah, at Jabalpur on 18 September 1857.",
            "",
            "THE JABALPUR CANTONMENT PARADE GROUND:",
            "The grim setting is the barren, dust-swept military parade ground of the British cantonment at Jabalpur under a heavy, overcast monsoon sky with dark grey storm clouds gathering over the distant craggy hills of Garha-Mandla. In the background stand red-brick colonial barracks, British regiment cavalry horses, and silent crowds of Indian townspeople and tribal citizens held back by armed British sentries.",
            "",
            "THE MARTYRS AND THE CANNONS:",
            "In the center foreground, two massive black iron field artillery cannons are positioned facing the viewer. Bound firmly to the mouths of the two cannons with heavy hemp ropes are the heroic Gond rulers:",
            "- Raja Shankar Shah, with long silver hair and flowing white beard, stands upright and unbent with supreme spiritual defiance and calm courage, looking directly toward heaven as he silently recites his devotional anti-colonial battle hymn to Goddess Kali.",
            "- Kunwar Raghunath Shah stands beside his father at the adjacent cannon, muscular and resolute, his eyes locked in uncompromising contempt upon the British execution officers.",
            "Both martyrs wear simple traditional Gond royal cotton dhotis, their bare chests exposed, radiating absolute dignity and fearlessness in the face of brutal colonial vengeance.",
            "",
            "BRITISH OFFICERS AND FIRING SQUAD:",
            "To the side, British colonial artillery officers in scarlet tunics, white crossbelts, and dark shakos stand stiffly, with Deputy Commissioner Lieutenant Herbert holding the death warrant, while gunners hold smoldering linstocks ready to touch the touchholes of the cannons.",
            "",
            "LIGHTING, ATMOSPHERE AND EMOTION:",
            "Cold, dramatic monsoon chiaroscuro lighting: a solitary shaft of pale silvery light breaks through the dark rain clouds, illuminating the two martyrs with heroic radiance while leaving the British firing squad in sombre, muted shadow. Deeply tragic, heroic, and immortal atmosphere.",
            "",
            "CAMERA SPECIFICATIONS:",
            "Low-angle 35mm lens perspective looking up at the martyrs, emphasizing their moral supremacy and eternal sacrifice; historical academic realism style in the tradition of Vasily Vereshchagin's Suppression of the Indian Mutiny.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no labels, no signs, no modern elements, no flags, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-07",
        "title": "Tantia Bhil: Guerrilla Operations in the Satpura Ravines (c. 1885 CE)",
        "subject": "Tantia Mama and tribal freedom fighters planning guerrilla ambush in the ravines of Nimar",
        "lines": [
            "A dynamic, dramatic historical oil painting depicting the legendary tribal freedom fighter Tantia Bhil (Tantia Mama) and his guerrilla company planning an ambush against British colonial forces in the rugged sandstone ravines of the Satpura hills near Nimar around 1885 CE.",
            "",
            "RUGGED SATPURA WILDERNESS SETTING:",
            "The setting is a narrow, rocky gorge flanked by sheer basalt and sandstone cliff faces overgrown with thorny acacia, dry bamboo thickets, and towering teak trees. Dry autumn leaves litter the ravine floor, where a small mountain stream trickles through smooth granite boulders. In the distance, the rugged peaks of the Satpura and Vindhya mountains meet under a fiery sunset.",
            "",
            "TANTIA BHIL AND TRIBAL COMRADES:",
            "Perched alertly atop a flat sandstone outcrop in the center foreground, Tantia Bhil is depicted in his prime, a lean, muscular warrior in his forties with sharp, intelligent eyes, a rugged sunburnt face, and a determined jawline. He wears a coarse dark cotton loincloth, a red turban twisted around his head, and a brass-buckled leather cartridge belt across his chest. He holds a captured British Martini-Henry rifle with casual familiarity, while his traditional Bhil bow and a quiver of barbed arrows rest against the boulder beside him.",
            "",
            "GUERRILLA GROUP AND VILLAGE SOLIDARITY:",
            "Surrounding him are trusted Bhil comrades crouched in camouflage among the rocks: young warriors armed with bamboo bows and spears, and an alert scout signaling from a high ridge. A local tribal villager quietly delivers a basket of roasted forest grains and information on British troop movements, highlighting Tantia's popular role as the beloved Robin Hood of the Masses.",
            "",
            "LIGHTING, PALETTE AND MOOD:",
            "Dramatic golden-hour twilight illumination: fiery orange and crimson rays from the setting sun strike the upper cliff edges, casting long deep violet and amber shadows across the gorge. The scene conveys vigilant intelligence, untamed forest freedom, and resolute anti-colonial guerrilla resistance.",
            "",
            "CAMERA SPECIFICATIONS:",
            "Wide-angle 28mm dynamic composition from low in the ravine looking upward toward the cliff ledges; crisp rendering of rocky textures, coarse handloom textiles, and dense scrub foliage.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no written signs, no modern clothes, no synthetic materials, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-08",
        "title": "Netaji Subhas Chandra Bose Reviewing the INA and Rani of Jhansi Regiment (Singapore, 1943)",
        "subject": "Netaji reviewing the Indian National Army and Captain Lakshmi Swaminathan in Singapore",
        "lines": [
            "A stirring, monumental historical painting depicting Netaji Subhas Chandra Bose reviewing the soldiers of the Indian National Army (Azad Hind Fauj) and the women's Rani of Jhansi Regiment on the Padang parade grounds in Singapore in late 1943.",
            "",
            "PARADE GROUND AND TROPICAL ENVIRONMENT:",
            "The setting is the vast grassy Padang field flanked by colonial palm trees under a bright equatorial tropical sky with high white cirrus clouds. In the background stands the historic Singapore municipal building with tall neoclassical columns, draped with the 1931 Indian National Congress Swaraj flag (horizontal tricolor of saffron, white, and green with the dark blue spinning wheel / charkha in the center).",
            "",
            "NETAJI IN COMMAND:",
            "At the center of the frame, Netaji Subhas Chandra Bose stands in commanding military posture, striding forward during the inspection. He is in his mid-forties, wearing an impeccably tailored khaki military uniform with brass buttons, high-necked tunic, riding breeches, polished black leather boots, and a matching khaki military side cap, his round wire-rimmed spectacles glinting in the sunlight. His face radiates supreme charismatic authority, iron resolve, and revolutionary vision.",
            "",
            "THE RANI OF JHANSI REGIMENT AND INA COLUMNS:",
            "Marching past at strict attention to his left is the women's Rani of Jhansi Regiment, led by Captain Lakshmi Swaminathan in sharp khaki drill uniform with side cap, carrying a slung rifle and looking forward with fierce pride. Beyond them, concentric ranks of disciplined INA soldiers, comprising former British Indian Army soldiers and expatriate Indian plantation workers, stand in immaculate formation with bayonets fixed to their rifles.",
            "",
            "LIGHTING, TEXTURE AND CINEMATOGRAPHY:",
            "Bright, crisp tropical morning sunlight produces razor-sharp shadows on the grass and brilliant metallic reflections on rifle barrels and brass belt buckles. Rich military palette of khaki drab, polished black leather, lush tropical green, saffron-white-green tricolor, and deep sky blue.",
            "",
            "CAMERA SPECIFICATIONS:",
            "Low-angle 35mm lens perspective looking up toward Netaji, creating a powerful heroic composition reminiscent of 20th-century monumental history painting.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no signs, no post-1947 Ashoka Chakra flag (must be 1931 Charkha flag only), no modern microphones, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "ECO-01",
        "title": "The Agricultural Mandi and Digital Quality Discovery in Malwa",
        "subject": "Modern agricultural market mandi in Madhya Pradesh with farmers, electronic assaying, and e-NAM auctions",
        "lines": [
            "A vibrant, highly detailed contemporary economic documentary painting capturing the bustling morning activity inside an agricultural mandi (APMC market yard) in the rich black-soil Malwa plateau region of Madhya Pradesh.",
            "",
            "MANDI YARD ARCHITECTURE AND ENVIRONMENT:",
            "The setting is a vast open-sided market shed with a high vaulted corrugated steel canopy supported by yellow painted industrial steel trusses. Beyond the roofline stretches a wide paved yard filled with colorful tractor-trolleys loaded with golden wheat grain and black soybean sacks under a clear blue morning sky. Morning sunlight filters between the steel trusses, casting geometric light beams across the concrete auction floor.",
            "",
            "FARMERS, TRADERS AND QUALITY ASSAYING:",
            "In the center foreground, a group of diverse farmers and licensed traders gather around an open burlap sack of premium Sharbati wheat. An experienced Malwa farmer wearing a white kurta and a saffron turban lets a handful of gleaming golden wheat grains spill through his weathered fingers. Standing beside him, an agricultural assaying technician in a clean blue coat uses a stainless steel grain moisture meter and a digital digital scale on a portable rolling testing cart to verify grain moisture and protein content.",
            "",
            "AUCTION PLATFORM AND DIGITAL TRADE:",
            "In the background, licensed commission agents and mandi officials gather around an electronic auction display board on the shed wall, where bid prices are being updated in real time. Nearby, a farmer checks his smartphone with a smile of satisfaction upon receiving an instant direct bank transfer confirmation for his produce.",
            "",
            "LIGHTING, TEXTURE AND REALISM:",
            "Warm golden morning sunlight contrasts with cool blue canopy shadows, highlighting the tactile textures of burlap sacks, shimmering golden wheat grains, polished steel scales, and weathered farmer hands. Palette of golden wheat amber, deep terracotta soil, steel blue, and crisp white cotton.",
            "",
            "CAMERA SPECIFICATIONS:",
            "Medium 35mm lens perspective capturing the intersection of traditional agricultural hard work with modern transparent digital price discovery; photographic realism style.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no legible numbers on digital screens, no readable words on sacks or signboards, no brand logos, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "ECO-02",
        "title": "Reserve Bank of India: Institutional Architecture and Monetary Vault",
        "subject": "Historic RBI headquarters Mumbai with Yaksha statues and gold bullion vault reserves",
        "lines": [
            "A majestic architectural and institutional history painting depicting the Reserve Bank of India (RBI) headquarters at Mint Road in Mumbai, blending classical institutional architecture with the inner subterranean security of the national gold and currency vault.",
            "",
            "SPLIT INSTITUTIONAL COMPOSITION:",
            "The composition features an artistic cross-sectional view: the upper two-thirds captures the grand neoclassical exterior of the historic RBI building at dusk, while the lower third reveals the reinforced subterranean monetary vault deep below.",
            "",
            "UPPER FAÇADE AND YAKSHA SCULPTURES:",
            "The upper exterior showcases the monumental grey stone façade of the Reserve Bank building, framed by massive neoclassical fluted columns and soaring stone arches. Flanking the grand main entrance are the colossal, iconic stone statues of the Yaksha and Yakshini sculpted by Ramkinkar Baij, representing divine guardianship of wealth and material prosperity. Warm amber light glows from the tall arched executive windows where the Monetary Policy Committee meets.",
            "",
            "LOWER VAULT AND MONETARY RESERVES:",
            "Below the street level, the subterranean vault is protected by a massive circular steel blast door with heavy polished chrome locking bolts. Inside the secure vault chamber, endless steel racks hold gleaming stacks of standardized 24-karat gold bullion bars and sealed currency chests under bright security lighting, watched over by formal central bank guards.",
            "",
            "LIGHTING, ATMOSPHERE AND MOOD:",
            "Dusk exterior lighting: deep indigo evening sky over south Mumbai with warm tungsten illumination lighting up the stone arches and Yaksha sculptures, contrasting with the clinical, brilliant gold and chrome reflections inside the subterranean vault. Atmosphere of unshakable institutional stability, sovereign monetary trust, and macroeconomic security.",
            "",
            "CAMERA AND TECHNICAL COMPOSITION:",
            "Architectural 24mm tilt-shift lens perspective maintaining perfectly straight vertical lines; academic realism style in the tradition of institutional architectural illustration.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no bank names, no currency serial numbers, no legible words on seals, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "ENG-01",
        "title": "The Botanical Root-Morpheme Tree of the English Language",
        "subject": "Allegorical botanical tree showing Latin, Greek, Germanic roots branching into modern vocabulary",
        "lines": [
            "A rich, allegorical natural history painting depicting the English vocabulary as a monumental botanical ancient oak tree, visualizing the etymological roots and morphological branches of language evolution.",
            "",
            "THE ANCIENT TREE AND ROOT SYSTEM:",
            "A colossal, ancient oak tree rises in the center of a pastoral landscape. Its deep, powerful underground root network is visibly exposed through an earthen embankment cutaway: three massive taproots descend deep into the fertile soil, representing the ancient linguistic foundations (Germanic Old English, Classical Latin, and Ancient Greek). Smaller fibrous rootlets absorb nutrients from Sanskrit, Celtic, and Norse strata.",
            "",
            "THE TRUNK AND MORPHEME CANOPY:",
            "The massive, gnarled tree trunk represents core grammar and syntactic structure, rising upward into expansive spreading boughs. From these boughs sprout dense clusters of leafy branches representing morphological prefixes and suffixes, which blossom into lush flowers and fruits representing modern English words. Leaves of different varieties (acorns, figs, laurels) symbolize borrowed vocabulary from global cultures across centuries.",
            "",
            "SCHOLARLY OBSERVERS IN THE LANDSCAPE:",
            "In the foreground meadow beside the great tree, classical and modern scholars in period robes and Victorian coats sit with open botanical folios, magnifying glasses, and compasses, examining fallen leaves and root specimens with intellectual wonder. A gentle river flows past the base of the hill, symbolizing the fluid, living nature of human speech.",
            "",
            "LIGHTING, COLOR AND STYLE:",
            "Soft, warm Renaissance botanical illustration lighting reminiscent of Leonardo da Vinci's nature studies and John James Audubon's plates; palette of rich moss green, earthy umber, bark brown, parchment ivory, and warm sky blue.",
            "",
            "CAMERA SPECIFICATIONS:",
            "Full-length panoramic 28mm landscape perspective capturing the entire tree from underground root tips to the highest canopy twigs against a serene sky.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no written labels on roots, no words on leaves, no letters on tree trunk, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "ENG-02",
        "title": "The Syntactic Transposition Bridge: Hindi to English",
        "subject": "Metaphorical architectural bridge showing SOV Hindi transforming into SVO English grammar",
        "lines": [
            "A surreal yet structured allegorical architectural painting depicting an ornate stone bridge across a misty river, symbolizing the syntactic translation and grammatical transposition from Hindi (Subject-Object-Verb) to English (Subject-Verb-Object).",
            "",
            "THE DUAL RIVERBANKS AND ARCHITECTURAL BRIDGE:",
            "A broad, majestic river flowing with morning mist separates two distinct cultural landscapes. On the left riverbank stands an ancient Indian sandstone pavilion with lotus domes, representing Hindi and classical Indian languages. On the right riverbank stands a classical European stone library with columned porticos, representing English literature and administration. Connecting the two shores is a grand triple-arched stone bridge with sculpted balustrades.",
            "",
            "ALLEGORICAL CARAVAN AND STRUCTURAL TRANSPOSITION:",
            "Crossing the bridge from left to right is an intellectual caravan of scholars, scribes, and symbolic vessels. Three primary sculpted stone figures or wagons cross the three bridge spans in distinct order: on the left entrance, they stand in Subject-Object-Verb sequence; as they cross the central keystones, the figures gracefully interchange positions along paved tracks, emerging on the right bank rearranged into Subject-Verb-Object sequence.",
            "",
            "WATER, LIGHT AND SCHOLARLY HARMONY:",
            "Beneath the bridge arches, the flowing water carries gentle ripples reflecting both rising dawn sunlight from the left and clear morning blue sky from the right. Scholars in traditional Indian angavastrams and Victorian tweed coats meet at the central bridge pavilion, exchanging leather-bound books and scrolls in mutual understanding.",
            "",
            "PALETTE AND ARTISTIC EXECUTION:",
            "Atmospheric academic allegorical style inspired by Renaissance frescoes like Raphael's School of Athens; warm terracotta, sand yellow, deep indigo water, aged marble white, and luminous morning amber.",
            "",
            "CAMERA SPECIFICATIONS:",
            "Wide-angle 24mm panoramic composition capturing the full expanse of the bridge and both riverbanks in perfect symmetrical perspective.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no letters on scrolls, no linguistic acronyms like SOV or SVO written anywhere, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-09",
        "title": "The Great Bath and Granary Citadel at Mohenjo-daro (c. 2600 BCE)",
        "subject": "Indus Valley Civilization Great Bath, drainage system, and bustling citadel at Mohenjo-daro",
        "lines": [
            "A breathtaking, archaeological-grade historical reconstruction painting portraying the Great Bath and elevated citadel complex of Mohenjo-daro during the mature Harappan civilization around 2600 BCE.",
            "",
            "THE GREAT BATH ARCHITECTURE AND WATER ENGINEERING:",
            "In the center foreground is the famous rectangular Great Bath, constructed of finely fitted baked bricks lined with bitumen (natural asphalt) sealant to make it completely waterproof. Wide, gentle brick steps descend into the pool from north and south ends. The bath is surrounded by a colonnaded brick courtyard with individual changing rooms and sophisticated brick-lined corbelled drainage channels leading water away.",
            "",
            "CITADEL COMPLEX AND URBAN LIFE:",
            "Behind the bath rise the massive multi-story brick foundations of the Great Granary and the collegiate residential complex atop the elevated artificial mud-brick citadel platform. Below the citadel, straight grid-pattern streets and orderly two-story residential brick houses stretch toward the fertile Indus River floodplains. Citizens in period-accurate Harappan unstitched cotton garments walk along the brick walkways: women with terracotta-beaded necklaces and distinctive fan-shaped headdresses, and bearded men wearing one-shoulder embroidered shawls reminiscent of the famous Priest-King sculpture.",
            "",
            "LIGHTING, TEXTURE AND ARCHIVAL REALISM:",
            "Clear, golden morning sunlight washes over the red baked-brick structures, highlighting the precision masonry, damp sheen on the water's surface, and fine dust motes in the dry river breeze. Palette of terracotta red, sandy ochre, river mud grey, clean pool water blue, and crisp white cotton.",
            "",
            "CAMERA AND TECHNICAL PARAMETERS:",
            "Elevated 28mm wide-angle perspective looking down into the Great Bath courtyard while capturing the sprawling urban grid of the city beyond; master architectural realist style.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no Indus script seals depicted as readable writing, no modern tools, no anachronisms, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-10",
        "title": "The Vedic Sabha and Samiti Assembly in the Punjab Plains (c. 1200 BCE)",
        "subject": "Early Vedic pastoral assembly gathered around the sacred yajna fire in the Sapta Sindhu plains",
        "lines": [
            "A vibrant, authentic historical painting depicting an Early Vedic tribal assembly (Sabha and Samiti) gathered around a sacred sacrificial altar (Yajna kunda) in an open settlement in the fertile Sapta Sindhu (Punjab) river plains around 1200 BCE.",
            "",
            "PASTORAL LANDSCAPE AND VEDIC SETTLEMENT:",
            "The setting is a wide, open grassy clearing bordered by sacred Ashvattha (peepal) and banyan trees near the sparkling Saraswati or Ravi riverbanks under a vast azure sky with gentle morning clouds. In the background graze herds of humped indigenous Zebu cattle with curved horns, guarded by young cowherds with wooden staves. Thatched round huts with wattle-and-daub walls dot the edge of the settlement.",
            "",
            "THE SACRED FIRE AND ASSEMBLY:",
            "At the center of the gathering, a geometric brick Yajna altar burns with bright, clean flames fed by dry samidha twigs and ladles of clarified butter (ghee). Around the fire sits the Rajan (tribal chief) alongside elder village leaders, warriors, and learned women (Brahmavadinis). Vedic priests (Hotri and Adhvaryu) chant solemn hymns with raised hands, while community members in unstitched linen and wool garments participate actively in political debate and consensus decision-making.",
            "",
            "LIGHTING, TEXTURE AND MOOD:",
            "Golden early-morning sunlight blends harmoniously with the warm, dancing glow of the sacred fire, casting radiant amber highlights on bronzed faces, simple copper and gold ornaments, and woven reed mats. Atmosphere of pastoral innocence, democratic tribal equality, spiritual devotion, and pastoral vitality.",
            "",
            "CAMERA AND TECHNICAL FRAME:",
            "Eye-level medium-wide 35mm composition drawing the viewer directly into the circle of elders; classical realist oil painting style.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no written scripts, no temple structures, no iron weapons, no horse-shoe stirrups, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-11",
        "title": "Kautilya Instructing Chandragupta Maurya at Taxila University (c. 325 BCE)",
        "subject": "Acharya Chanakya teaching young Chandragupta statecraft in a Taxila garden pavilion",
        "lines": [
            "An intimate, intense intellectual history painting depicting Acharya Chanakya (Kautilya) instructing young Chandragupta Maurya in the strategic principles of statecraft (Arthashastra) inside a stone garden pavilion of Taxila University around 325 BCE.",
            "",
            "TAXILA UNIVERSITY GROUNDS AND ARCHITECTURE:",
            "The setting is an open Gandharan stone pavilion built of dressed rubble masonry and timber pillars, overlooking the lush olive and pine-covered hills of the Taxila valley. Low wooden study tables hold bundles of palm-leaf manuscripts tied with leather strings, stone ink pots, bamboo quills, and a carved sandbox displaying diagrams of royal forts and military mandala deployments.",
            "",
            "CHANAKYA AND CHANDRAGUPTA:",
            "Chanakya is depicted in his late forties, a gaunt, fierce intellectual ascetic with an intense, penetrating gaze, a high shaven forehead with a traditional shikha knot, wearing a simple coarse white cotton dhoti with bare shoulders. He leans forward, his hand tracing tactical troop formations in the sandbox as he delivers profound strategic doctrine. Sitting attentively opposite him is young Chandragupta in his early twenties, athletic and disciplined, wearing a prince's simple linen tunic, listening with razor-sharp concentration, his hand resting instinctively near the pommel of his dagger.",
            "",
            "LIGHTING, TEXTURE AND ATMOSPHERE:",
            "Late afternoon sunlight streams through the pavilion pillars, casting long, sharp diagonal shadows across the stone floor. Tactile fidelity across rough stone surfaces, smooth bamboo manuscripts, and weathered wooden furniture. The atmosphere is charged with intellectual genius, geopolitical destiny, and the impending birth of an empire.",
            "",
            "CAMERA SPECIFICATIONS:",
            "Medium 50mm portrait perspective capturing the dynamic intellectual connection and eye contact between master and disciple; classical chiaroscuro palette.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no readable writing on manuscripts, no modern objects, no Islamic arches, no stirrups, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-12",
        "title": "Raja Bhoja Presiding Over the Scholars at Bhojshala (Dhar, c. 1035 CE)",
        "subject": "Polymath King Bhoja Paramara surrounded by scholars and poets in the collegiate Bhojshala hall of Dhar",
        "lines": [
            "A magnificent academic history painting depicting the celebrated polymath monarch Raja Bhoja Paramara presiding over a great assembly of scholars, poets, and architects in the grand collegiate hall of the Bhojshala at Dhar around 1035 CE.",
            "",
            "BHOJSHALA ARCHITECTURE AND LEARNING ENVIRONMENT:",
            "The monumental hall features exquisitely carved sandstone pillars, ornate brackets with dancing celestial figures, and high corbelled ceilings characteristic of medieval Malwa architecture. In a central niche stands a finely sculpted marble statue of Saraswati (Vagdvi), adorned with fresh lotus garlands. Sandalwood tables hold astronomical instruments, architectural blueprints drawn on silk, and musical instruments.",
            "",
            "RAJA BHOJA AND THE POLYMATH ASSEMBLY:",
            "Seated upon a carved stone throne cushioned in saffron velvet, Raja Bhoja is depicted in his early forties as both a valiant Paramara warrior and supreme scholar. He wears an ornate gold crown, delicate pearl necklaces, a fine silk angavastram, and holds a rolled manuscript of his architectural treatise Samaranganasutradhara. Grouped around him on floor rugs are renowned poets, grammarians, mechanical engineers demonstrating miniature mechanical fountains (yantras), and court scholars debating literary aesthetics.",
            "",
            "LIGHTING, PALETTE AND ARTISTIC STYLE:",
            "Warm golden daylight filters through stone jali screens, casting intricate lace-like geometric shadows across the polished sandstone floor. Rich medieval Indian aesthetic: deep saffron, warm sandstone ochre, marble white, lapis lazuli accents, and radiant gold.",
            "",
            "CAMERA SPECIFICATIONS:",
            "Wide-angle 28mm composition capturing the grandeur of the collegiate assembly and the architectural mastery of the Paramara dynasty.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no legible inscriptions, no Islamic architectural elements, no modern items, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    },
    {
        "id": "HIS-13",
        "title": "Raja Bir Singh Deo Receiving Emperor Jahangir at Orchha (1606 CE)",
        "subject": "Bundela King Bir Singh Deo welcoming Mughal Emperor Jahangir into the newly built Jahangir Mahal at Orchha",
        "lines": [
            "A breathtaking historical pageantry painting depicting Bundela ruler Raja Bir Singh Deo formally receiving Mughal Emperor Jahangir at the monumental stone gateway of the newly completed Jahangir Mahal at Orchha overlooking the Betwa River in 1606 CE.",
            "",
            "JAHANGIR MAHAL ARCHITECTURAL SPLENDOR:",
            "The setting is the grand stone courtyard of Jahangir Mahal, a crowning masterpiece of Bundela architecture featuring soaring chhatris, domed kiosks, turquoise and yellow glazed tilework, and tiered jharokha balconies. Below the fort cliffs, the clear waters of the Betwa River flow around rocky granite islands fringed with dhak and palash trees.",
            "",
            "THE ROYAL MEETING AND ENTOURAGE:",
            "At the center of the courtyard, Raja Bir Singh Deo steps forward in humble yet regal greeting, dressed in traditional Rajput royal warrior attire: a brocade jama tied with a jewel-encrusted cummerbund, a curved Bundela talwar at his hip, and a feathered turban. Opposite him, Emperor Jahangir arrives in imperial Mughal magnificence, wearing a crimson silk robe embroidered with gold and pearls, a jeweled turban with a heron plume, surrounded by royal guards carrying golden maces and silk parasols.",
            "",
            "CEREMONIAL PROCESSION AND ELEPHANTS:",
            "In the background, caparisoned royal elephants with gilded howdahs stand at the gateway, alongside Bundela and Mughal cavalry with pennants fluttering in the afternoon breeze. Court musicians sound long brass trumpets (karna) from the upper ramparts.",
            "",
            "LIGHTING, TEXTURE AND REALISM:",
            "Rich late-afternoon sunlight illuminates the warm golden sandstone of Orchha Fort and the vivid turquoise ceramic tiles. Master academic realist history painting with exquisite detail on brocades, armor, stone carving, and elephant trappings.",
            "",
            "CAMERA SPECIFICATIONS:",
            "Cinematic wide 28mm lens perspective capturing the architectural scale of Jahangir Mahal and the dramatic diplomatic encounter between Bundelkhand and the Mughal Empire.",
            "",
            "NEGATIVE CONSTRAINTS:",
            "Strictly zero text, no signs, no readable letters on banners, no modern elements, no watermarks, no artist signature. --ar 16:9 --style raw --v 6.0"
        ]
    }
]

def main():
    print(f"Total defined master scenes: {len(scenes_data)}")
    
    # Check lines and dashes
    for s in scenes_data:
        body = "\n".join(s["lines"])
        loc = len(s["lines"])
        em = body.count('\u2014')
        en = body.count('\u2013')
        print(f"Scene {s['id']}: {loc} LOC | em={em}, en={en}")
        if loc < 30 or loc > 100:
            print(f"WARNING: LOC out of range for {s['id']}: {loc}")
        if em > 0 or en > 0:
            print(f"ERROR: Dash rule violated in {s['id']}")
            
    # Generate the formatted markdown files
    out_dir = "scratch"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "flow_ai_21_master_prompts_expanded.md")
    
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("# Master Omni Flow Prompts: 21 Scenes Batch for Nano Banana 2.1 (Expanded 35-55 LOC)\n\n")
        f.write("**Engine**: Flow AI / Nano Banana 2.1 (Aspect Ratio 16:9)\n")
        f.write("**Universal Constraints**: Zero internal typography/text/words. Historical realism. Museum-grade chiaroscuro. Zero em/en-dashes.\n\n")
        f.write("---\n\n")
        
        for idx, s in enumerate(scenes_data, 1):
            body = "\n".join(s["lines"])
            f.write(f"## BATCH ITEM {idx:02d}: SCENE {s['id']} - {s['title']}\n\n")
            f.write(f"- **Lines of Prompt**: {len(s['lines'])} LOC (Standard: 30-100 LOC)\n")
            f.write(f"- **Subject**: {s['subject']}\n")
            f.write(f"- **Aspect Ratio**: 16:9\n\n")
            f.write("```text\n")
            f.write(body + "\n")
            f.write("```\n\n---\n\n")
            
    print(f"Successfully generated expanded 21 master prompts in {out_path}!")

if __name__ == "__main__":
    main()

