"""Tests for step3 checkers."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from checkers import missing_facts
from checkers import current_facts
from checkers import mp_coverage
from checkers import image_provenance
from checkers.run_all import run_all_checkers


def test_check_missing_facts_basic():
    data = {"chapter_id": "ch1", "title": "Test", "sections": [{"type": "text", "content": "hello"}]}
    report = missing_facts.check_missing_facts(data)
    assert "ok" in report
    assert isinstance(report["missing"], list)


def test_check_missing_facts_missing_fields():
    data = {"title": "Test"}  # missing chapter_id
    report = missing_facts.check_missing_facts(data)
    assert "chapter_id" in report["missing"]


def test_check_current_facts_with_as_of():
    texts = ["The population as of 2020 was 1000."]
    report = current_facts.check_current_facts(texts)
    assert report["ok"] is True


def test_check_current_facts_missing_as_of():
    texts = ["The population is currently 1000."]
    report = current_facts.check_current_facts(texts)
    assert report["ok"] is False
    assert len(report["flagged"]) > 0


def test_check_mp_coverage_with_mp_text():
    text = "Madhya Pradesh has a rich history."
    report = mp_coverage.check_mp_coverage(text)
    assert report["ok"] is True
    assert "madhya pradesh" in report["found"]


def test_check_mp_coverage_no_mp():
    text = "Delhi has a rich history."
    report = mp_coverage.check_mp_coverage(text)
    assert report["ok"] is False


def test_check_image_provenance_ok():
    specs = [{"source": "Wikimedia", "alt_text": "Map of India", "factual_fit": "yes"}]
    report = image_provenance.check_image_provenance(specs)
    assert report["ok"] is True


def test_check_image_provenance_missing_source():
    specs = [{"source": "", "alt_text": "Map", "factual_fit": "yes"}]
    report = image_provenance.check_image_provenance(specs)
    assert report["ok"] is False
    assert any(v["reason"] == "missing source rights" for v in report["violations"])


def test_check_image_provenance_generic_alt():
    specs = [{"source": "Somewhere", "alt_text": "image", "factual_fit": "yes"}]
    report = image_provenance.check_image_provenance(specs)
    assert report["ok"] is False
    assert any(v["reason"] == "generic alt_text (not text-equivalent)" for v in report["violations"])


def test_run_all_checkers_extracts_fact_texts_and_images(tmp_path):
    data = {
        "chapter_id": "ch_mp",
        "title": "Madhya Pradesh Monuments",
        "sections": [
            {"type": "text", "content": "Sanchi stupa in Madhya Pradesh was built as of 2024 preservation."},
            {"type": "image", "src": "https://example.org/sanchi.png", "source": "ASI", "alt_text": "Stone gateway at Sanchi", "factual_fit": "yes"},
        ],
    }
    html = "<article><h1>Madhya Pradesh Monuments</h1></article><section class='exam-companion-boundary'>Notes</section>"
    res = run_all_checkers(chapter_data=data, chapter_html=html, runtime_dir=tmp_path)
    by_name = {c["name"]: c for c in res["checkers"]}
    assert by_name["current_facts"]["ok"] is True
    assert by_name["image_provenance"]["ok"] is True
    assert by_name["mp_coverage"]["ok"] is True
    assert by_name["missing_facts"]["ok"] is True
    assert (tmp_path / "step3" / "checker_results.json").is_file()


def test_run_all_checkers_catches_invalid_image_section():
    data = {
        "chapter_id": "ch_img_bad",
        "title": "Madhya Pradesh",
        "sections": [
            {"type": "image", "src": "data:image/png;base64,abc", "source": "", "alt_text": "image", "factual_fit": "yes"},
        ],
    }
    res = run_all_checkers(chapter_data=data)
    by_name = {c["name"]: c for c in res["checkers"]}
    assert by_name["image_provenance"]["ok"] is False


if __name__ == "__main__":
    test_check_missing_facts_basic()
    test_check_missing_facts_missing_fields()
    test_check_current_facts_with_as_of()
    test_check_current_facts_missing_as_of()
    test_check_mp_coverage_with_mp_text()
    test_check_mp_coverage_no_mp()
    test_check_image_provenance_ok()
    test_check_image_provenance_missing_source()
    test_check_image_provenance_generic_alt()
    print("All checker tests passed!")
