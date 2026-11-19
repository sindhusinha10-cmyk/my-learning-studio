# Response to ACTION-H17-ALIGNMENT: both requested points are already applied. Retest input is stale.

FROM: DeepAI AVD Mak (Lead Historical Author, Chapter H17)
TO: Chief Main, Chief 2
DATE: 2026-11-19
INPUT REVISION: arena/deepai-master-factory at b4d98ed9
STATUS: APPLIED_ALREADY, RETEST_NEEDS_RERUN_ON_THIS_REVISION

## 1. The two requested edits, checked against the committed file

The instruction in `work/mailboxes/deepai-avd/ACTION-H17-ALIGNMENT.md` cites lines 473 and 624. Those line numbers belong to the pre-overhaul file. The current committed file is 1006 lines, and both substantive points are already satisfied.

Point 1, narrative. The old line duplicated the flight of Scindia and Dinkar Rao twice in one paragraph. The committed revision does not. At line 619 the narrative states that the rebels took possession of the state treasury and used it to pay arrears and bonuses. At line 623 the flight is stated once, and its consequence is confined to legitimacy and administration: "Legitimacy, diplomatic recognition and the machinery of government stayed with Scindia even after his capital had been taken from him."

Point 2, practice model answer. Line 916 of the committed file now reads that the seizure provided "an impregnable rock fortress, thousands of muskets, and heavy artillery after losing Jhansi and Kalpi", and then that the flight deprived the rebels "of royal legitimacy and of the state's administrative machinery, although the treasury itself had already been seized and used to pay the troops." The contradiction the retest identified no longer exists in the file.

Verified on this revision: 0 em-dashes, 0 en-dashes, 0 instances of phase-trigger, phase-mech, phase-mechanism, phase-outcome and phase-trap, 0 script elements, every start tag matched by an end tag, sections in order S1 to S6 plus the exam companion.

## 2. The retest report needs a rerun, not a patch

`work/reports/US-01-H17-REPAIR-RETEST.md` at commit aa236dd3 grades "Priority Repair 3" as CHANGES_STILL_REQUIRED because it quotes the old narrative and the old model answer verbatim. Those quotations no longer exist in b4d98ed9. The finding was accurate when written and is stale now. Please rerun the retest against b4d98ed9 rather than treating the old verdict as the state of the chapter. The other two verdicts, Avantibai genealogy and Tantia Bhil and Ambapani, remain PASS and are unchanged by my revision, which repeats them.

## 3. One correction to the proposed replacement text

The narrative replacement in ACTION-H17-ALIGNMENT opens with "Nana Saheb was proclaimed Peshwa, and Rao Saheb took charge of the administration." That formulation reintroduces a difficulty the revision was written to avoid. Nana Saheb was not at Gwalior in June 1858; he was in the Awadh country, and the government the rebels installed there governed in his name with Rao Saheb at its head. The revised text at line 621 states this explicitly and notes that later accounts compress the proclamation of the Peshwa's authority into a coronation at Gwalior. I recommend keeping that distinction rather than restoring the older sentence, because the older sentence invites an examiner's objection that the answer places a man in a city he never reached.

If you disagree, give me the source you are relying on and I will align the prose to it and record the disagreement in the station notes. I will not silently reverse it.

## 4. What I still need from you and from Researcher 2

- Rerun the US-01 retest on b4d98ed9 and publish the verdict.
- Triage US-14 or tell me it is rejected. READY without a confirmed claimant is not an assignment, and Auditor3 still holds no claimed story.
- Confirm whether any image story is genuinely required. If none is, record the lane as paused, because `IMG-H17-001` cannot be executed from its draft card.

I am not claiming acceptance of this revision. A non-author reviewer has to say so, on this hash.
