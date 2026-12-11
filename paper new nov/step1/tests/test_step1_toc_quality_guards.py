"""Comprehensive unit tests for Step 1 TOC quality guards, normalizers, slug/alias matching,
port 8089 config, nodash.py CLI recursion, drive_sync.py, and run_all_suites.py.
"""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

STAGED_ROOT = Path(__file__).resolve().parents[3]
PKG_ROOT = STAGED_ROOT / "paper new nov"
STEP1_DIR = PKG_ROOT / "step1"
for p in (str(PKG_ROOT), str(STEP1_DIR), str(STAGED_ROOT / "tools")):
    if p not in sys.path:
        sys.path.insert(0, p)

import legibility
import fiction
import topic_spine
import validator_guard
from step0 import config as step0_config
import nodash
import drive_sync


# ---------------------------------------------------------------------------
# 1. Legibility normalizer, PUA/ligature detection, truncation & dedup
# ---------------------------------------------------------------------------
def test_normalize_heading_strips_pua_and_nfkc_ligatures():
    raw = "\uf0b7  1.9 Prime Minister's O\ufb03ce *"
    assert legibility.has_pua_or_ligature(raw) is True
    cleaned = legibility.normalize_heading(raw)
    assert cleaned == "1.9 Prime Minister's Office"
    assert legibility.has_pua_or_ligature(cleaned) is False


def test_is_truncated_or_prose_heading_rejects_fragments_and_accepts_clean():
    bad_titles = [
        "Supremacy of the",
        "The Ashok Mehta Committee and",
        "Shyamji Krishna Verma established Indian Home Rule Society in",
        "Raja Ram Mohan Roy established Brahmo Samaj in",
        "Chapter 17: Emergence of Swarajists, Socialist Ideas,",
        "Himself is the chairman of the Business Advisory",
    ]
    for title in bad_titles:
        assert legibility.is_truncated_or_prose_heading(title) is True, title

    good_titles = [
        "State Executive",
        "Treaty of Bassein",
        "Effect of Economic Drain",
        "Growth of Trade and Railways to Help Britain",
        "Formation, Reorganisation and Cultural Heritage of Madhya Pradesh",
    ]
    for title in good_titles:
        assert legibility.is_truncated_or_prose_heading(title) is False, title


def test_join_multiline_comma_headings():
    rows = [
        {"book_id": "b1", "level": 1, "title": "Chapter 17: Emergence of Swarajists, Socialist Ideas,"},
        {"book_id": "b1", "level": 1, "title": "Revolutionary Activities and Other New Forces"},
    ]
    joined = legibility.join_multiline_comma_headings(rows)
    assert len(joined) == 1
    assert joined[0]["title"] == (
        "Chapter 17: Emergence of Swarajists, Socialist Ideas, "
        "Revolutionary Activities and Other New Forces"
    )


def test_dedup_numbered_headings():
    rows = [
        {"book_id": "b1", "title": "14.4. Delhi Manifesto", "source_map": [{"book_id": "b1", "sheet_start": 10, "sheet_end": 12}]},
        {"book_id": "b1", "title": "Delhi Manifesto", "source_map": [{"book_id": "b1", "sheet_start": 13, "sheet_end": 14}]},
    ]
    deduped = legibility.dedup_numbered_headings(rows)
    assert len(deduped) == 1
    assert deduped[0]["title"] == "Delhi Manifesto"
    assert len(deduped[0]["source_map"]) == 2


# ---------------------------------------------------------------------------
# 2. Canonical slug fix & alias/keyword matching (Polity & Modern History)
# ---------------------------------------------------------------------------
def test_polity_state_executive_matches_governor_and_cm():
    ct_path = STEP1_DIR / "canonical_topics.json"
    ct = json.loads(ct_path.read_text(encoding="utf-8"))
    declared = [
        {
            "id": t.get("id", ""),
            "title": t["title"],
            "aliases": t.get("aliases", []),
            "keywords": t.get("keywords", []),
            "kind": "",
            "family": "",
            "approval": "DRAFT",
            "evidence_file": str(ct_path),
            "proposal_id": "",
            "origin": "scaffold",
        }
        for t in ct["topics"]
    ]
    chapters = [
        {"title": "Governor", "book_id": "lakshmikanth", "sheet_start": 300, "sheet_end": 315},
        {"title": "Chief Minister", "book_id": "lakshmikanth", "sheet_start": 316, "sheet_end": 325},
        {"title": "State Council of Ministers", "book_id": "lakshmikanth", "sheet_start": 326, "sheet_end": 335},
    ]
    spine = topic_spine.derive_topic_spine(chapters, declared=declared, subject="polity")
    state_exec = next(t for t in spine["topics"] if t["id"] == "topic-state-executive")
    assert state_exec["status"] == "COVERED"
    assert len(spine["children"]["topic-state-executive"]) == 3


def test_modern_history_aliases_and_non_truncated_slug():
    ct_path = STEP1_DIR / "canonical_topics.modern-history.json"
    ct = json.loads(ct_path.read_text(encoding="utf-8"))
    declared = [
        {
            "id": t.get("id", ""),
            "title": t["title"],
            "aliases": t.get("aliases", []),
            "keywords": t.get("keywords", []),
            "kind": "",
            "family": "",
            "approval": "DRAFT",
            "evidence_file": str(ct_path),
            "proposal_id": "",
            "origin": "scaffold",
        }
        for t in ct["topics"]
    ]
    chapters = [
        {"title": "Treaty of Bassein", "book_id": "spectrum", "sheet_start": 50, "sheet_end": 55},
        {"title": "Effect of Economic Drain", "book_id": "spectrum", "sheet_start": 120, "sheet_end": 130},
        {"title": "Growth of Trade and Railways to Help Britain", "book_id": "spectrum", "sheet_start": 131, "sheet_end": 140},
        {"title": "Formation of Madhya Pradesh", "book_id": "mp_hist", "sheet_start": 200, "sheet_end": 220},
    ]
    spine = topic_spine.derive_topic_spine(chapters, declared=declared, subject="modern-history")
    by_id = {t["id"]: t for t in spine["topics"]}
    assert "topic-formation-reorganisation-and-cultural-heritage-o" not in by_id
    assert "topic-mp-formation-reorganisation-cultural-heritage" in by_id
    assert by_id["topic-wars-treaties-alliances-and-annexations"]["status"] == "COVERED"
    assert by_id["topic-trade-industry-and-the-drain-of-wealth"]["status"] == "COVERED"
    assert by_id["topic-mp-formation-reorganisation-cultural-heritage"]["status"] == "COVERED"

    # Also verify fiction._topic_id matches word-boundary / explicit id rule
    mp_topic = next(t for t in ct["topics"] if "Cultural Heritage" in t["title"])
    assert fiction._topic_id(mp_topic) == "topic-mp-formation-reorganisation-cultural-heritage"


# ---------------------------------------------------------------------------
# 3. Three new Step 1 validator guards (G-LEG-PUA-NFKC, G-LEG-TRUNC, G-CANON-SLUG)
# ---------------------------------------------------------------------------
def test_three_new_validator_guards_positive_and_negative():
    dirty_rows = [{"id": "r1", "title": "\uf0b7 Prime Minister's O\ufb03ce"}]
    dirty_nodes = [
        {"id": "topic-formation-reorganisation-and-cultural-heritage-o", "kind": "CANONICAL_TOPIC", "title": "Supremacy of the"},
    ]
    assert validator_guard.pua_nfkc_row(dirty_rows, dirty_nodes)["ok"] is False
    assert validator_guard.truncated_headings_row(dirty_rows, dirty_nodes)["ok"] is False
    assert validator_guard.canonical_slugs_row(dirty_nodes)["ok"] is False

    clean_rows = [{"id": "r1", "title": "Prime Minister's Office"}]
    clean_nodes = [
        {"id": "topic-mp-formation-reorganisation-cultural-heritage", "kind": "CANONICAL_TOPIC", "title": "Formation, Reorganisation and Cultural Heritage of Madhya Pradesh"},
    ]
    assert validator_guard.pua_nfkc_row(clean_rows, clean_nodes)["ok"] is True
    assert validator_guard.truncated_headings_row(clean_rows, clean_nodes)["ok"] is True
    assert validator_guard.canonical_slugs_row(clean_nodes)["ok"] is True


# ---------------------------------------------------------------------------
# 4. tools/nodash.py CLI recursion, step0/config.py, drive_sync.py, run_all_suites.py
# ---------------------------------------------------------------------------
def test_nodash_cli_scans_arbitrary_directory(tmp_path: Path):
    clean = tmp_path / "clean.md"
    clean.write_text("Clean text with ordinary hyphen - ok.\n", encoding="utf-8")
    assert nodash.main(["nodash.py", str(tmp_path)]) == 0

    bad = tmp_path / "bad.md"
    bad.write_text("Forbidden em dash \u2014 here.\n", encoding="utf-8")
    assert nodash.main(["nodash.py", str(tmp_path)]) == 1


def test_step0_config_port_8089_and_env_parser(tmp_path: Path):
    assert step0_config.DEFAULT_PORT == 8089
    env_file = tmp_path / "secrets.env"
    env_file.write_text(
        "# comment\nLEARNING_STUDIO_PORT=8089\nSECRET_ENC=encrypted:abc123\n",
        encoding="utf-8",
    )
    parsed = step0_config.parse_env_file(env_file)
    assert parsed == {"LEARNING_STUDIO_PORT": "8089"}


def test_drive_sync_excludes_secrets_and_routes_pdfs_privately(tmp_path: Path):
    (tmp_path / "secrets.env").write_text("SECRET=1", encoding="utf-8")
    (tmp_path / "book.pdf").write_bytes(b"%PDF-1.4")
    (tmp_path / "report.md").write_text("# Report", encoding="utf-8")
    plan = drive_sync.build_sync_plan(tmp_path, "PRIV_ID", "OUT_ID")
    names = {Path(item["relative_path"]).name: item for item in plan}
    assert "secrets.env" not in names
    assert names["book.pdf"]["target_folder_id"] == "PRIV_ID"
    assert names["book.pdf"]["lane"] == "private_sources"
    assert names["report.md"]["target_folder_id"] == "OUT_ID"
    assert names["report.md"]["lane"] == "outputs"


def test_run_all_suites_junit_xml_counting_and_no_dup_skipped_key(tmp_path: Path):
    spec = importlib.util.spec_from_file_location("run_all_suites", PKG_ROOT / "testing" / "run_all_suites.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    junit = tmp_path / "junit.xml"
    junit.write_text(
        '<testsuites><testsuite tests="5" failures="1" errors="0" skipped="2"/></testsuites>',
        encoding="utf-8",
    )
    counts = mod.count_junit_xml(junit)
    assert counts == {"passed": 2, "failed": 1, "skipped": 2, "errors": 0}
    src = (PKG_ROOT / "testing" / "run_all_suites.py").read_text(encoding="utf-8")
    assert '"suite_skipped": False' in src
    assert '"suite_skipped": True' in src


# ---------------------------------------------------------------------------
# 5. End-to-end toc_extractor + skeleton_builder 3-level hierarchy & mapping test
# ---------------------------------------------------------------------------
def test_skeleton_builder_preserves_3_level_hierarchy_and_passes_all_new_guards():
    import skeleton_builder
    import toc_extractor

    # Verify toc_extractor._title strips PUA bullets and NFKC ligatures
    assert toc_extractor._title("\uf0b7 1.9 Prime Minister's O\ufb03ce *") == "1.9 Prime Minister's Office"

    # Build a realistic TOC with dirty headings + 2-level book structure (Chapter -> Section)
    toc = {
        "books": [{"book_id": "lakshmikanth", "title": "Indian Polity"}],
        "toc": [
            {
                "id": "r1", "book_id": "lakshmikanth", "parent_id": None, "level": 1,
                "title": "\uf0b7 Governor", "sheet_start": 300, "sheet_end": 315,
                "printed_label": "300", "status": "COVERED",
                "source_map": [{"book_id": "lakshmikanth", "sheet_start": 300, "sheet_end": 315}],
            },
            {
                "id": "r2", "book_id": "lakshmikanth", "parent_id": "r1", "level": 2,
                "title": "Constitutional Position and O\ufb03cial Powers of Governor",
                "sheet_start": 305, "sheet_end": 310, "printed_label": "305", "status": "COVERED",
                "source_map": [{"book_id": "lakshmikanth", "sheet_start": 305, "sheet_end": 310}],
            },
            {
                "id": "r3", "book_id": "lakshmikanth", "parent_id": None, "level": 1,
                "title": "Supremacy of the", "sheet_start": 10, "sheet_end": 11,
                "printed_label": "10", "status": "COVERED",
                "source_map": [{"book_id": "lakshmikanth", "sheet_start": 10, "sheet_end": 11}],
            },
        ],
    }

    ct_path = STEP1_DIR / "canonical_topics.json"
    ct = json.loads(ct_path.read_text(encoding="utf-8"))
    declared = [
        {
            "id": t.get("id", ""), "title": t["title"],
            "aliases": t.get("aliases", []), "keywords": t.get("keywords", []),
            "kind": "", "family": "", "approval": "DRAFT",
            "evidence_file": str(ct_path), "proposal_id": "", "origin": "scaffold",
        }
        for t in ct["topics"]
    ]
    spine = topic_spine.derive_topic_spine(
        [{"title": "Governor", "book_id": "lakshmikanth", "sheet_start": 300, "sheet_end": 315}],
        declared=declared, subject="polity",
    )
    skel = skeleton_builder.build_skeleton(toc, spine=spine)
    nodes = skel["nodes"]
    by_title = {n["title"]: n for n in nodes}

    # Truncated fragment was dropped
    assert "Supremacy of the" not in by_title

    # 3-level hierarchy verified: Topic (L1) -> Subtopic (L2) -> Sub-subtopic (L3)
    state_exec = next(n for n in nodes if n["id"] == "topic-state-executive")
    gov = by_title["Governor"]
    gov_sub = by_title["Constitutional Position and Official Powers of Governor"]

    assert state_exec["level"] == 1 and state_exec["status"] == "COVERED"
    assert gov["level"] == 2 and gov["parent_id"] == "topic-state-executive"
    assert gov_sub["level"] == 3 and gov_sub["parent_id"] == gov["id"]
    assert state_exec["source_map"], "Canonical topic must inherit book-to-TOC source_map"

    # All 3 new validator guards pass on the built skeleton
    assert validator_guard.pua_nfkc_row([], nodes)["ok"] is True
    assert validator_guard.truncated_headings_row([], nodes)["ok"] is True
    assert validator_guard.canonical_slugs_row(nodes)["ok"] is True
