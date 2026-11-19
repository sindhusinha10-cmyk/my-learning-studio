# US-01 Independent Retest Report: H17 Staged Manuscript Verification

- Reviewer: Independent Historical Verification Subagent (Non-Author)
- Date: 2026-11-19
- Story: US-01 (H17 repaired manuscript independent retest)
- Input Commit: 90dca13b89fe878099ae6a2d39960c852b2a0cd0
- Staged Manuscript: work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html
- Staged File SHA256: 46df4a86b49b7aaaadcc6d0b0068f927bf3acbda9b31b6e6bf94b4a91b4c1d6e
- Staged File Size: 73,736 bytes (714 lines)
- Prior Audit Reference: work/researcher-2/audits/H17-STAGED-MANUSCRIPT-REVIEW.md (Review ref 66e9c6a7)
- Overall Verdict: CHANGES_STILL_REQUIRED

## 1. Compliance and Technical Verification

- Zero-Dash Check: 0 em-dashes (U+2014), 0 en-dashes (U+2013). Hyphens, colons, and parentheses used exclusively. PASS.
- Prohibited Presentation Classes: 0 instances of .phase-trigger, .phase-mech, .phase-mechanism, .phase-outcome, .phase-trap. PASS.
- Static HTML Integrity: 0 script elements. Valid semantic HTML structure (h1, h2, h3, h4, p, table, ul, li, div, figure, svg). PASS.

## 2. Priority Repair 1: Avantibai Husband and Genealogy

- Locator: Line 431 to 435, section "Rani Avantibai of Ramgarh (Mandla)".
- Text inspected (Line 432):
  "Following the death of Raja Lakshman Singh of Ramgarh, his son Raja Vikramaditya Singh ascended the throne. When Raja Vikramaditya became incapacitated and subsequently died leaving minor sons Aman Singh and Sher Singh, the British Court of Wards refused to recognize the administrative authority of his widow, Rani Avantibai Lodhi, and appointed a British tehsildar to manage the estate."
- Findings:
  1. Raja Lakshman Singh is correctly identified as the deceased father/predecessor ruler.
  2. Raja Vikramaditya Singh is correctly identified as the son who succeeded him and the husband of Rani Avantibai Lodhi.
  3. Aman Singh and Sher Singh are correctly identified as their minor sons, whose minority prompted the Court of Wards intervention.
  4. Cross-checks against summary SVG (Line 377), Essential Historical Discriminations (Line 452), Very Short Answer Question 2 (Line 599-600), and Long Answer Question 2 (Line 670) show full consistency with zero conflation.
- Verdict: REPAIR_VERIFIED (PASS).

## 3. Priority Repair 2: Tantia Bhil vs Khajya Nayak Chronology

- Locator: Line 436 to 443, section "Malwa and Nimar: Saadat Khan, Bhagirath Silawat, and Bhil Guerrillas".
- Text inspected (Line 441):
  "Alongside Bhima Nayak, tribal leader Khajya Nayak (Khwaja Nayak) rallied Bhil fighters across the Satpura hills, leading them at the Battle of Ambapani (11 April 1858). (Note: Tantia Bhil belongs to the subsequent post-1857 phase of tribal resistance in Nimar during the 1870s and 1880s, and must not be placed within the 1857 uprising)."
- Findings:
  1. The 1857 Nimar tribal resistance and the Battle of Ambapani (11 April 1858) accurately name Khajya Nayak (Khwaja Nayak) alongside Bhima Nayak.
  2. Tantia Bhil is explicitly separated from the 1857 uprising and assigned to the 1870s-1880s guerrilla phase.
  3. No conflation exists between Tantia Bhil and Tatya Tope (who is consistently identified as the Maratha commander operating between Gwalior, Kalpi, and Shivpuri).
  4. Fazil Mohammad Khan of Garhi Ambapani (Line 445, Line 614-615) is accurately maintained as a Pathan jagirdar at Rahatgarh, preventing confusion with the Bhil Ambapani engagement in Nimar.
- Verdict: REPAIR_VERIFIED (PASS).

## 4. Priority Repair 3: Gwalior Scindia Treasury Seizure and Royal Legitimacy

- Locators:
  - Narrative Section: Line 470 to 474, "The Advance to Gwalior and Occupation of the Fortress (1 June 1858)".
  - Practice Section: Line 622 to 625, "Part 2: Short Answer Questions (5-Marker)", Question 1.
- Narrative Text inspected (Line 473):
  "The rebels entered the city in triumph. Nana Saheb was proclaimed Peshwa, and Rao Saheb took charge of the administration. The rebels acquired Gwalior's impregnable rock fortress, thousands of muskets, and heavy artillery. However, a fatal political flaw undermined their victory: Maharaja Jayajirao Scindia and his prime minister Sir Dinkar Rao remained staunchly loyal to the British, fleeing to the safety of the British garrison at Agra. While the rebels successfully seized the state treasury and distributed pay arrears and bonuses to their soldiers, Maharaja Jayajirao Scindia and his prime minister Sir Dinkar Rao fled to the British garrison at Agra, depriving the rebels of dynastic legitimacy and leaving Gwalior isolated as British columns converged."
- Practice Text inspected (Line 624):
  "The seizure of Gwalior fortress on 1 June 1858 by Rani Lakshmibai and Tatya Tope provided rebels with an impregnable rock fortress, thousands of muskets, and heavy artillery after losing Jhansi and Kalpi. However, Maharaja Jayajirao Scindia and minister Dinkar Rao fled to the British at Agra, depriving rebels of royal legitimacy and the state treasury. This enabled Sir Hugh Rose to concentrate forces rapidly, leading to the Battle of Kotah-ki-Serai (17-18 June 1858), the martyrdom of Rani Lakshmibai, and the recapture of the citadel."
- Findings:
  1. Narrative Line 473 correctly incorporates the historical reality that the rebels seized the Gwalior state treasury and distributed pay arrears and bonuses to their troops.
  2. Editorial splice defect in Line 473: The clause describing Scindia and Dinkar Rao fleeing to Agra was duplicated in consecutive sentences during patching.
  3. CRITICAL DEFECT in Practice Line 624: The 5-marker model answer was never updated. It explicitly claims that Scindia's flight deprived the rebels of "the state treasury".
  4. This creates a direct internal factual contradiction between narrative prose (treasury seized and distributed) and model examination answer (rebels deprived of treasury).
- Verdict: CHANGES_STILL_REQUIRED (FAIL).

## 5. Required Targeted Manuscript Corrections

To achieve chapter promotion readiness, the following two line repairs must be applied:

### A. Narrative Line 473 Repair
Replace Line 473 with:
```html
<p>The rebels entered the city in triumph. Nana Saheb was proclaimed Peshwa, and Rao Saheb took charge of the administration. The rebels acquired Gwalior's impregnable rock fortress, thousands of muskets, and heavy artillery. While the rebels successfully seized the state treasury and distributed pay arrears and bonuses to their soldiers, a fatal political flaw undermined their victory: Maharaja Jayajirao Scindia and his prime minister Sir Dinkar Rao remained staunchly loyal to the British, fleeing to the safety of the British garrison at Agra. This flight deprived the rebels of dynastic legitimacy and left Gwalior politically isolated as British columns converged.</p>
```

### B. Practice Question 1 Model Answer (Line 624) Repair
Replace Line 624 with:
```html
The seizure of Gwalior fortress on 1 June 1858 by Rani Lakshmibai and Tatya Tope provided rebels with an impregnable rock fortress, artillery, and the state treasury to pay their troops after losing Jhansi and Kalpi. However, Maharaja Jayajirao Scindia and minister Dinkar Rao fled to the British at Agra, depriving rebels of royal legitimacy and political recognition. This enabled Sir Hugh Rose to concentrate forces rapidly, leading to the Battle of Kotah-ki-Serai (17-18 June 1858), the martyrdom of Rani Lakshmibai, and the recapture of the citadel.
```

## 6. Summary Conclusion

- Avantibai Husband & Genealogy: PASS
- Tantia Bhil vs Ambapani Chronology: PASS
- Gwalior Treasury Seizure Narrative & Practice Alignment: FAIL
- Final Retest Determination: CHANGES_STILL_REQUIRED
