# Visual Asset Master Specification
## GSD / SpecKit Discipline - Chapter 01 Primary, Chapters 02-03 Secondary

> **Purpose:** Before any image, SVG, SmartArt, flowchart, or diagram is created
> or regenerated, it must appear in this spec with its one-sentence message, its
> permitted form number (from TEACHING-SYSTEM §5), its chapter anchor, and its
> "doctrinal payload" - the rule or fact it carries. This prevents duplication,
> prevents gallery-dumping, and ensures every visual earns its place.

> **Zero-dash rule applies.** No em-dashes or en-dashes anywhere in captions,
> alt text, SVG labels, or aria-labels. Use hyphens, colons, or parentheses.

---

## PART I: AUDIT OF CHAPTER 01 - WHAT EXISTS vs. WHAT THE BLUEPRINT DEMANDS

### 1A. Scenes (scene plates - `scenes.html`)

| ID | File | Caption | what band | Status | Gap |
|---|---|---|---|---|---|
| 01-I1 | `01-i1-buxar.webp` | Buxar, 1764 | EMPTY | exists, incomplete | Caption fact missing |
| 01-I2 | `01-i2-revolt-1857.webp` | The Revolt, 1857 | has fact | complete | none |
| 01-I3 | `01-i3-jallianwala.webp` | Jallianwala Bagh, 1919 | has fact | complete | none |
| 01-I4 | `01-i4-round-table.webp` | Round Table, 1931 | EMPTY | incomplete | Caption fact missing |
| 01-I5 | `01-i5-partition-bengal.webp` | Partition of Bengal, 1905 | has fact | complete | none |
| 01-I6 | `01-i6-simon-boycott.webp` | Simon Commission, 1928 | EMPTY | incomplete | Caption fact missing |
| 01-I7 | `01-i7-poona-pact.webp` | Poona Pact, 1932 | has fact | complete | none |
| 01-I8 | `01-i8-jabalpur-flag.webp` | Flag Satyagraha, Jabalpur, 1923 | EMPTY | incomplete | Caption fact missing |
| 01-I9 | `01-i9-treaty-allahabad.webp` | Treaty of Allahabad, 1765 | EMPTY | incomplete | Caption fact missing |
| 01-I10 | `01-i10-simla-deputation.webp` | Simla Deputation, 1906 | EMPTY | incomplete | Caption fact missing |
| 01-I11 | `01-i11-cossijurah.webp` | Cossijurah, 1779 | EMPTY | incomplete | Caption fact missing |

**Immediate fix for empty captions (no image regeneration needed):**

| ID | what band text to insert in scenes.html |
|---|---|
| 01-I1 | 1764: Buxar ends Mughal-Nawab alliance; the Company takes the diwani (revenue rights) but leaves nizamat (civil justice) with the Nawab - the bifurcation the Regulating Act 1773 tries to close |
| 01-I4 | 1931: Gandhi attends as the Congress's sole representative; the conference fails to agree on minority electorates - the impasse that leads to the Communal Award 1932 |
| 01-I6 | 1928: An all-white commission arrives to review the Montagu-Chelmsford reforms; the boycott unites all parties behind the demand for self-determination |
| 01-I8 | 1923: Nationalists challenge the colonial prohibition on flying the Congress flag over public buildings in Jabalpur; Central Provinces becomes a primary theatre of civil disobedience in what will later become Madhya Pradesh |
| 01-I9 | 12 August 1765: Emperor Shah Alam II grants the diwani of Bengal, Bihar and Orissa to the East India Company; the Company gains revenue rights over 40 million people - the transaction the Regulating Act 1773 is written to manage |
| 01-I10 | 1 October 1906: The Muslim League's first formal demand to Viceroy Minto - separate electorates for Muslims in the reformed councils; Minto's sympathetic reply confirms the concession, enshrined in the Morley-Minto Reforms 1909 |
| 01-I11 | 1779: Hastings defies the Supreme Court's writ in the Cossijurah case, asserting the Court has no jurisdiction outside Calcutta; the constitutional collision is the direct cause of the Declaratory Act 1781, which limits the Court's jurisdiction |

### 1B. Figures (SVG diagrams in `01-historical-background.html`)

Per blueprint Section 4, 11 figures are specified. Current audit:

| # | id | Form (TEACHING-SYSTEM S5) | Message | Priority fix |
|---|---|---|---|---|
| 1.1 | ch01-machine | 5 - Authority chart | London decided, India executed, 6-9 month lag | verify arrows and lag label |
| 1.2 | ch01-1773 | 2 - Process flow | One office, one council, one court: two built-in collisions | verify decision diamond |
| 1.3 | ch01-charter | 4 - Timeline vertical | Five renewals: five negotiations, one long arc | verify date alignment |
| 1.4 | ch01-services | 7 - Case ladder | Patronage - promise disowned - examination - statute - Article 315 | verify rung progression |
| 1.5 | ch01-dyarchy | 6 - Decision tree | Responsibility on one fork, money on the other | must show fork clearly |
| 1.6 | ch01-lists | 12 - Before/after | 59/54/36 grew to 97/66/47; residuary power moved | verify number pairs |
| 1.7 | ch01-1935 | 12 - Before/after | Same province, different owner | verify delta arrows |
| 1.8 | ch01-transfer | 2 - Process flow (story, 6 steps) | Power transferred one function at a time, 1946-1950 | MUST BE ANIMATED Tier 2 |
| 1.9 | ch01-money | 7 - Case ladder | Power of the purse, 1861 to 1950 | verify rung dates |
| 1.10 | ch01-emergency | 6 - Decision tree | Three crises, machinery of 1935 becomes Part XVIII | verify 3 branches |
| 1.11 | ch01-mp | 4 - Timeline vertical | Nine beats, 1861-1956, two ancestries | verify MP-specific data |

---

## PART II: MISSING SCENE PLATES - BLUEPRINT CALLED FOR BUT NOT YET CREATED

The blueprint (Section 4) calls for 11 plates. Two were deferred (blueprint Section 9.7):

| Plate | Status | Doctrinal payload | Priority |
|---|---|---|---|
| Charan Paduka firing, 1931 | NOT CREATED | MP movements: tribal resistance in Central Provinces predates independence movement | HIGH for MPPSC |
| Tripuri Congress Session, 1939 | NOT CREATED | Bose elected despite Gandhi's opposition; internal democratic crisis of Congress | HIGH |
| Simla Conference, 1945 | NOT CREATED | Final attempt at power transfer before Cabinet Mission | MEDIUM |
| Cabinet Mission Plan, 1946 | NOT CREATED | Three-tier federation plan; rejection leads to Partition | HIGH (Chapter 02) |
| Transfer of Power, 14-15 Aug 1947 | NOT CREATED | Constituent Assembly's dual role begins | HIGH (Chapter 02) |
| Constituent Assembly First Session, 9 Dec 1946 | NOT CREATED | Sachchidananda Sinha presides; League boycotts | CRITICAL (Chapter 02) |

---

## PART III: GLOBAL STYLE GUIDE FOR ALL SCENE PLATES

Apply to every generated illustration:

```
STYLE: Detailed editorial illustration in the tradition of Oxford History of India.
Ink-wash underpainting with selective sepia-to-colour wash over the key focal point.
No photograph-style realism. No halftone. No comic-book line weights.
Palette: warm ochres, colonial buff, deep indigo for official dress, crimson for crisis.
Figures: identifiable by posture and setting, never caricatured.
Architecture: period-accurate; no anachronistic elements.
NO text, dates, numbers, or names inside the picture; captions carry all facts.
Aspect ratio: 16:9 for crowd/session scenes; 3:2 for figure/meeting scenes.
```

---

## PART IV: SCENE PLATE GENERATION PROMPTS

### PLATE A: 01-i1-buxar (REGENERATE - no colour anchor in current version)

```
Setting: Open plains near the Ganges, October 1764. Aftermath of the Battle of Buxar.
Focal subject: A British East India Company officer in scarlet and gold surveys the
battlefield; in the middle distance, defeated soldiers of the Nawab of Awadh and the
Mughal Emperor retreat. The officer holds a scroll (the diwani grant).
Mood: Quiet authority replacing open violence. The battle is over; the administrative
takeover begins.
Key detail: Indian soldiers laying down arms to the left; Company flag on a temporary
mast to the right.
Style: 16:9 editorial ink-wash, ochre-crimson palette, no text inside image.
```

Caption what band: "1764: Buxar ends Mughal-Nawab alliance; the Company takes the diwani (revenue rights) but leaves nizamat (civil justice) with the Nawab - the bifurcation the Regulating Act 1773 tries to close."

---

### PLATE B: 01-i4-round-table (REGENERATE - empty caption)

```
Setting: St James's Palace conference room, London, September 1931. Second Round Table.
Focal subject: A large oval table; British ministers on one side, Indian delegates on
the other. Gandhi identifiable by dhoti and staff; Ambedkar sits at the far end,
separate from Congress delegation.
Mood: Polite deadlock. Delegates lean back, not forward. No agreement is imminent.
Key detail: A chalkboard behind the British side with "Provincial Autonomy" visible
(only text in image); an empty chair at the head of the table.
Style: 3:2 editorial illustration, warm amber lighting, sepia wash, selective indigo
for official British dress.
```

Caption what band: "1931: The Second Round Table Conference collapses on the Communal Award question; Gandhi returns empty-handed, and the British PM issues the Communal Award (1932) unilaterally - the decision that forces the Poona Pact."

---

### PLATE C: 01-i6-simon-boycott (REGENERATE - empty caption)

```
Setting: A major Indian railway station (Bombay / Lahore style), February 1928.
Focal subject: A crowd of protesters holding placards reading "GO BACK" (the slogan,
not a date or name). A train has just pulled in; seven white men in colonial suits
descend into a sea of black flags.
Mood: Mass civic defiance, not violence. The crowd is enormous; the seven men small
and isolated.
Key detail: Black flags dominate the top third; British Indian police form a thin
cordon between the commissioners and the crowd.
Style: 16:9 editorial illustration, high contrast, soot-and-lamp-oil palette, crimson
accent on flags.
```

Caption what band: "1928: The Simon Commission (seven British MPs, no Indian member) arrives to review the Montagu-Chelmsford reforms; the unanimous boycott across all parties marks the point at which Indian self-determination becomes a non-negotiable demand."

---

### PLATE D: 01-i8-jabalpur-flag (REGENERATE - empty caption)

```
Setting: A major municipal building in Jabalpur, Central Provinces, March 1923.
Focal subject: A young nationalist (not Nehru specifically) hoists a tri-colour
Congress flag on the roof; a crowd below watches; a colonial police officer below
points upward with arm raised.
Mood: Defiant. The flag is the entire point; the building is the symbol.
Key detail: Central Provinces landscape - flat red-earth terrain, one large pipal
tree, colonial architecture in buff stone.
Style: 3:2 illustration, dawn-light gold over buff stone, crimson-and-green flag as
the single colour anchor.
```

Caption what band: "March 1923: The Flag Satyagraha at Jabalpur - nationalists challenge the colonial prohibition on the Congress flag over public buildings; Central Provinces becomes a primary theatre of civil disobedience in what will later become Madhya Pradesh."

---

### PLATE E: 01-i9-treaty-allahabad (REGENERATE - empty caption)

```
Setting: A Mughal pavilion on the Ganges, Allahabad, August 1765.
Focal subject: Emperor Shah Alam II (elderly, seated on a low throne) hands a scroll
to Lord Clive (standing, in full Company military dress). Attendants on both sides.
Mood: A transfer of sovereignty disguised as ceremonial gift; the Emperor is formal,
Clive composed. Neither looks triumphant - this is bureaucratic.
Key detail: The Ganges visible through arched windows behind the Emperor; the scroll
(the firman granting the diwani) is the focal object.
Style: 3:2 illustration, Mughal miniature-influenced palette (gold, lapis, crimson)
for the imperial side; Company scarlet on the British side.
```

Caption what band: "12 August 1765: Emperor Shah Alam II grants the diwani of Bengal, Bihar and Orissa to the East India Company at Allahabad; the Company gains revenue rights over 40 million people - the transaction the Regulating Act 1773 is written to manage."

---

### PLATE F: 01-i10-simla-deputation (REGENERATE - empty caption)

```
Setting: A large viceregal reception room, Simla, October 1906.
Focal subject: Thirty-five Indian Muslim leaders seated in formal rows, facing Viceroy
Minto (standing at a podium); the Aga Khan (identifiable by formal attire and bearing)
leads the delegation.
Mood: Formal petition. The delegation is large and organised; this is a political
demand dressed as a loyal address.
Key detail: Colonial grandeur of the viceregal lodge; a petition scroll on the table;
framed portraits on the walls.
Style: 3:2 illustration, deep indigo for official dress, gold viceregal decor, warm
amber lamp light.
```

Caption what band: "1 October 1906: The Simla Deputation presents the Muslim League's first formal demand to Viceroy Minto - separate electorates for Muslims; Minto's sympathetic reply confirms the concession, enshrined in the Morley-Minto Reforms 1909."

---

### PLATE G: 01-i11-cossijurah (REGENERATE - empty caption)

```
Setting: A zamindari estate (large haveli), Cossijurah, Bengal, 1779.
Focal subject: A Company sheriff's party attempts to serve a Supreme Court writ on
the estate; the Zamindar stands at his gate with retainers, blocking entry; a
Governor-General's representative watches in the background.
Mood: Legal deadlock and jurisdictional ambiguity. No violence - a standoff.
Key detail: The writ document (rolled paper) held by the British officer; the gate
of the haveli as the physical boundary of jurisdiction.
Style: 3:2 illustration, warm amber and grey-green palette, crisis-crimson light on
the writ document.
```

Caption what band: "1779: Hastings defies the Supreme Court's writ in the Cossijurah case; the constitutional collision between the Council and the King's Court is the immediate cause of the Declaratory Act 1781, which limits the Court's jurisdiction."

---

### PLATE H (NEW): Constituent Assembly First Session, 9 Dec 1946 (Chapter 02)

```
Setting: Constitution House, New Delhi, 9 December 1946. Central Hall or large
pillared chamber filled with delegates in a horseshoe arrangement of seats.
Focal subject: Sachchidananda Sinha (interim president, elderly, in formal dress)
presides at the head; delegates fill the hall; Indian flag prominently visible.
Mood: Gravity and possibility. Formal, historic, slightly tentative.
Key detail: The horseshoe of seats (not classroom rows); typed agendas on desks;
Nehru and Ambedkar visible as distinct figures (not labelled).
Style: 16:9 editorial illustration, warm golden-ochre interior light, white marble
columns, deep indigo for sherwanis and Congress white, one tri-colour flag.
```

Caption what band: "9 December 1946: The Constituent Assembly holds its first session at Constitution House, New Delhi; 207 of 389 members attend; the Muslim League boycotts - a fact that shapes every subsequent committee appointment and the Assembly's regional composition."

---

### PLATE I (NEW): Cabinet Mission Plan, May 1946 (Chapter 02)

```
Setting: Government House, New Delhi, May 1946.
Focal subject: Three British ministers (Pethick-Lawrence, Cripps, Alexander) seated
across a table from Nehru, Patel, and Jinnah. Maps and documents spread on the table.
A three-tier scheme is visible on a chalkboard behind (three concentric zones, no
labels inside image).
Mood: The last negotiation. Everyone knows this is close to the final offer.
Key detail: The map on the board is the visual heart; British ministers lean forward;
Indian leaders study the map, not the British.
Style: 3:2 illustration, warm South Asian afternoon light, maps in buff-paper tone,
official dress in indigo and white.
```

Caption what band: "May 1946: The Cabinet Mission proposes a three-tier federation (Group A - Hindu majority, Group B - Muslim majority northwest, Group C - Muslim majority northeast) with a weak centre; the Congress accepts with reservations; the League accepts then rejects; the plan collapses - Partition follows."

---

### PLATE J (NEW): Transfer of Power, 14-15 August 1947 (Chapter 02)

```
Setting: The Central Hall of the Constituent Assembly (now Parliament's Central Hall),
night of 14-15 August 1947.
Focal subject: Nehru at the podium, mid-speech, the hall filled with standing delegates;
two clocks showing midnight visible above and behind him; Indian flags draped on galleries.
Mood: Solemnity, not celebration. This is a constitutional moment, not a street party.
Key detail: The hall well-lit; delegates standing rather than sitting; the tricolour
prominent but not overwhelming; the podium is simple.
Style: 16:9 editorial illustration, dramatic night-time interior, golden lamp light,
deep navy of the midnight sky through high windows, white cotton and handloom dress
dominant.
```

Caption what band: "14-15 August 1947: The Constituent Assembly meets at midnight; India becomes a sovereign dominion; the Assembly now functions simultaneously as a constituent body (writing the Constitution) and the dominion legislature (governing) - a dual role that lasts until 26 January 1950."

---

### PLATE K (NEW): Tripuri Congress Session, 1939 (Chapter 01 / MP)

```
Setting: Tripuri, Central Provinces, February 1939. Open-air Congress session under
a massive pandal (tent structure) over thousands of seated delegates.
Focal subject: The session dais; Bose at the podium in a white uniform-style kurta
(recently elected President); Gandhi's supporters on one side of the dais, visibly
separate in posture. Bose looks isolated despite being the President.
Mood: Democratic tension within the movement - an internal confrontation.
Key detail: Central Provinces setting - flat terrain, large trees; a banner reading
"All India National Congress" (the only text inside the image).
Style: 3:2 illustration, warm ochre afternoon light, mass-meeting scale, crowd
density in background.
```

Caption what band: "February 1939: The Tripuri session (Central Provinces, present-day Madhya Pradesh) - Bose elected INC president over Gandhi's candidate; Gandhi's supporters refuse to serve in Bose's cabinet; Bose resigns April 1939; the episode shows that the question of executive accountability within a democratic body was being fought inside the Congress itself before independence."

---

### PLATE L (NEW): Charan Paduka Satyagraha, 1931 (Chapter 01 / MP)

```
Setting: Dense sal and teak forest of the Central Provinces, 1931.
Focal subject: Tribal (Gond) communities marching in protest against colonial forest
laws; a line of British Indian police (sepoys in khaki, British officer behind) faces
the procession; a forest-dwelling community leader (tribal dress, bare feet, small
Indian flag) faces the police cordon.
Mood: Non-violent defiance in a pre-industrial landscape. Quiet dignity against
colonial force.
Key detail: The forest itself - dense, ancient; a traditional footwear marker (charan
paduka) visible at the feet of the leader; colonial forest boundary markers in
the background.
Style: 3:2 editorial illustration, deep green-gold forest light, ochre and sienna for
earth tones, crimson accent on the small flag.
```

Caption what band: "1931: The Charan Paduka Satyagraha in the Central Provinces - tribal communities led by Gond leaders defy colonial forest laws in a non-violent mass protest; one of the earliest mass mobilisations of Adivasi communities under the nationalist umbrella, in what will become Madhya Pradesh."

---

## PART V: SVG / SMARTART / FLOWCHART SPECIFICATIONS

### Discipline rules before creating any SVG:

1. Form number must come from the twelve permitted forms (TEACHING-SYSTEM S5).
2. Every SVG must have role="img" and an aria-label stating the relationship.
3. Colour coding: amber = given/duty, indigo = institution, green = protection,
   crimson = failure/trap, gold = thesis. Apply consistently.
4. Maximum 4 figures per chapter. If a fifth is needed, convert it to a table.
5. No bullet list inside a rectangle.
6. Tier 2 animated figures use data-story="1" and class="s" step groups.
7. Caption format: Figure N.M - the takeaway sentence (not a description).

---

### SVG SPEC 1: ch01-machine (Form 5 - Authority Chart)

```
RELATIONSHIP: London decided; India executed; the 6-9 month lag made
accountability impossible.

NODES:
- Court of Directors (London) [indigo box, top-left]
- Board of Control (London, 1784+) [indigo box, top-right]
- Governor-General / Viceroy (Calcutta/Delhi) [amber box, centre]
- Provincial Governors (Bombay, Madras, Bengal) [amber boxes, bottom row]
- Indian Population [grey box, base]

ARROWS:
- Court of Directors -> Governor-General: "instructions (6 months by sea)"
- Board of Control -> Court of Directors: "overrides on political matters"
- Governor-General -> Provinces: "superintendence and control"
- RETURN ARROW: curved from India to London labelled "dispatch (6-9 months)"

ANIMATION (Tier 2, 4 steps):
Step 1: Show London nodes only
Step 2: Add the Governor-General node
Step 3: Add provincial governors
Step 4: Add time-lag arrows with "6-9 months" label

CAPTION: Figure 1.1 - The distance between authority and accountability made
every crisis in India a surprise in London.
```

---

### SVG SPEC 2: ch01-dyarchy (Form 6 - Decision Tree)

```
RELATIONSHIP: The Montagu-Chelmsford fork - reserved subjects (Governor/London)
vs. transferred subjects (elected ministers).

ROOT NODE: A legislative vote [gold, centre-top]

DECISION DIAMOND: "Is this a Reserved subject?"

LEFT BRANCH (YES - Reserved) [crimson accent]:
- Governor's discretion
- Finance, Law and Order, Land Revenue
- Governor can certify a budget even if rejected
- Label: NO democratic accountability

RIGHT BRANCH (NO - Transferred) [green accent]:
- Minister responsible to the legislature
- Education, Health, Public Works, Agriculture
- Subject to vote of no confidence
- Label: democratic accountability

BOTTOM CONVERGENCE [crimson box]:
"A legislature that can vote on half its affairs cannot build responsible
government. Provincial Autonomy (1935) abolishes the fork."

CAPTION: Figure 1.5 - Dyarchy split power along a line no responsible
government could survive.
```

---

### SVG SPEC 3: ch01-lists (Form 12 - Before/After)

```
RELATIONSHIP: The three legislative lists grew from 1935 to 1950 and
residuary power changed hands.

LEFT STATE (1935 Act):
Federal List: 59 subjects
Provincial List: 54 subjects
Concurrent List: 36 subjects
Residuary power: VICEROY (executive, not Parliament) [crimson]

RIGHT STATE (Constitution 1950):
Union List: 97 subjects
State List: 66 subjects
Concurrent List: 47 subjects
Residuary power: PARLIAMENT (Article 248) [green]

ARROW between states: "The Assembly, 1946-1949"

KEY DIFFERENCE CALLOUT [gold band]:
"Residuary power moved from executive discretion to elected Parliament -
the most important structural change between 1935 and 1950."

CAPTION: Figure 1.6 - The three lists expanded, but the transfer of
residuary power is what makes 1950 different from 1935.
```

---

### SVG SPEC 4: ch01-transfer (Form 2 - Process Flow, STORY 6 steps, ANIMATED)

```
RELATIONSHIP: Power transferred from the British Crown to the Constituent
Assembly one function at a time, 1946-1950.

STEP 1 (Interim Government, 2 Sep 1946):
Nehru forms interim government under British Crown; Crown above, government below.

STEP 2 (Constituent Assembly convenes, 9 Dec 1946):
207 members begin drafting; Muslim League absent; note the gap.

STEP 3 (Independence Act, 18 Jul 1947):
Indian Independence Act; dominion status; Governor-General becomes constitutional
head, not Imperial officer.

STEP 4 (Partition / Princely States, 15 Aug 1947):
Two dominions; Instrument of Accession for Princely States begins.

STEP 5 (Drafting Complete, 26 Nov 1949):
Constitution adopted; six articles come into force immediately.

STEP 6 (Republic Day, 26 Jan 1950):
Full Constitution in force; Governor-General replaced by President; British
Crown connection severed.

ANIMATION: Crown node dims; Constituent Assembly node brightens across
steps 1-6; a "power cursor" moves from Crown to Assembly.

CAPTION: Figure 1.8 - Six steps, three years: the transfer of power was
a process, not a single moment.
```

---

### SVG SPEC 5: ch01-emergency (Form 6 - Decision Tree)

```
RELATIONSHIP: Three emergency powers of the 1935 Act became Part XVIII
of the 1950 Constitution.

ROOT: A crisis arises [gold]

BRANCH 1 - External threat / war:
1935: Governor-General's special powers (Section 45)
1950: Article 352 - National Emergency
Distinction: 1935 was executive; 1950 requires parliamentary approval
within 2 months [indigo transitioning to green]

BRANCH 2 - State administration fails:
1935: Section 93 - Governor's rule
1950: Article 356 - President's Rule
Exam trap: Section 93 vs Article 356 - same mechanism, different master [amber]

BRANCH 3 - Financial stability threatened:
1935: Section 42 - financial emergency
1950: Article 360 - Financial Emergency
Never invoked under 1950 Constitution [crimson - never used]

BOTTOM VERDICT [gold band]:
"Article 395 repeals the 1935 Act. Article 372 keeps its output.
The machinery travelled; the colonial purpose did not."

CAPTION: Figure 1.10 - Three crises, three borrowed machines: Part XVIII
of the Constitution is the 1935 emergency structure with a democratic key.
```

---

### SVG SPEC 6: ch01-mp (Form 4 - Timeline Vertical, MP-specific)

```
RELATIONSHIP: Madhya Pradesh has two constitutional ancestries that meet
in 1956.

TIMELINE NODES (top to bottom):

1861: Central Provinces created under Punjab Codes; British administrative
unit; no legislature.

1903: Berar (Vidarbha) added to CP by Viceroy's executive order.

1921: Dyarchy applied; partial elected council for CP.

1923: Flag Satyagraha, Jabalpur; CP becomes a centre of nationalism.

1937: Congress ministry formed in CP under Ravi Shankar Shukla;
first elected government.

1939: Tripuri Congress session held in CP.

1947-48: CP and Berar merge with 10 smaller states; renamed Madhya Pradesh
(1950 Constitution, Article 1).

1948-49: Bhopal State accession; Malwa region integration.

1956: States Reorganisation; Vindhya Pradesh and Bhopal merged into MP;
Vidarbha goes to Bombay. Modern MP borders established.

DUAL ANCESTRY BANDS:
Band 1 [amber]: Central Provinces ancestry (1861 administrative unit)
Band 2 [indigo]: Maratha-Berar ancestry (pre-colonial Maratha rule,
British Berar 1853, added 1903)

CAPTION: Figure 1.11 - Madhya Pradesh is two states in one: a British
administrative unit merged with a Maratha-era province, unified in 1956.
```

---

## PART VI: CHAPTER 02 VISUAL PLAN (Supplementary)

For Chapter 02 (Making of the Constitution), the blueprint in
`prompts/02-making-of-constitution-master-audit.md` governs.

### Quick visual inventory for Chapter 02:

| # | Form | Message | Type | Priority |
|---|---|---|---|---|
| 2.1 | Authority chart (Form 5) | Who elected the Constituent Assembly and how | SVG | HIGH |
| 2.2 | Process flow animated (Form 2) | From Objectives Resolution to final adoption: 2 years 11 months 18 days | SVG story 6 steps | HIGH |
| 2.3 | Case ladder (Form 7) | The charges against the Assembly: not elected by adult suffrage, Congress-dominated, copied the West | SVG | MEDIUM |
| 2.4 | Comparison rail (Form 3) | Ambedkar's defence vs Ivor Jennings's critique | SVG | MEDIUM |
| 02-I1 | Scene plate | First session, 9 Dec 1946 (Plate H above) | illustration | CRITICAL |
| 02-I2 | Scene plate | Cabinet Mission plan, May 1946 (Plate I above) | illustration | HIGH |
| 02-I3 | Scene plate | Midnight independence, 14-15 Aug 1947 (Plate J above) | illustration | HIGH |

---

## PART VII: REVISION STRATEGY - FORMAT VARIATION, NOT REPETITION

Rule: The same fact appears in exactly one chapter. Cross-chapters link.
Revision is achieved through format variation, not content repetition:

| First exposure | Revision format | Chapter |
|---|---|---|
| Dyarchy mechanism (SVG decision tree) | Prelims trap table: reserved vs transferred | Ch 01 |
| Cabinet Mission (scene plate) | One-clause cross-link from Ch 02 | Ch 02 |
| Federal lists 59/54/36 to 97/66/47 (SVG before/after) | Recall question: What moved residuary power? | Ch 01 |
| Constituent Assembly composition (SVG authority chart) | Answer Canvas in Ch 02 | Ch 02 |
| Three emergency provisions (SVG decision tree) | Ladder revisited in Ch 18 | Ch 01 cross-links to Ch 18 |

Revision modules are question-based (the Recall block), never a repetition
of the prose or diagram from the main block.

---

## PART VIII: EXECUTION ORDER

1. Fix the 7 empty caption what bands in `scenes.html` (no image generation needed)
2. Regenerate Plates A, B, C, D, E, F, G (7 existing scene plates)
3. Create Plates H, I, J (3 new Chapter 02 scene plates)
4. Create Plates K, L (2 new MP-specific scene plates)
5. Audit SVG figures in `01-historical-background.html` against Specs 1-6 above
6. Fix any SVG that fails the "no bullet in a box" rule or has no aria-label
7. Add animation (Tier 2, 6 steps) to ch01-transfer if not yet done
8. Update scenes.html with new plates, maintaining one-scene-per-section rule
9. Run check_polity.py and audit.py to verify
10. Commit: "ch01: fix 7 captions, add 5 new scene plates, verify SVG specs"

---

*Specification locked: 2026-10-25. Supersedes any informal visual notes in
work/01/. Governs all Chapter 01 image work until a revised blueprint is approved.*
