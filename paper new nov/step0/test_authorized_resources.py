"""Bug 3 regression: Step 0 accepts catalogued subject resource dirs and refuses escapes."""
import json
import os
import sys
from pathlib import Path

STEP0 = Path(__file__).resolve().parent
if str(STEP0) not in sys.path:
    sys.path.insert(0, str(STEP0))

from subject_reports import catalog_resource_dirs, is_authorized_resource


def _project(tmp_path):
    repo = tmp_path / "repo"
    project = repo / "mppsc new nov"
    (project / "runtime" / "step0").mkdir(parents=True)
    catalog = {
        "b1": {"id": "b1", "relative_path": "polity/resource/polity-1.pdf"},
        "b2": {"id": "b2", "relative_path": "history/resource/modern-1.pdf"},
        "b3": {"id": "b3", "relative_path": "economy/resource/economy-1.pdf"},
    }
    (project / "runtime" / "step0" / "catalog.json").write_text(json.dumps(catalog), encoding="utf-8")
    for rel in ("polity/resource/polity-1.pdf", "history/resource/modern-1.pdf",
                "economy/resource/economy-1.pdf", "language/hindi-1.pdf", "subjects/notes.md"):
        target = repo / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(b"%PDF-1.4")
    return repo, project


def test_catalog_dirs_come_from_the_catalog(tmp_path):
    _, project = _project(tmp_path)
    dirs = catalog_resource_dirs(project)
    assert {"polity", "history", "economy"} <= dirs


def test_catalogued_subject_dirs_are_accepted(tmp_path):
    repo, project = _project(tmp_path)
    for rel in ("polity/resource/polity-1.pdf", "history/resource/modern-1.pdf",
                "economy/resource/economy-1.pdf", "language/hindi-1.pdf", "subjects/notes.md"):
        assert is_authorized_resource(project, repo / rel), rel


def test_uncatalogued_directory_is_refused(tmp_path):
    repo, project = _project(tmp_path)
    stray = repo / "private" / "secret.pdf"
    stray.parent.mkdir(parents=True)
    stray.write_bytes(b"%PDF-1.4")
    assert not is_authorized_resource(project, stray)


def test_parent_segment_is_refused(tmp_path):
    repo, project = _project(tmp_path)
    outside = tmp_path / "outside.pdf"
    outside.write_bytes(b"%PDF-1.4")
    escaped = repo / "polity" / ".." / ".." / "outside.pdf"
    assert not is_authorized_resource(project, escaped)


def test_absolute_path_outside_the_repository_is_refused(tmp_path):
    repo, project = _project(tmp_path)
    outside = tmp_path / "elsewhere" / "outside.pdf"
    outside.parent.mkdir(parents=True)
    outside.write_bytes(b"%PDF-1.4")
    assert not is_authorized_resource(project, outside)


def test_symlink_out_of_the_repository_is_refused(tmp_path):
    repo, project = _project(tmp_path)
    outside = tmp_path / "elsewhere" / "outside.pdf"
    outside.parent.mkdir(parents=True)
    outside.write_bytes(b"%PDF-1.4")
    link = repo / "polity" / "resource" / "link.pdf"
    if not os.path.islink(link):
        try:
            link.symlink_to(outside)
        except (OSError, NotImplementedError):
            return
    assert not is_authorized_resource(project, link)


def test_configured_source_root_is_honoured(tmp_path):
    repo, project = _project(tmp_path)
    extra = tmp_path / "extra-root"
    extra.mkdir()
    book = extra / "book.pdf"
    book.write_bytes(b"%PDF-1.4")
    assert is_authorized_resource(project, book, [extra])
    assert not is_authorized_resource(project, book)
