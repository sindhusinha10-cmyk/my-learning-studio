"""Regression test suite for Step 0 material linking, Step 1 TOC validation fixes,
server.py Step 0-2 contracts, and .agent/skills/ frontmatter invariants.

Runnable via:
    python3 -m unittest -v "paper new nov/testing/test_step0_linking_and_step1_fixes.py"
"""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from typing import Any, Dict, List, Optional


THIS_FILE = Path(__file__).resolve()
PAPER_DIR = THIS_FILE.parents[1]
RELEASE_BUNDLE_ROOT = PAPER_DIR.parent
STEP0_DIR = PAPER_DIR / "step0"
STEP1_DIR = PAPER_DIR / "step1"

REQUIRED_SKILL_NAMES = (
    "step0-intake-and-book-linking",
    "step1-toc-coverage-and-validation",
    "step2-to-step5-quality-and-storytelling",
)

_SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def _load_module_from_path(module_name: str, file_path: Path):
    """Load a Python module directly from file_path for isolated testing."""
    if not file_path.is_file():
        raise FileNotFoundError(f"Expected module not found: {file_path}")
    parent_dir = str(file_path.parent)
    if parent_dir not in sys.path:
        sys.path.insert(0, parent_dir)
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not create module spec for {file_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _find_skills_dir() -> Optional[Path]:
    """Locate .agent/skills under release_bundle or paper new nov."""
    for candidate in (
        RELEASE_BUNDLE_ROOT / ".agent" / "skills",
        PAPER_DIR / ".agent" / "skills",
    ):
        if candidate.is_dir():
            return candidate
    return None


def _iter_skeleton_nodes(obj: Any) -> List[Dict[str, Any]]:
    """Recursively collect all node dicts from a skeleton structure."""
    nodes: List[Dict[str, Any]] = []
    if isinstance(obj, list):
        for item in obj:
            nodes.extend(_iter_skeleton_nodes(item))
    elif isinstance(obj, dict):
        if "id" in obj or "title" in obj or "node_id" in obj:
            nodes.append(obj)
        for key in ("nodes", "children", "subtopics", "topics", "sections", "items"):
            child = obj.get(key)
            if isinstance(child, list):
                nodes.extend(_iter_skeleton_nodes(child))
    return nodes


class TestStep0MaterialLinker(unittest.TestCase):
    """Tests for step0/material_linker.py (link_or_create_material, list_linked_materials)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.module = _load_module_from_path(
            "step0_material_linker",
            STEP0_DIR / "material_linker.py",
        )

    def test_new_book_creates_canonical_folder_and_flags(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work_root = Path(tmp) / "work"
            result = self.module.link_or_create_material(
                work_root=work_root,
                subject="economy",
                mode="new_book",
                title="Indian Economy Fundamentals",
                content=(
                    "# Chapter 1: National Income\n\n"
                    "GDP measures total domestic output of goods and services.\n\n"
                    "# Chapter 2: Monetary Policy\n\n"
                    "The RBI uses repo rate to manage inflation.\n"
                ),
                material_type="book",
            )
            self.assertIsInstance(result, dict)
            self.assertTrue(result.get("ok"), f"Expected ok=True, got: {result}")

            books_dir = work_root / "subjects" / "economy" / "books"
            self.assertTrue(books_dir.is_dir(), f"Missing canonical books dir: {books_dir}")
            created_book_dirs = [p for p in books_dir.iterdir() if p.is_dir()]
            self.assertEqual(
                len(created_book_dirs),
                1,
                f"Expected exactly 1 created book directory, found: {created_book_dirs}",
            )
            book_dir = created_book_dirs[0]

            book_md = book_dir / "book.md"
            pages_json = book_dir / "pages.json"
            step0_meta_path = book_dir / "step0_meta.json"

            self.assertTrue(book_md.is_file(), f"Missing {book_md}")
            self.assertTrue(pages_json.is_file(), f"Missing {pages_json}")
            self.assertTrue(step0_meta_path.is_file(), f"Missing {step0_meta_path}")

            self.assertIn("National Income", book_md.read_text(encoding="utf-8"))
            pages_data = json.loads(pages_json.read_text(encoding="utf-8"))
            self.assertTrue(
                isinstance(pages_data, (list, dict)) and len(pages_data) > 0,
                "pages.json must be non-empty valid JSON",
            )
            meta = json.loads(step0_meta_path.read_text(encoding="utf-8"))
            self.assertIsInstance(meta, dict)

            md_ready = result.get("md_ready", meta.get("md_ready"))
            toc_unlocked = result.get("toc_unlocked", meta.get("toc_unlocked"))
            requires_delta_match = result.get(
                "requires_delta_match",
                meta.get("requires_delta_match"),
            )

            self.assertIs(md_ready, True, f"Expected md_ready=True, result={result}, meta={meta}")
            self.assertIs(
                toc_unlocked,
                False,
                f"Expected toc_unlocked=False, result={result}, meta={meta}",
            )
            self.assertIs(
                requires_delta_match,
                True,
                f"Expected requires_delta_match=True, result={result}, meta={meta}",
            )

    def test_new_book_current_affairs_creates_current_md(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work_root = Path(tmp) / "work"
            result = self.module.link_or_create_material(
                work_root=work_root,
                subject="economy",
                mode="new_book",
                title="Union Budget 2026 Highlights",
                content="# Union Budget 2026\n\nCapital expenditure outlay increased.\n",
                material_type="current_affairs",
            )
            self.assertIsInstance(result, dict)
            self.assertTrue(result.get("ok"), f"Expected ok=True, got: {result}")

            current_dir = work_root / "subjects" / "economy" / "current"
            self.assertTrue(current_dir.is_dir(), f"Missing current affairs dir: {current_dir}")
            md_files = sorted(current_dir.glob("*.md"))
            self.assertEqual(
                len(md_files),
                1,
                f"Expected 1 current affairs markdown file, found: {md_files}",
            )
            self.assertIn("Capital expenditure", md_files[0].read_text(encoding="utf-8"))

    def test_link_existing_supplement_and_missing_target_book_id(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work_root = Path(tmp) / "work"
            book_res = self.module.link_or_create_material(
                work_root=work_root,
                subject="economy",
                mode="new_book",
                title="MP Agriculture Base Book",
                content="# Land Use\n\nBase chapter content.\n",
                material_type="book",
            )
            self.assertTrue(book_res.get("ok"), f"Failed to seed base book: {book_res}")

            books_dir = work_root / "subjects" / "economy" / "books"
            book_dir = next(p for p in books_dir.iterdir() if p.is_dir())
            book_id = book_res.get("book_id") or book_res.get("slug") or book_dir.name

            # Link a note supplement to the newly created book
            link_res = self.module.link_or_create_material(
                work_root=work_root,
                subject="economy",
                mode="link_existing",
                title="MSP Procurement Update Notes",
                content="# MSP Update\n\nWheat procurement figures for 2025-26.\n",
                target_book_id=book_id,
                material_type="notes",
            )
            self.assertIsInstance(link_res, dict)
            self.assertTrue(link_res.get("ok"), f"Expected link_existing ok=True, got: {link_res}")

            supplements_dir = book_dir / "supplements"
            self.assertTrue(
                supplements_dir.is_dir(),
                f"Missing supplements directory: {supplements_dir}",
            )
            supp_files = sorted(supplements_dir.glob("*.md"))
            self.assertEqual(
                len(supp_files),
                1,
                f"Expected 1 supplement .md file, found: {supp_files}",
            )
            self.assertIn("Wheat procurement", supp_files[0].read_text(encoding="utf-8"))

            meta = json.loads((book_dir / "step0_meta.json").read_text(encoding="utf-8"))
            linked = meta.get("linked_materials")
            self.assertIsInstance(
                linked,
                list,
                f"step0_meta.json must contain linked_materials list, got: {meta}",
            )
            self.assertEqual(len(linked), 1)
            entry = linked[0]
            self.assertIsInstance(entry, dict)
            self.assertRegex(
                str(entry.get("sha256", "")),
                _SHA256_RE,
                f"linked_materials entry must record valid sha256, got: {entry}",
            )

            # Missing target_book_id must return ok: False
            missing_target_res = self.module.link_or_create_material(
                work_root=work_root,
                subject="economy",
                mode="link_existing",
                title="Orphan Supplement",
                content="# Orphan\n\nNo target book id supplied.\n",
                target_book_id="",
                material_type="notes",
            )
            self.assertIsInstance(missing_target_res, dict)
            self.assertIs(
                missing_target_res.get("ok"),
                False,
                f"Missing target_book_id must return ok: False, got: {missing_target_res}",
            )

    def test_rejects_path_traversal_and_invalid_subject(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work_root = Path(tmp) / "work"
            for bad_subject in ("../evil", "Bad Subject!"):
                with self.subTest(subject=bad_subject):
                    res = self.module.link_or_create_material(
                        work_root=work_root,
                        subject=bad_subject,
                        mode="new_book",
                        title="Invalid Subject Test",
                        content="# Test\n\nShould be rejected.\n",
                        material_type="book",
                    )
                    self.assertIsInstance(res, dict)
                    self.assertIs(
                        res.get("ok"),
                        False,
                        f"Invalid subject {bad_subject!r} must be rejected, got: {res}",
                    )
                    self.assertFalse(
                        (work_root / "evil").exists(),
                        "Path traversal must not create directories outside work/subjects/",
                    )

    def test_list_linked_materials_returns_accurate_counts(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work_root = Path(tmp) / "work"
            book_res = self.module.link_or_create_material(
                work_root=work_root,
                subject="economy",
                mode="new_book",
                title="Fiscal Policy Handbook",
                content="# Fiscal Policy\n\nDeficit and debt overview.\n",
                material_type="book",
            )
            self.assertTrue(book_res.get("ok"))

            books_dir = work_root / "subjects" / "economy" / "books"
            book_dir = next(p for p in books_dir.iterdir() if p.is_dir())
            book_id = book_res.get("book_id") or book_res.get("slug") or book_dir.name

            supp_res = self.module.link_or_create_material(
                work_root=work_root,
                subject="economy",
                mode="link_existing",
                title="FRBM Amendment Notes",
                content="# FRBM\n\nTarget glide path.\n",
                target_book_id=book_id,
                material_type="notes",
            )
            self.assertTrue(supp_res.get("ok"))

            ca_res = self.module.link_or_create_material(
                work_root=work_root,
                subject="economy",
                mode="new_book",
                title="RBI MPC Policy April 2026",
                content="# RBI MPC\n\nPolicy repo rate held steady.\n",
                material_type="current_affairs",
            )
            self.assertTrue(ca_res.get("ok"))

            summary = self.module.list_linked_materials(work_root=work_root, subject="economy")
            self.assertIsInstance(summary, dict)
            self.assertIn("books", summary)
            self.assertIsInstance(summary["books"], list)
            self.assertEqual(len(summary["books"]), 1)
            self.assertEqual(summary.get("linked_count"), 1)
            self.assertEqual(summary.get("current_count"), 1)

    def test_book_md_index_sync_books_list_format_new_book_and_link_existing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work_root = Path(tmp) / "work"
            index_path = Path(tmp) / "storage" / "book_md_index.json"
            index_path.parent.mkdir(parents=True, exist_ok=True)
            index_path.write_text(json.dumps({"books": []}, indent=2), encoding="utf-8")

            book_res = self.module.link_or_create_material(
                work_root=work_root,
                subject="economy",
                mode="new_book",
                title="Public Finance Primer",
                content="# Public Finance\n\nTaxation and expenditure overview.\n",
                material_type="book",
                book_md_index_path=index_path,
            )
            self.assertTrue(book_res.get("ok"), f"Expected ok=True, got: {book_res}")
            slug = book_res["book_slug"]

            idx_data = json.loads(index_path.read_text(encoding="utf-8"))
            self.assertIsInstance(idx_data.get("books"), list)
            matched = [b for b in idx_data["books"] if b.get("id") == slug]
            self.assertEqual(len(matched), 1)
            entry = matched[0]
            self.assertEqual(entry.get("title"), "Public Finance Primer")
            self.assertEqual(entry.get("subject"), "economy")
            self.assertIs(entry.get("md_ready"), True)
            self.assertEqual(entry.get("status"), "COMPLETED")
            self.assertEqual(entry.get("material_type"), "book")
            self.assertEqual(entry.get("linked_materials_count"), 0)
            self.assertRegex(str(entry.get("source_sha256", "")), _SHA256_RE)
            self.assertTrue(Path(entry["md_path"]).is_file())

            link_res = self.module.link_or_create_material(
                work_root=work_root,
                subject="economy",
                mode="link_existing",
                title="GST Council Update Notes",
                content="# GST Council\n\nRate rationalization decisions.\n",
                target_book_id=slug,
                material_type="notes",
                book_md_index_path=index_path,
            )
            self.assertTrue(link_res.get("ok"), f"Expected ok=True, got: {link_res}")

            idx_after = json.loads(index_path.read_text(encoding="utf-8"))
            matched_after = [b for b in idx_after["books"] if b.get("id") == slug]
            self.assertEqual(len(matched_after), 1)
            self.assertEqual(matched_after[0].get("linked_materials_count"), 1)
            self.assertTrue(
                isinstance(matched_after[0].get("last_linked_at"), str)
                and len(matched_after[0]["last_linked_at"]) > 0
            )

    def test_book_md_index_sync_dict_keyed_format_new_book_and_link_existing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            work_root = Path(tmp) / "work"
            index_path = Path(tmp) / "storage" / "book_md_index.json"
            index_path.parent.mkdir(parents=True, exist_ok=True)
            index_path.write_text(
                json.dumps(
                    {
                        "legacy_book": {
                            "id": "legacy_book",
                            "title": "Legacy Book",
                            "subject": "economy",
                            "md_ready": True,
                            "status": "COMPLETED",
                            "linked_materials_count": 0,
                        }
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )

            book_res = self.module.link_or_create_material(
                work_root=work_root,
                subject="economy",
                mode="new_book",
                title="Monetary Policy Notes",
                content="# RBI Tools\n\nCRR and SLR basics.\n",
                material_type="notes",
                book_md_index_path=index_path,
            )
            self.assertTrue(book_res.get("ok"))
            slug = book_res["book_slug"]

            idx_data = json.loads(index_path.read_text(encoding="utf-8"))
            self.assertIn("legacy_book", idx_data)
            self.assertIn(slug, idx_data)
            self.assertEqual(idx_data[slug]["id"], slug)
            self.assertEqual(idx_data[slug]["material_type"], "notes")
            self.assertEqual(idx_data[slug]["linked_materials_count"], 0)
            self.assertIs(idx_data[slug]["md_ready"], True)

            link_res = self.module.link_or_create_material(
                work_root=work_root,
                subject="economy",
                mode="link_existing",
                title="Liquidity Operations Addendum",
                content="# SDF\n\nStanding Deposit Facility overview.\n",
                target_book_id=slug,
                material_type="notes",
                book_md_index_path=index_path,
            )
            self.assertTrue(link_res.get("ok"))

            idx_after = json.loads(index_path.read_text(encoding="utf-8"))
            self.assertEqual(idx_after[slug].get("linked_materials_count"), 1)
            self.assertTrue(bool(idx_after[slug].get("last_linked_at")))


class TestStep1TocValidationFixer(unittest.TestCase):
    """Tests for step1/fix_toc_validation.py."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.module = _load_module_from_path(
            "step1_fix_toc_validation",
            STEP1_DIR / "fix_toc_validation.py",
        )

    @staticmethod
    def _sample_nested_skeleton() -> Dict[str, Any]:
        return {
            "subject": "economy",
            "nodes": [
                {
                    "id": "u1",
                    "title": "Unit 1: Macroeconomics",
                    "status": "COVERED",
                    "sources": ["book_macro_01"],
                    "children": [
                        {
                            "id": "u1_s1",
                            "title": "National Income Accounting",
                            "status": "COVERED",
                            "sources": ["book_macro_01"],
                            "children": [
                                {
                                    "id": "u1_s1_g1",
                                    "title": "Green GDP Estimation",
                                    "status": "GAP",
                                    "gap": True,
                                    "sources": [],
                                }
                            ],
                        },
                        {
                            "id": "u1_s2",
                            "title": "Informal Sector Measurement",
                            "status": "GAP",
                            "gap": True,
                            "sources": [],
                        },
                    ],
                }
            ],
        }

    @staticmethod
    def _sample_toc_rows() -> List[Dict[str, Any]]:
        return [
            {
                "id": "toc_01",
                "title": "Chapter 1: Agriculture and Cropping",
                "origin": "printed_contents",
                "reader": "printed_contents",
                "source_kind": "toc",
            },
            {
                "id": "toc_02",
                "title": "Chapter 2: Irrigation Systems",
                "origin": "contents_block",
                "reader": "contents_block",
                "source_kind": "toc",
            },
            {
                "id": "toc_03",
                "title": "Topic 3: Food Security and PDS",
                "origin": "derived_topic",
                "reader": "derived_topic",
                "source_kind": "toc",
            },
            {
                "id": "toc_04",
                "title": "Box 1.2: Inline Body Subheading",
                "origin": "body_text",
                "source_kind": "body_text",
                "promoted_from_body": True,
            },
            {
                "id": "toc_05",
                "title": "Table 4.3: Promoted Body Heading",
                "origin": "body_heading",
                "source_kind": "body_text",
                "promoted_from_body": True,
            },
        ]

    def test_repair_skeleton_kinds_stamps_all_nested_nodes(self) -> None:
        skeleton = self._sample_nested_skeleton()
        result = self.module.repair_skeleton_kinds(skeleton)

        self.assertIsInstance(result, dict)
        repaired_skeleton = result.get("skeleton") if isinstance(result.get("skeleton"), dict) else skeleton
        c1_06 = result.get("c1_06_compliant", repaired_skeleton.get("c1_06_compliant"))
        self.assertIs(
            c1_06,
            True,
            f"Expected c1_06_compliant is True, got result={result}",
        )

        nodes = _iter_skeleton_nodes(repaired_skeleton)
        self.assertEqual(len(nodes), 4, f"Expected 4 nested nodes, found {len(nodes)}")
        by_id = {n["id"]: n for n in nodes}

        for node in nodes:
            self.assertIn(
                node.get("kind"),
                ("source_derived", "gap_candidate"),
                f"Node {node.get('id')} missing valid kind: {node}",
            )

        self.assertEqual(by_id["u1"]["kind"], "source_derived")
        self.assertEqual(by_id["u1_s1"]["kind"], "source_derived")
        self.assertEqual(by_id["u1_s1_g1"]["kind"], "gap_candidate")
        self.assertEqual(by_id["u1_s2"]["kind"], "gap_candidate")

    def test_quarantine_promoted_body_headings(self) -> None:
        rows = self._sample_toc_rows()
        result = self.module.quarantine_promoted_body_headings(rows)

        self.assertIsInstance(result, dict)
        cleaned_rows = result.get("cleaned_rows")
        quarantined_rows = result.get("quarantined_rows")

        self.assertIsInstance(cleaned_rows, list)
        self.assertIsInstance(quarantined_rows, list)
        self.assertEqual(result.get("quarantined_count"), 2)

        cleaned_ids = {r["id"] for r in cleaned_rows}
        quarantined_ids = {r["id"] for r in quarantined_rows}

        self.assertEqual(
            cleaned_ids,
            {"toc_01", "toc_02", "toc_03"},
            "printed_contents, contents_block, and derived_topic rows must remain untouched",
        )
        self.assertEqual(
            quarantined_ids,
            {"toc_04", "toc_05"},
            "Body-promoted rows must be quarantined",
        )

    def test_repair_subject_step1_artifacts_writes_pending_readiness(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            step1_economy_dir = Path(tmp) / "step1" / "economy"
            step1_economy_dir.mkdir(parents=True, exist_ok=True)

            (step1_economy_dir / "skeleton.json").write_text(
                json.dumps(self._sample_nested_skeleton(), indent=2),
                encoding="utf-8",
            )
            (step1_economy_dir / "toc.json").write_text(
                json.dumps({"subject": "economy", "rows": self._sample_toc_rows()}, indent=2),
                encoding="utf-8",
            )

            self.module.repair_subject_step1_artifacts(step1_economy_dir, dry_run=False)

            readiness_path = step1_economy_dir / "step1_pre_owner_readiness.json"
            self.assertTrue(
                readiness_path.is_file(),
                f"Expected readiness file at {readiness_path}",
            )
            readiness = json.loads(readiness_path.read_text(encoding="utf-8"))
            self.assertIsInstance(readiness, dict)
            self.assertEqual(
                readiness.get("owner_gate_status"),
                "PENDING",
                f"Owner gate must remain PENDING, got: {readiness}",
            )
            self.assertIs(
                readiness.get("auto_signed"),
                False,
                f"Owner gate must never be auto-signed (auto_signed must be False), got: {readiness}",
            )


class TestServerAndSkillsContracts(unittest.TestCase):
    """Static contract tests for step0/server.py and .agent/skills/."""

    @staticmethod
    def _extract_route_block(source: str, route: str, window: int = 2500) -> str:
        idx = source.find(route)
        if idx == -1:
            return ""
        return source[idx : idx + window]

    def test_server_py_step0_linking_and_json_cap(self) -> None:
        server_path = STEP0_DIR / "server.py"
        self.assertTrue(server_path.is_file(), f"Missing {server_path}")
        source = server_path.read_text(encoding="utf-8")

        self.assertIn(
            "/api/step0/link-material",
            source,
            "step0/server.py must expose /api/step0/link-material",
        )
        self.assertIn(
            "/api/step0/linked-materials",
            source,
            "step0/server.py must expose /api/step0/linked-materials",
        )

        # The old per-route 16 MB whitelist was removed: every JSON POST body,
        # /api/step0/link-material included, is capped by MAX_JSON_BYTES (2 MB).
        self.assertIn(
            "MAX_JSON_BYTES = 2097152",
            source,
            "step0/server.py must define the 2 MB MAX_JSON_BYTES JSON cap",
        )
        legacy_whitelist = re.compile(
            r"/api/step0/link-material[^\n]*\n?\s*[^\n]*16777216"
            r"|16777216[^\n]*\n?\s*[^\n]*/api/step0/link-material",
            re.MULTILINE,
        )
        self.assertIsNone(
            legacy_whitelist.search(source),
            "The removed 16MB (16777216) whitelist for /api/step0/link-material must not return",
        )

    def test_server_py_step1_acceptance_and_step2_subject_awareness(self) -> None:
        server_path = STEP0_DIR / "server.py"
        source = server_path.read_text(encoding="utf-8")

        self.assertIn(
            "STEP1_ACCEPTED",
            source,
            "Step 1 acceptance routes must wire STEP1_ACCEPTED state",
        )
        self.assertIn(
            "toc_frozen",
            source,
            "Step 1 acceptance routes must wire toc_frozen",
        )
        self.assertIn(
            "step2_ready",
            source,
            "Step 1 acceptance routes must wire step2_ready",
        )

        for route in (
            "/api/step2/run-build",
            "/api/step2/ai-place",
            "/api/step2/apply-ai",
        ):
            with self.subTest(route=route):
                block = self._extract_route_block(source, route, window=1800)
                self.assertTrue(block, f"Missing route {route} in step0/server.py")
                self.assertIn(
                    "subject",
                    block,
                    f"Route {route} must be subject-aware in step0/server.py",
                )

    def test_server_py_preserves_port_8089_research_reideate_and_manual_gates(self) -> None:
        server_path = STEP0_DIR / "server.py"
        source = server_path.read_text(encoding="utf-8")

        self.assertIn("8089", source, "Port 8089 must be preserved in step0/server.py")
        self.assertIn(
            "/api/step1/independent-research",
            source,
            "/api/step1/independent-research must be preserved",
        )
        self.assertIn(
            "reideate_prompt",
            source,
            "reideate_prompt must be preserved",
        )
        self.assertIsNone(
            re.search(r"""['"]auto_signed['"]\s*:\s*True\b""", source),
            "Owner gates must never be auto-signed (auto_signed: True forbidden)",
        )

    def test_server_py_b021_frozen_toc_guard_and_force_unfreeze(self) -> None:
        server_path = STEP0_DIR / "server.py"
        source = server_path.read_text(encoding="utf-8")

        block = self._extract_route_block(source, "('/api/step1/build', '/api/step1/match')", window=5000)
        self.assertTrue(block, "Missing /api/step1/build and /api/step1/match route block")
        delta_idx = block.find("if s1_mode == 'delta':")
        guard_idx = block.find("force_unfreeze")
        build_idx = block.find("svc.build(")
        self.assertGreater(delta_idx, -1, "Missing delta mode branch")
        self.assertGreater(guard_idx, delta_idx, "B-021 force_unfreeze guard must appear after delta branch")
        self.assertGreater(build_idx, guard_idx, "B-021 guard must run before full svc.build()")
        self.assertIn("409", block[delta_idx:build_idx])
        self.assertIn("toc_frozen", block[delta_idx:build_idx])
        self.assertIn(
            'TOC is locked/frozen for this subject. Run mode="delta" to incorporate new material without breaking locked nodes, or pass force_unfreeze=true.',
            block[delta_idx:build_idx],
        )

    def test_server_py_b022a_link_material_syncs_index_and_scans(self) -> None:
        server_path = STEP0_DIR / "server.py"
        source = server_path.read_text(encoding="utf-8")

        block = self._extract_route_block(source, "if self.path == '/api/step0/link-material':", window=1800)
        self.assertTrue(block, "Missing /api/step0/link-material route block")
        self.assertIn("book_md_index_path=store.storage / 'book_md_index.json'", block)
        self.assertIn("store.scan()", block)

    def test_server_py_b022b_step1_repair_route(self) -> None:
        server_path = STEP0_DIR / "server.py"
        source = server_path.read_text(encoding="utf-8")

        self.assertIn("repair_subject_step1_artifacts", source)
        self.assertIn("step1.fix_toc_validation", source)
        block = self._extract_route_block(source, "if self.path == '/api/step1/repair':", window=2000)
        self.assertTrue(block, "Missing POST /api/step1/repair route block in server.py")
        self.assertIn("503", block)
        self.assertIn("400", block)
        self.assertIn("_step1_root(", block)
        self.assertIn("dry_run", block)
        self.assertIn("'owner_gate_status': 'PENDING'", block)
        self.assertIn("'auto_signed': False", block)

    def test_agent_skills_exist_with_valid_yaml_frontmatter(self) -> None:
        skills_dir = _find_skills_dir()
        self.assertIsNotNone(
            skills_dir,
            "Expected .agent/skills/ directory in release_bundle or paper new nov",
        )
        assert skills_dir is not None

        for skill_name in REQUIRED_SKILL_NAMES:
            with self.subTest(skill=skill_name):
                skill_file = skills_dir / skill_name / "SKILL.md"
                self.assertTrue(skill_file.is_file(), f"Missing skill file: {skill_file}")
                text = skill_file.read_text(encoding="utf-8")
                fm_match = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.DOTALL)
                self.assertIsNotNone(
                    fm_match,
                    f"{skill_file} must begin with YAML frontmatter delimited by ---",
                )
                assert fm_match is not None
                frontmatter = fm_match.group(1)
                self.assertRegex(
                    frontmatter,
                    r"(?m)^name:\s*\S+",
                    f"{skill_file} frontmatter missing non-empty name:",
                )
                self.assertRegex(
                    frontmatter,
                    r"(?m)^description:\s*\S+",
                    f"{skill_file} frontmatter missing non-empty description:",
                )

    def test_zero_en_and_em_dashes_in_test_file_and_agent_skills(self) -> None:
        files_to_check: List[Path] = [THIS_FILE]
        skills_dir = _find_skills_dir()
        if skills_dir is not None:
            for path in sorted(skills_dir.rglob("*")):
                if path.is_file() and not path.is_symlink():
                    files_to_check.append(path)

        offenders: List[str] = []
        for path in files_to_check:
            text = path.read_text(encoding="utf-8", errors="replace")
            en_count = text.count("\u2013")
            em_count = text.count("\u2014")
            if en_count or em_count:
                offenders.append(f"{path.name} (en={en_count}, em={em_count})")

        self.assertEqual(
            offenders,
            [],
            f"Forbidden U+2013/U+2014 dashes detected in: {', '.join(offenders)}",
        )


if __name__ == "__main__":
    unittest.main()
