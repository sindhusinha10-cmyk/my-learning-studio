"""Tests for step3 checkers."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from checkers import missing_facts
from checkers import current_facts
from checkers import mp_coverage
from checkers import image_provenance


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
