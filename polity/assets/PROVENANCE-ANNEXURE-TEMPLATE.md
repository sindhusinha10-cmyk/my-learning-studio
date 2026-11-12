# Provenance annexure, the 76 rows the asset register reads

The register does not invent a licence. `asset_register.py` reads markdown tables under a path that
contains `assets`, takes the file name from one cell and the licence from another cell of the same row,
and leaves the row at `UNKNOWN` when it finds neither. This file is that table, prepared so the signed
annexure can be dropped in as data rather than described in a message.

A row whose licence cell is empty leaves the asset out of service, which is the state this file is in
until the publisher pastes the signed columns. Do not paste a phrase such as "pending" or "to verify":
the register treats any cell carrying the word licence as a licence, so a placeholder would clear the asset
and the gate with it.

| asset | route | licence | evidence |
|---|---|---|---|
| 01-i9-treaty-allahabad.webp | generated_webp |  |  |
| 01-p04-buxar.webp | generated_webp |  |  |
| 01-p07-assembly-adoption.webp | generated_webp |  |  |
| 01-p08-simla-deputation.webp | generated_webp |  |  |
| 01-p10-allahabad-1765.webp | generated_webp |  |  |
| 01-p31-jallianwala.webp | generated_webp |  |  |
| 01-p32-revenue-and-famine.webp | generated_webp |  |  |
| 01-i10-simla-deputation.webp | generated_webp |  |  |
| 01-i11-cossijurah.webp | generated_webp |  |  |
| 01-i4-round-table.webp | generated_webp |  |  |
| 01-i5-partition-bengal.webp | generated_webp |  |  |
| 01-i6-simon-boycott.webp | generated_webp |  |  |
| 01-i7-poona-pact.webp | generated_webp |  |  |
| 01-i8-jabalpur-flag.webp | generated_webp |  |  |
| 01-p01-tilka-manjhi.webp | generated_webp |  |  |
| 01-p02-cossijurah.webp | generated_webp |  |  |
| 01-p03-assembly-first-sitting.webp | generated_webp |  |  |
| 01-p05-troops-and-villagers.webp | generated_webp |  |  |
| 01-p06-charan-paduka.webp | generated_webp |  |  |
| 01-p09-simon-commission.webp | generated_webp |  |  |
| 01-p11-hoare-committee.webp | generated_webp |  |  |
| 01-p12-indian-members.webp | generated_webp |  |  |
| 01-p13-nandakumar.webp | generated_webp |  |  |
| 01-p14-karachi-1931.webp | generated_webp |  |  |
| 01-p15-cripps.webp | generated_webp |  |  |
| 01-p16-cornwallis.webp | generated_webp |  |  |
| 01-p17-macaulay-penal-code.webp | generated_webp |  |  |
| 01-p18-birsa-munda.webp | generated_webp |  |  |
| 01-p19-select-committee.webp | generated_webp |  |  |
| 01-p20-shankar-shah.webp | generated_webp |  |  |
| 01-p21-communal-award-talks.webp | generated_webp |  |  |
| 01-p22-indigo.webp | generated_webp |  |  |
| 01-p23-house-of-lords.webp | generated_webp |  |  |
| 01-p24-cabinet-mission.webp | generated_webp |  |  |
| 01-p25-poona-pact.webp | generated_webp |  |  |
| 01-p26-north-1773.webp | generated_webp |  |  |
| 01-p27-ilbert-bill.webp | generated_webp |  |  |
| 01-p28-flag-satyagraha.webp | generated_webp |  |  |
| 01-p29-bhagnadih.webp | generated_webp |  |  |
| 01-p30-1935-bill.webp | generated_webp |  |  |
| 01-p33-betul.webp | generated_webp |  |  |
| 01-s01-plassey.webp | generated_webp |  |  |
| 01-s02-commons-1772.webp | generated_webp |  |  |
| 01-s03-buxar-1764.webp | generated_webp |  |  |
| 01-s04-nandakumar-1775.webp | generated_webp |  |  |
| 01-s05-hastings-1788.webp | generated_webp |  |  |
| 01-s06-meerut-1857.webp | generated_webp |  |  |
| 01-s07-jallianwala-1919.webp | generated_webp |  |  |
| 01-s08-assembly-1946.webp | generated_webp |  |  |
| 01-s09-august-1947.webp | generated_webp |  |  |
| 01-s10-dandi-1930.webp | generated_webp |  |  |
| 08b-i1-constituent-assembly.webp | generated_webp |  |  |
| 08b-i2-the-queue.webp | generated_webp |  |  |
| 08b-i3-the-courtroom.webp | generated_webp |  |  |
| 08b-i4-the-amendment.webp | generated_webp |  |  |
| Ambedkar_addressing_assembly_20261026014432.jpg | stock_jpg |  |  |
| Artists_creating_illuminated_par…_20261026014432.jpg | stock_jpg |  |  |
| Artists_illustrating_manuscript_…_20261026014432.jpg | stock_jpg |  |  |
| Assembly_in_circular_hall_20261026014432.jpg | stock_jpg |  |  |
| Assembly_taking_sovereign_oath_20261026014432.jpg | stock_jpg |  |  |
| Committee_drafting_legal_manuscr…_20261026014432.jpg | stock_jpg |  |  |
| Delegates_claiming_Constituent_A…_20261026014432.jpg | stock_jpg |  |  |
| Delegates_debating_language_comp…_20261026014432.jpg | stock_jpg |  |  |
| Delegates_voting_for_universal_s…_20261026014432.jpg | stock_jpg |  |  |
| Drafting_committee_debating_lega…_20261026014432.jpg | stock_jpg |  |  |
| Gandhi_rejects_Cripps_mission_pr…_20261026014432.jpg | stock_jpg |  |  |
| Leaders_adopting_the_objectives_…_20261026014432.jpg | stock_jpg |  |  |
| Leaders_negotiating_at_conferenc…_20261026014432.jpg | stock_jpg |  |  |
| Leaders_signing_the_constitution…_20261026014432.jpg | stock_jpg |  |  |
| Man_writing_Swaraj_Bill_20261026014432.jpg | stock_jpg |  |  |
| Men_at_historical_assembly_20261026014432.jpg | stock_jpg |  |  |
| Men_signing_historical_manuscrip…_20261026014432.jpg | stock_jpg |  |  |
| Nehru_Report_drafting_in_library_20261026014432.jpg | stock_jpg |  |  |
| Statesmen_attend_the_inaugural_a…_20261026014432.jpg | stock_jpg |  |  |
| Statesmen_debating_in_Constituti…_20261026014432.jpg | stock_jpg |  |  |
| Storyboard_of_historical_politic…_20261026014432.jpg | stock_jpg |  |  |
