"""
run_all.py: Run all Step 3 checkers and write checker_results.json.

Includes the six independent validation pillars:
1. Data & Fact Checker (MPPSC/UPSC/State PSC)
2. All-Books Coverage Checker
3. Current Affairs & Subtopic Coverage Checker
4. Storytelling & Teaching-Style Checker
5. Independent SVG & Image Validation Checker
6. Technical, Zero-Dash & Print/Accessibility Checker

Deterministic, stdlib-only.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
from typing import Any

from .current_facts import check_current_facts
from .image_provenance import check_image_provenance
from .missing_facts import check_missing_facts
from .mp_coverage import check_mp_coverage
from .section_10 import check_section_10
from .data_fact_checker import check_data_fact_checker, check_all_books_coverage, check_current_affairs_subtopic_coverage
from .storytelling_teaching_style import check_storytelling_teaching_style
from .svg_image_validation import check_svg_image_validation
from .technical_zero_dash_print import check_technical_zero_dash_print


def _as_dict(result: Any, name: str) -> dict:
    if isinstance(result, dict):
        out = dict(result)
        out.setdefault("name", name)
        out.setdefault("checker", name)
        if "ok" not in out:
            out["ok"] = False
        return out
    if isinstance(result, bool):
        return {"name": name, "checker": name, "ok": result}
    return {"name": name, "checker": name, "ok": bool(result), "raw": result}


def run_all_checkers(
    chapter_data: dict[str, Any] | None = None,
    chapter_html: str | None = None,
    manifest: dict[str, Any] | None = None,
    html_path: str | Path | None = None,
    runtime_dir: str | Path | None = None,
    output_path: str | Path | None = None,
    subject_slug: str = "modern-history",
    project_root: Path | None = None,
    step1_toc: dict[str, Any] | None = None,
    pdf_path: Path | None = None,
    test_dirs: list[Path] | None = None,
) -> dict[str, Any]:
    """
    Run all Step 3 checkers including six validation pillars.

    Returns a dict with checker_results.json shape:
      {"ok": bool, "checkers": [{"name": ..., "ok": ..., "pillar": ..., "score": ..., ...}, ...]}
    Also writes to output_path or runtime_dir/step3/checker_results.json when provided.
    """
    chapter_data = chapter_data if isinstance(chapter_data, dict) else {}
    if not chapter_html and isinstance(chapter_data.get("html"), str):
        chapter_html = chapter_data["html"]
    if not chapter_html and html_path:
        try:
            chapter_html = Path(html_path).read_text(encoding="utf-8")
        except Exception:
            chapter_html = chapter_html or ""

    # Build text for mp_coverage and current_facts, plus image specs for image_provenance.
    text_parts: list[str] = []
    fact_texts: list[str] = []
    image_specs: list[dict[str, Any]] = []

    for k in ("title", "summary", "content", "text", "html"):
        v = chapter_data.get(k)
        if isinstance(v, str) and v.strip():
            text_parts.append(v)
            if k != "html":
                fact_texts.append(v.strip())
    if isinstance(chapter_html, str) and chapter_html.strip():
        text_parts.append(chapter_html)

    if isinstance(chapter_data.get("image"), dict):
        image_specs.append(chapter_data["image"])
    for key in ("images", "image_specs"):
        raw_imgs = chapter_data.get(key)
        if isinstance(raw_imgs, list):
            for item in raw_imgs:
                if isinstance(item, dict):
                    image_specs.append(item)

    sections = chapter_data.get("sections")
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
            if isinstance(s.get("image"), dict):
                image_specs.append(s["image"])
            elif str(s.get("type", "")).lower().strip() == "image" or s.get("image_src") or s.get("src"):
                image_specs.append({
                    "source": s.get("source") or "",
                    "alt_text": s.get("alt_text") or s.get("alt") or "",
                    "caption": s.get("caption") or "",
                    "factual_fit": s.get("factual_fit") or "",
                })
    combined_text = "\n".join(text_parts)

    # mp_text may be nested
    if isinstance(chapter_data.get("mp_text"), str) and chapter_data["mp_text"].strip():
        combined_text = combined_text + "\n" + chapter_data["mp_text"]
        fact_texts.append(chapter_data["mp_text"].strip())

    results: list[dict[str, Any]] = []

    # --- Original checkers ---
    # missing_facts
    try:
        r = check_missing_facts(chapter_data)
    except Exception as e:
        r = {"ok": False, "error": str(e)}
    results.append(_as_dict(r, "missing_facts"))

    # current_facts
    try:
        r = check_current_facts(fact_texts)
    except Exception as e:
        r = {"ok": False, "error": str(e)}
    results.append(_as_dict(r, "current_facts"))

    # mp_coverage
    try:
        r = check_mp_coverage(combined_text)
    except Exception as e:
        r = {"ok": False, "error": str(e)}
    results.append(_as_dict(r, "mp_coverage"))

    # image_provenance
    try:
        r = check_image_provenance(image_specs)
    except Exception as e:
        r = {"ok": False, "error": str(e)}
    results.append(_as_dict(r, "image_provenance"))

    # section_10 / X-0
    try:
        r = check_section_10(chapter_html=chapter_html, chapter_data=chapter_data, manifest=manifest, html_path=html_path)
    except Exception as e:
        r = {"ok": False, "error": str(e)}
    d = _as_dict(r, "section_10")
    d.setdefault("aliases", ["X-0", "x0", "section_10"])
    results.append(d)

    # duplicate_ids
    try:
        html_src = chapter_html or ""
        ids = re.findall(r'\bid\s*=\s*["\']([^"\']+)["\']', html_src, flags=re.IGNORECASE)
        dups = sorted(k for k, cnt in Counter(ids).items() if cnt > 1)
        dup_res = {
            "name": "duplicate_ids",
            "checker": "duplicate_ids",
            "ok": len(dups) == 0,
            "duplicate_ids": dups,
            "failures": [f"Duplicate HTML id: {d}" for d in dups],
        }
    except Exception as e:
        dup_res = {"name": "duplicate_ids", "checker": "duplicate_ids", "ok": False, "error": str(e)}
    results.append(dup_res)

    # --- Six Validation Pillars ---
    hp = Path(html_path) if html_path else None
    pr = project_root or Path(".")

    # Pillar 1: Data & Fact Checker
    try:
        r = check_data_fact_checker(chapter_data, chapter_html or "", subject_slug)
    except Exception as e:
        r = {"ok": False, "error": str(e), "pillar": 1, "pillar_name": "Data & Fact Checker", "score": 0.0}
    results.append(_as_dict(r, "data_fact_checker"))

    # Pillar 2: All-Books Coverage Checker
    try:
        r = check_all_books_coverage(pr, subject_slug, chapter_data, chapter_html or "")
    except Exception as e:
        r = {"ok": False, "error": str(e), "pillar": 2, "pillar_name": "All-Books Coverage Checker", "score": 0.0}
    results.append(_as_dict(r, "all_books_coverage"))

    # Pillar 3: Current Affairs & Subtopic Coverage Checker
    try:
        r = check_current_affairs_subtopic_coverage(chapter_data, chapter_html or "", step1_toc)
    except Exception as e:
        r = {"ok": False, "error": str(e), "pillar": 3, "pillar_name": "Current Affairs & Subtopic Coverage", "score": 0.0}
    results.append(_as_dict(r, "current_affairs_subtopic_coverage"))

    # Pillar 4: Storytelling & Teaching-Style Checker
    try:
        r = check_storytelling_teaching_style(chapter_html or "", chapter_data, hp)
    except Exception as e:
        r = {"ok": False, "error": str(e), "pillar": 4, "pillar_name": "Storytelling & Teaching-Style Checker", "score": 0.0}
    results.append(_as_dict(r, "storytelling_teaching_style"))

    # Pillar 5: Independent SVG & Image Validation Checker
    try:
        r = check_svg_image_validation(chapter_html or "", chapter_data, hp)
    except Exception as e:
        r = {"ok": False, "error": str(e), "pillar": 5, "pillar_name": "Independent SVG & Image Validation", "score": 0.0}
    results.append(_as_dict(r, "svg_image_validation"))

    # Pillar 6: Technical, Zero-Dash & Print/Accessibility Checker
    try:
        r = check_technical_zero_dash_print(
            chapter_html or "",
            chapter_data,
            hp,
            pr,
            pdf_path,
            test_dirs,
        )
    except Exception as e:
        r = {"ok": False, "error": str(e), "pillar": 6, "pillar_name": "Technical Zero-Dash Print", "score": 0.0}
    results.append(_as_dict(r, "technical_zero_dash_print"))

    # Overall: all original checkers AND all six pillars must pass
    overall_ok = all(bool(r.get("ok")) for r in results)

    # Pillar-specific summary
    pillar_results = [r for r in results if r.get("pillar")]
    pillar_scores = {r.get("pillar_name", r.get("name", "")): r.get("score", 0) for r in pillar_results}
    all_pillars_ok = all(r.get("ok") for r in pillar_results)
    min_pillar_score = min(pillar_scores.values()) if pillar_scores else 0

    payload = {
        "ok": overall_ok,
        "checkers": results,
        "pillar_summary": {
            "all_pillars_ok": all_pillars_ok,
            "pillar_scores": pillar_scores,
            "min_pillar_score": min_pillar_score,
            "pillars_passed": sum(1 for r in pillar_results if r.get("ok")),
            "pillars_total": len(pillar_results),
        },
    }

    # determine output path
    out = None
    if output_path:
        out = Path(output_path)
    elif runtime_dir:
        out = Path(runtime_dir) / "step3" / "checker_results.json"
    if out:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        payload["output_path"] = str(out)

    return payload


# Convenience name
run_all = run_all_checkers


def main() -> int:
    import argparse, sys
    ap = argparse.ArgumentParser(description="Run all Step 3 checkers including six validation pillars")
    ap.add_argument("--html", help="Path to chapter HTML")
    ap.add_argument("--data", help="Path to chapter data JSON")
    ap.add_argument("--manifest", help="Path to manifest JSON")
    ap.add_argument("--runtime-dir", help="Runtime dir (writes step3/checker_results.json)")
    ap.add_argument("--output", help="Explicit output path for checker_results.json")
    ap.add_argument("--subject", default="modern-history", help="Subject slug")
    ap.add_argument("--project-root", help="Project root path")
    ap.add_argument("--step1-toc", help="Path to Step 1 TOC JSON")
    ap.add_argument("--pdf", help="Path to PDF proof")
    ap.add_argument("--test-dirs", nargs="*", help="Test directories for pytest")
    args = ap.parse_args()

    chapter_data = None
    manifest = None
    if args.data:
        chapter_data = json.loads(Path(args.data).read_text(encoding="utf-8"))
    if args.manifest:
        manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    chapter_html = None
    if args.html:
        chapter_html = Path(args.html).read_text(encoding="utf-8")

    step1_toc = None
    if args.step1_toc:
        step1_toc = json.loads(Path(args.step1_toc).read_text(encoding="utf-8"))

    pdf_path = Path(args.pdf) if args.pdf else None
    test_dirs = [Path(d) for d in args.test_dirs] if args.test_dirs else None
    project_root = Path(args.project_root) if args.project_root else Path(".")

    payload = run_all_checkers(
        chapter_data=chapter_data,
        chapter_html=chapter_html,
        manifest=manifest,
        html_path=args.html,
        runtime_dir=args.runtime_dir,
        output_path=args.output,
        subject_slug=args.subject,
        project_root=project_root,
        step1_toc=step1_toc,
        pdf_path=pdf_path,
        test_dirs=test_dirs,
    )
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if payload.get("ok") else 1


if __name__ == "__main__":
    import sys
    sys.exit(main())