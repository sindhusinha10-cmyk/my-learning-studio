"""StudyForge-inspired Topic Discovery, Multi-Prompt Drafting, Text Classification, and Local PDF Path Intake."""
from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Any

from free_model_router import route_free_completion
from notes_ingest import ingest_text as ingest_note_text


def sanitize_name(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", str(name or "").strip()).strip("._-")
    return cleaned[:80] or "item"

_DASH_TRANS = str.maketrans({"\u2014": "-", "\u2013": "-"})

SUBJECT_KEYWORDS: dict[str, tuple[str, ...]] = {
    "modern": (
        "1857", "revolt", "gandhi", "nehru", "congress", "british", "east india",
        "swadeshi", "non-cooperation", "civil disobedience", "quit india", "sepoy",
        "governor general", "viceroy", "partition", "modern history", "freedom struggle",
        "tatya tope", "avantibai", "neemuch", "mhow", "bundela", "bhimrao", "subhash",
        "reformer", "brahmo", "arya samaj", "spectrum", "bipan chandra", "grover",
    ),
    "ancient": (
        "harappa", "indus", "vedic", "maurya", "ashoka", "gupta", "buddhism", "jainism",
        "chalcolithic", "bhimbetka", "sanchi", "ujjain", "malwa culture", "satavahana",
        "ancient history", "rigveda", "upanishad", "sangam",
    ),
    "medieval": (
        "delhi sultanate", "mughal", "akbar", "aurangzeb", "babur", "maratha", "holkar",
        "scindia", "bhosle", "gond", "rani durgavati", "mandla", "chanderi", "mandu",
        "medieval history", "bhakti", "sufi", "vijayanagara", "mansabdari",
    ),
    "polity": (
        "constitution", "parliament", "fundamental rights", "directive principles", "article",
        "governor", "panchayat", "municipality", "supreme court", "high court", "election",
        "amendment", "schedule", "federalism", "lok sabha", "rajya sabha", "polity",
        "governance", "73rd", "74th", "pesa", "niti aayog",
    ),
    "economy": (
        "gdp", "gnp", "national income", "inflation", "rbi", "monetary policy", "fiscal",
        "budget", "gst", "balance of payments", "repo rate", "agriculture", "msp",
        "economy", "industrial", "nbfc", "sebi", "poverty", "unemployment", "fdi",
    ),
    "geography": (
        "monsoon", "river", "narmada", "chambal", "satpura", "vindhya", "malwa plateau",
        "soil", "climate", "mineral", "forest", "national park", "biosphere", "tectonic",
        "geography", "drainage", "latitude", "longitude",
    ),
    "science": (
        "isro", "satellite", "dna", "rna", "vaccine", "quantum", "artificial intelligence",
        "cyber", "biotechnology", "nuclear", "renewable", "solar", "semiconductor",
        "science", "physics", "chemistry", "biology", "genetics",
    ),
    "language": (
        "hindi", "grammar", "sandhi", "samas", "alankar", "ras", "chhand", "literature",
        "essay", "comprehension", "translation", "vyakaran", "bhasha", "bundeli", "bagheli",
    ),
    "exam": (
        "pyq", "previous year", "mppsc", "upsc", "prelims", "mains", "syllabus",
        "mock test", "model answer", "question paper", "cutoff",
    ),
}

TOPIC_SUBTOPIC_TEMPLATES: dict[str, list[tuple[str, str]]] = {
    "modern": [
        ("Background and Structural Causes", "Establishes political, economic, and social drivers before the event."),
        ("Key Timeline, Phases, and Turning Points", "Tracks chronological progression and inflection dates."),
        ("Major Leaders, Institutions, and Movements", "Maps key actors and organizational roles."),
        ("Madhya Pradesh Regional Dimension", "Links national developments to MP centers (Malwa, Bundelkhand, Mahakoshal, Baghelkhand)."),
        ("Consequences, Historiography, and Limits", "Covers outcomes, competing scholarly interpretations, and qualifications."),
    ],
    "polity": [
        ("Constitutional Basis and Articles", "Anchors the topic in exact constitutional provisions and schedules."),
        ("Institutional Powers and Procedure", "Explains composition, powers, checks, and balances."),
        ("Landmark Supreme Court Judgments", "Captures judicial interpretation and evolving doctrine."),
        ("Madhya Pradesh Governance Context", "Connects provisions to state-level bodies and PESA/local governance."),
        ("Recent Amendments and Reform Debates (2020-present)", "Captures recent statutory and policy updates."),
    ],
    "economy": [
        ("Core Definitions, Formulas, and Indicators", "Precise economic concepts and measurement methodology."),
        ("Institutional Framework (RBI, Ministry, NITI)", "Explains policy levers and transmission channels."),
        ("Recent Trends, Data, and Budget Context", "Grounds analysis in dated official statistics and policy shifts."),
        ("Madhya Pradesh Economic Linkage", "Covers state GSDP, agriculture, industrial corridors, and welfare schemes."),
        ("Structural Challenges and Policy Trade-offs", "Highlights constraints, critiques, and reform options."),
    ],
}

DEFAULT_SUBTOPIC_TEMPLATES: list[tuple[str, str]] = [
    ("Core Concepts and Definitions", "Defines terminology, scope, and foundational principles."),
    ("Historical or Institutional Background", "Provides context and origin of the topic."),
    ("Key Mechanisms, Components, and Examples", "Explains how the system works with concrete cases."),
    ("Madhya Pradesh and Indian Context", "Connects the topic to MPPSC-relevant regional specifics."),
    ("Recent Developments, Debates, and Exam Takeaways", "Captures current relevance, limitations, and PYQ angles."),
]


def _scrub(text: str) -> str:
    return str(text or "").translate(_DASH_TRANS)


def classify_text_subject(text: str, title: str = "") -> dict[str, Any]:
    """Deterministically detect subject, title suggestion, key topics, and year markers from raw text."""
    combined = f"{title}\n{text}".lower()
    scores: dict[str, int] = {}
    matched_terms: dict[str, list[str]] = {}
    for subj, kws in SUBJECT_KEYWORDS.items():
        hits = [kw for kw in kws if kw in combined]
        if hits:
            scores[subj] = len(hits)
            matched_terms[subj] = hits[:8]

    if scores:
        best_subject = max(scores, key=lambda k: scores[k])
        confidence = min(0.98, 0.45 + 0.1 * scores[best_subject])
    else:
        best_subject = "other"
        confidence = 0.25

    # Extract year markers and candidate headings/key topics
    years = sorted(set(re.findall(r"\b(?:1[7-9]\d{2}|20[0-2]\d)\b", text)))[:15]
    lines = [ln.strip(" #*-\t") for ln in text.splitlines() if ln.strip()]
    suggested_title = _scrub(title.strip()) if title.strip() else (_scrub(lines[0][:80]) if lines else f"{best_subject}_note")

    heading_candidates = []
    for ln in text.splitlines():
        s = ln.strip()
        if s.startswith("#") or (3 < len(s) <= 70 and s.endswith(":")):
            clean_h = _scrub(s.lstrip("#").rstrip(":").strip())
            if clean_h and clean_h not in heading_candidates:
                heading_candidates.append(clean_h)
        if len(heading_candidates) >= 8:
            break

    key_topics = heading_candidates or matched_terms.get(best_subject, [])[:6]
    return {
        "ok": True,
        "subject": best_subject,
        "confidence": round(confidence, 2),
        "scores": scores,
        "suggested_title": suggested_title,
        "key_topics": [_scrub(t) for t in key_topics],
        "year_markers": years,
        "word_count": len(text.split()),
    }


def _build_multi_prompts(topic: str, subtopics: list[str], depth: str, exam_context: str) -> dict[str, str]:
    sub_json = json.dumps(subtopics, ensure_ascii=False)
    return {
        "AI_01A_SCOPE": _scrub(
            f"TASK: Expand the study scope before source material is drafted.\n"
            f"Main topic: {topic}\nUser-entered sub-topics: {sub_json}\n"
            f"Requested depth: {depth}\nExam context: {exam_context}\n"
            f"Identify guaranteed_topics, suggested_essential, suggested_optional, and current_topics."
        ),
        "AI_01B_EXPOSITION": _scrub(
            f"TASK: Draft exhaustive textbook-grade study material for {topic}.\n"
            f"Approved sub-topics: {sub_json}\nDepth: {depth}\nExam context: {exam_context}\n"
            f"Include formal definitions, historical/statutory context, causal mechanics, examples, and qualifications."
        ),
        "MP_CONNECT": _scrub(
            f"TASK: Map {topic} specifically to Madhya Pradesh history, geography, polity, economy, and MPPSC Mains/Prelims relevance."
        ),
        "CURRENT_AFFAIRS": _scrub(
            f"TASK: Identify verified 2020-2024 and post-2024 developments, policy changes, or debates linked to {topic}."
        ),
    }


def _extract_json_block(raw: str) -> dict[str, Any] | None:
    if not raw:
        return None
    m = re.search(r"\{[\s\S]*\}", raw)
    if not m:
        return None
    try:
        obj = json.loads(m.group(0))
        return obj if isinstance(obj, dict) else None
    except json.JSONDecodeError:
        return None


def discover_topic_subtopics(
    topic: str,
    user_subtopics: list[str] | None = None,
    depth: str = "comprehensive",
    exam_context: str = "MPPSC / UPSC",
    extra_keys: dict | None = None,
    preferred_model: str | None = None,
) -> dict[str, Any]:
    """StudyForge AI_01A pattern: auto-discover required subtopics and prepare multi-prompt bundle."""
    topic = _scrub(topic).strip()
    if not topic:
        raise ValueError("topic is required")
    seeds = [_scrub(s).strip() for s in (user_subtopics or []) if str(s).strip()]
    cls = classify_text_subject(topic, title=topic)
    subject = cls["subject"]
    prompts = _build_multi_prompts(topic, seeds, depth, exam_context)

    ai_status = "deterministic_fallback"
    ai_model = ""
    scope_data: dict[str, Any] | None = None

    # Try configured free AI route first
    ai_prompt = (
        prompts["AI_01A_SCOPE"]
        + '\nReturn JSON with keys: "guaranteed_topics", "suggested_essential", "suggested_optional", "current_topics", "scope_notes".'
    )
    ai_resp = route_free_completion(ai_prompt, extra_keys=extra_keys, preferred=preferred_model)
    if ai_resp.get("status") == "OK" and ai_resp.get("text"):
        parsed = _extract_json_block(ai_resp["text"])
        if parsed:
            scope_data = parsed
            ai_status = "ai_generated"
            ai_model = ai_resp.get("model_used", "")

    if scope_data is None:
        templates = TOPIC_SUBTOPIC_TEMPLATES.get(subject, DEFAULT_SUBTOPIC_TEMPLATES)
        guaranteed = [{"title": s, "reason": "User-entered subtopic."} for s in seeds]
        essential = [
            {"title": f"{topic}: {t}", "reason": r}
            for t, r in templates[:3]
            if not any(s.lower() in t.lower() for s in seeds)
        ]
        optional = [
            {"title": f"{topic}: {t}", "reason": r}
            for t, r in templates[3:]
            if not any(s.lower() in t.lower() for s in seeds)
        ]
        current = [
            {
                "title": f"Recent Developments & Policy Relevance ({topic})",
                "reason": "Covers 2020-present updates and MPPSC Mains linkage.",
            }
        ]
        scope_data = {
            "guaranteed_topics": guaranteed,
            "suggested_essential": essential,
            "suggested_optional": optional,
            "current_topics": current,
            "scope_notes": [f"Auto-classified subject: {subject}. Generated via StudyForge AI_01A scope expansion."],
        }

    return {
        "ok": True,
        "topic": topic,
        "subject": subject,
        "depth": depth,
        "exam_context": exam_context,
        "mode": ai_status,
        "model_used": ai_model,
        "scope": scope_data,
        "prompts": prompts,
    }


def draft_topic_material(
    topic: str,
    approved_subtopics: list[str] | None = None,
    depth: str = "comprehensive",
    exam_context: str = "MPPSC / UPSC",
    subject: str | None = None,
    extra_keys: dict | None = None,
    preferred_model: str | None = None,
    save: bool = False,
    project_root: Path | None = None,
) -> dict[str, Any]:
    """StudyForge AI_01B multi-prompt pattern: draft structured study material for approved subtopics."""
    topic = _scrub(topic).strip()
    if not topic:
        raise ValueError("topic is required")
    subtopics = [_scrub(s).strip() for s in (approved_subtopics or []) if str(s).strip()]
    if not subtopics:
        disc = discover_topic_subtopics(topic, depth=depth, exam_context=exam_context, extra_keys=extra_keys)
        sc = disc["scope"]
        subtopics = [x["title"] for x in (sc.get("guaranteed_topics", []) + sc.get("suggested_essential", [])) if x.get("title")]
        if not subject:
            subject = disc["subject"]

    if not subject or subject == "auto":
        subject = classify_text_subject(topic, title=topic)["subject"]

    prompts = _build_multi_prompts(topic, subtopics, depth, exam_context)
    ai_status = "deterministic_template"
    ai_model = ""
    draft_md = ""

    ai_resp = route_free_completion(
        prompts["AI_01B_EXPOSITION"] + "\n\n" + prompts["MP_CONNECT"] + "\nReturn clean Markdown only.",
        extra_keys=extra_keys,
        preferred=preferred_model,
    )
    if ai_resp.get("status") == "OK" and len((ai_resp.get("text") or "").strip()) >= 120:
        draft_md = _scrub(ai_resp["text"].strip())
        ai_status = "ai_generated"
        ai_model = ai_resp.get("model_used", "")

    if not draft_md:
        sections = [
            f"# {topic}",
            f"- Subject: {subject}",
            f"- Exam Context: {exam_context} | Depth: {depth}",
            "",
            "## Study Scope & Guiding Questions",
            f"Why does {topic} matter for {exam_context}, how did its key mechanisms unfold, and what regional links apply to Madhya Pradesh?",
            "",
        ]
        for idx, sub in enumerate(subtopics, start=1):
            sections.extend([
                f"## {idx}. {sub}",
                f"### Core Concept & Context",
                f"Detailed analysis of {sub} within {topic}. Add verified statutory, historical, or empirical evidence here.",
                "",
                "### Key Mechanisms, Examples & Qualifications",
                f"- Primary drivers and institutional/historical context for {sub}.",
                "- Important qualifications, limits, and counter-arguments.",
                "",
            ])
        sections.extend([
            "## Madhya Pradesh Linkage",
            f"Connect {topic} to Madhya Pradesh-specific events, administration, economy, or geography relevant to MPPSC.",
            "",
            "## Revision Takeaways",
            *[f"- {s}" for s in subtopics],
        ])
        draft_md = _scrub("\n".join(sections))

    saved_info = None
    if save and project_root is not None:
        saved_info = ingest_note_text(draft_md, title=topic, subject=subject, project_root=project_root)

    return {
        "ok": True,
        "topic": topic,
        "subject": subject,
        "subtopics": subtopics,
        "mode": ai_status,
        "model_used": ai_model,
        "prompts_used": list(prompts.keys()),
        "content": draft_md,
        "saved": saved_info,
    }


def add_pdf_by_path(
    file_path: str,
    subject: str | None = None,
    store: Any = None,
    project_root: Path | None = None,
) -> dict[str, Any]:
    """Validate a local PDF/MD/TXT path, copy it into sources/<pdfs|notes>/<subject>/, and rescan Step 0."""
    raw_path = str(file_path or "").strip().strip('"').strip("'")
    if not raw_path:
        return {"ok": False, "error": "File path is required"}

    src = Path(raw_path)
    try:
        if not src.exists() or not src.is_file() or src.is_symlink():
            return {"ok": False, "error": f"File not found or invalid regular file: {raw_path}"}
        real_src = src.resolve()
    except OSError as exc:
        return {"ok": False, "error": f"Cannot access path: {exc}"}

    ext = real_src.suffix.lower()
    if ext not in {".pdf", ".md", ".txt"}:
        return {"ok": False, "error": "Only .pdf, .md, and .txt files are supported"}

    if not subject or subject == "auto":
        subject = classify_text_subject(real_src.stem.replace("_", " ").replace("-", " "), title=real_src.stem)["subject"]
    clean_subj = sanitize_name(subject) or "other"
    safe_name = sanitize_name(real_src.stem) + ext

    root = Path(project_root) if project_root is not None else Path.cwd()
    dest_dir = root / "sources" / ("pdfs" if ext == ".pdf" else "notes") / clean_subj
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / safe_name

    if real_src != dest.resolve():
        shutil.copy2(real_src, dest)

    scan_result = store.scan() if store is not None and hasattr(store, "scan") else None
    return {
        "ok": True,
        "subject": clean_subj,
        "filename": safe_name,
        "relative_path": str(dest.relative_to(root)).replace("\\", "/"),
        "bytes": dest.stat().st_size,
        "scanned": scan_result is not None,
    }
