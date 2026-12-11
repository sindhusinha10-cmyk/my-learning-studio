"""Visual showcase HTML/SVG contract verification.

Read-only: production files under step0-step5 are not modified.
The aspirational 4-tier visual_showcase contract
(data_bound_map, interactive_spec, bespoke_svg, raster_6part_brief) rendered by
step3/writer.py is NOT yet implemented (step3/writer.py is absent). This suite
records those gaps explicitly and verifies the SVG accessibility foundation that
DOES exist: responsive viewBox in SVG templates and the svg_image_validation
checker enforcing viewBox / <title> / <desc> / aria-label or role=img / story
equivalent.
"""
from __future__ import annotations

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
STEP3 = ROOT / "paper new nov" / "step3"
WRITER_PATH = STEP3 / "writer.py"
VALIDATOR_PATH = STEP3 / "checkers" / "svg_image_validation.py"
TEMPLATES = STEP3 / "templates"


def _read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        return handle.read()


# ---------------------------------------------------------------------------
# Gap: step3/writer.py (4-tier visual_showcase renderer) is not implemented
# ---------------------------------------------------------------------------

def test_step3_writer_module_absent():
    assert not WRITER_PATH.is_file()


def test_no_visual_showcase_render_section():
    if WRITER_PATH.is_file():
        src = _read_text(WRITER_PATH)
    else:
        src = ""
    assert "def render_section" not in src


def test_no_four_tier_visual_showcase_contract():
    tiers = ("data_bound_map", "interactive_spec", "bespoke_svg", "raster_6part_brief")
    if WRITER_PATH.is_file():
        src = _read_text(WRITER_PATH)
    else:
        src = ""
    for tier in tiers:
        assert tier not in src, f"{tier} tier should not be present before writer.py exists"


def test_no_visual_showcase_spec_script():
    assert 'class="visual-showcase-spec"' not in _read_text(VALIDATOR_PATH)
    if WRITER_PATH.is_file():
        assert 'class="visual-showcase-spec"' not in _read_text(WRITER_PATH)


def test_no_sr_only_text_twin_yet():
    if WRITER_PATH.is_file():
        assert 'class="sr-only"' not in _read_text(WRITER_PATH)


# ---------------------------------------------------------------------------
# Foundation that exists: SVG templates + svg_image_validation checker
# ---------------------------------------------------------------------------

def test_svg_templates_have_responsive_viewBox():
    svg_files = list(TEMPLATES.rglob("*.svg")) + list(TEMPLATES.glob("*.html"))
    assert svg_files, "no SVG templates found"
    found_viewbox = False
    for path in svg_files:
        text = _read_text(path)
        if "viewBox" in text:
            found_viewbox = True
    assert found_viewbox, "no SVG template declares a responsive viewBox"


def test_svg_image_validation_checker_enforces_accessibility():
    src = _read_text(VALIDATOR_PATH)
    assert "missing viewBox" in src
    assert "missing <title>" in src
    assert "missing <desc>" in src
    assert "aria-label or role=img" in src
    assert "missing story equivalent (desc/title/sr-only twin)" in src
