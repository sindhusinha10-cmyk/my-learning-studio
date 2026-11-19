# Master Image Generation Pipeline & Historical Asset Catalogue

**Supervising Authority:** Antigravity (Chief) & Akshat (User)  
**Execution Node:** Kilo (Visual Dispatcher & Quality Controller)  
**Generator Node:** Auditor 3 (Image Generator & Asset Auditor)  
**Failover Dispatcher:** DeepAI AVD / DeepAI Legion  
**Zero-Dash Status:** Certified clean (0 em-dashes, 0 en-dashes)  

---

## 1. Operational Protocol: Continuous Mailbox Pipeline

1. **Initial Dispatch (Batch of 3 Images):**
   - Kilo dispatches the first three detailed image briefs to Auditor 3 in `work/mailboxes/auditor-3/DISPATCH.md`.
2. **Sequential Generation & One-by-One Feeding:**
   - As Auditor 3 completes an image, it immediately records the image metadata, prompt, and output path in `work/mailboxes/auditor-3/REPLY.md`.
   - Upon receiving each completion, Kilo immediately serves the next single image prompt from the queue through the mail service. Auditor 3 is never left without an active queued image prompt.
3. **The 70 Percent Threshold Checkpoint:**
   - When 70 percent of the active queue is complete (e.g. 5 out of 8 images), Auditor 3 and Kilo prompt Chief in the mailbox: "70 percent milestone reached. Requesting next image batch and validation report."
   - Chief inspects generated images, verifies historical accuracy, reports any discrepancies, and unlocks the next batch.
4. **Failover Safeguard:**
   - If Kilo is idle or paused for more than 5 minutes, DeepAI AVD (or DeepAI Legion) automatically assumes the dispatcher role, reads this pipeline file, and continues feeding Auditor 3 using verified free model routes.

---

## 2. Master Image Catalogue: Active Queue (Images 1 to 8)

### Batch 1: Immediate Execution (Images 1 to 3)

#### [H17-IMG-01] Execution of Raja Shankar Shah and Kunwar Raghunath Shah (Jabalpur, 18 Sept 1857)
- **Target File:** `image repo/h17-01-shankar-shah-jabalpur.jpg`
- **Historical Subject:** 70-year-old Gond king of Garha-Mandla, Raja Shankar Shah, and his son Kunwar Raghunath Shah facing execution by cannon at Jabalpur Cantonment Parade Ground.
- **Context & Accuracy Anchors:** Arrested at Purwa on 14 Sept 1857 after British agents discovered their patriotic anti-colonial poetry; executed on 18 Sept 1857 by Deputy Commissioner E. Clark.
- **Visual Composition:** Regal Gond tribal attire, fearless dignified expressions, bound to the muzzles of two British 9-pounder field guns. British officers on horseback and sepoy firing party in the background under an overcast morning sky.
- **Style & Specs:** High-contrast documentary realism, 16:9 aspect ratio, print-safe monochrome clarity, zero romanticized distortion.

#### [H17-IMG-02] Rani Avantibai of Ramgarh Defense Against Major Waddington (Late 1857)
- **Target File:** `image repo/h17-02-rani-avantibai-ramgarh.jpg`
- **Historical Subject:** Rani Avantibai of Ramgarh leading her tribal and peasant army against British colonial forces led by Deputy Commissioner Waddington.
- **Context & Accuracy Anchors:** Ramgarh estate (Mandla district). Avantibai refused to surrender to the Court of Wards, mobilized 4,000 fighters across the Narmada valley, and achieved an initial victory near Mandla before her final stand at Devhargad.
- **Visual Composition:** Rani Avantibai on a dark horse, traditional Bundela armor and veil, holding a curved sword, directing archers and matchlock riflemen from forested hill ravines against a colonial infantry column in red coats.
- **Style & Specs:** Dynamic historical action, 16:9 aspect ratio, lush Central Indian Sal and Teak forest backdrop, authentic 19th-century weaponry.

#### [H17-IMG-03] Saadat Khan and Malwa Mutineers Storming Indore Residency (1 July 1857)
- **Target File:** `image repo/h17-03-saadat-khan-indore-residency.jpg`
- **Historical Subject:** Saadat Khan and Bhagirath Silawat leading Holkar cavalry and rebel sepoys in the surprise attack on the British Residency at Indore.
- **Context & Accuracy Anchors:** 1 July 1857, 8:40 AM. Resident Colonel Henry Marion Durand was caught unprepared; rebel cavalry stormed the gates while the residency treasury was captured. Durand fled toward Sehore and Hoshangabad.
- **Visual Composition:** Saadat Khan on horseback with drawn talwar urging Holkar sowars through the iron gates of the white neoclassical Residency building. Smoke from two 6-pounder guns, panic among colonial sentries, morning sunlight breaking through cannon smoke.
- **Style & Specs:** Dramatic historical battle scene, 16:9 aspect ratio, neoclassical colonial architecture contrast with central Indian cavalry.

---

### Batch 2: Immediate Successors (Images 4 to 5)

#### [H17-IMG-04] Tatya Tope's Mobile Cavalry Evading Converging Columns (Autumn 1858)
- **Target File:** `image repo/h17-04-tatya-tope-narmada-crossing.jpg`
- **Historical Subject:** Tatya Tope leading his veteran cavalry across the rugged river ravines of Central India during his 10-month elusive guerrilla campaign.
- **Context & Accuracy Anchors:** Crossing the Betwa and Narmada rivers between Bundelkhand, Malwa, and the Satpura ranges, evading British divisions under Napier, Michel, and Roberts.
- **Visual Composition:** Tatya Tope in Maratha turban and woolen cloak on horseback at riverbank shallows at dusk, scouts scanning the ridgeline, supply horses carrying salvaged ammunition boxes, rugged sandstone ravines.
- **Style & Specs:** Atmospheric wilderness realism, 16:9 aspect ratio, tactical mobility emphasis.

#### [H17-IMG-05] Entry of Rebel Forces into Gwalior Fortress & Treasury (1 June 1858)
- **Target File:** `image repo/h17-05-gwalior-fort-rebel-entry.jpg`
- **Historical Subject:** Rebel coalition led by Rani Lakshmibai of Jhansi, Rao Sahib, and Tatya Tope entering the historic Gwalior Fort (Gopachal) after routing Scindia royal forces at Morar.
- **Context & Accuracy Anchors:** 1 June 1858. Rebel forces took possession of the fortress, artillery arsenals, and state treasury; Maharaja Jayajirao Scindia and minister Dinkar Rao fled to British protection at Agra.
- **Visual Composition:** Vast sandstone ramparts and Man Mandir palace towers of Gwalior Fort towering above. Rani Lakshmibai in warrior attire beside Rao Sahib entering the massive Elephant Gate (Hathi Pol) greeted by cheering local soldiers.
- **Style & Specs:** Monumental architectural realism, 16:9 aspect ratio, historically verified fort layout.

---

### Batch 3: Chapter H20 National Movement in MP (Images 6 to 8)

#### [H20-IMG-01] Jabalpur Jhanda Satyagraha at Town Hall (18 March 1923)
- **Target File:** `image repo/h20-01-jabalpur-jhanda-satyagraha.jpg`
- **Historical Subject:** Civil disobedience activists hoisting the National Tricolour atop the Jabalpur Town Hall dome, inaugurating the nationwide Flag Satyagraha.
- **Context & Accuracy Anchors:** 18 March 1923. Key figures: Sunderlal, Nathuram Modi, Subhadra Kumari Chauhan, and Premchand Jain. Colonial police ordered the flag hauled down, triggering widespread arrests and the movement transfer to Nagpur.
- **Visual Composition:** Young satyagrahis in white khadi dhotis and Gandhi caps unfurling the charkha-centered Tricolour on the stone balustrade of the Victorian-Gothic Town Hall while colonial police with batons advance below.
- **Style & Specs:** Early 20th-century historical documentary style, 16:9 aspect ratio, civic architectural focus.

#### [H20-IMG-02] Charan Paduka Firing on the Urmil River (14 January 1931)
- **Target File:** `image repo/h20-02-charan-paduka-massacre.jpg`
- **Historical Subject:** Colonial police under Political Agent Colonel Fisher opening fire on a peaceful Makar Sankranti public assembly at Charan Paduka on the banks of the Urmil river near Chhatarpur.
- **Context & Accuracy Anchors:** 14 January 1931 during the Civil Disobedience Movement. Known as the Jallianwala Bagh of Madhya Pradesh. Unarmed villagers trapped against the river loop with no exit route.
- **Visual Composition:** Broad sandy riverbanks of the Urmil river with leafless winter trees. Unarmed villagers in rural Bundelkhand attire fleeing in panic as British-officered troops fire volleys from the river bluffs above.
- **Style & Specs:** Tragic historical realism, high emotional gravity, 16:9 aspect ratio, winter morning lighting.

#### [H20-IMG-03] Jungle Satyagraha at Turia and Ghoda Dongri (August-October 1930)
- **Target File:** `image repo/h20-03-jungle-satyagraha-betul-seoni.jpg`
- **Historical Subject:** Tribal Gond and Korku villagers openly defying colonial forest laws by peacefully cutting forest grass with sickles in the Central Provinces.
- **Context & Accuracy Anchors:** Led by Ganjan Singh Korku at Ghoda Dongri (Betul) and Muka Gond / Boma Gond at Turia (Seoni). Colonial police responded with punitive firings.
- **Visual Composition:** Hundreds of tribal men and women standing peacefully amidst dense teak forest, holding hand sickles and bundles of harvested grass, facing armed colonial forest guards and police inspectors.
- **Style & Specs:** Vivid naturalistic realism, 16:9 aspect ratio, authentic Central Indian tribal dress and forest landscape.

---

## 3. Successor Queue (Unlocked at 70 Percent Milestone)
When Image 5 is completed, Chief will formally dispatch:
- **[H20-IMG-04] Mandleshwar Armed Jailbreak (August 1942)**
- **[H20-IMG-05] Saraf Bazaar Firing at Indore (September 1942)**
- **[H20-IMG-06] Boras Martyrdom on Narmada River (Bhopal State Merger Movement, 14 Jan 1949)**
