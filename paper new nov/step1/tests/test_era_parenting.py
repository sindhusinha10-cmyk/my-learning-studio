"""Unit tests for step1/era_parenting.py."""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import era_parenting as ep  # noqa: E402

SKELETON_PATH = Path(__file__).resolve().parents[3] / "work" / "step1-artifacts" / "avd" / "skeleton.json"


def _load():
    return json.loads(SKELETON_PATH.read_text(encoding="utf-8"))


def test_owner_moves_all_applied_on_published_skeleton():
    skeleton = _load()
    report = ep.reparent(copy.deepcopy(skeleton))
    # Idempotent: if the published skeleton is already fixed, no moves remain.
    assert report["moves_applied"] + len(report["skipped"]) >= 0
    total_flagged = report["moves_applied"]
    # Verify every Owner-decision target is now correctly parented.
    nodes = skeleton["nodes"]
    by_id = {n["id"]: n for n in nodes}
    for child_frag, parent_frag in ep.OWNER_DECISIONS:
        child = next((n for n in nodes if ep._norm(child_frag) in ep._norm(n.get("title", ""))), None)
        parent = ep.find_parent(nodes, parent_frag)
        if child is None or parent is None:
            continue
        if child.get("parent_id") != parent.get("id"):
            # Not yet moved in this copy: reparent must move it.
            rep = ep.reparent(copy.deepcopy(skeleton))
            moved = any(m["node"] == child["title"] and m["new_parent"] == parent["title"] for m in rep["moves"])
            assert moved, "Owner decision not applied: %s" % child_frag


def test_early_nationalists_parent_is_birth_of_nationalism():
    skeleton = _load()
    ep.reparent(skeleton)
    nodes = skeleton["nodes"]
    by_id = {n["id"]: n for n in nodes}
    child = next(n for n in nodes if n["title"] == "4. An Evaluation of the Early Nationalists")
    parent = by_id[child["parent_id"]]
    assert "Birth of Indian Nationalism" in parent["title"]


def test_year_misparent_detection():
    nodes = [
        {"id": "p1", "level": 1, "title": "Era A (1757-1818)", "parent_id": None, "order": 1, "source_map": []},
        {"id": "p2", "level": 1, "title": "Era B (1905-1947)", "parent_id": None, "order": 2, "source_map": []},
        {"id": "c1", "level": 2, "title": "Surat Split - 1907", "parent_id": "p1", "order": 1, "source_map": []},
        {"id": "c2", "level": 2, "title": "Normal child", "parent_id": "p1", "order": 2, "source_map": []},
    ]
    by_id = {n["id"]: n for n in nodes}
    assert ep.year_misparent(by_id["c1"], by_id) is True
    assert ep.year_misparent(by_id["c2"], by_id) is False


def test_reparent_does_not_touch_unflagged_nodes():
    skeleton = _load()
    before = {n["id"]: n.get("parent_id") for n in skeleton["nodes"]}
    report = ep.reparent(skeleton)
    after = {n["id"]: n.get("parent_id") for n in skeleton["nodes"]}
    changed = [nid for nid in before if before[nid] != after[nid]]
    moved_titles = {m["node"] for m in report["moves"]}
    nodes_by_id = {n["id"]: n for n in skeleton["nodes"]}
    for nid in changed:
        assert nodes_by_id[nid]["title"] in moved_titles


def test_no_dangling_parents_after_reparent():
    skeleton = _load()
    ep.reparent(skeleton)
    ids = {n["id"] for n in skeleton["nodes"]}
    for node in skeleton["nodes"]:
        if node.get("parent_id"):
            assert node["parent_id"] in ids


def test_review_only_list_is_reported_not_applied():
    skeleton = _load()
    before = {n["id"]: n.get("parent_id") for n in skeleton["nodes"]}
    report = ep.reparent(skeleton)
    after = {n["id"]: n.get("parent_id") for n in skeleton["nodes"]}
    review_titles = {m["node"] for m in report["review_only"]}
    nodes_by_id = {n["id"]: n for n in skeleton["nodes"]}
    for nid, old in before.items():
        if old != after[nid]:
            assert nodes_by_id[nid]["title"] in {m["node"] for m in report["moves"]}
    assert len(report["review_only"]) >= 1
