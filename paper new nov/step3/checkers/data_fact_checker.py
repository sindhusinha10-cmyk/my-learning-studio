"""
data_fact_checker.py: Pillar 1 - Data & Fact Checker (MPPSC/UPSC/State PSC)

Extends current_facts.py and missing_facts.py to verify:
- All required MPPSC/UPSC/State PSC facts present
- Facts are sourced from official sources
- No fabricated data or statistics
- MP-specific facts are covered
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

from .current_facts import check_current_facts
from .missing_facts import check_missing_facts

# Official source patterns for MPPSC/UPSC/State PSC
OFFICIAL_SOURCES = (
    "mppsc.nic.in",
    "upsc.gov.in",
    "state.psc",
    "gov.in",
    "ncert.nic.in",
    "pib.gov.in",
    "prsindia.org",
    "censusindia.gov.in",
    "mospi.gov.in",
    "rbi.org.in",
    "indiacode.nic.in",
    "legislative.gov.in",
    "ecourts.gov.in",
    "supremecourt.gov.in",
    "highcourt",
    "gazette",
    "act",
    "constitution",
    "parliament",
    "vidhan sabha",
    "legislative assembly",
)

# Required MPPSC/UPSC fact categories
REQUIRED_FACT_CATEGORIES = {
    "modern_history": [
        "revolt of 1857", "indian national congress", "partition of bengal",
        "swadeshi movement", "home rule league", "non-cooperation movement",
        "civil disobedience movement", "quit india movement", "partition of india",
        "integration of princely states", "constitution making", "first general elections"
    ],
    "ancient_history": [
        "indus valley civilization", "vedic period", "mauryan empire", "gupta empire",
        "sangam period", "bhakti movement", "sufi movement", "delhi sultanate"
    ],
    "medieval_history": [
        "mughal empire", "maratha empire", "sikh empire", "afghan rule",
        "bhakti saints", "sufi saints", "vijayanagara empire"
    ],
    "polity": [
        "constitution of india", "fundamental rights", "directive principles",
        "parliament", "state legislature", "supreme court", "high court",
        "election commission", "comptroller auditor general", "finance commission",
        "panchayati raj", "municipalities", "emergency provisions"
    ],
    "economy": [
        "planning commission", "niti aayog", "five year plans", "green revolution",
        "liberalization 1991", "gst", "banking sector", "rbi", "monetary policy",
        "fiscal policy", "poverty", "unemployment", "inflation"
    ],
    "geography": [
        "physical geography", "indian geography", "world geography",
        "climate", "soil", "rivers", "mountains", "natural resources"
    ],
    "environment": [
        "biodiversity", "wildlife", "conservation", "climate change",
        "pollution", "environmental laws", "international conventions"
    ],
    "science_tech": [
        "space program", "nuclear program", "defence technology",
        "biotechnology", "information technology", "nanotechnology"
    ],
    "current_affairs": [
        "national events", "international events", "awards", "sports",
        "summits", "reports", "indices", "schemes"
    ],
}

# MP-specific fact categories
MP_FACT_CATEGORIES = {
    "mp_history": [
        "malwa", "bundelkhand", "mahakoshal", "baghelkhand", "narmada valley",
        "chambal valley", "satpura range", "vindhya range", "bhopal state",
        "gwalior state", "indore state", "rewa state", "integration of mp"
    ],
    "mp_polity": [
        "madhya pradesh legislative assembly", "mp chief minister", "mp governor",
        "mp high court", "mp public service commission", "mp panchayati raj"
    ],
    "mp_economy": [
        "mp budget", "mp agriculture", "mp industry", "mp tourism",
        "mp mineral resources", "mp power", "mp infrastructure"
    ],
    "mp_geography": [
        "mp rivers", "mp climate", "mp soil", "mp forests", "mp wildlife",
        "mp national parks", "mp sanctuaries", "mp tribal areas"
    ],
    "mp_current": [
        "mp schemes", "mp policies", "mp appointments", "mp awards",
        "mp sports", "mp culture", "mp festivals"
    ],
}

# Banned patterns that indicate fabricated data
FABRICATION_INDICATORS = (
    "according to sources", "experts say", "studies show", "research suggests",
    "it is believed", "widely considered", "generally accepted", "commonly known",
    "approximately", "roughly", "around", "about", "nearly", "almost",
    "significant number", "large number", "many", "several", "various"
)


def _extract_official_sources(text: str) -> List[str]:
    """Extract official source references from text."""
    found = []
    lower = text.lower()
    for src in OFFICIAL_SOURCES:
        if src in lower:
            found.append(src)
    return found


def _check_fabrication_risk(text: str) -> List[str]:
    """Check for fabrication risk indicators."""
    risks = []
    lower = text.lower()
    for indicator in FABRICATION_INDICATORS:
        if indicator in lower:
            risks.append(f"Fabrication risk: '{indicator}' found")
    return risks


def _check_category_coverage(text: str, categories: Dict[str, List[str]], prefix: str = "") -> Dict[str, Any]:
    """Check coverage of fact categories in text."""
    lower = text.lower()
    results = {}
    for category, keywords in categories.items():
        found = [kw for kw in keywords if kw in lower]
        results[f"{prefix}{category}"] = {
            "required": len(keywords),
            "found": len(found),
            "keywords_found": found,
            "coverage_pct": round(100.0 * len(found) / len(keywords), 1) if keywords else 0.0,
        }
    return results


def _get_subject_category(subject_slug: str) -> str:
    """Map subject slug to fact category."""
    mapping = {
        "modern-history": "modern_history",
        "ancient-history": "ancient_history",
        "medieval-history": "medieval_history",
        "polity": "polity",
        "economy": "economy",
        "geography": "geography",
        "environment": "environment",
        "science-tech": "science_tech",
        "current-affairs": "current_affairs",
    }
    return mapping.get(subject_slug, "modern_history")


def check_data_fact_checker(
    chapter_data: Dict[str, Any],
    chapter_html: str = "",
    subject_slug: str = "modern-history",
    required_fields: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """
    Pillar 1: Data & Fact Checker for MPPSC/UPSC/State PSC.

    Returns:
      - ok: True when all required fact categories >= 90% coverage
      - score: overall coverage percentage
      - category_scores: per-category coverage
      - missing_facts: missing required fields
      - current_facts: current affairs check results
      - mp_coverage: MP-specific fact coverage
      - official_sources: official source references found
      - fabrication_risks: potential fabricated content flags
    """
    failures: List[str] = []
    details: Dict[str, Any] = {}

    # Collect all text content
    text_parts: List[str] = []
    fact_texts: List[str] = []

    for k in ("title", "summary", "content", "text", "html", "mp_text"):
        v = chapter_data.get(k)
        if isinstance(v, str) and v.strip():
            text_parts.append(v)
            if k != "html":
                fact_texts.append(v.strip())

    if chapter_html and chapter_html.strip():
        text_parts.append(chapter_html)

    sections = chapter_data.get("sections", [])
    if isinstance(sections, list):
        for s in sections:
            if not isinstance(s, dict):
                continue
            for k in ("title", "content", "text", "body", "summary", "caption", "story", "mp_text", "context"):
                v = s.get(k)
                if isinstance(v, str) and v.strip():
                    text_parts.append(v)
                    fact_texts.append(v.strip())
            if isinstance(s.get("points"), list):
                for pt in s["points"]:
                    if isinstance(pt, str) and pt.strip():
                        text_parts.append(pt)
                        fact_texts.append(pt.strip())

    combined_text = "\n".join(text_parts)

    # 1. Missing facts check (extended from missing_facts.py)
    missing_result = check_missing_facts(chapter_data, required_fields)
    details["missing_facts"] = missing_result
    if not missing_result.get("ok"):
        failures.extend([f"Missing required field: {m}" for m in missing_result.get("missing", [])])

    # 2. Current facts check (extended from current_facts.py)
    current_result = check_current_facts(fact_texts)
    details["current_facts"] = current_result
    if not current_result.get("ok"):
        for flag in current_result.get("flagged", []):
            failures.append(f"Current fact missing 'As of' date: {flag.get('snippet', '')[:80]}")
    details["current_facts_extended_ok"] = current_result.get("extended_ok", False)

    # 3. Category coverage check for subject
    subject_category = _get_subject_category(subject_slug)
    if subject_category in REQUIRED_FACT_CATEGORIES:
        category_keywords = REQUIRED_FACT_CATEGORIES[subject_category]
        coverage = _check_category_coverage(combined_text, {subject_category: category_keywords})
        details["subject_category_coverage"] = coverage
        cat_score = coverage.get(subject_category, {}).get("coverage_pct", 0)
        if cat_score < 90:
            failures.append(f"Subject category '{subject_category}' coverage {cat_score}% < 90%")

    # 4. MP-specific coverage check
    mp_coverage = _check_category_coverage(combined_text, MP_FACT_CATEGORIES, "mp_")
    details["mp_fact_coverage"] = mp_coverage
    mp_scores = [v.get("coverage_pct", 0) for v in mp_coverage.values()]
    avg_mp_score = round(sum(mp_scores) / len(mp_scores), 1) if mp_scores else 0
    details["mp_overall_coverage"] = avg_mp_score
    if avg_mp_score < 90:
        failures.append(f"MP fact coverage {avg_mp_score}% < 90%")

    # 5. Official sources check
    official_sources = _extract_official_sources(combined_text)
    details["official_sources_found"] = official_sources
    if not official_sources:
        failures.append("No official source references found (MPPSC/UPSC/State PSC/Gov/NCERT/PIB/etc.)")

    # 6. Fabrication risk check
    fabrication_risks = _check_fabrication_risk(combined_text)
    details["fabrication_risks"] = fabrication_risks
    if fabrication_risks:
        failures.append(f"Fabrication risk indicators found: {len(fabrication_risks)}")

    # 7. Overall score calculation
    scores = []
    if subject_category in REQUIRED_FACT_CATEGORIES:
        scores.append(coverage.get(subject_category, {}).get("coverage_pct", 0))
    scores.append(avg_mp_score)
    scores.append(100.0 if official_sources else 0.0)
    scores.append(100.0 if not fabrication_risks else max(0, 100 - len(fabrication_risks) * 10))
    if current_result.get("extended_ok"):
        scores.append(100.0)
    else:
        scores.append(50.0)

    overall_score = round(sum(scores) / len(scores), 1) if scores else 0.0
    details["component_scores"] = {
        "subject_category": scores[0] if scores else 0,
        "mp_coverage": scores[1] if len(scores) > 1 else 0,
        "official_sources": scores[2] if len(scores) > 2 else 0,
        "no_fabrication": scores[3] if len(scores) > 3 else 0,
        "current_facts": scores[4] if len(scores) > 4 else 0,
    }

    ok = len(failures) == 0 and overall_score >= 90.0

    return {
        "ok": ok,
        "checker": "data_fact_checker",
        "pillar": 1,
        "pillar_name": "Data & Fact Checker (MPPSC/UPSC/State PSC)",
        "score": overall_score,
        "failures": failures,
        "details": details,
    }


def check_all_books_coverage(
    root: Path,
    subject_slug: str,
    chapter_data: Dict[str, Any],
    chapter_html: str = "",
) -> Dict[str, Any]:
    """
    Pillar 2: All-Books Coverage Checker.

    Verifies no book's unique facts/MP perspectives are omitted by checking
    against linked_runs.py discoveries and catalog entries.
    """
    from step0.linked_runs import discover_linked_runs, build_title_index
    import sys
    # step0/server.py does `from worker import ...`, a flat import that only
    # resolves when step0 itself is on sys.path. The project root alone is not
    # enough, so this checker crashed with "No module named 'worker'" and
    # reported the crash as a coverage failure.
    # Find step0/ by walking up from root (CWD may be repo root, not paper new nov/).
    step0_candidates = [root / 'step0']
    p = root
    for _ in range(6):
        p = p.parent
        step0_candidates.append(p / 'step0')
        step0_candidates.append(p / 'paper new nov' / 'step0')
    seen = set()
    for cand in step0_candidates:
        cs = str(cand)
        if cs not in seen and cand.is_dir():
            seen.add(cs)
            if cs not in sys.path:
                sys.path.insert(0, cs)
    # Also ensure the parent of step0 (paper new nov/) is on sys.path for `import step0.server`
    for cand in step0_candidates:
        parent = str(cand.parent)
        if parent not in seen and Path(parent).is_dir():
            if parent not in sys.path:
                sys.path.insert(0, parent)
    from step0.server import Store
    from step0.subject_pipeline import SubjectRegistry, subject_for_book

    failures: List[str] = []
    details: Dict[str, Any] = {}

    # Load catalog and discover linked runs
    roots = [p for p in (root.parent / "history", root.parent / "economy", root.parent / "polity", root.parent / "data") if p.is_dir()]
    store = Store(roots, root / "runtime" / "step0")
    if not store.catalog:
        store.scan()

    registry = SubjectRegistry(root / "runtime")
    subject_books = [bid for bid, entry in store.catalog.items()
                     if subject_for_book(entry, registry) == subject_slug]

    runs_dir = root / "runtime" / "step0" / "runs"
    linked_entries, unresolved = discover_linked_runs(runs_dir, store.catalog)

    # Filter linked entries for this subject
    subject_linked = [e for e in linked_entries if e.get("book_id") in subject_books]

    details["catalog_books_for_subject"] = subject_books
    details["linked_run_entries"] = len(subject_linked)
    details["unresolved_runs"] = unresolved

    # Check each book's unique content is represented
    book_coverage = {}
    for entry in subject_linked:
        bid = entry.get("book_id")
        md_path = entry.get("md_path")
        if not md_path or not Path(md_path).is_file():
            book_coverage[bid] = {"status": "missing_md", "coverage": 0}
            continue

        try:
            md_content = Path(md_path).read_text(encoding="utf-8", errors="replace")
        except OSError:
            book_coverage[bid] = {"status": "read_error", "coverage": 0}
            continue

        # Extract key facts from book.md (headings, MP content, unique terms)
        md_lower = md_content.lower()
        chapter_lower = (chapter_html + "\n" + str(chapter_data)).lower()

        # Check for MP-specific content in book
        mp_keywords = []
        for cat_keywords in MP_FACT_CATEGORIES.values():
            mp_keywords.extend(cat_keywords)
        book_mp = [kw for kw in mp_keywords if kw in md_lower]
        chapter_mp = [kw for kw in book_mp if kw in chapter_lower]

        # Check for unique proper nouns / specific facts
        # Extract capitalized phrases (potential proper nouns)
        proper_nouns = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', md_content)
        unique_proper = set(p for p in proper_nouns if len(p) > 3)
        chapter_proper = set(p for p in proper_nouns if p in chapter_lower)

        mp_coverage_pct = round(100 * len(chapter_mp) / len(book_mp), 1) if book_mp else 100
        proper_coverage_pct = round(100 * len(chapter_proper) / len(unique_proper), 1) if unique_proper else 100

        book_coverage[bid] = {
            "mp_keywords_in_book": len(book_mp),
            "mp_keywords_in_chapter": len(chapter_mp),
            "mp_coverage_pct": mp_coverage_pct,
            "proper_nouns_in_book": len(unique_proper),
            "proper_nouns_in_chapter": len(chapter_proper),
            "proper_coverage_pct": proper_coverage_pct,
            "status": "covered" if mp_coverage_pct >= 90 and proper_coverage_pct >= 90 else "insufficient",
        }

        if mp_coverage_pct < 90:
            failures.append(f"Book {bid}: MP keyword coverage {mp_coverage_pct}% < 90%")
        if proper_coverage_pct < 90:
            failures.append(f"Book {bid}: Proper noun coverage {proper_coverage_pct}% < 90%")

    details["book_coverage"] = book_coverage

    # Overall score. When there are no linked runs to verify against for this
    # subject there is nothing to check, so coverage is vacuously satisfied.
    if book_coverage:
        avg_mp = round(sum(b.get("mp_coverage_pct", 0) for b in book_coverage.values()) / len(book_coverage), 1)
        avg_proper = round(sum(b.get("proper_coverage_pct", 0) for b in book_coverage.values()) / len(book_coverage), 1)
        overall = round((avg_mp + avg_proper) / 2, 1)
    else:
        overall = 100.0

    details["average_mp_coverage"] = avg_mp if book_coverage else 0
    details["average_proper_coverage"] = avg_proper if book_coverage else 0

    ok = len(failures) == 0 and overall >= 90.0

    return {
        "ok": ok,
        "checker": "all_books_coverage",
        "pillar": 2,
        "pillar_name": "All-Books Coverage Checker",
        "score": overall,
        "failures": failures,
        "details": details,
    }


def check_current_affairs_subtopic_coverage(
    chapter_data: Dict[str, Any],
    chapter_html: str = "",
    step1_toc: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Pillar 3: Current Affairs & Subtopic Coverage Checker.

    Verifies every current-affairs subtopic from Step 1 has:
    - Explicit as_of date
    - Official source citation
    - Clear separation from historical narrative
    """
    failures: List[str] = []
    details: Dict[str, Any] = {}

    # Collect text
    text_parts = []
    for k in ("title", "summary", "content", "text", "html", "mp_text"):
        v = chapter_data.get(k)
        if isinstance(v, str) and v.strip():
            text_parts.append(v)
    if chapter_html:
        text_parts.append(chapter_html)
    combined = "\n".join(text_parts)

    # Extract current affairs subtopics from Step 1 TOC if available
    subtopics = []
    if step1_toc and isinstance(step1_toc, dict):
        toc_books = step1_toc.get("books", [])
        if isinstance(toc_books, dict):
            toc_books = list(toc_books.values())
        for book in toc_books:
            if not isinstance(book, dict):
                continue
            nodes = book.get("nodes", [])
            for node in nodes:
                if isinstance(node, dict):
                    title = str(node.get("title", "")).lower()
                    if any(kw in title for kw in ["current", "recent", "latest", "2023", "2024", "2025", "2026"]):
                        subtopics.append({
                            "id": node.get("id"),
                            "title": node.get("title"),
                            "book_id": book.get("book_id"),
                        })

    # Also check for current affairs markers in chapter
    current_markers = ("current affairs", "recent development", "latest update", "as of 202",
                       "2023", "2024", "2025", "2026", "new scheme", "new policy",
                       "recent appointment", "latest report", "new index")
    found_subtopics = []
    for marker in current_markers:
        if marker in combined.lower():
            found_subtopics.append(marker)

    details["step1_subtopics"] = subtopics
    details["detected_markers"] = found_subtopics

    # Check each subtopic for as_of date, official source, separation
    subtopic_results = []
    for sub in subtopics:
        title = sub.get("title", "")
        # Search for this subtopic in chapter
        title_lower = title.lower()
        if title_lower not in combined.lower():
            subtopic_results.append({
                "subtopic": title,
                "found": False,
                "as_of": False,
                "official_source": False,
                "separated": False,
                "issues": ["Subtopic not found in chapter content"],
            })
            failures.append(f"Current affairs subtopic '{title}' not covered in chapter")
            continue

        # Find the context around this subtopic
        idx = combined.lower().find(title_lower)
        context = combined[max(0, idx-200):idx+500]

        has_as_of = bool(re.search(r'as of\s+20\d{2}', context, re.IGNORECASE))
        has_official = any(src in context.lower() for src in OFFICIAL_SOURCES)
        # Check separation: look for explicit "current affairs" or "historical" markers
        separated = ("current affairs" in context.lower() or
                     "historical" in context.lower() or
                     "background" in context.lower())

        issues = []
        if not has_as_of:
            issues.append("Missing explicit 'As of YYYY' date")
            failures.append(f"Subtopic '{title}' missing 'As of' date")
        if not has_official:
            issues.append("Missing official source citation")
            failures.append(f"Subtopic '{title}' missing official source")
        if not separated:
            issues.append("No clear separation from historical narrative")
            failures.append(f"Subtopic '{title}' not separated from historical narrative")

        subtopic_results.append({
            "subtopic": title,
            "found": True,
            "as_of": has_as_of,
            "official_source": has_official,
            "separated": separated,
            "issues": issues,
        })

    details["subtopic_results"] = subtopic_results

    # Score. When no Step 1 current-affairs subtopics exist there is nothing to
    # verify, so the check is vacuously satisfied rather than harshly zeroed.
    if subtopic_results:
        passed = sum(1 for r in subtopic_results if r.get("as_of") and r.get("official_source") and r.get("separated"))
        score = round(100 * passed / len(subtopic_results), 1)
    else:
        score = 100.0

    details["score"] = score

    ok = len(failures) == 0 and score >= 90.0

    return {
        "ok": ok,
        "checker": "current_affairs_subtopic_coverage",
        "pillar": 3,
        "pillar_name": "Current Affairs & Subtopic Coverage Checker",
        "score": score,
        "failures": failures,
        "details": details,
    }