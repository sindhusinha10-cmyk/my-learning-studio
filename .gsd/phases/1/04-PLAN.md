---
phase: 1
plan: 4
wave: 3
depends_on: ["03"]
files_modified:
  - subjects/polity/02-production/_temp/01c-station-1-2.html
  - subjects/polity/02-production/_temp/01c-station-3-4.html
  - subjects/polity/02-production/_temp/01c-station-5-6.html
  - subjects/polity/02-production/01c-crown-rule.html
autonomous: true
user_setup: []

must_haves:
  truths:
    - "Chapter 01C production HTML assembled from modular station fragments in _temp/."
    - "Four inline SVGs embedded with viewBox, accessible text twins, and 45-second ballpoint sketches."
    - "All 80 Fact IDs rendered across statutory narratives and model answers."
    - "Zero em-dashes and zero en-dashes across all production HTML files."
  artifacts:
    - subjects/polity/02-production/01c-crown-rule.html
---

# Plan 1.4: Chapter 01C Multi-Agent Production Assembly & Inline SVGs

<objective>
Execute the multi-agent production build of Chapter 01C (Crown Rule and Transfer of Power 1858 to 1947). Compile the six instructional stations into temporary HTML fragments, embed four production inline SVGs (Crown Command Architecture, Separate Electorates Matrix, Provincial Dyarchy Two-Track Swimlane, and the 1935 Federal Chassis Stepper), concatenate into `subjects/polity/02-production/01c-crown-rule.html`, and verify on port 8092.

Purpose: Deliver the second published chapter of the Constitutional History Trilogy.
Output: Master production textbook file `subjects/polity/02-production/01c-crown-rule.html`.
</objective>

<context>
Load for context:
- subjects/polity/01-blueprints/part-01/ch-01c/00-chapter-01c-master-blueprint.md
- subjects/polity/01-blueprints/part-01/ch-01c/atoms/
- subjects/polity/02-production/01b-company-rule.html (benchmark layout)
</context>

<tasks>

<task type="auto">
  <name>Compile Station Fragments in _temp Directory</name>
  <files>
    subjects/polity/02-production/_temp/01c-station-1-2.html
    subjects/polity/02-production/_temp/01c-station-3-4.html
    subjects/polity/02-production/_temp/01c-station-5-6.html
  </files>
  <action>
    Compile modular station fragments:
    1. Fragment 1 (Stations 1 &amp; 2): 1858 Crown Takeover, 1861 Portfolio System &amp; Ordinances, 1892 Councils. Embed Imperial Crown Command Architecture inline SVG (viewBox 0 0 950 400).
    2. Fragment 2 (Stations 3 &amp; 4): 1909 Morley-Minto Reforms &amp; Separate Electorates, 1919 Montford Dyarchy &amp; Bicameralism, 1932 Poona Pact. Embed Separate Electorates Matrix SVG and Provincial Dyarchy Swimlane SVG.
    3. Fragment 3 (Stations 5 &amp; 6): 1935 GOI Act Federal Chassis, 1947 Indian Independence Act, Complete Model Answer Bank (3m, 5m, 11m), and Master Crown Comparison Matrix. Embed 1935 Federal Chassis Stepper SVG.
    AVOID: Any em-dash or en-dash characters.
  </action>
  <verify>
    python tools/nodash.py "f:/Code by Akshat/mppsc/subjects/polity/02-production/_temp/01c-station-1-2.html"
  </verify>
  <done>
    All three fragments exist in _temp/, contain valid inline SVGs, and pass nodash checks.
  </done>
</task>

<task type="auto">
  <name>Concatenate and Polish Master Production HTML</name>
  <files>
    subjects/polity/02-production/01c-crown-rule.html
  </files>
  <action>
    Merge the three fragments into the final production textbook chapter:
    1. Standard HTML5 head with StudyForge design tokens, responsive CSS, and reading progress bar.
    2. Chapter header with metadata (Crown Rule 1858 to 1947, 80 Fact IDs, reading time 35 min).
    3. Seamless insertion of Stations 1 through 6.
    4. Clean footer with backward navigation link to Chapter 01B and forward link to Chapter 02.
  </action>
  <verify>
    python tools/nodash.py "f:/Code by Akshat/mppsc/subjects/polity/02-production/01c-crown-rule.html"
  </verify>
  <done>
    01c-crown-rule.html is complete (>50 KB), clean of dashes, and renders all stations with SVGs.
  </done>
</task>

<task type="auto">
  <name>Live Preview Verification on Local Server</name>
  <files>
    subjects/polity/blueprint-studio.html
  </files>
  <action>
    Test HTTP 200 response on local preview server:
    1. Request `http://127.0.0.1:8092/subjects/polity/02-production/01c-crown-rule.html`.
    2. Confirm HTTP status 200 and complete rendered payload.
    3. Update `blueprint-studio.html` header actions with a green pill linking directly to `01c-crown-rule.html`.
  </action>
  <verify>
    python -c "import urllib.request; r = urllib.request.urlopen('http://127.0.0.1:8092/subjects/polity/02-production/01c-crown-rule.html'); assert r.status == 200; print('Port 8092 verification passed')"
  </verify>
  <done>
    Chapter 01C is live, returns HTTP 200, and is directly accessible from the Blueprint Studio.
  </done>
</task>

</tasks>

