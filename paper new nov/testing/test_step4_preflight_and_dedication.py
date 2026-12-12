"""Tests for the Step 4 print/SVG pre-flight validator and the dedication template.

Covers the four validator checks (zero-dash floor, SVG font floor, broken media
links, XSS/print safety) against temporary fixtures, and asserts the dedication
template is print-safe and structurally valid.

The forbidden dash characters are written as escapes so this file itself holds
zero U+2013 and zero U+2014.
"""

from __future__ import annotations

import importlib.util
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Set

import pytest

HERE = Path(__file__).resolve().parent
NOV = HERE.parent
REPO = NOV.parent

VALIDATOR_PATH = NOV / "step4" / "preflight_validator.py"
TEMPLATE_PATH = NOV / "step4" / "templates" / "dedication_page.html"

EN_DASH = "\u2013"
EM_DASH = "\u2014"

VOID_ELEMENTS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


def _load_validator():
    spec = importlib.util.spec_from_file_location("preflight_validator", VALIDATOR_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


validator = _load_validator()


def _write(root: Path, name: str, text: str) -> Path:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _checks(result: Dict) -> Set[str]:
    return {item["check"] for item in result["violations"]}


def _clean_html(body: str = "") -> str:
    """Well-formed HTML that satisfies every check, including print CSS."""
    return (
        "<!DOCTYPE html>\n"
        "<html lang=\"en\">\n"
        "<head>\n"
        "  <meta charset=\"utf-8\">\n"
        "  <title>Clean chapter</title>\n"
        "  <style>\n"
        "    @page { size: A4; margin: 18mm; }\n"
        "    body { color: #1C1B18; }\n"
        "  </style>\n"
        "</head>\n"
        "<body>\n"
        "  <main class=\"printable\">\n"
        f"{body}"
        "  </main>\n"
        "</body>\n"
        "</html>\n"
    )


class _StructureParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: List[str] = []
        self.counts: Dict[str, int] = {}
        self.errors: List[str] = []
        self.doctype = 0

    def handle_decl(self, decl: str) -> None:
        if decl.lower().startswith("doctype"):
            self.doctype += 1

    def handle_starttag(self, tag: str, attrs) -> None:
        self.counts[tag] = self.counts.get(tag, 0) + 1
        if tag not in VOID_ELEMENTS:
            self.stack.append(tag)

    def handle_startendtag(self, tag: str, attrs) -> None:
        self.counts[tag] = self.counts.get(tag, 0) + 1

    def handle_endtag(self, tag: str) -> None:
        if tag in VOID_ELEMENTS:
            return
        if not self.stack:
            self.errors.append("stray end tag </%s>" % tag)
            return
        if self.stack[-1] == tag:
            self.stack.pop()
        else:
            self.errors.append(
                "mismatched end tag: expected </%s> got </%s>" % (self.stack[-1], tag)
            )


@pytest.fixture()
def template_text() -> str:
    return TEMPLATE_PATH.read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# Validator: each check must fire
# ---------------------------------------------------------------------------


def test_validator_flags_en_dash(tmp_path: Path) -> None:
    body = "    <p>Chapter one" + EN_DASH + "part two</p>\n"
    _write(tmp_path, "chapter.html", _clean_html(body))

    result = validator.validate_root(tmp_path)

    assert result["status"] == "FAIL"
    assert validator.CHECK_ZERO_DASH in _checks(result)
    dash_hits = [v for v in result["violations"] if v["check"] == validator.CHECK_ZERO_DASH]
    assert dash_hits, "expected at least one zero-dash violation"
    assert dash_hits[0]["line"] > 0, "violation must carry a real line number"


def test_validator_flags_em_dash(tmp_path: Path) -> None:
    body = "    <p>Chapter one" + EM_DASH + "part two</p>\n"
    _write(tmp_path, "chapter.html", _clean_html(body))

    result = validator.validate_root(tmp_path)

    assert result["status"] == "FAIL"
    assert validator.CHECK_ZERO_DASH in _checks(result)


def test_validator_flags_svg_font_below_floor(tmp_path: Path) -> None:
    svg = (
        "    <svg viewBox=\"0 0 200 60\" xmlns=\"http://www.w3.org/2000/svg\">\n"
        "      <text x=\"10\" y=\"30\" font-size=\"10\">Too small</text>\n"
        "    </svg>\n"
    )
    _write(tmp_path, "chapter.html", _clean_html(svg))

    result = validator.validate_root(tmp_path)

    assert result["status"] == "FAIL"
    assert validator.CHECK_SVG_FONT in _checks(result)
    hits = [v for v in result["violations"] if v["check"] == validator.CHECK_SVG_FONT]
    assert hits[0]["line"] > 0


def test_validator_flags_standalone_svg_font_below_floor(tmp_path: Path) -> None:
    _write(tmp_path, "figure.svg", (
        "<svg viewBox=\"0 0 200 60\" xmlns=\"http://www.w3.org/2000/svg\">\n"
        "  <text x=\"10\" y=\"30\" font-size=\"9\">Too small</text>\n"
        "</svg>\n"
    ))
    _write(tmp_path, "chapter.html", _clean_html(""))

    result = validator.validate_root(tmp_path)

    assert result["status"] == "FAIL"
    assert validator.CHECK_SVG_FONT in _checks(result)


def test_validator_flags_broken_local_image(tmp_path: Path) -> None:
    body = "    <img src=\"assets/missing-plate.png\" alt=\"Missing\">\n"
    _write(tmp_path, "chapter.html", _clean_html(body))

    result = validator.validate_root(tmp_path)

    assert result["status"] == "FAIL"
    assert validator.CHECK_BROKEN_MEDIA in _checks(result)


def test_validator_allows_external_and_present_local_image(tmp_path: Path) -> None:
    _write(tmp_path, "assets/present.png", "not really a png but it resolves")
    body = (
        "    <img src=\"assets/present.png\" alt=\"Present\">\n"
        "    <img src=\"https://example.com/remote.png\" alt=\"Remote\">\n"
    )
    _write(tmp_path, "chapter.html", _clean_html(body))

    result = validator.validate_root(tmp_path)

    assert validator.CHECK_BROKEN_MEDIA not in _checks(result)


def test_validator_flags_script_injection(tmp_path: Path) -> None:
    body = "    <script>alert('xss')</script>\n"
    _write(tmp_path, "chapter.html", _clean_html(body))

    result = validator.validate_root(tmp_path)

    assert result["status"] == "FAIL"
    assert validator.CHECK_XSS_PRINT in _checks(result)


def test_validator_flags_inline_event_handler(tmp_path: Path) -> None:
    body = "    <img src=\"assets/present.png\" alt=\"x\" onerror=\"alert(1)\">\n"
    _write(tmp_path, "assets/present.png", "resolves")
    _write(tmp_path, "chapter.html", _clean_html(body))

    result = validator.validate_root(tmp_path)

    assert result["status"] == "FAIL"
    assert validator.CHECK_XSS_PRINT in _checks(result)


def test_validator_flags_javascript_url(tmp_path: Path) -> None:
    body = "    <a href=\"javascript:alert(1)\">Click</a>\n"
    _write(tmp_path, "chapter.html", _clean_html(body))

    result = validator.validate_root(tmp_path)

    assert result["status"] == "FAIL"
    assert validator.CHECK_XSS_PRINT in _checks(result)


# ---------------------------------------------------------------------------
# Validator: clean fixture and contract
# ---------------------------------------------------------------------------


def test_validator_passes_clean_fixture(tmp_path: Path) -> None:
    body = (
        "    <h1>Chapter one</h1>\n"
        "    <p>Plain ASCII prose with a hyphen - not a dash.</p>\n"
        "    <svg viewBox=\"0 0 200 60\" xmlns=\"http://www.w3.org/2000/svg\">\n"
        "      <text x=\"10\" y=\"30\" font-size=\"14\">Large enough</text>\n"
        "    </svg>\n"
    )
    _write(tmp_path, "chapter.html", _clean_html(body))

    result = validator.validate_root(tmp_path)

    assert result["violations"] == [], "clean fixture must produce no violations: %r" % result
    assert result["status"] == "PASS"
    assert result["checks_total"] == 4
    assert result["checks_passed"] == 4


def test_validator_result_contract_keys(tmp_path: Path) -> None:
    _write(tmp_path, "chapter.html", _clean_html(""))

    result = validator.validate_root(tmp_path)

    assert set(result.keys()) == {"status", "checks_passed", "checks_total", "violations"}
    assert result["status"] in {"PASS", "FAIL"}
    assert isinstance(result["checks_passed"], int)
    assert isinstance(result["checks_total"], int)
    assert isinstance(result["violations"], list)


def test_validator_violation_shape(tmp_path: Path) -> None:
    body = "    <p>Bad" + EN_DASH + "dash</p>\n"
    _write(tmp_path, "chapter.html", _clean_html(body))

    result = validator.validate_root(tmp_path)

    assert result["violations"], "expected a violation"
    for violation in result["violations"]:
        assert set(violation.keys()) == {"check", "file", "line", "detail"}
        assert isinstance(violation["line"], int)


def test_validator_is_deterministic(tmp_path: Path) -> None:
    body = "    <p>Bad" + EN_DASH + "dash</p>\n    <script>x</script>\n"
    _write(tmp_path, "chapter.html", _clean_html(body))

    first = validator.validate_root(tmp_path)
    second = validator.validate_root(tmp_path)

    assert first == second, "repeated runs must produce identical results"


def test_validator_reports_missing_root_without_crashing(tmp_path: Path) -> None:
    missing = tmp_path / "does-not-exist"

    result = validator.validate_root(missing)

    assert result["status"] == "FAIL"
    assert result["checks_total"] == 4
    assert result["violations"], "a missing root must be reported, not silently passed"


def test_validator_reports_empty_root_without_crashing(tmp_path: Path) -> None:
    result = validator.validate_root(tmp_path)

    assert result["status"] == "FAIL"
    assert result["violations"], "an empty root must be reported, not silently passed"


def test_validator_source_has_zero_forbidden_dashes() -> None:
    source = VALIDATOR_PATH.read_text(encoding="utf-8")
    assert EN_DASH not in source, "validator source must contain no U+2013"
    assert EM_DASH not in source, "validator source must contain no U+2014"


# ---------------------------------------------------------------------------
# Dedication template
# ---------------------------------------------------------------------------


def test_template_exists(template_text: str) -> None:
    assert template_text.strip(), "dedication template must not be empty"


def test_template_references_crest_asset(template_text: str) -> None:
    assert "sinha_c2_white.svg" in template_text, "template must reference the crest asset"


def test_template_asset_path_resolves(template_text: str) -> None:
    import re

    match = re.search(r'src="([^"]*sinha_c2_white\.svg)"', template_text)
    assert match, "template must reference the crest via a src attribute"
    resolved = (TEMPLATE_PATH.parent / match.group(1)).resolve()
    assert resolved.is_file(), "crest reference must resolve on disk, got %s" % resolved
    assert REPO in resolved.parents, "crest must resolve inside the repository"


def test_template_has_author_credit(template_text: str) -> None:
    assert "Akshat Sinha" in template_text, "template must credit the author"


def test_template_has_imprint_and_isbn_placeholders(template_text: str) -> None:
    assert "[Sinha Group Publishing Imprint - Legal Entity Name]" in template_text
    assert "[ISBN Placeholder]" in template_text


def test_template_has_zero_forbidden_dashes(template_text: str) -> None:
    assert EN_DASH not in template_text, "template must contain no U+2013"
    assert EM_DASH not in template_text, "template must contain no U+2014"


def test_template_has_zero_script_tags(template_text: str) -> None:
    lowered = template_text.lower()
    assert "<script" not in lowered, "template must contain no script tags"
    assert "onload=" not in lowered, "template must contain no onload handler"
    assert "onerror=" not in lowered, "template must contain no onerror handler"
    assert "javascript:" not in lowered, "template must contain no javascript: URL"


def test_template_is_structurally_valid_html(template_text: str) -> None:
    parser = _StructureParser()
    parser.feed(template_text)

    assert parser.doctype == 1, "template must declare exactly one doctype"
    assert parser.counts.get("html") == 1, "template must have exactly one html element"
    assert parser.counts.get("head") == 1, "template must have exactly one head element"
    assert parser.counts.get("body") == 1, "template must have exactly one body element"
    assert parser.counts.get("title", 0) >= 1, "template must have a title"
    assert parser.stack == [], "template has unclosed tags: %r" % parser.stack
    assert parser.errors == [], "template has structural errors: %r" % parser.errors


def test_template_has_print_css(template_text: str) -> None:
    assert "@page" in template_text, "template must define @page print CSS"
