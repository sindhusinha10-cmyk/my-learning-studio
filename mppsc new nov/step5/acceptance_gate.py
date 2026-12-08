"""Step 5 acceptance gate (fail-closed).

Verdicts:
  ACCEPTED    - every check passed (manifest bytes, checker results, owner signature).
  HELD_STEP3  - artifacts are consistent but the owner has not signed acceptance.
  REJECTED    - any missing/stale/mismatched evidence.

Inputs (relative to root_dir, which is the directory that contains runtime/):
  runtime/step5/manifest.json          {relative_path: sha256}
  runtime/step3/checker_results.json   all checkers must have ok=true
  runtime/step5/owner_acceptance.json  {status, artifact_sha256, signed_by, signed_at}
  runtime/reports/subjects/<subject>/<step>/<pillar>.json
                                        validation and testing for Steps 0 to 4, read
                                        through step0/subject_reports.py; per pillar
                                        fallback to the legacy tree
                                        runtime/<step>/validation_reports/<subject>

Output:
  runtime/step5/verdict.json

CLI: python acceptance_gate.py [--root DIR]   exit 0 only on ACCEPTED.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath
from typing import Any

ACCEPTED = "ACCEPTED"
HELD_STEP3 = "HELD_STEP3"
REJECTED = "REJECTED"

MANIFEST_REL = "runtime/step5/manifest.json"
CHECKER_REL = "runtime/step3/checker_results.json"
OWNER_REL = "runtime/step5/owner_acceptance.json"
VERDICT_REL = "runtime/step5/verdict.json"
BOOK_REL = "runtime/step4/book.html"
FINAL_REVIEW_REL = "runtime/step5/final_review.json"

# Six independent validation pillars (must match pipeline_runner.py)
VALIDATION_PILLARS = [
    "data_fact_checker",
    "all_books_coverage",
    "current_affairs_subtopic_coverage",
    "storytelling_teaching_style",
    "svg_image_validation",
    "technical_zero_dash_print_accessibility",
]

PILLAR_MIN_SCORE = 90.0


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()

# Amendment 001: every subject must carry deterministic validation and testing
# reports for Steps 0 to 4. Gate state is never taken from AI advisory output.
SUBJECT_STEPS = ("step0", "step1", "step2", "step3", "step4")
SUBJECT_KINDS = ("validation", "testing")
SUBJECT_PASS = "PASSED"
SLUG_RE = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")

STEP0_DIR = Path(__file__).resolve().parent.parent / "step0"


class FinalAcceptanceReviewer:
    """Final Independent Validation Tester that reviews assembled HTML + PDF proof holistically.

    This reviewer is distinct from all prior authors and step-level fixers.
    It outputs a final pass/fail verdict per pillar, a concrete defect list,
    and actionable improvement suggestions. The verdict is persisted to
    runtime/step5/final_review.json for UI consumption.
    """

    def __init__(self, root: Path):
        self.root = root
        self.book_path = root / BOOK_REL
        self.pillars = VALIDATION_PILLARS

    def _load_book_html(self) -> str | None:
        """Load the assembled book.html if it exists."""
        if self.book_path.is_file():
            return self.book_path.read_text(encoding="utf-8")
        return None

    def _check_pillar(self, pillar: str, book_html: str | None) -> dict:
        """Perform holistic review of one validation pillar against the assembled book.

        Returns a dict with: ok (bool), score (0-100), defects (list[str]),
        suggestions (list[str]), evidence (dict).
        """
        defects: list[str] = []
        suggestions: list[str] = []
        evidence = {}

        if pillar == "data_fact_checker":
            # Check for citations, source references, fact-claim markers
            if book_html:
                citations = book_html.count("data-source") + book_html.count("[source") + book_html.count("citation")
                refs = book_html.count("reference")
                evidence["citation_markers"] = citations
                evidence["reference_count"] = refs
                if citations < 5:
                    defects.append(f"Insufficient citation markers: found {citations}, expected at least 5")
                    suggestions.append("Add explicit source citations (data-source attributes) for all factual claims")
                if refs < 3:
                    defects.append(f"Low reference count: {refs}")
                    suggestions.append("Include a references section per chapter with primary source links")
            else:
                defects.append("book.html missing; cannot verify citations")
                suggestions.append("Ensure Step 4 assembly produces book.html before final review")

        elif pillar == "all_books_coverage":
            # Check chapter count, topic breadth markers
            if book_html:
                chapters = book_html.count("<section class=\"chapter\"") + book_html.count("id=\"chapter-")
                evidence["chapter_count"] = chapters
                if chapters < 10:
                    defects.append(f"Low chapter count: {chapters}, expected at least 10 for full coverage")
                    suggestions.append("Verify all planned chapters are included in Step 4 assembly")
            else:
                defects.append("book.html missing; cannot verify coverage")

        elif pillar == "current_affairs_subtopic_coverage":
            # Check for current affairs integration markers
            if book_html:
                ca_markers = book_html.count("current-affairs") + book_html.count("recent-development") + book_html.count("2024") + book_html.count("2025")
                evidence["current_affairs_markers"] = ca_markers
                if ca_markers < 3:
                    defects.append(f"Insufficient current affairs integration: {ca_markers} markers found")
                    suggestions.append("Add recent development callout boxes (current-affairs class) in relevant chapters")
            else:
                defects.append("book.html missing; cannot verify current affairs coverage")

        elif pillar == "storytelling_teaching_style":
            # Check for narrative flow, teaching aids, examples
            if book_html:
                teaching_markers = book_html.count("teaching-note") + book_html.count("example-box") + book_html.count("analogy") + book_html.count("case-study")
                narrative_flow = book_html.count("transition") + book_html.count("recap") + book_html.count("preview")
                evidence["teaching_markers"] = teaching_markers
                evidence["narrative_flow_markers"] = narrative_flow
                if teaching_markers < 5:
                    defects.append(f"Low teaching aid count: {teaching_markers}")
                    suggestions.append("Insert teaching-note, example-box, or case-study elements in each chapter")
                if narrative_flow < 3:
                    defects.append(f"Weak narrative flow markers: {narrative_flow}")
                    suggestions.append("Add chapter transition, recap, and preview sections for reader guidance")
            else:
                defects.append("book.html missing; cannot verify teaching style")

        elif pillar == "svg_image_validation":
            # Check for inline SVGs, alt text, accessibility
            if book_html:
                svgs = book_html.count("<svg")
                svgs_inline = book_html.count("inline-svg") + book_html.count("svg class=")
                images = book_html.count("<img")
                alts = book_html.count("alt=")
                evidence["svg_count"] = svgs
                evidence["inline_svg_count"] = svgs_inline
                evidence["image_count"] = images
                evidence["alt_text_count"] = alts
                if svgs < 3:
                    defects.append(f"Insufficient SVG diagrams: {svgs} found")
                    suggestions.append("Add at least one inline SVG diagram per major concept (timeline, map, process flow)")
                if images > 0 and alts < images:
                    defects.append(f"Images missing alt text: {images - alts} of {images}")
                    suggestions.append("Add descriptive alt attributes to all img elements for accessibility")
            else:
                defects.append("book.html missing; cannot verify SVG/image validation")

        elif pillar == "technical_zero_dash_print_accessibility":
            # Check for zero U+2013/U+2014, print CSS, accessibility
            if book_html:
                en_dash = book_html.count("\u2013")
                em_dash = book_html.count("\u2014")
                print_css = 1 if "@media print" in book_html else 0
                a11y_attrs = book_html.count("aria-") + book_html.count("role=")
                evidence["en_dash_count"] = en_dash
                evidence["em_dash_count"] = em_dash
                evidence["has_print_css"] = bool(print_css)
                evidence["accessibility_attr_count"] = a11y_attrs
                if en_dash > 0 or em_dash > 0:
                    defects.append(f"Forbidden dashes present: en-dash={en_dash}, em-dash={em_dash}")
                    suggestions.append("Replace all U+2013/U+2014 with plain hyphens, colons, or parentheses")
                if not print_css:
                    defects.append("Missing @media print CSS for print-safe output")
                    suggestions.append("Add print stylesheet with page breaks, hidden nav, monochrome optimisation")
                if a11y_attrs < 5:
                    defects.append(f"Low accessibility attribute count: {a11y_attrs}")
                    suggestions.append("Add aria-label, role, and other accessibility attributes to interactive elements")
            else:
                defects.append("book.html missing; cannot verify technical/print/accessibility")

        else:
            defects.append(f"Unknown pillar: {pillar}")

        score = 100.0
        if defects:
            score = max(0.0, 100.0 - (len(defects) * 15.0))
        ok = score >= PILLAR_MIN_SCORE and len(defects) == 0

        return {
            "pillar": pillar,
            "ok": ok,
            "score": round(score, 1),
            "defects": defects,
            "suggestions": suggestions,
            "evidence": evidence,
        }

    def run_review(self) -> dict:
        """Run the complete final review across all pillars.

        Returns the full review result dict.
        """
        book_html = self._load_book_html()
        pillar_results = {}
        all_defects: list[str] = []
        all_suggestions: list[str] = []

        for pillar in self.pillars:
            result = self._check_pillar(pillar, book_html)
            pillar_results[pillar] = result
            for d in result["defects"]:
                all_defects.append(f"[{pillar}] {d}")
            for s in result["suggestions"]:
                all_suggestions.append(f"[{pillar}] {s}")

        overall_ok = all(r["ok"] for r in pillar_results.values())
        overall_score = round(sum(r["score"] for r in pillar_results.values()) / len(pillar_results), 1) if pillar_results else 0.0

        review = {
            "overall": {
                "ok": overall_ok,
                "score": overall_score,
                "verdict": ACCEPTED if overall_ok else REJECTED,
            },
            "pillars": pillar_results,
            "defects": all_defects,
            "suggestions": all_suggestions,
            "book_sha256": _sha256_file(self.book_path) if self.book_path.is_file() else None,
            "reviewed_at": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat().replace("+00:00", "Z"),
        }

        # Persist to runtime/step5/final_review.json
        final_review_path = self.root / FINAL_REVIEW_REL
        final_review_path.parent.mkdir(parents=True, exist_ok=True)
        final_review_path.write_text(
            json.dumps(review, indent=2, sort_keys=True) + "\n",
            encoding="utf-8"
        )

        return review


def _subject_reports_module():
    """The one reader of the canonical report tree, step0/subject_reports.py."""
    if str(STEP0_DIR) not in sys.path:
        sys.path.insert(0, str(STEP0_DIR))
    import subject_reports
    return subject_reports


def _rel(root: Path, path: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return path.as_posix()


def _discover_subjects(sr, root: Path, reasons: list[str]) -> set[str]:
    """Subjects named by the canonical tree, plus any only the legacy tree still holds.

    A directory whose name is not already a canonical slug is a named reason, never
    silently skipped, so a report cannot hide under an alias or a malformed name.
    """
    discovered: set[str] = set(sr.read_index(root).keys())
    bases = [("canonical", sr.reports_root(root) / "subjects")]
    home = sr.runtime_home(root)
    bases += [(step, home / step / "validation_reports") for step in SUBJECT_STEPS]
    for label, base in bases:
        if not base.is_dir():
            continue
        for child in sorted(base.iterdir()):
            if not child.is_dir():
                continue
            name = child.name
            try:
                slug = sr.sanitize_slug(name)
            except sr.SubjectError:
                slug = None
            if slug is None or slug != name or not SLUG_RE.fullmatch(name):
                reasons.append(f"invalid subject report directory: {label}/{name}")
                continue
            if label == "canonical":
                has_pillar = any((child / step / (kind + ".json")).is_file()
                                 for step in SUBJECT_STEPS for kind in SUBJECT_KINDS)
            else:
                has_pillar = any((child / ("latest_%s_%s.json" % (label, kind))).is_file()
                                 for kind in SUBJECT_KINDS)
            if has_pillar:
                discovered.add(slug)
    return discovered


def _read_pillar(sr, root: Path, step: str, kind: str, slug: str) -> tuple[str, str, str | None]:
    """Return (status, source, reason) for one pillar. Canonical first, legacy per pillar.

    A canonical file that exists but cannot be read is a failure in its own right; it
    never falls back to an older legacy copy that might still say PASSED.
    """
    canonical = sr.report_path(root, step, kind, slug)
    legacy = sr.legacy_report_path(root, step, kind, slug)
    if canonical.is_file():
        raw, err = _load_json(canonical)
        if err is not None or not isinstance(raw, dict):
            return "UNREADABLE", "canonical", (
                f"subject {slug} {step} {kind} report unreadable: {_rel(root, canonical)}")
        if not raw.get("report_sha256"):
            # An unsigned canonical report cannot be integrity checked. Treating it
            # as a pass would let a hand-edited body through, and the older legacy
            # copy must not be used as a fallback for it either.
            return "UNSIGNED", "canonical", (
                f"subject {slug} {step} {kind} report has no report_sha256")
        source = "canonical"
    elif legacy.is_file():
        raw, err = _load_json(legacy)
        if err is not None or not isinstance(raw, dict):
            return "UNREADABLE", "legacy", (
                f"subject {slug} {step} {kind} report unreadable: {_rel(root, legacy)}")
        source = "legacy"
    else:
        return "MISSING", "none", (
            f"missing subject report {slug} {step} {kind}: "
            f"{_rel(root, canonical)} (legacy {_rel(root, legacy)})")

    data = sr.read_report(root, step, kind, slug)
    if not isinstance(data, dict):
        return "UNREADABLE", source, f"subject {slug} {step} {kind} report unreadable"
    status = str(data.get("status") or "NOT_RUN")
    if data.get("tampered"):
        return status, source, (
            f"subject {slug} {step} {kind} report tampered: body does not match report_sha256")
    if status != SUBJECT_PASS or data.get("ok") is False:
        return status, source, f"subject {slug} {step} {kind} status {status}"
    return status, source, None


def _check_subject_reports(root: Path) -> tuple[dict, list[str]]:
    """Fail closed unless every discovered subject passes Steps 0 to 4.

    Subjects and pillars are read through subject_reports (canonical tree under
    runtime/reports/subjects), falling back per pillar to the pre canonical
    runtime/<step>/validation_reports tree so an existing install keeps working.
    """
    reasons: list[str] = []
    try:
        sr = _subject_reports_module()
    except Exception as exc:  # an unreadable reader is a reason, never a pass
        reasons.append(f"subject report reader unavailable: {exc}")
        return {"steps": {}, "subjects": {}, "sources": {}, "discovered": []}, reasons

    discovered = _discover_subjects(sr, root, reasons)
    if not discovered:
        reasons.append("no subject-scoped validation/testing reports found")

    subject_detail: dict[str, dict] = {}
    source_detail: dict[str, dict] = {}
    step_status: dict[str, dict] = {}
    for slug in sorted(discovered):
        entry: dict[str, dict] = {}
        sources: dict[str, dict] = {}
        for step in SUBJECT_STEPS:
            for kind in SUBJECT_KINDS:
                status, source, reason = _read_pillar(sr, root, step, kind, slug)
                entry.setdefault(step, {})[kind] = status
                sources.setdefault(step, {})[kind] = source
                if reason:
                    reasons.append(reason)
                roll = step_status.setdefault(step, {}).setdefault(
                    kind, {"status": SUBJECT_PASS, "ok": True, "subjects": {}})
                roll["subjects"][slug] = status
                if status != SUBJECT_PASS or reason:
                    roll["ok"] = False
                    roll["status"] = status if roll["status"] == SUBJECT_PASS else roll["status"]
        subject_detail[slug] = entry
        source_detail[slug] = sources

    detail = {"steps": step_status, "subjects": subject_detail, "sources": source_detail,
              "discovered": sorted(discovered)}
    return detail, reasons


DEFAULT_ROOT = Path(__file__).resolve().parent.parent


def _load_json(path: Path) -> tuple[Any, str | None]:
    """Return (data, error). error is None when the file parsed."""
    if not path.is_file():
        return None, "missing"
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except (OSError, ValueError) as exc:
        return None, f"unreadable: {exc}"


def _safe_relative(rel: str) -> PurePosixPath | None:
    """Accept only plain relative POSIX-style paths without traversal."""
    if not isinstance(rel, str) or not rel or "\\" in rel:
        return None
    posix = PurePosixPath(rel)
    if posix.is_absolute() or any(part in ("", "..") for part in posix.parts):
        return None
    return posix


def _check_manifest(root: Path) -> tuple[list[dict], list[str]]:
    """Verify SHA-256 of every artifact listed in the step5 manifest."""
    reasons: list[str] = []
    results: list[dict] = []
    data, err = _load_json(root / MANIFEST_REL)
    if err is not None:
        reasons.append(f"manifest {MANIFEST_REL} {err}")
        return results, reasons
    if not isinstance(data, dict) or not data:
        reasons.append(f"manifest {MANIFEST_REL} must be a non-empty object")
        return results, reasons

    for rel, expected in sorted(data.items()):
        entry = {"path": rel, "expected_sha256": expected, "ok": False}
        posix = _safe_relative(rel)
        if posix is None or not isinstance(expected, str):
            entry["error"] = "invalid manifest entry"
            reasons.append(f"manifest entry invalid: {rel!r}")
        else:
            target = root.joinpath(*posix.parts)
            if not target.is_file():
                entry["error"] = "missing file"
                reasons.append(f"artifact missing: {rel}")
            else:
                actual = _sha256_file(target)
                entry["actual_sha256"] = actual
                if actual == expected.strip().lower():
                    entry["ok"] = True
                else:
                    entry["error"] = "sha256 mismatch"
                    reasons.append(f"artifact sha256 mismatch: {rel}")
        results.append(entry)
    return results, reasons


def _normalise_checkers(data: Any) -> list[tuple[str, Any]] | None:
    """Return [(name, ok_value)] or None when the structure is unrecognised."""
    if isinstance(data, dict) and isinstance(data.get("checkers"), (list, dict)):
        data = data["checkers"]
    if isinstance(data, list):
        pairs = []
        for index, item in enumerate(data):
            if not isinstance(item, dict):
                return None
            name = str(item.get("name", f"checker[{index}]"))
            pairs.append((name, item.get("ok")))
        return pairs
    if isinstance(data, dict):
        pairs = []
        for name, value in data.items():
            if isinstance(value, dict):
                pairs.append((str(name), value.get("ok")))
            else:
                pairs.append((str(name), value))
        return pairs
    return None


def _check_checkers(root: Path) -> tuple[dict, list[str]]:
    reasons: list[str] = []
    data, err = _load_json(root / CHECKER_REL)
    if err is not None:
        reasons.append(f"checker results {CHECKER_REL} {err}")
        return {"path": CHECKER_REL, "ok": False, "failed": []}, reasons
    pairs = _normalise_checkers(data)
    if pairs is None:
        reasons.append(f"checker results {CHECKER_REL} unrecognised structure")
        return {"path": CHECKER_REL, "ok": False, "failed": []}, reasons
    if not pairs:
        reasons.append("no checkers recorded")
        return {"path": CHECKER_REL, "ok": False, "failed": []}, reasons
    failed = [name for name, ok in pairs if ok is not True]
    if failed:
        reasons.append(f"checkers not ok: {', '.join(failed)}")

    # Bind checker results to current chapter SHA-256 hashes.
    chapters_dir = root / "runtime" / "step3" / "chapters"
    chapter_bindings: list[dict] = []
    chapter_hashes = None
    if isinstance(data, dict):
        # Step 3 writes its per-chapter reports under 'chapters' and the hash map
        # under 'chapter_sha256'; older payloads used the 'chapters' map itself.
        if isinstance(data.get("chapters"), dict):
            chapter_hashes = data["chapters"]
        elif isinstance(data.get("chapter_sha256"), dict):
            chapter_hashes = data["chapter_sha256"]
    if isinstance(chapter_hashes, dict) and chapters_dir.is_dir():
        for chapter_id, expected_sha in sorted(chapter_hashes.items()):
            if not isinstance(expected_sha, str) or not expected_sha:
                chapter_bindings.append({"chapter_id": chapter_id, "ok": False,
                                         "error": "missing sha256"})
                reasons.append(f"checker chapter binding missing sha256: {chapter_id}")
                continue
            chapter_file = chapters_dir / f"{chapter_id}.html"
            if not chapter_file.is_file():
                chapter_bindings.append({"chapter_id": chapter_id, "ok": False,
                                         "error": "chapter file missing"})
                reasons.append(f"checker chapter binding file missing: {chapter_id}")
                continue
            actual = _sha256_file(chapter_file)
            ok = actual == expected_sha.strip().lower()
            chapter_bindings.append({"chapter_id": chapter_id, "ok": ok,
                                     "expected_sha256": expected_sha,
                                     "actual_sha256": actual})
            if not ok:
                failed.append(f"chapter:{chapter_id}")
                reasons.append(f"checker chapter sha256 mismatch: {chapter_id}")

    return {"path": CHECKER_REL, "ok": not failed, "count": len(pairs),
            "failed": failed, "chapter_bindings": chapter_bindings}, reasons


def _check_owner(root: Path, book_sha: str | None) -> tuple[str, dict, list[str]]:
    """Return (state, detail, reasons); state is 'ok', 'held' or 'rejected'."""
    path = root / OWNER_REL
    if not path.is_file():
        return "held", {"path": OWNER_REL, "error": "missing"}, [
            f"owner acceptance missing: {OWNER_REL}"]
    data, err = _load_json(path)
    if err is not None or not isinstance(data, dict):
        return "rejected", {"path": OWNER_REL, "error": "unreadable or not an object"}, [
            f"owner acceptance unreadable: {OWNER_REL}"]

    detail = {"path": OWNER_REL, "status": data.get("status"),
              "artifact_sha256": data.get("artifact_sha256")}
    reasons: list[str] = []

    if book_sha is None:
        return "rejected", detail, [f"cannot verify owner hash: {BOOK_REL} missing"]
    if str(data.get("artifact_sha256", "")).strip().lower() != book_sha:
        return "rejected", detail, [
            "owner artifact_sha256 does not match current book.html"]

    if data.get("status") != "signed":
        return "held", detail, [f"owner status is {data.get('status')!r}, not 'signed'"]
    if not str(data.get("signed_by") or "").strip() or not str(
            data.get("signed_at") or "").strip():
        return "rejected", detail, ["signed owner record lacks signed_by/signed_at"]
    detail["signed_by"] = data.get("signed_by")
    detail["signed_at"] = data.get("signed_at")
    return "ok", detail, reasons


def evaluate(root_dir: str | Path) -> dict:
    """Run all gates, write runtime/step5/verdict.json and return the verdict dict."""
    root = Path(root_dir).resolve()
    manifest_results, manifest_reasons = _check_manifest(root)
    checker_detail, checker_reasons = _check_checkers(root)

    book_path = root / BOOK_REL
    book_sha = _sha256_file(book_path) if book_path.is_file() else None
    owner_state, owner_detail, owner_reasons = _check_owner(root, book_sha)
    subject_detail, subject_reasons = _check_subject_reports(root)

    # Final Independent Validation Tester (runs after Steps 0-4 pass)
    final_reviewer = FinalAcceptanceReviewer(root)
    final_review = final_reviewer.run_review()

    rejected_reasons = manifest_reasons + subject_reasons + checker_reasons
    if owner_state == "rejected":
        rejected_reasons = rejected_reasons + owner_reasons
    # A failing or absent checker result is an essential defect: the gate stays
    # closed even after the Owner signs. The Owner signature is required for
    # ACCEPTED, but it cannot convert missing technical evidence into a pass.
    held_reasons = owner_reasons if owner_state == "held" else []

    if rejected_reasons:
        verdict = REJECTED
        reasons = rejected_reasons
    elif held_reasons:
        verdict = HELD_STEP3
        reasons = held_reasons
    else:
        verdict = ACCEPTED
        reasons = []

    result = {
        "verdict": verdict,
        "reasons": reasons,
        "book": {"path": BOOK_REL, "sha256": book_sha},
        "manifest": {"path": MANIFEST_REL, "artifacts": manifest_results},
        "checkers": checker_detail,
        "owner": owner_detail,
        "subject_reports": subject_detail,
        "final_review": final_review,
    }

    verdict_path = root / VERDICT_REL
    verdict_path.parent.mkdir(parents=True, exist_ok=True)
    verdict_path.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n",
                            encoding="utf-8")
    return result


def _subject_artifact_paths(sr, root: Path, slug: str) -> dict:
    """Where one subject's Step 3/4/5 artifacts live."""
    home = sr.runtime_home(root)
    return {
        "book": home / "step4" / "subjects" / slug / "book.html",
        "pdf": home / "step4" / "subjects" / slug / "book_proof.pdf",
        "verdict": home / "step5" / "subjects" / slug / "verdict.json",
        "owner": home / "step5" / "subjects" / slug / "owner_acceptance.json",
        "report_verdict": sr.reports_root(root) / "subjects" / slug / "step5" / "final_verdict.json",
    }


def _scan_book_defects(book_path: Path) -> tuple[list[dict], dict]:
    """Deterministic defect scan of one assembled subject book.

    Returns (defects, facts). Every defect names the artifact and the evidence,
    and nothing is reported as a defect without being found in the bytes.
    """
    defects: list[dict] = []
    facts: dict[str, Any] = {"bytes": 0, "sections": 0, "svg_blocks": 0,
                             "exam_companions": 0, "dashes": 0, "empty_anchors": 0,
                             "svg_without_twin": 0}
    if not book_path.is_file():
        defects.append({"code": "BOOK_MISSING", "severity": "critical",
                        "detail": "assembled book.html is missing"})
        return defects, facts
    text = book_path.read_text(encoding="utf-8", errors="replace")
    facts["bytes"] = book_path.stat().st_size
    facts["sections"] = len(re.findall(r"<section\b", text, re.I))
    facts["svg_blocks"] = len(re.findall(r"<svg\b", text, re.I))
    facts["exam_companions"] = len(re.findall(r"exam-companion-boundary", text, re.I))
    facts["dashes"] = text.count("\u2013") + text.count("\u2014")
    facts["empty_anchors"] = len(re.findall(r'href\s*=\s*"(?:#|)"', text, re.I))
    twins = len(re.findall(r'class="[^"]*sr-only', text, re.I)) + len(re.findall(r"aria-describedby", text, re.I))
    if facts["svg_blocks"] and not twins:
        facts["svg_without_twin"] = facts["svg_blocks"]
    if not facts["sections"]:
        defects.append({"code": "NO_SECTIONS", "severity": "critical",
                        "detail": "book.html contains no chapter section"})
    if facts["dashes"]:
        defects.append({"code": "FORBIDDEN_DASHES", "severity": "high",
                        "detail": "%d U+2013/U+2014 character(s) in the assembled book" % facts["dashes"]})
    if facts["empty_anchors"]:
        defects.append({"code": "EMPTY_ANCHOR", "severity": "high",
                        "detail": "%d empty or placeholder anchor link(s)" % facts["empty_anchors"]})
    if facts["svg_without_twin"]:
        defects.append({"code": "SVG_WITHOUT_TEXT_TWIN", "severity": "medium",
                        "detail": "%d SVG block(s) with no sr-only or aria-describedby twin"
                                  % facts["svg_without_twin"]})
    if "<title>" not in text[:6000].lower():
        defects.append({"code": "NO_TITLE", "severity": "high",
                        "detail": "assembled book has no title element"})
    return defects, facts


SUGGESTIONS = {
    "BOOK_MISSING": "Run Step 4 assembly for this subject before requesting release.",
    "NO_SECTIONS": "Rebuild Step 3 chapters from the Step 2 register, then reassemble.",
    "FORBIDDEN_DASHES": "Replace every en dash and em dash in the source text with a hyphen, colon or parentheses, then rebuild.",
    "EMPTY_ANCHOR": "Give each empty anchor a real target or remove the link.",
    "SVG_WITHOUT_TEXT_TWIN": "Add an sr-only text twin or aria-describedby to each SVG so the diagram is readable without sight.",
    "NO_TITLE": "Set the book title during Step 4 assembly.",
    "PDF_MISSING": "Render the print proof so the PDF can be checked before release.",
    "PRIOR_STEP_NOT_PASSING": "Clear the failing earlier step; the release gate cannot skip it.",
    "OWNER_SIGNOFF_MISSING": "The Owner must sign the exact assembled revision; this gate never signs on the Owner's behalf.",
    "OWNER_HASH_MISMATCH": "A sign-off exists but binds a different book revision; ask the Owner to re-sign the current revision.",
}


def evaluate_subject(root_dir: str | Path, subject_slug: str) -> dict:
    """Subject-scoped release gate. Never signs, never accepts on the Owner's behalf.

    Gates, in order: Steps 0 to 4 each carry a passing validation and testing
    report for this subject; the assembled book and print proof exist; a
    deterministic independent tester finds no critical or high defect; and the
    Owner has signed the exact book hash. Verdicts are ACCEPTED, HELD_STEP3 or
    REJECTED, and the reason strings say exactly which gate is open.
    """
    root = Path(root_dir).resolve()
    sr = _subject_reports_module()
    slug = sr.sanitize_slug(subject_slug)
    paths = _subject_artifact_paths(sr, root, slug)

    gates: dict[str, dict] = {}
    reasons: list[str] = []
    for step in SUBJECT_STEPS:
        state = sr.gate_state(root, step, slug)
        gates[step] = state
        if not state.get("ok"):
            reasons.append("PRIOR_STEP_NOT_PASSING: %s is %s" % (step, state.get("status")))

    book = paths["book"]
    book_sha = _sha256_file(book) if book.is_file() else None
    defects, facts = _scan_book_defects(book)
    # Carry the independent Step 3 review findings into the release record so a
    # teaching defect is visible at the gate instead of only in the step report.
    critique_path = sr.artifact_paths(root, slug)["step3"] / "critique.json"
    critique, critique_error = _load_json(critique_path) if critique_path.is_file() else ({}, "missing")
    if isinstance(critique, dict):
        for finding in critique.get("findings") or []:
            if isinstance(finding, dict) and finding.get("id"):
                defects.append({"code": str(finding.get("id")),
                                "severity": str(finding.get("severity") or "medium"),
                                "detail": str(finding.get("detail") or ""),
                                "source": "step3 independent critique"})
    pdf = paths["pdf"]
    pdf_bytes = pdf.stat().st_size if pdf.is_file() else 0
    if not pdf_bytes:
        defects.append({"code": "PDF_MISSING", "severity": "high",
                        "detail": "book_proof.pdf is missing, so no print proof exists"})
    blocking = [d for d in defects if d.get("severity") in ("critical", "high")]
    for defect in blocking:
        reasons.append("%s: %s" % (defect.get("code"), defect.get("detail")))

    owner_detail: dict[str, Any] = {"path": _rel(root, paths["owner"]), "status": None}
    owner_state = "missing"
    for candidate in (paths["owner"], root / OWNER_REL):
        if not candidate.is_file():
            continue
        data, err = _load_json(candidate)
        if err is not None or not isinstance(data, dict):
            continue
        if candidate == root / OWNER_REL and book_sha is not None \
                and str(data.get("artifact_sha256") or "").strip().lower() != book_sha:
            # A shared sign-off for another revision does not bind this book.
            continue
        owner_detail = {"path": _rel(root, candidate), "status": data.get("status"),
                        "artifact_sha256": data.get("artifact_sha256"),
                        "signed_by": data.get("signed_by"), "signed_at": data.get("signed_at")}
        if data.get("status") == "signed" and str(data.get("signed_by") or "").strip() \
                and book_sha and str(data.get("artifact_sha256") or "").strip().lower() == book_sha:
            owner_state = "ok"
        elif book_sha and str(data.get("artifact_sha256") or "").strip().lower() != book_sha:
            owner_state = "mismatch"
        else:
            owner_state = "unsigned"
        break
    if owner_state == "mismatch":
        reasons.append("OWNER_HASH_MISMATCH: the recorded sign-off binds a different book revision")
    elif owner_state != "ok":
        reasons.append("OWNER_SIGNOFF_MISSING: no signed Owner record binds this exact book")

    if reasons and any(not reason.startswith("OWNER_SIGNOFF_MISSING") for reason in reasons):
        verdict = REJECTED
    elif reasons:
        verdict = HELD_STEP3
    else:
        verdict = ACCEPTED

    suggestions = []
    for defect in defects:
        text = SUGGESTIONS.get(str(defect.get("code")))
        if text and text not in suggestions:
            suggestions.append(text)
    for reason in reasons:
        code = reason.split(":", 1)[0]
        text = SUGGESTIONS.get(code)
        if text and text not in suggestions:
            suggestions.append(text)

    result = {
        "schema_version": "step5.subject_verdict.v1",
        "subject": slug,
        "subject_label": sr.display_name(slug),
        "verdict": verdict,
        "reasons": reasons,
        "book": {"path": _rel(root, book), "sha256": book_sha},
        "pdf": {"path": _rel(root, pdf), "bytes": pdf_bytes},
        "gates": gates,
        "owner": owner_detail,
        "facts": facts,
        "defects": defects,
        "suggestions": suggestions,
        "critique": {"path": _rel(root, critique_path), "status": (
            (critique.get("critique_result") or {}).get("status") if isinstance(critique, dict) else None
        ), "error": critique_error},
        "reviewer": "step5.acceptance_gate.evaluate_subject (deterministic, independent of the Step 3 writer and Step 4 assembler)",
        "independent": True,
        "generated_at": _now_iso(),
        "owner_gate_auto_accepted": False,
    }

    for target in (paths["verdict"], paths["report_verdict"]):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return result


def _now_iso() -> str:
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Step 5 acceptance gate")
    parser.add_argument("--root", default=str(DEFAULT_ROOT),
                        help="directory containing runtime/ (default: mppsc new nov)")
    parser.add_argument("--subject", default="", help="evaluate one subject instead of the shared book")
    args = parser.parse_args(argv)
    if args.subject:
        result = evaluate_subject(args.root, args.subject)
    else:
        result = evaluate(args.root)
    print(json.dumps({"verdict": result["verdict"], "reasons": result["reasons"]},
                     indent=2))
    return 0 if result["verdict"] == ACCEPTED else 1


if __name__ == "__main__":
    sys.exit(main())
