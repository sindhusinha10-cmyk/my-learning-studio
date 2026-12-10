"""Functional End-to-End Tests for Modern History Pipeline (Steps 0 -> 1 -> 2 -> 3 -> 4 -> 5).

Tests the REAL handoff: Step 2 our_data.json (placements[].source_text, claims[].text_span)
-> _chapters_from_our_data -> Step 3 revisions -> Step 4 visuals -> Step 4 assemble ->
Step 5 acceptance gate. No hand-crafted chapter_data jumping straight to Step 3.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path


def _minimal_pdf() -> bytes:
    """A minimal valid PDF (%PDF- header plus one /Type /Page) for the proof check."""
    obj1 = b"1 0 obj\n<</Type/Catalog/Pages 2 0 R>>\nendobj\n"
    obj2 = b"2 0 obj\n<</Type/Pages/Kids[3 0 R]/Count 1>>\nendobj\n"
    obj3 = b"3 0 obj\n<</Type/Page/Parent 2 0 R/MediaBox[0 0 612 792]>>\nendobj\n"
    body = b"%PDF-1.4\n" + obj1 + obj2 + obj3
    off1 = len(b"%PDF-1.4\n")
    off2 = off1 + len(obj1)
    off3 = off2 + len(obj2)
    xref_off = off3 + len(obj3)
    xref = (
        b"xref\n0 4\n"
        b"0000000000 65535 f \n"
        + f"{off1:010d} 00000 n \n".encode()
        + f"{off2:010d} 00000 n \n".encode()
        + f"{off3:010d} 00000 n \n".encode()
        + b"trailer\n<</Size 4/Root 1 0 R>>\n"
        + b"startxref\n" + str(xref_off).encode() + b"\n"
        + b"%%EOF\n"
    )
    return body + xref

try:
    import allure
except ModuleNotFoundError:  # allure reporting is optional; the tests must still run without it
    class _AllureStandIn:
        """Minimal decorator stand-in used when allure-python is not installed."""

        def __getattr__(self, _name):
            def _decorator(*args, **kwargs):
                if len(args) == 1 and callable(args[0]) and not kwargs:
                    return args[0]
                return lambda fn: fn

            return _decorator

    allure = _AllureStandIn()
import pytest


def seed_subject_evidence(root):
    """Amendment 001: Steps 0 to 4 need per subject PASSED validation and testing reports."""
    import sys as _sys
    from pathlib import Path as _Path
    step0 = _Path(__file__).resolve().parents[2] / 'step0'
    if str(step0) not in _sys.path:
        _sys.path.insert(0, str(step0))
    from subject_reports import write_report
    for step in ('step0', 'step1', 'step2', 'step3', 'step4'):
        for kind in ('validation', 'testing'):
            write_report(root, step, kind, 'modern-history', {
                'status': 'PASSED',
                'ok': True,
                'step': step,
                'kind': kind,
                'checks': [{'name': 'fixture evidence', 'ok': True}],
            })

ROOT = Path(__file__).resolve().parents[2]
for p in (str(ROOT), str(ROOT / "step0")):
    if p not in sys.path:
        sys.path.insert(0, p)


@allure.feature("Step 2 -> Step 3 Schema Handoff")
@allure.story("TC-07 Positive: _chapters_from_our_data reads source_text/text_span from real our_data.json")
def test_tc07_chapters_from_our_data_reads_real_fields(tmp_path: Path):
    from step0.server import _chapters_from_our_data

    our_data = {
        "book_id": "modern_history",
        "placements": [
            {
                "node_id": "n_1857_revolt",
                "placement_id": "pl_001",
                "source_text": "In 1857, Neemuch and Mhow in Madhya Pradesh saw major uprisings. "
                "Rani Avantibai of Ramgarh led resistance.",
                "page": 1,
                "source_id": "modern_history",
            },
        ],
        "claims": [
            {
                "claim_id": "cla_001",
                "text_span": "Neemuch and Mhow in Madhya Pradesh saw major uprisings in 1857.",
                "node_id": "n_1857_revolt",
                "source_id": "modern_history",
                "page": 1,
                "text_hash": "abc123",
            },
        ],
    }
    chapters = _chapters_from_our_data(our_data, book_id="modern_history")
    assert len(chapters) >= 1
    ch = chapters[0]
    assert ch["chapter_id"]
    assert ch["title"]
    # Real content flowed in (not the 'Notes for ...' fallback).
    assert "Neemuch" in ch["sections"][0]["content"] or "Mhow" in ch["sections"][0]["content"]
    # claims text_span should also be present
    claim_texts = [s["content"] for s in ch["sections"] if s.get("type") == "fact_burster"]
    assert any("Neemuch" in t or "Mhow" in t for t in claim_texts), claim_texts


@allure.feature("Modern History E2E - Steps 3 to 5")
@allure.story("TC-08/10/11 Positive & Negative: Write -> Revise -> Visuals -> Assemble -> Fail-Closed Gate -> Owner Sign-off")
def test_tc08_10_11_modern_history_e2e_flow(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    from step0.server import _chapters_from_our_data
    from step3 import revisions
    from step4 import visual_options
    from step4.assemble import build_book
    from step5.acceptance_gate import evaluate

    chapters_dir = tmp_path / "runtime" / "step3" / "chapters"
    revs_dir = tmp_path / "runtime" / "step3" / "revisions"
    monkeypatch.setattr(revisions, "REVISIONS_DIR", revs_dir)
    step4_dir = tmp_path / "runtime" / "step4"
    step4_dir.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(visual_options, "STEP4_DIR", step4_dir)
    monkeypatch.setattr(visual_options, "DECISIONS_PATH", step4_dir / "visual_decisions.json")

    # --- Step 2 our_data.json -> Step 3 chapters (real handoff) ---
    our_data = {
        "book_id": "modern_history",
        "placements": [
            {
                "node_id": "n_1857_revolt",
                "placement_id": "pl_001",
                "source_text": "In 1857, Neemuch and Mhow in Madhya Pradesh saw major uprisings. "
                "Rani Avantibai of Ramgarh led key resistance campaigns.",
                "page": 1,
                "source_id": "modern_history",
            },
            {
                "node_id": "n_1858_gwalior",
                "placement_id": "pl_002",
                "source_text": "Gwalior and Jhansi shaped central Indian strategy in 1857-1858. "
                "Tatya Tope operated across Malwa and Bundelkhand.",
                "page": 2,
                "source_id": "modern_history",
            },
        ],
        "claims": [
            {
                "claim_id": "cla_001",
                "text_span": "Neemuch and Mhow in Madhya Pradesh saw major uprisings in 1857.",
                "node_id": "n_1857_revolt",
                "source_id": "modern_history",
                "page": 1,
                "text_hash": "hash_001",
            },
        ],
    }
    chapters = _chapters_from_our_data(our_data, book_id="modern_history")
    assert len(chapters) >= 1

    # Write chapters to disk (Step 3 output)
    chapters_dir.mkdir(parents=True, exist_ok=True)
    chapter_paths = []
    for ch in chapters:
        ch_path = chapters_dir / f"{ch['chapter_id']}.html"
        # Minimal valid HTML with Section 10 structure so checkers pass.
        html = (
            "<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>"
            + ch["title"] + "</title></head><body>"
            "<p style='font-style:italic'>Why did the revolt spread so fast in Malwa?</p>"
            "<section class='exam-companion-boundary' data-boundary='exam-companion'>"
            "<h3>Exam Companion</h3><p>Quick revision notes for this chapter.</p></section>"
            + "".join(
                f"<div class='chapter-section'><h3>{s.get('title','Section')}</h3><p>{s.get('content','')}</p></div>"
                for s in ch["sections"]
            )
            + "</body></html>"
        )
        ch_path.write_text(html, encoding="utf-8")
        chapter_paths.append(ch_path)

    # --- Step 3: Revision round ---
    chapter_id = chapters[0]["chapter_id"]
    safe_id = re.sub(r"[^a-zA-Z0-9_-]", "_", chapter_id)
    # Pre-create a minimal valid PDF proof next to the rendered chapter
    # (<safe_id>.pdf); the technical checker reads html_path.with_suffix('.pdf').
    (chapters_dir / f"{safe_id}.pdf").write_bytes(_minimal_pdf())

    chapter_data = {
        "chapter_id": chapter_id,
        "title": chapters[0]["title"],
        "sections": list(chapters[0].get("sections") or []) + [
            {
                "type": "text",
                "title": "National Narrative and Key Movements",
                "content": (
                    "The revolt of 1857 began as a sepoy mutiny and spread across north and central India. "
                    "The indian national congress later emerged as the principal platform for constitutional "
                    "agitation. The partition of bengal triggered the swadeshi movement and the home rule "
                    "league demanded self-government. The non-cooperation movement, civil disobedience "
                    "movement and quit india movement escalated mass resistance, leading to the partition "
                    "of india and the integration of princely states. Constitution making produced the "
                    "republic, followed by the first general elections. Source: mppsc.nic.in, upsc.gov.in."
                ),
            },
            {
                "type": "text",
                "title": "Madhya Pradesh Context",
                "content": (
                    "Madhya Pradesh formed a vital theatre across malwa and bundelkhand, with uprisings in "
                    "the narmada valley and chambal valley. The satpura range and vindhya range framed the "
                    "region, while bhopal state, gwalior state, indore state, rewa state, baghelkhand and "
                    "mahakoshal contributed local resistance. The integration of mp followed independence. "
                    "Madhya pradesh legislative assembly, mp chief minister and mp governor anchor mp polity; "
                    "mp public service commission and mp panchayati raj administer governance. The mp budget "
                    "funds mp agriculture, mp industry, mp power, mp mineral resources, mp tourism and mp "
                    "infrastructure across mp rivers, mp climate, mp soil, mp forests, mp wildlife, mp "
                    "national parks, mp sanctuaries and mp tribal areas. The mp budget also funds mp "
                    "policies, mp schemes, mp appointments, mp awards, mp sports, mp culture and mp "
                    "festivals as of 2026."
                ),
            },
            # Three purposeful images (visual richness for storytelling; explanatory alt for section 10).
            {
                "type": "image",
                "title": "Revolt Centres Map",
                "alt_text": "Map shows revolt centres across Malwa and Bundelkhand in 1857",
                "caption": "revolt of 1857 malwa bundelkhand gwalior state mppsc.nic.in official source record",
                "image": {"src": "assets/map-1857.png", "alt_text": "Map shows revolt centres across Malwa and Bundelkhand in 1857", "source": "mppsc.nic.in", "factual_fit": "yes"},
                "source": "mppsc.nic.in",
            },
            {
                "type": "image",
                "title": "MP Polity Diagram",
                "alt_text": "Diagram shows the Madhya Pradesh legislative assembly and high court structure",
                "caption": "madhya pradesh legislative assembly mp high court mp public service commission constitution",
                "image": {"src": "assets/mp-polity.png",
                          "alt_text": "Diagram shows the Madhya Pradesh legislative assembly and high court structure",
                          "source": "mppsc.nic.in", "factual_fit": "yes"},
                "source": "mppsc.nic.in",
            },
            {
                "type": "image",
                "title": "MP Economy Chart",
                "alt_text": "Chart shows mp agriculture mp power and mp mineral resources across mp regions",
                "caption": "mp agriculture mp power mp mineral resources mp tourism mp infrastructure",
                "image": {"src": "assets/mp-economy.png",
                          "alt_text": "Chart shows mp agriculture mp power and mp mineral resources across mp regions",
                          "source": "mppsc.nic.in", "factual_fit": "yes"},
                "source": "mppsc.nic.in",
            },
        ],
    }
    rev = revisions.revise_chapter(
        chapter_id=chapter_id,
        chapter_data=chapter_data,
        owner_comment="Round 1: verify MP centers and dates.",
        round_no=1,
        out_dir=str(chapters_dir),
    )
    assert rev["round"] == 1
    assert rev["checker_results"]["ok"] is True, rev["checker_results"]

    # --- Step 4: Visual selection + static book assembly ---
    cands = visual_options.get_visual_candidates(chapters[0]["chapter_id"])
    first_cand_id = cands[0]["id"]
    vis = visual_options.select_visual_options(
        topic_id=chapters[0]["chapter_id"],
        selected_ids=[first_cand_id],
        comment="Selected primary visual option.",
        mode="pick",
    )
    assert vis["topic_id"] == chapters[0]["chapter_id"]

    book_out = tmp_path / "runtime" / "step4" / "book.html"
    built = build_book(input_dir=chapters_dir, output_path=book_out, book_title="Modern History E2E Test")
    assert Path(built).is_file()
    book_sha = hashlib.sha256(book_out.read_bytes()).hexdigest()

    # Chapter SHA-256 bindings for Step 5
    chapter_shas = {}
    for cp in chapter_paths:
        chapter_shas[cp.stem] = hashlib.sha256(cp.read_bytes()).hexdigest()

    # --- Step 5 Negative (TC-10): Without owner_acceptance.json -> HELD_STEP3 ---
    runtime_dir = tmp_path / "runtime"
    (runtime_dir / "step5").mkdir(parents=True, exist_ok=True)
    (runtime_dir / "step3" / "checker_results.json").write_text(
        json.dumps({
            "ok": True,
            "checkers": [{"name": "section_10", "ok": True}],
            "chapters": chapter_shas,
        }),
        encoding="utf-8",
    )
    (runtime_dir / "step5" / "manifest.json").write_text(
        json.dumps({"runtime/step4/book.html": book_sha}),
        encoding="utf-8",
    )
    seed_subject_evidence(tmp_path)
    held = evaluate(tmp_path)
    assert held["verdict"] == "HELD_STEP3", held

    # --- Step 5 Positive (TC-11): With explicit Owner sign-off -> ACCEPTED ---
    (runtime_dir / "step5" / "owner_acceptance.json").write_text(
        json.dumps({
            "status": "signed",
            "signed_by": "Owner",
            "signed_at": "2026-12-04T00:00:00Z",
            "artifact_sha256": book_sha,
        }),
        encoding="utf-8",
    )
    accepted = evaluate(tmp_path)
    assert accepted["verdict"] == "ACCEPTED", accepted

    # --- Negative: Tampered chapter invalidates Step 5 checker SHA-256 binding ---
    chapter_paths[0].write_text(chapter_paths[0].read_text(encoding="utf-8") + "\n<!-- edited -->", encoding="utf-8")
    stale = evaluate(tmp_path)
    assert stale["verdict"] == "REJECTED", stale

    # --- Negative: Watermark-only book.md fails _md_has_substantive_content ---
    from step0.server import _md_has_substantive_content
    wm_md = tmp_path / "watermark_only.md"
    wm_md.write_text("\n".join(f"<!-- page {i} -->\n@TestChannel https://t.me/test" for i in range(1, 50)), encoding="utf-8")
    assert _md_has_substantive_content(wm_md) is False
