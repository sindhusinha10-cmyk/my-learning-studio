"""Tests for step3 writer."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from writer import write_chapter, write_chapters, render_section


def _sample_data(title="Test Chapter"):
    return {
        "chapter_id": "ch1",
        "title": title,
        "sections": [
            {"type": "text", "content": "Hello world"},
            {"type": "fact_burster", "title": "Test fact", "content": "A fact", "source": "NCERT"},
        ],
    }


def _rich_scoring_data():
    return {
        "chapter_id": "rich",
        "title": "A chapter about photosynthesis",
        "sections": [
            {"type": "text", "content": "Photosynthesis is the process by which plants convert sunlight into chemical energy. It uses chlorophyll to capture light."},
            {"type": "fact_burster", "title": "Key Fact", "content": "Chlorophyll absorbs red and blue light most efficiently.", "source": "NCERT Biology", "date": "2024"},
            {"type": "timeline", "events": [
                {"label": "Discovery of chlorophyll", "date": "1817"},
                {"label": "First equation of photosynthesis", "date": "1845"},
                {"label": "Light-dependent reactions described", "date": "1930"},
            ]},
            {"type": "comic_callout", "title": "Check for understanding", "speaker": "Teacher", "text": "Can you explain how plants make food using sunlight? Why do leaves appear green?", "context": "End of section review"},
            {"type": "infographic", "title": "How Photosynthesis Works", "caption": "Three main stages: light absorption, electron transport, sugar production.", "svg_content": "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200'><rect x='20' y='20' width='160' height='160' fill='green'/><circle cx='100' cy='100' r='40' fill='yellow'/><text x='100' y='110' text-anchor='middle' fill='white' font-size='16'>Sun</text></svg>"},
            {"type": "history_connect", "title": "MP History Connect", "subject": "Madhya Pradesh", "mp_text": "The Narmada river valley has evidence of early agricultural settlements.", "source": "Local archive"},
            {"type": "svg", "title": "Diagram", "caption": "Chlorophyll structure diagram", "svg_content": "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200'><circle cx='100' cy='100' r='50' fill='blue'/><title>Chlorophyll structure</title><desc>A simplified chlorophyll molecule with a porphyrin ring and phytol tail.</desc></svg>"},
        ],
    }


def test_write_chapter_basic(tmp_path):
    data = _sample_data()
    out = write_chapter(data, out_dir=str(tmp_path))
    assert out
    files = [p.strip() for p in out.split(",") if p.strip()]
    assert len(files) == 1
    p = Path(files[0])
    assert p.exists()
    html = p.read_text(encoding="utf-8")
    assert "Test Chapter" in html
    assert "Hello world" in html
    assert "Test fact" in html


def test_write_chapter_timeline_and_comic(tmp_path):
    data = {
        "chapter_id": "ch2",
        "title": "Timeline test",
        "sections": [
            {"type": "timeline", "events": [{"label": "E1", "date": "1900"}]},
            {"type": "comic_callout", "speaker": "A", "text": "Hello", "context": "Dialogue"},
        ],
    }
    out = write_chapter(data, out_dir=str(tmp_path))
    assert out
    p = Path(tmp_path) / "ch2.html"
    content = p.read_text(encoding="utf-8")
    assert "E1" in content
    assert "Hello" in content
    assert "Dialogue" in content


def test_write_chapter_score_integration(tmp_path):
    """Score integration must produce a score panel and report."""
    data = _rich_scoring_data()
    out = write_chapter(data, out_dir=str(tmp_path))
    p = Path(out.split(",")[0].strip())
    html = p.read_text(encoding="utf-8")
    assert "Explanation quality report" in html
    assert "score-json" in html
    assert "score-report" in html
    import re, html as html_mod
    m = re.search(r'<pre class="score-json">(.*?)</pre>', html, re.DOTALL)
    assert m, "score-json pre not found"
    payload = html_mod.unescape(m.group(1).strip())
    parsed = json.loads(payload)
    assert isinstance(parsed, dict)
    expected_dims = {
        "conceptual_clarity", "causal_depth", "learner_question_coverage",
        "svg_accuracy", "image_captioning", "teaching_style",
    }
    assert expected_dims.issubset(set(parsed.keys())), f"Missing dims: {expected_dims - set(parsed.keys())}"
    assert "Explanation Quality Report" in html_mod.unescape(html) or "Conceptual clarity" in html_mod.unescape(html)


def test_write_chapter_all_asset_types(tmp_path):
    data = _rich_scoring_data()
    out = write_chapter(data, out_dir=str(tmp_path))
    html = Path(tmp_path / "rich.html").read_text(encoding="utf-8")
    assert "fact-burster" in html
    assert "timeline" in html
    assert "comic-callout" in html
    assert "infographic" in html
    assert "history-connect" in html
    assert "Narmada river valley" in html
    assert "Check for understanding" in html


def test_render_image_section_safe_and_blueprint():
    safe_img = render_section({
        "type": "image",
        "title": "Sanchi Torana",
        "src": "https://example.org/sanchi.png",
        "alt_text": "Northern gateway at Sanchi",
        "caption": "Built in 1st century BCE",
    })
    assert "<img" in safe_img
    assert "https://example.org/sanchi.png" in safe_img
    assert "Northern gateway at Sanchi" in safe_img

    unsafe_img = render_section({
        "type": "image",
        "title": "Blocked",
        "src": "javascript:alert(1)",
        "alt_text": "Blocked image",
    })
    assert "javascript:" not in unsafe_img
    assert "<img" not in unsafe_img


def test_write_chapter_preserves_exam_companion_boundary(tmp_path):
    data = {
        **_sample_data("With Companion"),
        "chapter_id": "ch_comp",
        "exam_companion": {"notes": ["Verify prelims facts."]},
    }
    out = write_chapter(data, out_dir=str(tmp_path))
    assert (tmp_path / "ch_comp.html").is_file()
    assert (tmp_path / "ch_comp.exam_companion.html").is_file()
    html = (tmp_path / "ch_comp.html").read_text(encoding="utf-8")
    # B-003: exam companion boundary lives strictly in the separate .exam_companion.html,
    # never inline in the teaching chapter HTML.
    assert "exam-companion-boundary" not in html
    assert "exam-companion" in (tmp_path / "ch_comp.exam_companion.html").read_text(encoding="utf-8")
    assert "score-panel" in html


def test_write_chapters_wrapper(tmp_path):
    data = {"chapters": [_sample_data("A"), {**_sample_data("B"), "chapter_id": "ch2"}]}
    paths = write_chapters(data, out_dir=str(tmp_path))
    assert len(paths) == 2
    assert all(Path(p).exists() for p in paths)


def test_write_chapter_from_json_file(tmp_path):
    src = tmp_path / "in.json"
    src.write_text(json.dumps(_sample_data("FromFile")), encoding="utf-8")
    out = write_chapter(str(src), out_dir=str(tmp_path / "out"))
    assert out
    assert Path(out.split(",")[0].strip()).exists()


def test_write_chapter_escapes_html(tmp_path):
    data = {
        "chapter_id": "xss",
        "title": "<script>alert(1)</script>",
        "sections": [{"type": "text", "content": "<img onerror=bad>"}],
    }
    out = write_chapter(data, out_dir=str(tmp_path))
    html = Path(out.split(",")[0].strip()).read_text(encoding="utf-8")
    assert "<script>alert(1)</script>" not in html
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html
    assert "<img onerror=bad>" not in html


def test_render_section_all_types():
    rich = _rich_scoring_data()
    for sec in rich["sections"]:
        rendered = render_section(sec)
        assert isinstance(rendered, str)
        assert len(rendered) > 0


def test_collect_text_and_svg():
    data = _rich_scoring_data()
    from writer import _collect_text as ct, _collect_svg as cs, _collect_image as ci
    text = ct(data)
    assert "Photosynthesis" in text
    svg = cs(data)
    assert svg is None or isinstance(svg, str)
    img = ci(data)
    assert img is None or isinstance(img, dict)


def test_no_em_or_en_dash_in_writer():
    from pathlib import Path
    p = Path(__file__).resolve().parents[1] / "writer.py"
    s = p.read_text(encoding="utf-8")
    assert "\u2013" not in s, "en dash in writer.py"
    assert "\u2014" not in s, "em dash in writer.py"
