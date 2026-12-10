"""StudyForge-inspired Topic Discovery, Multi-Prompt Drafting, Text Classification, and Local PDF Path Intake."""
from __future__ import annotations

import hashlib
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


SYSTEM_PROMPT_SCOPE = (
    "You are the MPPSC/UPSC Educational Content Intelligence System. "
    "Design focused, accurate, exam-relevant study scopes for competitive exams (MPPSC Prelims/Mains and UPSC CSE). "
    "Never invent sources, dates, or statistics. Use ordinary ASCII hyphens (-) only; never use em-dash or en-dash."
)

SYSTEM_PROMPT_EXPOSITION = (
    "You are a skilled, accurate MPPSC/UPSC teacher explaining to an independent learner. "
    "Provide necessary background, clear mechanisms, causal relationships where supported, concrete Indian and Madhya Pradesh examples, "
    "and explicit qualifications or scholarly limits. Never use banned templates (phase-trigger, phase-mech, phase-outcome, phase-trap). "
    "Use ordinary ASCII hyphens (-) only; never use em-dash (U+2014) or en-dash (U+2013)."
)


def _build_multi_prompts(
    topic: str,
    subtopics: list[str],
    depth: str,
    exam_context: str,
    subject: str = "general",
) -> dict[str, str]:
    sub_json = json.dumps(subtopics, ensure_ascii=False)
    return {
        "AI_01A_SCOPE": _scrub(
            "TASK: Expand the study scope before source material is drafted.\n\n"
            f"Main topic:\n{topic}\n\n"
            f"Detected or target subject:\n{subject}\n\n"
            f"User-entered sub-topics:\n{sub_json}\n\n"
            f"Requested depth:\n{depth}\n\n"
            f"Exam or learning context:\n{exam_context}\n\n"
            "Rules:\n"
            '1. Every user-entered sub-topic is guaranteed. Put every one of them in "guaranteed_topics" exactly once.\n'
            "2. Identify only related sub-topics that are genuinely needed to understand the main topic at the requested depth.\n"
            '3. Separate additions into "suggested_essential" and "suggested_optional".\n'
            '4. Identify relevant recent developments, statutory updates, or policy debates in "current_topics" only when genuinely applicable.\n'
            "5. Give a concise reason for every suggested item so the user can decide whether to include it.\n"
            "6. Do not draft full notes yet; return only the structured JSON scope proposal:\n"
            '{\n  "guaranteed_topics": [{"title": "", "reason": ""}],\n'
            '  "suggested_essential": [{"title": "", "reason": ""}],\n'
            '  "suggested_optional": [{"title": "", "reason": ""}],\n'
            '  "current_topics": [{"title": "", "reason": ""}],\n'
            '  "scope_notes": [""]\n}'
        ),
        "AI_01B_EXPOSITION": _scrub(
            "TASK: Draft complete, exhaustive, textbook-grade study material before it enters the Step 1-5 pipeline.\n\n"
            f"Main topic:\n{topic}\n\n"
            f"Subject:\n{subject}\n\n"
            f"Approved sub-topics (every item below must be covered in full):\n{sub_json}\n\n"
            f"Requested depth:\n{depth}\n\n"
            f"Exam or learning context:\n{exam_context}\n\n"
            "Requirements:\n"
            "1. EXHAUSTIVE TEXTBOOK DEPTH: Generate deep, analytical study material (target 2,500-4,000+ words when depth is comprehensive). Do not output a brief outline.\n"
            "2. FULL SUBTOPIC EXPOSITION: Dedicate complete multi-paragraph subsections to EVERY approved subtopic, including formal definitions, historical/constitutional/economic context, causal mechanics, concrete case examples, and explicit limits/qualifications.\n"
            "3. LOGICAL HEADING HIERARCHY: Use clear Markdown headings (# for Main Topic, ## for Approved Subtopics, ### for Sub-sections).\n"
            "4. ANALYTICAL RIGOR: Maintain competitive-exam accuracy suitable for MPPSC Mains/Prelims and UPSC CSE. Mark uncertain or contested claims explicitly.\n"
            "5. TYPOGRAPHY: Never use em-dash (U+2014) or en-dash (U+2013); use ordinary hyphens (-), colons (:), or parentheses."
        ),
        "MP_CONNECT": _scrub(
            f"TASK: Map '{topic}' ({subject}) specifically to Madhya Pradesh.\n"
            "Cover: (a) MP-specific historical centers, personalities, statutes, or economic/geographic data; "
            "(b) MPPSC Prelims factual hooks; and (c) MPPSC Mains analytical framing with verified dates and limits."
        ),
        "CURRENT_AFFAIRS": _scrub(
            f"TASK: Identify verified 2020-2024 basic updates and post-2024 comprehensive developments linked to '{topic}' ({subject}).\n"
            "Label each dated entry clearly with 'As of <year>' and state scope/uncertainty if official current data is unavailable."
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
    prompts = _build_multi_prompts(topic, seeds, depth, exam_context, subject=subject)

    ai_status = "deterministic_fallback"
    ai_model = ""
    scope_data: dict[str, Any] | None = None

    # Try configured free AI route first
    ai_prompt = prompts["AI_01A_SCOPE"]
    ai_resp = route_free_completion(ai_prompt, extra_keys=extra_keys, system=SYSTEM_PROMPT_SCOPE, preferred=preferred_model)
    if str(ai_resp.get("status") or "").lower() == "ok" and ai_resp.get("text"):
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

    prompts = _build_multi_prompts(topic, subtopics, depth, exam_context, subject=subject)
    ai_status = "deterministic_template"
    ai_model = ""
    draft_md = ""

    ai_resp = route_free_completion(
        prompts["AI_01B_EXPOSITION"] + "\n\n" + prompts["MP_CONNECT"] + "\n\n" + prompts["CURRENT_AFFAIRS"] + "\n\nReturn clean Markdown only.",
        extra_keys=extra_keys,
        system=SYSTEM_PROMPT_EXPOSITION,
        preferred=preferred_model,
    )
    if str(ai_resp.get("status") or "").lower() == "ok" and len((ai_resp.get("text") or "").strip()) >= 120:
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


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _find_verified_book_by_sha(root: Path, subject: str, source_sha256: str) -> dict[str, Any] | None:
    repo_root = root.parent if root.name in ("paper new nov", "mppsc new nov") else root
    books_dir = repo_root / "work" / "subjects" / subject / "books"
    if not books_dir.is_dir():
        return None
    for meta_path in books_dir.glob("*/step0_meta.json"):
        book_dir = meta_path.parent
        md_path = book_dir / "book.md"
        if not md_path.is_file() or md_path.stat().st_size == 0:
            continue
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        recorded_sha = str(meta.get("source_sha256") or meta.get("sha256") or "").strip().lower()
        if recorded_sha and recorded_sha == source_sha256.lower():
            return {
                "book_id": book_dir.name,
                "book_md": str(md_path),
                "archive_path": meta.get("archive_path") or "",
                "source_path": meta.get("source_path") or "",
            }
    return None


def add_pdf_by_path(
    file_path: str,
    subject: str | None = None,
    store: Any = None,
    project_root: Path | None = None,
) -> dict[str, Any]:
    """Validate a local PDF/MD/TXT path, deduplicate by SHA-256, copy if new, and rescan Step 0."""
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
    source_sha256 = _sha256_file(real_src)

    root = Path(project_root) if project_root is not None else Path.cwd()
    existing = _find_verified_book_by_sha(root, clean_subj, source_sha256)
    if existing is not None:
        return {
            "ok": True,
            "reused": True,
            "subject": clean_subj,
            "book_id": existing["book_id"],
            "source_sha256": source_sha256,
            "archive_path": existing["archive_path"],
            "filename": real_src.name,
            "bytes": real_src.stat().st_size,
            "scanned": False,
        }

    safe_name = sanitize_name(real_src.stem) + ext
    dest_dir = root / "sources" / ("pdfs" if ext == ".pdf" else "notes") / clean_subj
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / safe_name
    if dest.exists() and dest.resolve() != real_src and _sha256_file(dest) != source_sha256:
        safe_name = f"{sanitize_name(real_src.stem)}_{source_sha256[:8]}{ext}"
        dest = dest_dir / safe_name

    if real_src != dest.resolve():
        shutil.copy2(real_src, dest)

    scan_result = store.scan() if store is not None and hasattr(store, "scan") else None
    return {
        "ok": True,
        "reused": False,
        "subject": clean_subj,
        "source_sha256": source_sha256,
        "filename": safe_name,
        "relative_path": str(dest.relative_to(root)).replace("\\", "/"),
        "bytes": dest.stat().st_size,
        "scanned": scan_result is not None,
    }
