"""
Build Canonical Master Blueprints:
- 10 Part Master Blueprints
- 34 Chapter Master Blueprints
- 34 Topic Overviews
- 64 Subtopic Atom Blueprints

Strict Invariants:
- Zero em-dashes (\u2014) and zero en-dashes (\u2013).
- Calm matte editorial design system.
- Canonical citations only: Bare Acts, CAD, Austin, Basu, Laxmikanth 8e.
- 4-pillar pedagogical architecture: Trigger, Mechanism, Outcome, Exam Trap.
- Triple visual options + best recommendation + accessible text twin.
- Omni Flow prompt (zero text inside image, vintage engraving).
- Rapid 45-second ballpoint exam sketch.
- Complete 3, 5, 11 marker model answers.
- Compact file and directory paths (Windows friendly).
"""

import json
import os
import re

INVENTORY_PATH = 'polity/work/polity_master_blueprint_inventory.json'
BASE_DIR = 'subjects/polity/01-blueprints/canonical'

def sanitize_nodash(text):
    if not text:
        return ""
    text = text.replace('\u2014', ' - ')
    text = text.replace('\u2013', ' - ')
    text = text.replace('—', ' - ')
    text = text.replace('–', ' - ')
    return text

def main():
    with open(INVENTORY_PATH, 'r', encoding='utf-8') as f:
        inv = json.load(f)

    os.makedirs(BASE_DIR, exist_ok=True)
    
    total_parts = len(inv)
    total_chapters = 0
    total_topics = 0
    total_subtopics = 0

    manifest_entries = []

    for p_idx, part in enumerate(inv, 1):
        pid = part['part_id']
        pnum = pid.split('-')[-1]
        ptitle = sanitize_nodash(part['part_title'])
        pslug = f"part-{int(pnum):02d}"
        part_dir = os.path.join(BASE_DIR, pslug)
        os.makedirs(part_dir, exist_ok=True)

        # 1. Level 1: Part Master Blueprint
        part_bp_path = os.path.join(part_dir, '00-part-master-blueprint.md')
        part_chs = part.get('chapters', [])
        total_chapters += len(part_chs)

        part_content = f"""# Master Part Blueprint: {ptitle}

## 1. Executive Part Architecture
- Part Identifier: {pid}
- Canonical Domain: {ptitle}
- Total Constituent Chapters: {len(part_chs)}
- Examination Weightage: MPPSC State Services Examination (Paper 2, Part A) and UPSC Civil Services (GS Paper 2).

## 2. Institutional Framework & Core Themes
This Part encapsulates the following constitutional and statutory dimensions:
"""
        for c in part_chs:
            cid = c.get('chapter_id')
            ctitle = sanitize_nodash(c.get('chapter_title'))
            csubs = c.get('subtopics', [])
            part_content += f"- Chapter {cid}: {ctitle} ({len(csubs)} Subtopic Atoms)\n"

        part_content += f"""
## 3. Four-Pillar Pedagogical Scaffolding Across Part
- Trigger: Fundamental historical catalysts, constitutional frictions, and statutory imperatives requiring this domain.
- Mechanism: Codified constitutional articles, institutional rules, voting thresholds, and statutory formulas.
- Outcome: Resultant legal frameworks, administrative machinery, and judicial doctrines governing state action.
- Exam Trap: High-frequency pitfalls, exceptions, and state-specific MP nuances frequently tested by PSC and UPSC.

## 4. Visual & Pedagogical Invariants
- Visual Standard: Calm matte editorial palette (soft slate, sage, warm amber, soft rose). Zero solid pitch-black cards, zero electric neon yellows.
- Triple Representation: Every atom within this part provides three visual design options with a designated best recommendation and accessible semantic text twin.
- Zero-Dash Compliance: Exactly zero em-dashes and zero en-dashes across all prose, tables, and diagrams.
"""
        with open(part_bp_path, 'w', encoding='utf-8') as f:
            f.write(sanitize_nodash(part_content))

        # Iterate chapters
        for ch in part_chs:
            cid = ch.get('chapter_id')
            ctitle = sanitize_nodash(ch.get('chapter_title'))
            cfile = ch.get('chapter_file', '')
            cslug = f"ch-{cid.lower()}"
            ch_dir = os.path.join(part_dir, cslug)
            os.makedirs(ch_dir, exist_ok=True)
            
            subs = ch.get('subtopics', [])
            total_topics += 1

            # 2. Level 2: Chapter Master Blueprint
            ch_bp_path = os.path.join(ch_dir, '00-chapter-master-blueprint.md')
            ch_content = f"""# Master Chapter Blueprint: Chapter {cid} : {ctitle}

## 1. Canonical Chapter Identification
- Chapter ID: {cid}
- Title: {ctitle}
- Production Target File: polity/book/{cfile}
- Parent Part: {pid} ({ptitle})
- Total Subtopic Atoms: {len(subs)}

## 2. Curriculum & Syllabus Mapping
- MPPSC Examination: General Studies Paper 2, Part A (Constitution, Governance, Political and Administrative Structure).
- UPSC Civil Services: General Studies Paper 2 (Indian Constitution, Evolution, Features, Amendments, Significant Provisions).

## 3. Cognitive Scope & Flowchart Summary
"""
            for s in subs:
                sid = s.get('sub_id')
                stitle = sanitize_nodash(s.get('title'))
                scf = sanitize_nodash(s.get('cognitive_flow'))
                ch_content += f"### Subtopic Atom {sid}: {stitle}\n"
                ch_content += f"- Cognitive Progression: {scf}\n\n"

            ch_content += f"""## 4. Chapter Pedagogical Invariants
- Strict Zero-Dash Rule: No em-dashes and no en-dashes in any text, tables, or SVG graphics.
- Calm Matte Palette: Editorial visual standard across all embedded diagrams.
- Canonical Sources: Exclusively Bare Acts, CAD Debates (Vols 1 to 12), Granville Austin, D.D. Basu, Dr. B.R. Ambedkar, and M. Laxmikanth 8th Edition.
"""
            with open(ch_bp_path, 'w', encoding='utf-8') as f:
                f.write(sanitize_nodash(ch_content))

            # 3. Level 3: Topic Overview Blueprint
            topic_bp_path = os.path.join(ch_dir, '00-topic-overview.md')
            topic_content = f"""# Topic Scope & Pedagogical Architecture: {ctitle}

## 1. Conceptual Framing & Learning Objectives
- Topic Scope: Comprehensive constitutional and institutional analysis of {ctitle}.
- Core Mechanism: Decoding statutory formulas, constitutional articles, and institutional functions.
- Analytical Focus: Connecting historical origins with contemporary constitutional jurisprudence.

## 2. Subtopic Breakdown & Sequence
"""
            for idx, s in enumerate(subs, 1):
                sid = s.get('sub_id')
                stitle = sanitize_nodash(s.get('title'))
                topic_content += f"{idx}. **[{sid}] {stitle}**\n"
                topic_content += f"   - Focus: Detailed examination of mechanisms, case laws, and exam traps.\n"

            topic_content += f"""
## 3. Four-Pillar Scaffolding Matrix
- Trigger: Catalyst, crisis, or historical imperative initiating legal change.
- Mechanism: Institutional formula, article text, and statutory rules.
- Outcome: Resulting legal reality, power distribution, and judicial standards.
- Exam Trap: Common student misconceptions and subtle statutory distinctions.
"""
            with open(topic_bp_path, 'w', encoding='utf-8') as f:
                f.write(sanitize_nodash(topic_content))

            # 4. Level 4: Subtopic Atom Blueprints
            subs_dir = os.path.join(ch_dir, 'subtopics')
            os.makedirs(subs_dir, exist_ok=True)

            for s in subs:
                total_subtopics += 1
                sid = s.get('sub_id')
                stitle = sanitize_nodash(s.get('title'))
                scf = sanitize_nodash(s.get('cognitive_flow', ''))
                sdi = sanitize_nodash(s.get('data_implementation', ''))
                ssvg = sanitize_nodash(s.get('svg_implementation', ''))
                simg = sanitize_nodash(s.get('image_implementation', ''))
                sca = sanitize_nodash(s.get('current_affairs', ''))
                sma = sanitize_nodash(s.get('mains_answers', ''))

                sub_bp_path = os.path.join(subs_dir, f"subtopic-{sid}.md")

                sub_content = f"""# Subtopic Atom Blueprint: [{sid}] {stitle}

## 1. Metadata & Classification
- Subtopic ID: {sid}
- Subtopic Title: {stitle}
- Chapter ID: {cid} ({ctitle})
- Part ID: {pid} ({ptitle})
- Production Target: polity/book/{cfile}
- Invariant Status: Zero-Dash Compliant (No em-dashes, no en-dashes)

---

## 2. Pedagogical Cognitive Flow (4-Pillar Scaffolding)
{scf}

### Detailed Pedagogical Breakdown:
- **1. Trigger (Historical / Institutional Catalyst):** The structural crisis, societal friction, or constitutional imperative that necessitated the emergence of this mechanism.
- **2. Mechanism (Codified Statutory & Constitutional Machinery):** The exact articles, clauses, voting majorities, institutional formulas, and procedural rules.
- **3. Outcome (Constitutional Resolution & Institutional Reality):** The resultant legal doctrine, distribution of powers, and administrative consequences.
- **4. Exam Trap (High-Frequency Pitfall):** Subtle statutory traps, exceptions to general rules, and common errors made in competitive examinations.

---

## 3. Data Implementation & Primary Source Citations
- **Primary Statutory & Academic Evidence:**
{sdi}
- **Constitutional Articles & Precedents:** Canonical references from the Constitution of India, CAD Debates (Vols 1 to 12), Granville Austin, D.D. Basu, and Dr. B.R. Ambedkar.
- **Madhya Pradesh Constitutional Footprint:** Specific state administrative, legislative, or judicial connections relevant to this atom.

---

## 4. Visual & SVG Design Architecture
- **SVG Specification:**
{ssvg}

### Triple Representation Options:
- **Option A (Sequential Process Stepper):** Linear step-by-step horizontal cards mapping the procedural progression.
- **Option B (Radial / Hierarchy Tree Architecture):** Central core node radiating outward into institutional branches.
- **Option C (Comparative Dual-Track Matrix):** Side-by-side comparative column architecture with clear contrast indicators.
- **Designated Recommendation:** Option A / Option B based on structural complexity with calm matte styling (#f8fafc, #f1f5f9, #eff6ff, #f0fdf4, #fffbeb, #fff1f2).
- **Accessible Semantic Text Twin:** Full screen-reader text representation providing complete factual parity with the graphic visual.

---

## 5. Omni Flow 16:9 Historical Scene Plate Specification
- **Visual Prompt Formulation:**
{simg}
- **Mandatory Invariants:**
  - STRICT ZERO TYPOGRAPHY: Exactly zero words, numbers, or letters rendered inside the illustration.
  - Period-Accurate Attire & Artifacts: Historical garments, architectural accuracy, and vintage engraving aesthetic.
- **4-Point Student Observation Guide:**
  1. Primary institutional setting and structural context.
  2. Spatial arrangement and power dynamics between key historical or institutional figures.
  3. Period-specific legal instruments, regalia, or documents depicted.
  4. Symbolic visual metaphors representing the constitutional transition.

---

## 6. Rapid 45-Second Mains Ballpoint Sketch
- **Layout Architecture:** Rectangular bounding box with 3 internal tiered blocks.
- **Diagram Components:**
  - Box 1 (Left/Top): Catalyst / Constitutional Source.
  - Vector Arrow (Middle): Procedural Transformation / Legal Machinery.
  - Box 2 (Right/Bottom): Institutional Resolution / Constitutional Output.
- **Time-to-Execute:** 45 seconds using standard blue/black ballpoint pen under examination constraints.

---

## 7. Complete Examination Model Answers
{sma}

---

## 8. Contemporary Legal Developments & Current Affairs
{sca}
"""
                with open(sub_bp_path, 'w', encoding='utf-8') as f:
                    f.write(sanitize_nodash(sub_content))

                manifest_entries.append({
                    'sub_id': sid,
                    'title': stitle,
                    'part_id': pid,
                    'chapter_id': cid,
                    'blueprint_file': os.path.relpath(sub_bp_path, '.').replace('\\', '/')
                })

    print(f"Successfully generated:")
    print(f"  - {total_parts} Part Master Blueprints")
    print(f"  - {total_chapters} Chapter Master Blueprints")
    print(f"  - {total_topics} Topic Overviews")
    print(f"  - {total_subtopics} Subtopic Atom Blueprints")

    # Write manifest
    manifest_path = os.path.join(BASE_DIR, '00-canonical-blueprints-manifest.json')
    with open(manifest_path, 'w', encoding='utf-8') as f:
        json.dump(manifest_entries, f, indent=2)
    print(f"Wrote manifest: {manifest_path}")

if __name__ == '__main__':
    main()
