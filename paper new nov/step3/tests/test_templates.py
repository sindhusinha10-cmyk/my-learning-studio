"""Tests for step3 templates existence and basic structure."""
from pathlib import Path

TEMPLATE_DIR = Path(__file__).resolve().parents[1] / "templates"


def test_fact_burster_exists():
    p = TEMPLATE_DIR / "fact_burster.html"
    assert p.exists()
    s = p.read_text(encoding="utf-8")
    assert "fact-burster" in s


def test_timeline_exists():
    p = TEMPLATE_DIR / "timeline.html"
    assert p.exists()
    s = p.read_text(encoding="utf-8")
    assert "timeline-svg" in s


def test_comic_callout_exists():
    p = TEMPLATE_DIR / "comic_callout.html"
    assert p.exists()
    s = p.read_text(encoding="utf-8")
    assert "comic" in s.lower() or "callout" in s.lower()


def test_infographic_exists():
    p = TEMPLATE_DIR / "infographic.html"
    assert p.exists()
    s = p.read_text(encoding="utf-8")
    assert "infographic" in s


def test_history_connect_exists():
    p = TEMPLATE_DIR / "history_connect.html"
    assert p.exists()
    s = p.read_text(encoding="utf-8")
    assert "History Connect" in s or "history-connect" in s


def test_explanation_assets_page_exists():
    p = TEMPLATE_DIR / "explanation_assets.html"
    assert p.exists()
    s = p.read_text(encoding="utf-8")
    assert "Step 3 Explanation Assets" in s
    assert "Madhya Pradesh History Connect" in s
    assert "timeline" in s


def test_svg_templates_exist_and_accessible():
    svg_dir = TEMPLATE_DIR / "svg"
    assert svg_dir.exists()
    expected = [
        "timeline.svg",
        "infographic.svg",
        "fact_burster.svg",
        "comic_callout.svg",
        "history_connect_mp.svg",
    ]
    for name in expected:
        p = svg_dir / name
        assert p.exists(), f"missing {name}"
        s = p.read_text(encoding="utf-8")
        assert "<svg" in s
        assert "<title" in s, f"{name} missing <title>"
        assert "<desc" in s, f"{name} missing <desc>"
        assert "aria-label" in s or "aria-labelledby" in s, f"{name} missing aria label"


def test_templates_have_no_em_or_en_dash():
    for p in TEMPLATE_DIR.rglob("*"):
        if p.is_file() and p.suffix in {".html", ".svg"}:
            s = p.read_text(encoding="utf-8")
            assert "\u2013" not in s, f"en dash in {p}"
            assert "\u2014" not in s, f"em dash in {p}"
