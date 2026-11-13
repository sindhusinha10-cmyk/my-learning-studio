---
phase: 9
plan: 1
wave: 1
gap_closure: false
---

# Plan 9.1: Panchayati Raj & PESA Act 1996 (Chapter 38)

## Objective
Author the source keymap, relational hierarchy, and atom blueprints for Chapter 38: Panchayati Raj (Part IX, Articles 243 to 243-O, 11th Schedule: 29 functional items). Covers historical evolution and committees (Balwant Rai Mehta 1957 3-tier model, Ashok Mehta 1977 2-tier model, GVK Rao 1985 "grass without roots", LM Singhvi 1986 constitutional recognition, Thungon Committee 1988), 73rd Constitutional Amendment Act 1992 (mandatory vs voluntary provisions, 3-tier structure Gram/Intermediate/District, direct elections, 1/3rd women reservation, State Election Commission Art 243K, State Finance Commission Art 243I, bar to judicial interference Art 243-O), PESA Act 1996 (Bhuria Committee recommendations, self-rule for Fifth Schedule areas, Gram Sabha ownership of minor forest produce and minerals), and Madhya Pradesh Panchayati Raj Avam Gram Swaraj Adhiniyam 1993 (first state to conduct panchayat elections after 73rd Amendment, MP 50 percent reservation for women in 2007).

## Context
Load these files for context:
- .gsd/SPEC.md
- polity/resource/Indian Polity  8e (M Laxmikanth) (Chapter 38, pp. 533-560)
- Provisions of the Panchayats (Extension to the Scheduled Areas) Act, 1996 (PESA)
- Madhya Pradesh Panchayati Raj Avam Gram Swaraj Adhiniyam, 1993

## Tasks

<task type="auto">
  <name>Panchayati Raj & PESA Key-Map & Fact Inventory</name>
  <files>
    subjects/polity/00-source-vault/keymap-38-panchayati-raj.md
  </files>
  <action>
    Extract all constitutional, statutory, and MP-specific facts:
    1. Committees on Panchayati Raj:
       - Balwant Rai Mehta Committee (1957): Recommended 3-tier system (Gram Panchayat, Panchayat Samiti, Zila Parishad) and democratic decentralization; first established in Nagaur (Rajasthan) on 2 October 1959 by Nehru; second in Andhra Pradesh.
       - Ashok Mehta Committee (1977): Recommended 2-tier system (Mandal Panchayat and Zila Parishad); political parties participation; compulsory taxation powers.
       - G.V.K. Rao Committee (1985): District Development Commissioner; development bureaucracy leading to "grass without roots".
       - L.M. Singhvi Committee (1986): Recommended constitutional recognition, protection, and preservation of Panchayats.
    2. 73rd Constitutional Amendment Act 1992:
       - Came into force on 24 April 1993 (National Panchayati Raj Day); added Part IX (Arts 243-243-O) and Eleventh Schedule (29 functional subjects).
       - Mandatory (Compulsory) Provisions: Gram Sabha in each village (Art 243A); 3-tier system in all states (states with population below 20 Lakh need not constitute intermediate level, Art 243B); direct elections for all seats at all levels; indirect election of chairperson at intermediate and district level; minimum age 21 years; reservation for SCs/STs in proportion to population; not less than 1/3rd reservation for women (Art 243D); 5-year tenure (fresh elections within 6 months of dissolution, Art 243E); State Election Commission (Art 243K); State Finance Commission every 5 years (Art 243I).
       - Voluntary (Discretionary) Provisions: Voting rights to MPs/MLAs in Panchayats; OBC reservations; devolution of powers and 29 subjects under 11th Schedule; tax levying powers.
    3. PESA Act 1996:
       - Recommended by Dilip Singh Bhuria Committee; extends Part IX to Fifth Schedule areas in 10 states (including Madhya Pradesh).
       - Gram Sabha Sovereignty: Custodian of customary law and community resources; mandatory prior consultation before land acquisition; mandatory recommendation for mining leases of minor minerals; ownership of Minor Forest Produce (MFP); power to enforce prohibition/control intoxicants; manage village markets and control moneylending.
    4. Madhya Pradesh Specific Nuances:
       - MP was the FIRST state in India to enact conformity legislation: MP Panchayati Raj Adhiniyam 1993 (came into force 25 Jan 1994) and first state to hold elections under 73rd Amendment (May-June 1994).
       - MP Panchayati Raj Avam Gram Swaraj Adhiniyam: Renamed in 2001 to introduce Gram Swaraj system.
       - MP enhanced women reservation in Panchayats from 33% to 50% in 2007 (pioneer along with Bihar).
    Catalog with Fact IDs F-38-001 through F-38-070.
  </action>
  <verify>
    python tools/nodash.py subjects/polity/00-source-vault/keymap-38-panchayati-raj.md
  </verify>
  <done>
    keymap-38-panchayati-raj.md created with over 70 cataloged facts and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Author Panchayati Raj Atom Blueprints & SVGs</name>
  <files>
    subjects/polity/01-blueprints/part-09-local-governance/ch-38/00-panchayati-raj-blueprint.md
  </files>
  <action>
    Author complete blueprints with:
    1. Four-Pillar Scaffold: Trigger, Mechanism, Outcome, Exam Trap.
    2. Visual Anchor: 3-Tier Decentralization Architecture & PESA Gram Sabha Sovereignty SVG (viewBox="0 0 1200 700", Mandatory vs Voluntary provisions matrix, PESA powers radial, MP 50% reservation highlight).
    3. Model Answers: 3-markers (LM Singhvi Committee, Article 243K SEC, PESA minor forest produce ownership), 5-markers (Mandatory vs Voluntary provisions under 73rd Amendment, Salient features of PESA Act 1996), 11-markers ("The 73rd Constitutional Amendment Act transformed grassroots democracy from an administrative directive into a constitutional mandate, yet genuine devolution of 3Fs (Funds, Functions, Functionaries) remains incomplete." Critically evaluate this statement with special reference to Madhya Pradesh).
  </action>
  <verify>
    python tools/nodash.py subjects/polity/01-blueprints/part-09-local-governance/ch-38/00-panchayati-raj-blueprint.md
  </verify>
  <done>
    Blueprint file validated with zero dashes.
  </done>
</task>

