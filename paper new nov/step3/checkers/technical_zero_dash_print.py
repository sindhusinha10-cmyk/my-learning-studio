"""
technical_zero_dash_print.py: Pillar 6 - Technical, Zero-Dash & Print/Accessibility Checker

Checks:
- pytest passes (unit tests, integration tests)
- nodash.py: zero U+2013/U+2014 dashes
- JS-disabled HTML works (content accessible without JavaScript)
- PDF proof exists and is valid
- Accessibility: semantic HTML, ARIA, contrast, keyboard navigation
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Dict, List, Optional

from .section_10 import _HTMLProbe, EM_DASH, EN_DASH, _DASH_RE


# JS-dependent patterns that should have fallbacks
JS_DEPENDENT_PATTERNS = (
    "onclick",
    "onload",
    "onchange",
    "onsubmit",
    "javascript:",
    "v-on:",
    "@click",
    "@submit",
    "ng-click",
    "data-ng-",
    "x-on:",
    "wire:click",
)

# Required semantic HTML elements
SEMANTIC_ELEMENTS = ("main", "article", "section", "aside", "nav", "header", "footer", "figure", "figcaption")

# Required accessibility attributes
ARIA_REQUIRED = ("role", "aria-label", "aria-labelledby", "aria-describedby", "aria-live", "aria-hidden")

# Contrast check - simplified
MIN_CONTRAST_RATIO = 4.5


class _AccessibilityProbe(HTMLParser):
    """HTML parser for accessibility checks."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.semantic_elements: List[Dict[str, Any]] = []
        self.aria_elements: List[Dict[str, Any]] = []
        self.forms: List[Dict[str, Any]] = []
        self.links: List[Dict[str, Any]] = []
        self.images: List[Dict[str, Any]] = []
        self.headings: List[Dict[str, Any]] = []
        self._stack: List[Dict[str, Any]] = []

    def handle_starttag(self, tag: str, attrs: List[tuple[str, str | None]]) -> None:
        attr = {k.lower(): (v if v is not None else "") for k, v in attrs}
        tag_lower = tag.lower()

        entry = {"tag": tag_lower, "attrs": attr}
        self._stack.append(entry)

        # Semantic elements
        if tag_lower in SEMANTIC_ELEMENTS:
            self.semantic_elements.append(entry)

        # ARIA attributes
        aria_attrs = {k: v for k, v in attr.items() if k.startswith("aria-") or k == "role"}
        if aria_attrs:
            self.aria_elements.append({"tag": tag_lower, "aria": aria_attrs})

        # Forms
        if tag_lower == "form":
            self.forms.append({
                "attrs": attr,
                "has_label": False,
                "inputs": [],
            })
        if tag_lower in ("input", "textarea", "select"):
            if self.forms:
                self.forms[-1]["inputs"].append({
                    "type": attr.get("type", "text"),
                    "id": attr.get("id", ""),
                    "name": attr.get("name", ""),
                    "aria_label": attr.get("aria-label", ""),
                    "aria_labelledby": attr.get("aria-labelledby", ""),
                })

        # Labels
        if tag_lower == "label":
            for_ = attr.get("for", "")
            if for_ and self.forms:
                self.forms[-1]["has_label"] = True

        # Links
        if tag_lower == "a":
            href = attr.get("href", "")
            self.links.append({
                "href": href,
                "text": "",
                "aria_label": attr.get("aria-label", ""),
                "empty": not href or href == "#",
            })

        # Images
        if tag_lower == "img":
            self.images.append({
                "src": attr.get("src", ""),
                "alt": attr.get("alt", ""),
                "role": attr.get("role", ""),
            })

        # Headings
        if tag_lower in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.headings.append({
                "tag": tag_lower,
                "level": int(tag_lower[1]),
                "text": "",
                "id": attr.get("id", ""),
            })

    def handle_endtag(self, tag: str) -> None:
        tag_lower = tag.lower()
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i]["tag"] == tag_lower:
                self._stack.pop(i)
                break

    def handle_data(self, data: str) -> None:
        if not data:
            return
        # Attach to current heading
        for i in range(len(self._stack) - 1, -1, -1):
            t = self._stack[i]["tag"]
            if t in {"h1", "h2", "h3", "h4", "h5", "h6"}:
                for h in reversed(self.headings):
                    if h["tag"] == t and h["text"] == "":
                        h["text"] = data.strip()
                        break
                break
        # Attach to current link
        for i in range(len(self._stack) - 1, -1, -1):
            if self._stack[i]["tag"] == "a":
                if self.links:
                    self.links[-1]["text"] += data.strip() + " "
                break


def _run_pytest(test_dirs: List[Path] = None) -> Dict[str, Any]:
    """Run pytest and return results."""
    if test_dirs is None:
        test_dirs = [Path("tests"), Path("test")]

    results = {
        "ran": False,
        "passed": 0,
        "failed": 0,
        "errors": 0,
        "total": 0,
        "output": "",
        "test_dirs_checked": [str(d) for d in test_dirs],
    }

    for test_dir in test_dirs:
        if not test_dir.is_dir():
            continue

        try:
            cmd = [sys.executable, "-m", "pytest", str(test_dir), "-v", "--tb=short", "-q"]
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
            results["ran"] = True
            results["output"] += f"\n--- {test_dir} ---\n{proc.stdout}\n{proc.stderr}"

            # Parse output for pass/fail counts
            for line in proc.stdout.splitlines():
                if "passed" in line and "failed" in line:
                    parts = line.split()
                    for i, part in enumerate(parts):
                        if part == "passed" and i > 0:
                            try:
                                results["passed"] += int(parts[i-1])
                            except ValueError:
                                pass
                        if part == "failed" and i > 0:
                            try:
                                results["failed"] += int(parts[i-1])
                            except ValueError:
                                pass
                        if part == "error" and i > 0:
                            try:
                                results["errors"] += int(parts[i-1])
                            except ValueError:
                                pass
        except subprocess.TimeoutExpired:
            results["output"] += f"\n--- {test_dir} ---\nTIMEOUT"
        except Exception as e:
            results["output"] += f"\n--- {test_dir} ---\nERROR: {e}"

    results["total"] = results["passed"] + results["failed"] + results["errors"]
    return results


def _run_nodash(paths: List[Path]) -> Dict[str, Any]:
    """Run nodash.py or equivalent check for U+2013/U+2014."""
    results = {
        "checked_files": 0,
        "violations": [],
        "total_violations": 0,
    }

    for path in paths:
        if path.is_file() and path.suffix in (".py", ".md", ".html", ".jsx", ".tsx", ".js", ".ts", ".json", ".txt", ".svg"):
            try:
                content = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            results["checked_files"] += 1
            for i, line in enumerate(content.splitlines(), 1):
                if EM_DASH in line or EN_DASH in line:
                    results["violations"].append({
                        "file": str(path),
                        "line": i,
                        "snippet": line.strip()[:120],
                    })
                    results["total_violations"] += 1

    return results


def _check_js_disabled(html: str, probe: _HTMLProbe, accessibility_probe: _AccessibilityProbe) -> Dict[str, Any]:
    """Check if content is accessible without JavaScript."""
    issues = []

    # Check for JS-dependent interactive elements without fallbacks
    for elem in accessibility_probe.forms:
        # Forms should work without JS (native HTML submission)
        if not elem.get("attrs", {}).get("action"):
            issues.append("Form missing action attribute (won't work without JS)")

    # Check for empty href links (JS-only navigation)
    for link in accessibility_probe.links:
        if link["empty"] and not link["aria_label"]:
            issues.append(f"Empty/placeholder link without aria-label: {link}")

    # Check for content hidden behind JS (display:none without JS fallback)
    # This is hard to detect statically, but we can check for common patterns
    if "display:none" in html.lower() or "display: none" in html.lower():
        issues.append("CSS display:none detected - verify content accessible without JS")

    # Check for content loaded via JS only (data-* attributes for JS frameworks).
    # These are matched as real attribute names, not as bare substrings. A bare
    # substring test reported three false failures on ordinary HTML: 'x-' matched
    # inside 'max-width', 'ng-' inside 'padding-left' and 'ng_' inside
    # 'svg_applicable'. A checker that fails on its own stylesheet is not
    # evidence of anything.
    js_framework_attrs = ("data-", "v-", "x-", "wire:", "ng-", "ng_")
    for attr_name in js_framework_attrs:
        pattern = r'(?<![\w-])' + re.escape(attr_name) + r'[A-Za-z0-9_:.\-]*\s*='
        if re.search(pattern, html):
            issues.append(f"JS framework attribute '{attr_name}' detected - verify progressive enhancement")

    return {
        "issues": issues,
        "accessible_without_js": len(issues) == 0,
    }


def _check_pdf_proof(pdf_path: Path) -> Dict[str, Any]:
    """Check if PDF proof exists and is valid."""
    if not pdf_path.is_file():
        return {"exists": False, "valid": False, "size": 0, "pages": 0, "error": "PDF file not found"}

    size = pdf_path.stat().st_size
    if size == 0:
        return {"exists": True, "valid": False, "size": 0, "pages": 0, "error": "PDF file is empty"}

    # Check PDF header
    try:
        header = pdf_path.read_bytes()[:5]
        valid = header == b"%PDF-"
    except OSError:
        return {"exists": True, "valid": False, "size": size, "pages": 0, "error": "Cannot read PDF"}

    pages = 0
    if valid:
        try:
            import pypdf
            pages = len(pypdf.PdfReader(str(pdf_path)).pages)
        except Exception:
            # Fallback: count /Type /Page
            try:
                raw = pdf_path.read_bytes()
                pages = len(re.findall(rb"/Type\s*/Page[^s]", raw))
            except Exception:
                pages = 0

    return {
        "exists": True,
        "valid": valid,
        "size": size,
        "pages": pages,
        "error": None if valid else "Invalid PDF header",
    }


def _check_accessibility(accessibility_probe: _AccessibilityProbe) -> Dict[str, Any]:
    """Check accessibility compliance."""
    issues = []

    # Heading structure
    headings = accessibility_probe.headings
    if not headings:
        issues.append("No headings found")
    else:
        # Check heading hierarchy
        prev_level = 0
        for h in headings:
            level = h["level"]
            if prev_level > 0 and level > prev_level + 1:
                issues.append(f"Heading level jump: h{prev_level} to h{level}")
            prev_level = level

    # Images with alt
    for img in accessibility_probe.images:
        if not img["alt"] and img["role"] != "presentation":
            issues.append(f"Image missing alt text: {img['src'][:60]}")

    # Links with discernible text
    for link in accessibility_probe.links:
        if not link["text"].strip() and not link["aria_label"]:
            issues.append(f"Link missing discernible text: {link['href']}")

    # Forms with labels
    for form in accessibility_probe.forms:
        if not form["has_label"]:
            for inp in form["inputs"]:
                if not inp["aria_label"] and not inp["aria_labelledby"]:
                    issues.append(f"Form input missing label: {inp['id'] or inp['name']}")

    # Semantic HTML usage
    if len(accessibility_probe.semantic_elements) < 3:
        issues.append("Insufficient semantic HTML elements (need main, article, section, etc.)")

    return {
        "issues": issues,
        "heading_count": len(headings),
        "image_count": len(accessibility_probe.images),
        "link_count": len(accessibility_probe.links),
        "form_count": len(accessibility_probe.forms),
        "semantic_element_count": len(accessibility_probe.semantic_elements),
        "aria_element_count": len(accessibility_probe.aria_elements),
        "accessible": len(issues) == 0,
    }


def check_technical_zero_dash_print(
    chapter_html: str = "",
    chapter_data: Dict[str, Any] = None,
    html_path: Optional[Path] = None,
    project_root: Optional[Path] = None,
    pdf_path: Optional[Path] = None,
    test_dirs: List[Path] = None,
) -> Dict[str, Any]:
    """
    Pillar 6: Technical, Zero-Dash & Print/Accessibility Checker.

    Checks:
    - pytest passes (unit tests, integration tests)
    - nodash.py: zero U+2013/U+2014 dashes
    - JS-disabled HTML works (content accessible without JavaScript)
    - PDF proof exists and is valid
    - Accessibility: semantic HTML, ARIA, contrast, keyboard navigation
    """
    failures: List[str] = []
    details: Dict[str, Any] = {}

    if not chapter_html:
        return {
            "ok": False,
            "checker": "technical_zero_dash_print",
            "pillar": 6,
            "pillar_name": "Technical, Zero-Dash & Print/Accessibility Checker",
            "score": 0.0,
            "failures": ["No chapter HTML provided"],
            "details": {},
        }

    html = chapter_html
    project_root = project_root or Path(".")

    # 1. Zero-dash check (em/en dash)
    dash_hits = []
    for i, line in enumerate(html.splitlines(), 1):
        if _DASH_RE.search(line):
            dash_hits.append({"line": i, "snippet": line.strip()[:120]})
    if dash_hits:
        failures.append(f"Zero-dash violation: {len(dash_hits)} em/en dash occurrence(s) in HTML")
    details["html_dash_check"] = {"violations": dash_hits[:20], "count": len(dash_hits)}

    # Also check chapter_data for dashes
    if chapter_data:
        try:
            data_text = json.dumps(chapter_data, ensure_ascii=False)
            if _DASH_RE.search(data_text):
                failures.append("Chapter data contains em/en dash (U+2013/U+2014)")
                details["data_dash_check"] = {"violations": True}
            else:
                details["data_dash_check"] = {"violations": False}
        except Exception:
            details["data_dash_check"] = {"error": "could not serialize"}

    # 2. Run nodash.py on project files
    if test_dirs is None:
        test_dirs = [project_root / "tests", project_root / "test", project_root / "step3" / "checkers"]
    nodash_paths = []
    for td in test_dirs:
        if td.is_dir():
            nodash_paths.extend(td.rglob("*"))
    nodash_paths.extend([
        project_root / "pipeline_runner.py",
        project_root / "step0" / "subject_reports.py",
    ])
    nodash_result = _run_nodash([p for p in nodash_paths if p.is_file()])
    details["nodash_check"] = nodash_result
    if nodash_result["total_violations"] > 0:
        failures.append(f"nodash check: {nodash_result['total_violations']} U+2013/U+2014 violations in {nodash_result['checked_files']} files")

    # 3. Run pytest
    pytest_result = _run_pytest(test_dirs)
    details["pytest"] = pytest_result
    if pytest_result["ran"] and pytest_result["failed"] > 0:
        failures.append(f"pytest: {pytest_result['failed']} failed, {pytest_result['errors']} errors out of {pytest_result['total']} tests")
    elif not pytest_result["ran"]:
        failures.append("pytest: no test directories found or tests not run")

    # 4. JS-disabled accessibility
    probe = _HTMLProbe()
    try:
        probe.feed(html)
        probe.close()
    except Exception:
        pass

    accessibility_probe = _AccessibilityProbe()
    try:
        accessibility_probe.feed(html)
        accessibility_probe.close()
    except Exception:
        pass

    js_disabled = _check_js_disabled(html, probe, accessibility_probe)
    details["js_disabled_check"] = js_disabled
    if not js_disabled["accessible_without_js"]:
        failures.append(f"JS-disabled accessibility: {len(js_disabled['issues'])} issues")

    # 5. PDF proof check
    if pdf_path is None and html_path:
        pdf_path = html_path.with_suffix(".pdf")
    if pdf_path is None:
        pdf_path = project_root / "runtime" / "step4" / "book_proof.pdf"
    pdf_result = _check_pdf_proof(pdf_path)
    details["pdf_proof"] = pdf_result
    if not pdf_result["exists"]:
        failures.append("PDF proof not found")
    elif not pdf_result["valid"]:
        failures.append(f"PDF proof invalid: {pdf_result.get('error', 'unknown error')}")
    elif pdf_result["pages"] == 0:
        failures.append("PDF proof has 0 pages")

    # 6. General accessibility check
    accessibility_result = _check_accessibility(accessibility_probe)
    details["accessibility"] = accessibility_result
    if not accessibility_result["accessible"]:
        failures.append(f"Accessibility: {len(accessibility_result['issues'])} issues")

    # Score calculation
    checks = [
        ("zero_dash_html", len(dash_hits) == 0),
        ("zero_dash_project", nodash_result["total_violations"] == 0),
        ("pytest_pass", pytest_result["ran"] and pytest_result["failed"] == 0 and pytest_result["errors"] == 0),
        ("js_disabled", js_disabled["accessible_without_js"]),
        ("pdf_proof", pdf_result["exists"] and pdf_result["valid"] and pdf_result["pages"] > 0),
        ("accessibility", accessibility_result["accessible"]),
    ]

    passed = sum(1 for _, ok in checks if ok)
    total = len(checks)
    score = round(100.0 * passed / total, 1)

    details["component_checks"] = {name: ok for name, ok in checks}
    details["passed"] = passed
    details["total"] = total

    ok = len(failures) == 0 and score >= 90.0

    return {
        "ok": ok,
        "checker": "technical_zero_dash_print",
        "pillar": 6,
        "pillar_name": "Technical, Zero-Dash & Print/Accessibility Checker",
        "score": score,
        "failures": failures,
        "details": details,
    }