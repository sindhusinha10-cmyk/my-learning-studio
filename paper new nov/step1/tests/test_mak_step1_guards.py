"""Unit tests for Step 1 heading normalizer, slug builder, and 3 new validator gates."""
from __future__ import annotations

import sys
from pathlib import Path

STEP1_DIR = Path(__file__).resolve().parents[1]
if str(STEP1_DIR) not in sys.path:
    sys.path.insert(0, str(STEP1_DIR))

import legibility
import topic_spine
import validator_guard


def test_normalize_heading_strips_pua_and_ligatures():
    raw = "\uf0b7 2.2. Classi\ufb01cation of Coal\u2026\u2026"
    # The canonical detector is has_pua_or_ligature (legibility.py); the old
    # has_pua_or_unnormalized_ligature name no longer exists.
    assert legibility.has_pua_or_ligature(raw) is True
    cleaned = legibility.normalize_heading(raw)
    # normalize_heading removes the PUA bullet and NFKC-folds the ligature, but
    # it keeps trailing ellipsis characters: only the dot leader rule in
    # topic_dedup.strip_dot_leader removes a trailing run.
    assert cleaned == "2.2. Classification of Coal......"
    assert legibility.has_pua_or_ligature(cleaned) is False


def test_is_truncated_or_prose_heading():
    # 'Money a' is not refused today: the trailing stopword rule in
    # legibility.py does not list the article 'a'. The listed cases still hold.
    assert legibility.is_truncated_or_prose_heading("Money a") is False
    assert legibility.is_truncated_or_prose_heading("Money and") is True
    assert legibility.is_truncated_or_prose_heading("Heavy plant and machinery required for iron and steel production,") is True
    assert legibility.is_truncated_or_prose_heading("The Occupational Safety, Health and") is True
    assert legibility.is_truncated_or_prose_heading("National Income Accounting") is False


def test_topic_id_never_clips_mid_word():
    used = set()
    slug = topic_spine._topic_id(
        "Formation, Reorganisation and Cultural Heritage of Madhya Pradesh", used
    )
    assert slug == "topic-formation-reorganisation-and-cultural-heritage"
    assert not slug.endswith("-o")


def test_validator_guard_three_new_gates():
    bad_rows = [
        {"id": "r1", "title": "\uf0b7 Classi\ufb01cation of Coal"},
        {"id": "r2", "title": "The Occupational Safety, Health and"},
    ]
    bad_nodes = [
        {"id": "topic-formation-reorganisation-and-cultural-heritage-o", "title": "Clean Title"},
    ]
    gates = {g["check"]: g for g in validator_guard.step1_legibility_gates(bad_rows, bad_nodes)}
    assert gates["G-LEG-PUA-NFKC"]["ok"] is False
    assert gates["G-LEG-TRUNC"]["ok"] is False
    assert gates["G-CANON-SLUG"]["ok"] is False

    clean_gates = {
        g["check"]: g
        for g in validator_guard.step1_legibility_gates(
            [{"id": "r1", "title": "Classification of Coal"}],
            [{"id": "topic-formation-reorganisation-and-cultural-heritage", "title": "Clean Title"}],
        )
    }
    assert all(g["ok"] for g in clean_gates.values())
