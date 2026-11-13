---
phase: 1
plan: 1
wave: 1
depends_on: []
files_modified:
  - subjects/polity/02-production/01b-company-rule.html
  - subjects/polity/01-blueprints/part-01/ch-01b/atoms/01B.4-charter-acts-1793-1853.md
  - subjects/polity/04-research/PART-1-COMPANY-RULE-PRACTICE-BANK.md
autonomous: true
user_setup: []

must_haves:
  truths:
    - "Chapter 01B incorporates Bengal Regulation I of 1793 (Permanent Settlement) and the Sunset Law."
    - "Charter Act 1793 subordinate presidency override and fiscal salary drain are explicitly codified."
    - "Section 87 of 1833 eligibility principle is strictly disambiguated from 1853 Macaulay open competitive exams."
    - "Researcher 12-question practice bank is embedded with exact word count limits."
    - "Zero em-dashes and zero en-dashes across all files."
  artifacts:
    - subjects/polity/02-production/01b-company-rule.html
    - subjects/polity/04-research/PART-1-COMPANY-RULE-PRACTICE-BANK.md
---

# Plan 1.1: Chapter 01B Gap Closure & Master Production Alignment

<objective>
Execute the gap closure directives from the plan-checker audit for Chapter 01B (Company Rule 1765 to 1853). Re-align the production HTML with the 70 Fact Keymap (`keymap-01b.md`), ingesting Bengal Regulation I of 1793 (Permanent Settlement), Charter Act 1793 override clauses, disambiguating Section 87 (1833) from the 1853 Macaulay civil service merit system, and embedding the Researcher 12-question practice bank.

Purpose: Eliminate all syllabus omissions between Chapter 01B and canonical authorities (Laxmikanth 8e, D.D. Basu, Spectrum, Bare Acts).
Output: Updated `subjects/polity/02-production/01b-company-rule.html` and verified `PART-1-COMPANY-RULE-PRACTICE-BANK.md`.
</objective>

<context>
Load for context:
- .gsd/milestones/plan-checker-report.md
- .gsd/milestones/gap-closure-plan.md
- subjects/polity/00-source-vault/keymap-01b.md
- subjects/polity/04-research/PART-1-COMPANY-RULE-PRACTICE-BANK.md
- subjects/polity/02-production/01b-company-rule.html
</context>

<tasks>

<task type="auto">
  <name>Integrate Permanent Settlement and 1793 Override into Chapter 01B Production HTML</name>
  <files>
    subjects/polity/02-production/01b-company-rule.html
    subjects/polity/01-blueprints/part-01/ch-01b/atoms/01B.4-charter-acts-1793-1853.md
  </files>
  <action>
    Update Station 4 in `01b-company-rule.html` and Atom 01B.4 blueprint:
    1. Ingest Bengal Regulation I of 1793: Lord Cornwallis Code, declaration of zamindars as absolute proprietors, 10/11th to EIC and 1/11th to Zamindar, and the Sunset Law auction mechanism.
    2. Ingest Charter Act 1793 (33 Geo. III, c. 52): Governor-General override over Bombay and Madras Governors when present; salaries of Board of Control staff charged to Indian revenues (statutory origin of the Drain of Wealth).
    3. Update Section 87 of 1833: Clarify that it was an eligibility non-discrimination declaration on paper, negated by the Court of Directors, whereas open competitive civil service exams were enacted under the Charter Act 1853 (Macaulay Committee of 1854).
    4. Add Non-Regulation tribal administrative tract origins (precursor to Schedules 5 and 6).
    AVOID: Any em-dash or en-dash characters; use standard hyphens or colons.
  </action>
  <verify>
    python tools/nodash.py "f:/Code by Akshat/mppsc/subjects/polity/02-production/01b-company-rule.html"
  </verify>
  <done>
    01b-company-rule.html contains all 70 keymap facts and passes nodash check with 0 hits.
  </done>
</task>

<task type="auto">
  <name>Embed Full Researcher 12-Question Practice Bank into Station 6</name>
  <files>
    subjects/polity/02-production/01b-company-rule.html
    subjects/polity/04-research/PART-1-COMPANY-RULE-PRACTICE-BANK.md
  </files>
  <action>
    Incorporate the verified Researcher question bank into Station 6 of `01b-company-rule.html`:
    1. Four 3-Markers (Diwani 1765, Act of Settlement 1781, Board of Control, Saint Helena Act 1833) with strict 15-20 word limits.
    2. Four 5-Markers (1773 Central Administration, 1784 Double Government, 1813 Free Trade & Education, 1853 Law-Making Machinery) with strict 50-60 word limits.
    3. Four 11-Markers (Parliamentary Control 1773 to 1853, 1833 Centralization Zenith, 1774-1781 Council vs Supreme Court conflict, 1793 Permanent Settlement state-building) with 200 word limits.
    4. Include confidence badges (Tier A statutory / Tier B documentary) and primary legal anchors.
  </action>
  <verify>
    python -c "c = open('subjects/polity/02-production/01b-company-rule.html', encoding='utf-8').read(); assert 'Permanent Settlement' in c; assert 'Sunset Law' in c; print('Station 6 verification passed')"
  </verify>
  <done>
    Station 6 renders all 12 model answers with rubric metadata and zero dashes.
  </done>
</task>

<task type="auto">
  <name>Live Preview Verification & Multi-AI War Room Stats Sync</name>
  <files>
    subjects/polity/blueprint-studio.html
  </files>
  <action>
    Validate live preview and synchronize studio stats:
    1. Confirm HTTP 200 on `http://127.0.0.1:8092/subjects/polity/02-production/01b-company-rule.html`.
    2. Confirm dynamic option switcher in `blueprint-studio.html` renders Options A, B, and C with gap-closed facts.
    3. Verify nodash across `blueprint-studio.html`.
  </action>
  <verify>
    python tools/nodash.py "f:/Code by Akshat/mppsc/subjects/polity/blueprint-studio.html"
  </verify>
  <done>
    Port 8092 serves updated chapter with HTTP 200; studio displays live visual previews for all options.
  </done>
</task>

</tasks>
