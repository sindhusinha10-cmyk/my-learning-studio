# tools/patch_app_blueprint.py
# Cleanly updates subjects/polity/app.py blueprint_page implementation
# Zero-Dash rule strictly enforced.

import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP_PATH = os.path.join(BASE_DIR, "subjects", "polity", "app.py")

with open(APP_PATH, "r", encoding="utf-8") as f:
    content = f.read()

start_marker = '@app.get("/blueprint", response_class=HTMLResponse)'
end_marker = '@app.get("/book-coverage", response_class=HTMLResponse)'

if start_marker not in content or end_marker not in content:
    print("Error: Could not locate markers in app.py")
    sys.exit(1)

pre_code = content.split(start_marker)[0]
post_code = end_marker + content.split(end_marker)[1]

new_blueprint_code = '''@app.get("/blueprint", response_class=HTMLResponse)
async def blueprint_page(
    selected: str = Query("01.1.1"),
    chapter: str = Query("01"),
    level: str = Query("atom"),
    option: str = Query("A")
):
    # Normalize level
    if level not in ["chapter", "topic", "subtopic", "atom"]:
        level = "atom"

    # Normalize chapter
    if not chapter or chapter == "all":
        chapter = "01"

    # Build clean chapters list directly from CHAPTERS_CATALOG
    chapters_map = {}
    for ch_id, ch_data in sorted(CHAPTERS_CATALOG.items()):
        if ch_id in ["01A", "01B", "01C"]:
            continue
        if len(ch_id) == 2 and (ch_id.isdigit() or ch_id.startswith("0")):
            chapters_map[ch_id] = f"Chapter {ch_id}: {ch_data.get('title', '')}"

    chapter_options_html = ""
    for ch_id in sorted(chapters_map.keys()):
        ch_name = chapters_map[ch_id]
        sel_attr = " selected" if ch_id == chapter else ""
        chapter_options_html += f'<option value="{ch_id}"{sel_attr}>{ch_name}</option>'

    # LEVEL SWITCHER TABS HTML
    level_tabs_html = f"""
    <div style="display: flex; gap: 0.35rem; background: var(--bg); padding: 0.35rem; border-radius: 8px; border: 1px solid var(--border); margin-bottom: 1rem;">
      <a href="/blueprint?chapter={chapter}&level=chapter&selected={selected}&option={option}" class="btn" style="flex: 1; text-align: center; font-size: 0.76rem; font-weight: 800; padding: 0.45rem 0.5rem; background: {'var(--accent)' if level == 'chapter' else '#ffffff'}; color: {'#ffffff' if level == 'chapter' else 'var(--text)'}; border: 1px solid {'var(--accent)' if level == 'chapter' else 'var(--border)'}; text-decoration: none; border-radius: 6px;">
        1. Chapter Plan
      </a>
      <a href="/blueprint?chapter={chapter}&level=topic&selected={selected}&option={option}" class="btn" style="flex: 1; text-align: center; font-size: 0.76rem; font-weight: 800; padding: 0.45rem 0.5rem; background: {'var(--accent)' if level == 'topic' else '#ffffff'}; color: {'#ffffff' if level == 'topic' else 'var(--text)'}; border: 1px solid {'var(--accent)' if level == 'topic' else 'var(--border)'}; text-decoration: none; border-radius: 6px;">
        2. Topic Plan
      </a>
      <a href="/blueprint?chapter={chapter}&level=subtopic&selected={selected}&option={option}" class="btn" style="flex: 1; text-align: center; font-size: 0.76rem; font-weight: 800; padding: 0.45rem 0.5rem; background: {'var(--accent)' if level == 'subtopic' else '#ffffff'}; color: {'#ffffff' if level == 'subtopic' else 'var(--text)'}; border: 1px solid {'var(--accent)' if level == 'subtopic' else 'var(--border)'}; text-decoration: none; border-radius: 6px;">
        3. Subtopic Plan
      </a>
      <a href="/blueprint?chapter={chapter}&level=atom&selected={selected}&option={option}" class="btn" style="flex: 1; text-align: center; font-size: 0.76rem; font-weight: 800; padding: 0.45rem 0.5rem; background: {'var(--accent)' if level == 'atom' else '#ffffff'}; color: {'#ffffff' if level == 'atom' else 'var(--text)'}; border: 1px solid {'var(--accent)' if level == 'atom' else 'var(--border)'}; text-decoration: none; border-radius: 6px;">
        4. Sub-Atomic Live Page
      </a>
    </div>
    """

    sidebar_items_html = ""
    content_panel_html = ""

    # =========================================================================
    # TIER 1: CHAPTER LEVEL
    # =========================================================================
    if level == "chapter":
        ch_obj = CHAPTERS_CATALOG.get(chapter, CHAPTERS_CATALOG["01"])
        
        # Sidebar lists all chapters
        for ch_id in sorted(chapters_map.keys()):
            is_sel = (ch_id == chapter)
            active_class = "active" if is_sel else ""
            ch_title = chapters_map[ch_id]
            sidebar_items_html += f"""
            <div class="subtopic-nav-item {active_class}" onclick="location.href='/blueprint?chapter={ch_id}&level=chapter'" style="padding: 0.65rem 0.75rem; border-radius: 6px; margin-bottom: 0.35rem; cursor: pointer; background: {'var(--accent-light)' if is_sel else '#ffffff'}; color: {'var(--accent)' if is_sel else 'var(--text)'}; border: 1px solid {'var(--accent-border)' if is_sel else 'var(--border)'}; font-weight: {'700' if is_sel else '500'};">
              <div style="font-size: 0.7rem; font-family: var(--font-mono); color: {'var(--accent)' if is_sel else 'var(--text-muted)'}; font-weight: 800;">CHAPTER {ch_id}</div>
              <div style="font-weight: 700; font-size: 0.82rem; line-height: 1.35; margin-top: 0.15rem;">{ch_title}</div>
            </div>
            """

        vis = ch_obj.get("visual_planning", {})
        svg_plan = vis.get("svg_mindmap", {})
        scene_plan = vis.get("scene_plate_16_9", {})

        guide_items = "".join([f'<li style="margin-bottom: 0.3rem;">{g}</li>' for g in scene_plan.get("student_guide", [])])
        node_badges = "".join([f'<span class="badge badge-blue" style="font-size: 0.72rem; margin-bottom: 0.3rem;">{n["label"]}</span>' for n in svg_plan.get("nodes", [])])

        # Topics list cards
        topic_cards_html = ""
        for t in ch_obj.get("topics", []):
            t_id = t.get("topic_id", "")
            sub_count = len(t.get("subtopics", []))
            topic_cards_html += f"""
            <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 8px; padding: 1.15rem; margin-bottom: 0.85rem; box-shadow: 0 1px 2px rgba(0,0,0,0.02);">
              <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.4rem;">
                <div>
                  <span class="badge badge-purple" style="font-size: 0.68rem; font-weight: 800;">TOPIC {t_id}</span>
                  <h4 style="font-size: 1.05rem; font-weight: 800; color: var(--text); margin-top: 0.2rem;">{t.get('title', '')}</h4>
                </div>
                <span class="badge badge-blue">{sub_count} Subtopics</span>
              </div>
              <p style="font-size: 0.84rem; color: var(--text-secondary); line-height: 1.5; margin-bottom: 0.75rem;">
                {t.get('scope', '')}
              </p>
              <div style="display: flex; justify-content: space-between; align-items: center; border-top: 1px solid var(--border); padding-top: 0.65rem;">
                <span style="font-size: 0.76rem; color: var(--text-muted);"><strong>Statutes:</strong> {t.get('statutes', 'Historical & Constitutional Charters')}</span>
                <a href="/blueprint?chapter={chapter}&level=topic&selected={t_id}" class="btn btn-primary" style="font-size: 0.75rem; padding: 0.35rem 0.75rem;">
                  Explore Topic Plan &rarr;
                </a>
              </div>
            </div>
            """

        content_panel_html = f"""
        <!-- CHAPTER HEADER -->
        <div style="background: linear-gradient(135deg, var(--navy) 0%, #1e3a8a 100%); color: #ffffff; padding: 1.5rem 1.75rem; border-radius: 10px; margin-bottom: 1.5rem;">
          <span class="badge badge-purple" style="font-size: 0.72rem; font-weight: 800; text-transform: uppercase;">TIER 1 CHAPTER BLUEPRINT</span>
          <h2 style="font-size: 1.6rem; font-weight: 900; color: #ffffff; margin-top: 0.35rem;">Chapter {ch_obj.get('id', chapter)}: {ch_obj.get('title', '')}</h2>
          <div style="font-size: 0.85rem; color: #cbd5e1; margin-top: 0.4rem; line-height: 1.5;">{ch_obj.get('thesis', '')}</div>
          <div style="display: flex; gap: 1rem; margin-top: 1rem; font-size: 0.78rem; border-top: 1px solid rgba(255,255,255,0.15); padding-top: 0.75rem; flex-wrap: wrap;">
            <span><strong>Scope:</strong> {ch_obj.get('exam_scope', '')}</span>
            <span><strong>Authorities:</strong> {ch_obj.get('primary_authorities', '')}</span>
          </div>
        </div>

        <!-- TOPICS IN THIS CHAPTER -->
        <div style="margin-bottom: 1.5rem;">
          <h3 style="font-size: 1.1rem; font-weight: 800; color: var(--text); margin-bottom: 0.75rem; display: flex; align-items: center; gap: 0.4rem;">
            <span>📚 Canonical Topics in Chapter {ch_obj.get('id', chapter)}</span>
          </h3>
          {topic_cards_html}
        </div>

        <!-- CHAPTER VISUAL PLANNING 1: MINDMAP SVG -->
        <div class="card" style="margin-bottom: 1.5rem; padding: 1.25rem;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem;">
            <h3 style="font-size: 1.05rem; font-weight: 800; color: var(--text); display: flex; align-items: center; gap: 0.4rem;">
              <span>📐 Chapter Visual Plan 1: Master Cognitive Mindmap SVG</span>
            </h3>
            <span class="badge badge-emerald">Layout: {svg_plan.get('layout', 'Radial Mindmap')}</span>
          </div>
          <p style="font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 0.75rem;">
            <strong>SVG Canvas:</strong> ViewBox <code>{svg_plan.get('viewbox', '0 0 1200 600')}</code> | Calm Matte Theme (#0f172a, #2563eb, #059669, #d97706)
          </p>
          <div style="background: var(--bg); border: 1px solid var(--border); border-radius: 6px; padding: 0.85rem; margin-bottom: 0.75rem;">
            <strong style="font-size: 0.8rem; color: var(--text); display: block; margin-bottom: 0.4rem;">Constitutional Milestone Node Matrix:</strong>
            <div style="display: flex; flex-wrap: wrap; gap: 0.35rem;">
              {node_badges}
            </div>
          </div>
          <div style="background: var(--emerald-light); border: 1px solid var(--emerald-border); border-radius: 6px; padding: 0.75rem 1rem; font-size: 0.82rem; color: #065f46;">
            <strong>Accessible Semantic Text Twin (Screen-Reader Parity):</strong><br>
            {svg_plan.get('accessible_twin', 'Full chronological timeline connecting imperial charters to democratic sovereignty.')}
          </div>
        </div>

        <!-- CHAPTER VISUAL PLANNING 2: 16:9 ERA HERO SCENE PLATE -->
        <div class="card" style="margin-bottom: 1.5rem; padding: 1.25rem;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem;">
            <h3 style="font-size: 1.05rem; font-weight: 800; color: var(--text); display: flex; align-items: center; gap: 0.4rem;">
              <span>🎨 Chapter Visual Plan 2: 16:9 Era Hero Scene Plate Specification</span>
            </h3>
            <span class="badge badge-amber">Omni Flow Master Prompt</span>
          </div>
          <div style="background: #ffffff; border: 1.5px dashed var(--border); border-radius: 8px; padding: 1.25rem; margin-bottom: 0.85rem;">
            <div style="font-size: 0.75rem; font-weight: 800; color: var(--accent); text-transform: uppercase; margin-bottom: 0.25rem;">Prompt Formulation (Strict Zero Typography Invariant):</div>
            <p style="font-size: 0.85rem; color: var(--text); font-style: italic; line-height: 1.5;">
              "{scene_plan.get('prompt', '')}"
            </p>
          </div>
          <div style="background: var(--amber-light); border: 1px solid var(--amber-border); border-radius: 6px; padding: 0.85rem 1rem;">
            <strong style="font-size: 0.82rem; color: #92400e; display: block; margin-bottom: 0.35rem;">4-Point Student Observation Guide:</strong>
            <ul style="margin: 0; padding-left: 1.2rem; font-size: 0.82rem; color: #78350f; line-height: 1.5;">
              {guide_items}
            </ul>
          </div>
        </div>

        <div style="text-align: right;">
          <a href="/blueprint?chapter={chapter}&level=topic" class="btn btn-primary">
            Next: Explore Topics in Chapter {chapter} &rarr;
          </a>
        </div>
        """

    # =========================================================================
    # TIER 2: TOPIC LEVEL
    # =========================================================================
    elif level == "topic":
        ch_topics = [t for t_id, t in TOPICS_CATALOG.items() if t.get("chapter_id") == chapter]
        if not ch_topics:
            ch_topics = [t for t_id, t in TOPICS_CATALOG.items() if t.get("chapter_id") == "01"]
        
        # Find active topic
        topic_obj = None
        if selected in TOPICS_CATALOG:
            topic_obj = TOPICS_CATALOG[selected]
        elif selected in SUBTOPICS_CATALOG:
            t_id = SUBTOPICS_CATALOG[selected].get("topic_id", "")
            topic_obj = TOPICS_CATALOG.get(t_id)
        if not topic_obj and ch_topics:
            topic_obj = ch_topics[0]

        sel_topic_id = topic_obj.get("topic_id", topic_obj.get("id", ""))

        # Sidebar lists topics
        for t in ch_topics:
            t_id = t.get("topic_id", t.get("id", ""))
            is_sel = (t_id == sel_topic_id)
            active_class = "active" if is_sel else ""
            sidebar_items_html += f"""
            <div class="subtopic-nav-item {active_class}" onclick="location.href='/blueprint?chapter={chapter}&level=topic&selected={t_id}'" style="padding: 0.65rem 0.75rem; border-radius: 6px; margin-bottom: 0.35rem; cursor: pointer; background: {'var(--accent-light)' if is_sel else '#ffffff'}; color: {'var(--accent)' if is_sel else 'var(--text)'}; border: 1px solid {'var(--accent-border)' if is_sel else 'var(--border)'}; font-weight: {'700' if is_sel else '500'};">
              <div style="font-size: 0.7rem; font-family: var(--font-mono); color: {'var(--accent)' if is_sel else 'var(--text-muted)'}; font-weight: 800;">TOPIC {t_id}</div>
              <div style="font-weight: 700; font-size: 0.82rem; line-height: 1.35; margin-top: 0.15rem;">{t.get('title', '')}</div>
            </div>
            """

        vis = topic_obj.get("visual_planning", {})
        svg_topic = vis.get("svg_topic", {})
        scene_plate = vis.get("scene_plate", {})
        guide_items = "".join([f'<li style="margin-bottom: 0.3rem;">{g}</li>' for g in scene_plate.get("student_guide", [])])

        # Subtopics in this topic
        subs_html = ""
        for sub in topic_obj.get("subtopics", []):
            s_id = sub.get("subtopic_id", "")
            subs_html += f"""
            <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 8px; padding: 1rem; margin-bottom: 0.75rem;">
              <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.35rem;">
                <span class="badge badge-emerald" style="font-size: 0.68rem; font-weight: 800;">SUBTOPIC {s_id}</span>
                <div style="display: flex; gap: 0.3rem;">
                  <a href="/blueprint?chapter={chapter}&level=subtopic&selected={s_id}" class="btn btn-outline" style="font-size: 0.72rem; padding: 0.25rem 0.6rem;">
                    3-Way Options &rarr;
                  </a>
                  <a href="/blueprint?chapter={chapter}&level=atom&selected={s_id}" class="btn btn-primary" style="font-size: 0.72rem; padding: 0.25rem 0.6rem;">
                    Live Page &rarr;
                  </a>
                </div>
              </div>
              <h4 style="font-size: 0.95rem; font-weight: 800; color: var(--text); margin-bottom: 0.4rem;">{sub.get('title', '')}</h4>
              <p style="font-size: 0.82rem; color: var(--text-secondary); line-height: 1.45; margin: 0;">
                <strong>Trigger:</strong> {sub.get('trigger', '')[:140]}...
              </p>
            </div>
            """

        content_panel_html = f"""
        <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 10px; padding: 1.5rem; margin-bottom: 1.5rem; box-shadow: 0 1px 3px rgba(0,0,0,0.03);">
          <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.75rem;">
            <div>
              <span class="badge badge-purple" style="font-size: 0.72rem; font-weight: 800;">TIER 2 TOPIC BLUEPRINT</span>
              <h2 style="font-size: 1.35rem; font-weight: 900; color: var(--text); margin-top: 0.25rem;">{topic_obj.get('title', '')}</h2>
            </div>
            <span class="badge badge-blue">Chapter {chapter}</span>
          </div>
          <p style="font-size: 0.88rem; color: var(--text-secondary); line-height: 1.55; margin-bottom: 1rem;">
            {topic_obj.get('scope', '')}
          </p>
          <div style="background: var(--bg); border: 1px solid var(--border); border-radius: 6px; padding: 0.65rem 0.85rem; font-size: 0.8rem; color: var(--text);">
            <strong>Statutory Authorities:</strong> {topic_obj.get('statutes', '')}
          </div>
        </div>

        <!-- SUBTOPICS GRID -->
        <div style="margin-bottom: 1.5rem;">
          <h3 style="font-size: 1.05rem; font-weight: 800; color: var(--text); margin-bottom: 0.75rem;">
            📑 Subtopics in this Topic ({len(topic_obj.get('subtopics', []))} Units)
          </h3>
          {subs_html}
        </div>

        <!-- TOPIC VISUAL 1: COMPARATIVE STEPPER SVG -->
        <div class="card" style="margin-bottom: 1.5rem; padding: 1.25rem;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem;">
            <h3 style="font-size: 1.05rem; font-weight: 800; color: var(--text);">📐 Topic Visual Plan 1: {svg_topic.get('title', 'Comparative Stepper SVG')}</h3>
            <span class="badge badge-emerald">Layout: {svg_topic.get('layout', 'Comparative Matrix')}</span>
          </div>
          <div style="background: var(--emerald-light); border: 1px solid var(--emerald-border); border-radius: 6px; padding: 0.75rem 1rem; font-size: 0.82rem; color: #065f46; margin-bottom: 0.75rem;">
            <strong>Accessible Semantic Text Twin:</strong><br>
            {svg_topic.get('accessible_twin', 'Statutory progression tracking legal powers and devolution.')}
          </div>
        </div>

        <!-- TOPIC VISUAL 2: HISTORICAL SCENE PLATE -->
        <div class="card" style="margin-bottom: 1.5rem; padding: 1.25rem;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem;">
            <h3 style="font-size: 1.05rem; font-weight: 800; color: var(--text);">🎨 Topic Visual Plan 2: {scene_plate.get('title', 'Historical Scene')}</h3>
            <span class="badge badge-amber">16:9 Engraving Card</span>
          </div>
          <div style="background: #ffffff; border: 1.5px dashed var(--border); border-radius: 8px; padding: 1rem; margin-bottom: 0.75rem; font-style: italic; font-size: 0.85rem;">
            "{scene_plate.get('prompt', '')}"
          </div>
          <div style="background: var(--amber-light); border: 1px solid var(--amber-border); border-radius: 6px; padding: 0.75rem 1rem;">
            <strong style="font-size: 0.8rem; color: #92400e; display: block; margin-bottom: 0.25rem;">Student Observation Guide:</strong>
            <ul style="margin: 0; padding-left: 1.2rem; font-size: 0.82rem; color: #78350f; line-height: 1.5;">
              {guide_items}
            </ul>
          </div>
        </div>

        <div style="display: flex; justify-content: space-between;">
          <a href="/blueprint?chapter={chapter}&level=chapter" class="btn btn-outline">&larr; Back to Chapter Plan</a>
          <a href="/blueprint?chapter={chapter}&level=subtopic&selected={sel_topic_id}.1" class="btn btn-primary">Next: Explore Subtopics &rarr;</a>
        </div>
        """

    # =========================================================================
    # TIER 3: SUBTOPIC LEVEL (3-WAY PEDAGOGICAL REPRESENTATION OPTIONS)
    # =========================================================================
    elif level == "subtopic":
        sub_list = [s for s in SUBTOPICS_CATALOG.values() if s.get("chapter_id") == chapter]
        if not sub_list:
            sub_list = [s for s in SUBTOPICS_CATALOG.values() if s.get("chapter_id") == "01"]

        # Resolve selected subtopic
        sub_obj = SUBTOPICS_CATALOG.get(selected)
        if not sub_obj and selected in SUBATOMIC_ATOMS_ENRICHED:
            s_id = SUBATOMIC_ATOMS_ENRICHED[selected].get("subtopic_id")
            sub_obj = SUBTOPICS_CATALOG.get(s_id)
        if not sub_obj and sub_list:
            sub_obj = sub_list[0]

        sel_sub_id = sub_obj.get("subtopic_id", sub_obj.get("id", "01.1.1"))

        # Sidebar lists all subtopics
        for s in sub_list:
            s_id = s.get("subtopic_id", s.get("id", ""))
            is_sel = (s_id == sel_sub_id)
            active_class = "active" if is_sel else ""
            sidebar_items_html += f"""
            <div class="subtopic-nav-item {active_class}" onclick="location.href='/blueprint?chapter={chapter}&level=subtopic&selected={s_id}&option={option}'" style="padding: 0.65rem 0.75rem; border-radius: 6px; margin-bottom: 0.35rem; cursor: pointer; background: {'var(--accent-light)' if is_sel else '#ffffff'}; color: {'var(--accent)' if is_sel else 'var(--text)'}; border: 1px solid {'var(--accent-border)' if is_sel else 'var(--border)'}; font-weight: {'700' if is_sel else '500'};">
              <div style="font-size: 0.7rem; font-family: var(--font-mono); color: {'var(--accent)' if is_sel else 'var(--text-muted)'}; font-weight: 800;">SUBTOPIC {s_id}</div>
              <div style="font-weight: 700; font-size: 0.82rem; line-height: 1.35; margin-top: 0.15rem;">{s.get('title', '')}</div>
            </div>
            """

        # 3-Way Representation Options rendering
        options = sub_obj.get("options", [])
        if not options:
            options = [
                {"id": "A", "name": "Option A (Interactive Chronological Stepper)", "desc": "Step-by-step milestone progression mapping triggers, legal machinery, and outcomes."},
                {"id": "B", "name": "Option B (Statutory Comparative Matrix)", "desc": "Dimension-by-dimension comparative analysis highlighting powers, limits, and judicial checks."},
                {"id": "C", "name": "Option C (Institutional Mechanism Radial Flowchart)", "desc": "Authority and power hierarchy diagram illustrating executive-legislative-judicial balance."}
            ]

        options_cards_html = ""
        for opt in options:
            opt_id = opt.get("id", "A")
            is_active_opt = (opt_id == option)
            border_style = "2px solid var(--accent)" if is_active_opt else "1px solid var(--border)"
            badge_bg = "var(--accent)" if is_active_opt else "var(--text-muted)"
            
            # Recommendation rationale
            rec_tag = ""
            if opt_id == "A":
                rec_tag = '<span class="badge badge-blue" style="font-size: 0.68rem;">Recommended for Prelims Quick Recall</span>'
            elif opt_id == "B":
                rec_tag = '<span class="badge badge-emerald" style="font-size: 0.68rem;">Recommended for 5-Marker Comparison</span>'
            else:
                rec_tag = '<span class="badge badge-purple" style="font-size: 0.68rem;">Recommended for 11-Marker Structural Synthesis</span>'

            options_cards_html += f"""
            <div style="background: #ffffff; border: {border_style}; border-radius: 8px; padding: 1.15rem; margin-bottom: 0.85rem; box-shadow: 0 1px 2px rgba(0,0,0,0.02);">
              <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem; flex-wrap: wrap; gap: 0.4rem;">
                <div style="display: flex; align-items: center; gap: 0.5rem;">
                  <span class="badge" style="background: {badge_bg}; color: #ffffff; font-weight: 800; font-size: 0.72rem;">OPTION {opt_id}</span>
                  <strong style="font-size: 0.95rem; color: var(--text);">{opt.get('name', '')}</strong>
                </div>
                {rec_tag}
              </div>
              <p style="font-size: 0.86rem; color: var(--text-secondary); line-height: 1.5; margin-bottom: 0.85rem;">
                {opt.get('desc', '')}
              </p>
              <div style="display: flex; justify-content: flex-end; gap: 0.4rem;">
                <a href="/blueprint?chapter={chapter}&level=atom&selected={sel_sub_id}&option={opt_id}" class="btn btn-primary" style="font-size: 0.76rem; padding: 0.35rem 0.85rem;">
                  Adopt Option {opt_id} in Live Page &rarr;
                </a>
              </div>
            </div>
            """

        content_panel_html = f"""
        <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 10px; padding: 1.5rem; margin-bottom: 1.5rem; box-shadow: 0 1px 3px rgba(0,0,0,0.03);">
          <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.75rem;">
            <div>
              <span class="badge badge-purple" style="font-size: 0.72rem; font-weight: 800;">TIER 3 SUBTOPIC BLUEPRINT</span>
              <h2 style="font-size: 1.35rem; font-weight: 900; color: var(--text); margin-top: 0.25rem;">{sub_obj.get('title', '')}</h2>
            </div>
            <span class="badge badge-emerald">Subtopic {sel_sub_id}</span>
          </div>

          <!-- 4 PILLARS SUMMARY -->
          <div style="margin-top: 1rem;">
            <div class="pillar-box pillar-why">
              <strong style="display: block; font-size: 0.75rem; text-transform: uppercase; margin-bottom: 0.2rem;">1. Historical / Constitutional Catalyst (Trigger):</strong>
              {sub_obj.get('trigger', '')}
            </div>
            <div class="pillar-box pillar-how">
              <strong style="display: block; font-size: 0.75rem; text-transform: uppercase; margin-bottom: 0.2rem;">2. Statutory Machinery &amp; Rules (Mechanism):</strong>
              {sub_obj.get('mechanism', '')}
            </div>
            <div class="pillar-box pillar-outcome">
              <strong style="display: block; font-size: 0.75rem; text-transform: uppercase; margin-bottom: 0.2rem;">3. Constitutional Outcome &amp; 1950 Continuity (Result):</strong>
              {sub_obj.get('outcome', '')}
            </div>
            <div class="pillar-box pillar-trap">
              <strong style="display: block; font-size: 0.75rem; text-transform: uppercase; margin-bottom: 0.2rem;">4. Forensic Distinction (Exam Trap):</strong>
              {sub_obj.get('exam_trap', '')}
            </div>
          </div>
        </div>

        <!-- 3-WAY PEDAGOGICAL REPRESENTATION OPTIONS -->
        <div style="margin-bottom: 1.5rem;">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem;">
            <div>
              <h3 style="font-size: 1.1rem; font-weight: 800; color: var(--text);">
                🎨 3-Way Pedagogical Representation Options &amp; Recommendations
              </h3>
              <p style="font-size: 0.8rem; color: var(--text-muted); margin-top: 0.15rem;">
                Select between 3 distinct presentation strategies calibrated for different MPPSC / UPSC evaluation formats.
              </p>
            </div>
          </div>
          {options_cards_html}
        </div>

        <div style="display: flex; justify-content: space-between; margin-top: 1.5rem;">
          <a href="/blueprint?chapter={chapter}&level=topic" class="btn btn-outline">&larr; Back to Topic Plan</a>
          <a href="/blueprint?chapter={chapter}&level=atom&selected={sel_sub_id}&option={option}" class="btn btn-primary" style="background: var(--accent); padding: 0.5rem 1.25rem;">
            🚀 Open Sub-Atomic Live Page Preview &rarr;
          </a>
        </div>
        """

    # =========================================================================
    # TIER 4: SUB-ATOMIC ATOM LEVEL (SIMULATED BOOK PAGE LAYOUT)
    # =========================================================================
    else:
        sub_list = [s for s in SUBTOPICS_CATALOG.values() if s.get("chapter_id") == chapter]
        if not sub_list:
            sub_list = [s for s in SUBTOPICS_CATALOG.values() if s.get("chapter_id") == "01"]

        # Resolve atom
        enriched = SUBATOMIC_ATOMS_ENRICHED.get(selected)
        if not enriched and selected in SUBTOPICS_CATALOG:
            sub_o = SUBTOPICS_CATALOG[selected]
            atoms = sub_o.get("subatomic_atoms", [])
            if atoms:
                enriched = atoms[0]
        if not enriched and sub_list:
            first_s = sub_list[0]
            selected = first_s.get("subtopic_id", "01.1.1")
            enriched = SUBATOMIC_ATOMS_ENRICHED.get(selected)

        # Sidebar lists all atoms
        for s in sub_list:
            s_id = s.get("subtopic_id", s.get("id", ""))
            is_sel = (s_id == selected) or (enriched and enriched.get("subtopic_id") == s_id)
            active_class = "active" if is_sel else ""
            sidebar_items_html += f"""
            <div class="subtopic-nav-item {active_class}" onclick="location.href='/blueprint?chapter={chapter}&level=atom&selected={s_id}&option={option}'" style="padding: 0.6rem 0.75rem; border-radius: 6px; margin-bottom: 0.35rem; cursor: pointer; background: {'var(--accent-light)' if is_sel else '#ffffff'}; color: {'var(--accent)' if is_sel else 'var(--text)'}; border: 1px solid {'var(--accent-border)' if is_sel else 'var(--border)'}; font-weight: {'700' if is_sel else '500'};">
              <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.15rem;">
                <span style="font-size: 0.7rem; font-family: var(--font-mono); color: {'var(--accent)' if is_sel else 'var(--text-muted)'}; font-weight: 700;">Atom {s_id}</span>
                <span style="font-size: 0.65rem; color: var(--text-muted);">Chapter {chapter}</span>
              </div>
              <div style="font-weight: 700; font-size: 0.82rem; line-height: 1.35;">{s.get('title', '')}</div>
            </div>
            """

        if enriched:
            title = enriched.get("title", selected)
            why = enriched.get("why", "")
            how = enriched.get("how", "")
            outcome = enriched.get("outcome", "")
            trap = enriched.get("trap", "")
            mp_link = enriched.get("mp_link", "Madhya Pradesh statutory footprint and relevant judicial precedents.")
            models = enriched.get("model_answers", {})
            vis_render = enriched.get("visual_render", {})
            svg_rendered = vis_render.get("svg_code", "")
            svg_twin = vis_render.get("accessible_twin", "")
            scene_card = vis_render.get("scene_plate_card", {})
            sketch_45s = vis_render.get("sketch_45s", {})
            headings = enriched.get("headings", {
                "h1": f"Chapter {chapter} : Historical Background (1600 to 1947)",
                "h2": "Module : Administrative & Constitutional Evolution",
                "h3": "Section : Statutory Framework",
                "h4": f"{title}"
            })
            options = enriched.get("options", [])
        else:
            title = selected
            why = "Historical trigger and catalyst for constitutional legislation."
            how = "Institutional mechanism and statutory procedure enacted by Parliament."
            outcome = "Constitutional continuity into the 1950 Republic of India."
            trap = "Distinction between colonial executive discretion and democratic rule of law."
            mp_link = "Central Provinces and Berar institutional linkages and state precedents."
            models = {
                "m3": "Concise 3-marker definition grounded in canonical statutory terms.",
                "m5": "Structured 5-marker response analyzing catalyst, legal machinery, and outcome.",
                "m11": "Comprehensive 11-marker essay evaluating constitutional evolution and 1950 continuity."
            }
            svg_rendered = ""
            svg_twin = "Structural flowchart mapping statutory provisions into institutional mechanisms."
            scene_card = {"title": f"Historical Setting: {title}", "prompt": "Historical political cartoon engraving in vintage editorial style, strictly zero text.", "guide": ["Observe legal instruments and protocol."]}
            sketch_45s = {"title": "45-Second Exam Sketch", "steps": ["1. Draw catalyst box.", "2. Draw statutory machinery block.", "3. Draw outcome box."]}
            headings = {
                "h1": f"Chapter {chapter} : Historical Background",
                "h2": "Module : Administrative & Constitutional Evolution",
                "h3": "Section : Statutory Framework",
                "h4": f"{title}"
            }
            options = []

        content_url = f"/actual-content?chapter=01a-trading-company.html"

        # Build Model Answers HTML
        models_html = f"""
        <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 8px; margin-bottom: 0.75rem; overflow: hidden; box-shadow: 0 1px 2px rgba(0,0,0,0.02);">
          <div style="background: var(--bg); padding: 0.5rem 0.85rem; font-size: 0.76rem; font-weight: 800; color: var(--accent); border-bottom: 1px solid var(--border);">
            3-Marker Model Answer (15 to 20 words / Direct Definition)
          </div>
          <div style="padding: 0.85rem; font-size: 0.88rem; color: var(--text-secondary); line-height: 1.5;">{models.get('m3', '')}</div>
        </div>
        <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 8px; margin-bottom: 0.75rem; overflow: hidden; box-shadow: 0 1px 2px rgba(0,0,0,0.02);">
          <div style="background: var(--bg); padding: 0.5rem 0.85rem; font-size: 0.76rem; font-weight: 800; color: var(--emerald); border-bottom: 1px solid var(--border);">
            5-Marker Model Answer (50 to 60 words / 5 Distinct Dimensions)
          </div>
          <div style="padding: 0.85rem; font-size: 0.88rem; color: var(--text-secondary); line-height: 1.5; white-space: pre-wrap;">{models.get('m5', '')}</div>
        </div>
        <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 8px; margin-bottom: 0.75rem; overflow: hidden; box-shadow: 0 1px 2px rgba(0,0,0,0.02);">
          <div style="background: var(--bg); padding: 0.5rem 0.85rem; font-size: 0.76rem; font-weight: 800; color: var(--amber); border-bottom: 1px solid var(--border);">
            11-Marker Model Answer (200 words / Full Jurisprudential Essay)
          </div>
          <div style="padding: 0.85rem; font-size: 0.88rem; color: var(--text-secondary); line-height: 1.5; white-space: pre-wrap;">{models.get('m11', '')}</div>
        </div>
        """

        # Representation Option Switcher Tabs in Live View
        opt_switcher_html = ""
        if options:
            opt_switcher_html = '<div style="display: flex; gap: 0.4rem; margin-bottom: 0.75rem;">'
            for o in options:
                o_id = o.get("id", "A")
                is_act = (o_id == option)
                opt_switcher_html += f"""
                <a href="/blueprint?chapter={chapter}&level=atom&selected={selected}&option={o_id}" class="btn" style="font-size: 0.75rem; padding: 0.35rem 0.75rem; background: {'var(--accent)' if is_act else '#ffffff'}; color: {'#ffffff' if is_act else 'var(--text)'}; border: 1px solid {'var(--accent)' if is_act else 'var(--border)'}; text-decoration: none; border-radius: 6px;">
                  {o.get('name', 'Option ' + o_id)}
                </a>
                """
            opt_switcher_html += '</div>'

        svg_display = svg_rendered if svg_rendered else ('<div style="height: 180px; background: var(--bg); border: 1.5px dashed var(--border); border-radius: 8px; display: flex; justify-content: center; align-items: center; color: var(--text-muted); font-size: 0.85rem;">Static SVG Vector: ' + title + ' (ViewBox: 1000x600)</div>')

        content_panel_html = f"""
        <!-- 16-PHASE STATUS STEPPER & DISPATCHER -->
        <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 8px; padding: 0.85rem 1rem; margin-bottom: 1.25rem; box-shadow: 0 1px 2px rgba(0,0,0,0.02);">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem; flex-wrap: wrap; gap: 0.5rem;">
            <div style="display: flex; align-items: center; gap: 0.5rem;">
              <span style="font-size: 0.75rem; font-weight: 800; color: var(--text); text-transform: uppercase;">Station Assembly Pipeline:</span>
              <span class="badge badge-emerald" style="font-size: 0.68rem;">14 / 16 Phases Complete</span>
            </div>
            <div style="display: flex; gap: 0.4rem;">
              <button class="btn btn-outline" style="font-size: 0.72rem; padding: 0.25rem 0.6rem;" onclick="copyStationPrompt('{selected}', '{title}')">
                📋 Copy Prompt for IDE
              </button>
              <button class="btn btn-primary" style="font-size: 0.72rem; padding: 0.25rem 0.6rem;" onclick="runStationWithFreeModel('{selected}', '{title}')">
                ⚡ Run Free AI Model
              </button>
              <button onclick="runStage1Audit('{selected}')" class="btn" style="background: #2563eb; color: #fff; font-size: 0.72rem; padding: 0.25rem 0.6rem;">
                🛡️ Stage I Audit
              </button>
              <button onclick="runStage2Audit('{selected}')" class="btn" style="background: var(--emerald); color: #fff; font-size: 0.72rem; padding: 0.25rem 0.6rem;">
                ⚖️ Stage II Audit
              </button>
              <a href="{content_url}" class="btn btn-studio" style="font-weight: 800; color: var(--accent); font-size: 0.72rem; padding: 0.25rem 0.6rem;">
                Actual Content &rarr;
              </a>
            </div>
          </div>
          <div style="display: flex; gap: 0.3rem; overflow-x: auto; padding-bottom: 0.25rem;">
            <span class="badge badge-blue" style="font-size: 0.65rem;">P0 Setup ✓</span>
            <span class="badge badge-blue" style="font-size: 0.65rem;">P1 Ingestion ✓</span>
            <span class="badge badge-blue" style="font-size: 0.65rem;">P1.5 Facts ✓</span>
            <span class="badge badge-emerald" style="font-size: 0.65rem;">P2 Syllabus ✓</span>
            <span class="badge badge-emerald" style="font-size: 0.65rem;">P2.5 Regional MP ✓</span>
            <span class="badge badge-purple" style="font-size: 0.65rem;">P3 Coverage ✓</span>
            <span class="badge badge-amber" style="font-size: 0.65rem;">P4 Visuals ✓</span>
            <span class="badge badge-amber" style="font-size: 0.65rem;">P5 Blueprint ✓</span>
            <span class="badge badge-amber" style="font-size: 0.65rem;">P6 Content ✓</span>
            <span class="badge badge-amber" style="font-size: 0.65rem;">P7 SVG ✓</span>
            <span class="badge badge-purple" style="font-size: 0.65rem;">P7.5 Consolidation ✓</span>
            <span class="badge badge-purple" style="font-size: 0.65rem;">P8-9 Refinement ✓</span>
            <span class="badge badge-emerald" style="font-size: 0.65rem;">P10 Audit ✓</span>
            <span class="badge badge-blue" style="font-size: 0.65rem;">P13 Deploy ✓</span>
            <span class="badge badge-gray" style="font-size: 0.65rem;">P14 Final Pass ⚡</span>
          </div>
        </div>

        <!-- SIMULATED BOOK PAGE LAYOUT -->
        <div style="background: #ffffff; border: 1px solid var(--border); border-radius: 10px; padding: 2rem; margin-bottom: 1.5rem; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.03);">
          
          <!-- HIERARCHICAL BOOK HEADINGS SCAFFOLDING -->
          <div style="border-bottom: 2px solid var(--border); padding-bottom: 1rem; margin-bottom: 1.5rem;">
            <div style="font-size: 0.72rem; font-weight: 800; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.05em;">
              {headings['h1']} &bull; {headings['h2']}
            </div>
            <div style="font-size: 0.88rem; font-weight: 700; color: var(--accent); margin-top: 0.25rem;">
              {headings['h3']}
            </div>
            <h1 style="font-size: 1.5rem; font-weight: 900; color: var(--text); line-height: 1.3; margin-top: 0.35rem;">
              {headings['h4']}
            </h1>
          </div>

          <!-- 4-PILLAR CONTENT EXPLANATION -->
          <div style="margin-bottom: 1.75rem;">
            <h4 style="font-size: 0.95rem; font-weight: 800; color: var(--text); margin-bottom: 0.6rem;">
              Substantive Pedagogical Derivation (4 Pillars):
            </h4>
            <div class="pillar-box pillar-why">
              <strong style="display: block; font-size: 0.75rem; text-transform: uppercase; margin-bottom: 0.2rem;">1. Historical / Constitutional Catalyst (Why):</strong>
              {why}
            </div>
            <div class="pillar-box pillar-how">
              <strong style="display: block; font-size: 0.75rem; text-transform: uppercase; margin-bottom: 0.2rem;">2. Statutory Machinery &amp; Rules (How):</strong>
              {how}
            </div>
            <div class="pillar-box pillar-outcome">
              <strong style="display: block; font-size: 0.75rem; text-transform: uppercase; margin-bottom: 0.2rem;">3. Constitutional Outcome &amp; 1950 Continuity (Result):</strong>
              {outcome}
            </div>
            <div class="pillar-box pillar-trap">
              <strong style="display: block; font-size: 0.75rem; text-transform: uppercase; margin-bottom: 0.2rem;">4. Forensic Distinction (Exam Trap):</strong>
              {trap}
            </div>
          </div>

          <!-- PEDAGOGICAL REPRESENTATION SWITCHER -->
          <div style="margin-bottom: 1.5rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
              <h3 style="font-size: 0.95rem; font-weight: 800; color: var(--text);">📐 Pedagogical Visual Presentation (Option {option})</h3>
              <span class="badge badge-emerald">Interactive Visual View</span>
            </div>
            {opt_switcher_html}
            <div style="border: 1px solid var(--border); border-radius: 6px; padding: 1rem; background: #fafafa; margin-bottom: 0.75rem;">
              {svg_display}
            </div>
            <div style="background: var(--emerald-light); border: 1px solid var(--emerald-border); border-radius: 6px; padding: 0.75rem 1rem; font-size: 0.8rem; color: #065f46;">
              <strong>Accessible Semantic Text Twin (Screen-Reader Parity):</strong><br>
              {svg_twin}
            </div>
          </div>

          <!-- 16:9 HISTORICAL SCENE PLATE CARD -->
          <div style="background: #ffffff; border: 1.5px solid var(--border); border-radius: 8px; padding: 1.25rem; margin-bottom: 1.5rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.75rem;">
              <h3 style="font-size: 0.95rem; font-weight: 800; color: var(--text);">🎨 16:9 Historical Scene Plate Card: {scene_card.get('title', '')}</h3>
              <span class="badge badge-purple">Omni Flow Cinematic Card</span>
            </div>
            <div style="background: var(--bg); border: 1px solid var(--border); border-radius: 6px; padding: 0.85rem; font-size: 0.85rem; color: var(--text-secondary); margin-bottom: 0.75rem; font-style: italic;">
              {scene_card.get('prompt', scene_card.get('description', ''))}
            </div>
            <div style="background: var(--purple-light); border: 1px solid var(--purple-border); border-radius: 6px; padding: 0.75rem 1rem; font-size: 0.8rem; color: #4c1d95;">
              <strong style="display: block; margin-bottom: 0.25rem;">Student Observation &amp; Synthesis Guide:</strong>
              <ul style="margin: 0; padding-left: 1.1rem; line-height: 1.45;">
                {''.join([f'<li>{g}</li>' for g in scene_card.get('guide', [])])}
              </ul>
            </div>
          </div>

          <!-- 45-SECOND BALLPOINT EXAM SKETCH -->
          <div style="background: var(--amber-light); border: 1.5px solid var(--amber-border); border-radius: 8px; padding: 1.25rem; margin-bottom: 1.5rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
              <h3 style="font-size: 0.95rem; font-weight: 800; color: #92400e;">✍️ {sketch_45s.get('title', '45-Second Exam Sketch')}</h3>
              <span class="badge badge-amber">{sketch_45s.get('time_budget', '45 seconds')}</span>
            </div>
            <div style="font-size: 0.85rem; color: #78350f; line-height: 1.5;">
              {'<br>'.join(sketch_45s.get('steps', []))}
            </div>
          </div>

          <!-- MADHYA PRADESH REGIONAL CONNECTION -->
          <div style="background: var(--purple-light); border: 1px solid var(--purple-border); border-radius: 8px; padding: 0.85rem 1rem; margin-bottom: 1.5rem;">
            <strong style="color: #6b21a8; font-size: 0.82rem; display: block; margin-bottom: 0.25rem;">📍 Madhya Pradesh Regional &amp; Judicial Footprint:</strong>
            <span style="font-size: 0.88rem; color: #3b0764; line-height: 1.5;">{mp_link}</span>
          </div>

          <!-- MPPSC MODEL ANSWERS -->
          <h4 style="font-size: 0.95rem; font-weight: 800; color: var(--text); margin-bottom: 0.75rem;">
            MPPSC Examination Model Answers:
          </h4>
          {models_html}

        </div>
        """

    # Build final page HTML
    html = f"""<!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="utf-8">
      <title>Hierarchical Blueprint &amp; Visual Studio | StudyForge Polity</title>
      <style>
        {get_base_css()}
        .subtopic-nav-item:hover {{ background: #f1f5f9; }}
        .modal-overlay {{
          display: none; position: fixed; top: 0; left: 0; width: 100%; height: 100%;
          background: rgba(15, 23, 42, 0.6); z-index: 9999; justify-content: center; align-items: center;
        }}
        .modal-box {{
          background: #ffffff; border-radius: 12px; max-width: 720px; width: 90%; max-height: 85vh;
          overflow-y: auto; padding: 2rem; box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1); border: 1px solid var(--border);
        }}
      </style>
    </head>
    <body>
      {get_nav_header('blueprint')}
      
      <div class="container">
        <!-- TOP VIEW LEVEL SELECTOR -->
        {level_tabs_html}

        <div class="split-layout">
          <!-- SIDEBAR PANEL -->
          <div class="sidebar-panel">
            <label style="font-size: 0.75rem; font-weight: 800; color: var(--text-muted); text-transform: uppercase; display: block; margin-bottom: 0.35rem;">
              Filter By Chapter:
            </label>
            <select class="search-input" style="margin-bottom: 0.75rem; font-weight: 700; color: var(--text);" onchange="location.href='/blueprint?chapter=' + encodeURIComponent(this.value) + '&level={level}&option={option}'">
              {chapter_options_html}
            </select>

            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
              <h4 style="font-size: 0.82rem; font-weight: 800; color: var(--text); text-transform: uppercase;">
                Navigation ({level.upper()})
              </h4>
              <span class="badge badge-purple" style="font-size: 0.65rem;">Canonical</span>
            </div>

            <input type="text" class="search-input" placeholder="Search in list..." oninput="filterSubtopics(this.value)">
            
            <div id="subtopics-container" style="max-height: calc(100vh - 300px); overflow-y: auto;">
              {sidebar_items_html}
            </div>
          </div>

          <!-- CONTENT PANEL -->
          <div class="content-panel">
            {content_panel_html}
          </div>
        </div>
      </div>

      <!-- AUDIT MODAL -->
      <div id="audit-modal" class="modal-overlay" onclick="closeModal(event)">
        <div class="modal-box">
          <div id="modal-body"></div>
        </div>
      </div>

      <script>
        {get_blueprint_client_js()}
      </script>
    </body>
    </html>
    """
    return HTMLResponse(content=html)
'''

full_new_content = pre_code + new_blueprint_code + "\n\n" + post_code
with open(APP_PATH, "w", encoding="utf-8") as f:
    f.write(full_new_content)

print(f"app.py patched successfully! ({len(full_new_content)} bytes)")
