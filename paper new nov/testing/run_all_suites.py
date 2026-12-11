"""Run each MPPSC Factory Studio test kind separately with Allure or JUnit XML reporting.

Kinds: unit, integration, e2e, ui.
Each kind runs under its own pytest process when pytest is installed, with guarded
--alluredir (only when allure_pytest is installed) and automatic JUnit XML fallback.
When the pytest CLI is not installed on the host, a stdlib fallback discovers and runs
all test_*.py modules with lightweight tmp_path/monkeypatch/raises support and writes
the same JUnit XML + summary.json outputs so counts are always honestly recorded.
"""
from __future__ import annotations

import contextlib
import importlib.machinery
import importlib.util
import inspect
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import traceback
import types
import unittest
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TESTING_DIR = Path(__file__).resolve().parent
ALLURE_RESULTS_ROOT = TESTING_DIR / "allure-results"
ALLURE_REPORT_ROOT = TESTING_DIR / "allure-report"

KINDS = ("unit", "integration", "e2e", "ui")
PYTHON = sys.executable
def _has_real_pytest() -> bool:
    existing = sys.modules.get("pytest")
    if existing is not None and getattr(existing, "_is_stdlib_shim", False):
        return False
    try:
        return importlib.util.find_spec("pytest") is not None
    except (ValueError, ModuleNotFoundError):
        return False


HAS_PYTEST = _has_real_pytest()
HAS_ALLURE_PLUGIN = importlib.util.find_spec("allure_pytest") is not None


class _FallbackSkipped(Exception):
    """Raised by the stdlib fallback shim when a test calls pytest.skip()."""


class _FallbackMonkeyPatch:
    """Minimal stdlib replacement for pytest.MonkeyPatch."""

    def __init__(self) -> None:
        self._undo_stack: list[tuple] = []

    def setattr(self, target, name, value=..., raising: bool = True) -> None:
        if isinstance(target, str):
            parts = target.rsplit(".", 1)
            if len(parts) != 2:
                raise ValueError(f"Invalid dotted target: {target}")
            mod = __import__(parts[0], fromlist=[parts[1]])
            target, value, name = mod, name, parts[1]
        sentinel = object()
        old = getattr(target, name, sentinel)
        if old is sentinel and raising:
            raise AttributeError(f"{target!r} has no attribute {name!r}")
        setattr(target, name, value)
        self._undo_stack.append(("attr", target, name, old, sentinel))

    def delattr(self, target, name, raising: bool = True) -> None:
        sentinel = object()
        old = getattr(target, name, sentinel)
        if old is sentinel:
            if raising:
                raise AttributeError(f"{target!r} has no attribute {name!r}")
            return
        delattr(target, name)
        self._undo_stack.append(("attr", target, name, old, sentinel))

    def setitem(self, mapping, name, value) -> None:
        sentinel = object()
        old = mapping.get(name, sentinel)
        mapping[name] = value
        self._undo_stack.append(("item", mapping, name, old, sentinel))

    def delitem(self, mapping, name, raising: bool = True) -> None:
        sentinel = object()
        old = mapping.get(name, sentinel)
        if old is sentinel:
            if raising:
                raise KeyError(name)
            return
        del mapping[name]
        self._undo_stack.append(("item", mapping, name, old, sentinel))

    def setenv(self, name: str, value: str, prepend: str | None = None) -> None:
        old = os.environ.get(name)
        if prepend and old:
            value = value + prepend + old
        os.environ[name] = value
        self._undo_stack.append(("env", name, old))

    def delenv(self, name: str, raising: bool = True) -> None:
        old = os.environ.get(name)
        if old is None:
            if raising:
                raise KeyError(name)
            return
        del os.environ[name]
        self._undo_stack.append(("env", name, old))

    def chdir(self, path) -> None:
        old = os.getcwd()
        os.chdir(str(path))
        self._undo_stack.append(("chdir", old))

    def syspath_prepend(self, path) -> None:
        old = list(sys.path)
        sys.path.insert(0, str(path))
        self._undo_stack.append(("syspath", old))

    def undo(self) -> None:
        while self._undo_stack:
            entry = self._undo_stack.pop()
            kind = entry[0]
            if kind == "attr":
                _, target, name, old, sentinel = entry
                if old is sentinel:
                    if hasattr(target, name):
                        delattr(target, name)
                else:
                    setattr(target, name, old)
            elif kind == "item":
                _, mapping, name, old, sentinel = entry
                if old is sentinel:
                    mapping.pop(name, None)
                else:
                    mapping[name] = old
            elif kind == "env":
                _, name, old = entry
                if old is None:
                    os.environ.pop(name, None)
                else:
                    os.environ[name] = old
            elif kind == "chdir":
                os.chdir(entry[1])
            elif kind == "syspath":
                sys.path[:] = entry[1]


class _FallbackExceptionInfo:
    def __init__(self) -> None:
        self.value: BaseException | None = None
        self.type: type[BaseException] | None = None


@contextlib.contextmanager
def _fallback_raises(expected_exception, match: str | None = None):
    info = _FallbackExceptionInfo()
    try:
        yield info
    except expected_exception as exc:
        info.value = exc
        info.type = type(exc)
        if match is not None and not re.search(match, str(exc)):
            raise AssertionError(
                f"Regex pattern {match!r} did not match {str(exc)!r}"
            ) from exc
    else:
        raise AssertionError(f"DID NOT RAISE {expected_exception!r}")


class _FallbackMark:
    def skip(self, reason: str = ""):
        def _deco(fn):
            def _wrapped(*args, **kwargs):
                raise _FallbackSkipped(reason or "skipped")
            _wrapped.__name__ = getattr(fn, "__name__", "skipped_test")
            _wrapped.__module__ = getattr(fn, "__module__", "")
            return _wrapped
        return _deco

    def skipif(self, condition: bool, reason: str = ""):
        if condition:
            return self.skip(reason)
        return lambda fn: fn

    def __getattr__(self, _name: str):
        def _maker(*_args, **_kwargs):
            return lambda fn: fn
        return _maker


def _install_pytest_shim() -> bool:
    """Install a minimal stdlib pytest shim into sys.modules when pytest is absent."""
    if "pytest" in sys.modules:
        return False
    shim = types.ModuleType("pytest")
    shim.__spec__ = importlib.machinery.ModuleSpec("pytest", loader=None)
    shim._is_stdlib_shim = True
    shim.MonkeyPatch = _FallbackMonkeyPatch
    shim.raises = _fallback_raises
    shim.skip = lambda reason="": (_ for _ in ()).throw(_FallbackSkipped(reason))
    shim.fail = lambda msg="": (_ for _ in ()).throw(AssertionError(msg))
    shim.fixture = lambda *args, **kwargs: (
        args[0] if (len(args) == 1 and callable(args[0]) and not kwargs) else (lambda fn: fn)
    )
    shim.mark = _FallbackMark()
    shim.approx = lambda expected, rel=1e-6, abs=1e-12: expected
    sys.modules["pytest"] = shim
    return True


def discover_test_targets(kind: str) -> list[Path]:
    """Return test directories for a kind.

    For unit, includes testing/unit (if present) plus step*/tests directories that
    contain test_*.py files (covering step1/tests/test_step0_amend_and_step1.py,
    step1/tests/test_step1_toc_quality_guards.py,
    step3/tests/test_visual_showcase_and_curation.py, etc.).
    For integration, includes testing/integration (covering
    test_pipeline_e2e_modern.py and test_e2e_step0_to_step4_local.py when present).
    """
    targets: list[Path] = []
    primary = TESTING_DIR / kind
    if primary.is_dir() and any(primary.rglob("test_*.py")):
        targets.append(primary)
    if kind == "unit":
        for stage in ("step0", "step1", "step2", "step3", "step4", "step5"):
            stage_dir = ROOT / stage / "tests"
            if stage_dir.is_dir() and any(stage_dir.rglob("test_*.py")) and stage_dir not in targets:
                targets.append(stage_dir)
    return targets


def discover_test_files(test_targets: list[Path]) -> list[Path]:
    files: list[Path] = []
    seen: set[Path] = set()
    for target in test_targets:
        candidates = (
            [target]
            if target.is_file() and target.name.startswith("test_") and target.suffix == ".py"
            else sorted(target.rglob("test_*.py")) if target.is_dir() else []
        )
        for path in candidates:
            if "__pycache__" in path.parts:
                continue
            resolved = path.resolve()
            if resolved not in seen:
                seen.add(resolved)
                files.append(path)
    return files


def count_allure_results(results_dir: Path) -> dict[str, int]:
    counts = {"passed": 0, "failed": 0, "skipped": 0, "errors": 0}
    if not results_dir.is_dir():
        return counts
    for path in sorted(results_dir.glob("*-result.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            counts["errors"] += 1
            continue
        status = str(data.get("status", "")).lower()
        if status == "passed":
            counts["passed"] += 1
        elif status == "failed":
            counts["failed"] += 1
        elif status == "skipped":
            counts["skipped"] += 1
        else:
            counts["errors"] += 1
    return counts


def count_junit_xml(junit_path: Path) -> dict[str, int]:
    counts = {"passed": 0, "failed": 0, "skipped": 0, "errors": 0}
    if not junit_path.is_file():
        return counts
    try:
        tree = ET.parse(junit_path)
        root = tree.getroot()
    except Exception:
        counts["errors"] += 1
        return counts
    suites = [root] if root.tag == "testsuite" else list(root.findall("testsuite"))
    for suite in suites:
        tests = int(suite.attrib.get("tests", 0))
        failures = int(suite.attrib.get("failures", 0))
        errors = int(suite.attrib.get("errors", 0))
        skipped = int(suite.attrib.get("skipped", 0))
        counts["failed"] += failures
        counts["errors"] += errors
        counts["skipped"] += skipped
        counts["passed"] += max(0, tests - failures - errors - skipped)
    return counts


def _write_junit_xml(junit_path: Path, suite_name: str, cases: list[dict]) -> None:
    failures = sum(1 for c in cases if c["status"] == "failed")
    errors = sum(1 for c in cases if c["status"] == "errors")
    skipped = sum(1 for c in cases if c["status"] == "skipped")
    testsuites = ET.Element("testsuites")
    suite = ET.SubElement(
        testsuites,
        "testsuite",
        {
            "name": suite_name,
            "tests": str(len(cases)),
            "failures": str(failures),
            "errors": str(errors),
            "skipped": str(skipped),
        },
    )
    for case in cases:
        tc = ET.SubElement(
            suite,
            "testcase",
            {"classname": case["classname"], "name": case["name"]},
        )
        if case["status"] == "failed":
            el = ET.SubElement(tc, "failure", {"message": case.get("message", "AssertionError")})
            el.text = case.get("detail", "")
        elif case["status"] == "errors":
            el = ET.SubElement(tc, "error", {"message": case.get("message", "Error")})
            el.text = case.get("detail", "")
        elif case["status"] == "skipped":
            ET.SubElement(tc, "skipped", {"message": case.get("message", "skipped")})
    tree = ET.ElementTree(testsuites)
    tree.write(junit_path, encoding="utf-8", xml_declaration=True)


def run_stdlib_fallback(test_targets: list[Path], results_dir: Path, suite_name: str = "stdlib") -> tuple[int, dict[str, int]]:
    """Run discovered test_*.py files using Python stdlib when pytest is not installed."""
    if results_dir.exists():
        shutil.rmtree(results_dir)
    results_dir.mkdir(parents=True, exist_ok=True)
    junit_path = results_dir / "junit.xml"

    shim_installed = _install_pytest_shim()
    cases: list[dict] = []
    test_files = discover_test_files(test_targets)

    try:
        for idx, test_file in enumerate(test_files):
            rel = str(test_file.relative_to(ROOT)) if test_file.is_relative_to(ROOT) else str(test_file)
            orig_path = list(sys.path)
            orig_cwd = os.getcwd()
            mod_name = f"_stdlib_suite_{suite_name}_{idx}_{test_file.stem}"
            try:
                for p in (str(ROOT), str(test_file.parent)):
                    if p not in sys.path:
                        sys.path.insert(0, p)
                spec = importlib.util.spec_from_file_location(mod_name, test_file)
                if spec is None or spec.loader is None:
                    cases.append({
                        "classname": rel,
                        "name": "<load>",
                        "status": "errors",
                        "message": "Unable to load module spec",
                        "detail": rel,
                    })
                    continue
                mod = importlib.util.module_from_spec(spec)
                sys.modules[mod_name] = mod
                spec.loader.exec_module(mod)
            except _FallbackSkipped as exc:
                cases.append({
                    "classname": rel,
                    "name": "<module>",
                    "status": "skipped",
                    "message": str(exc) or "skipped",
                })
                continue
            except Exception as exc:
                tb = traceback.format_exc()
                print(f"[stdlib_fallback] ERROR importing {rel}: {exc}")
                cases.append({
                    "classname": rel,
                    "name": "<import>",
                    "status": "errors",
                    "message": str(exc),
                    "detail": tb,
                })
                continue
            finally:
                os.chdir(orig_cwd)

            try:
                # 1. Run unittest.TestCase subclasses if present
                for attr_name, obj in vars(mod).items():
                    if (
                        isinstance(obj, type)
                        and issubclass(obj, unittest.TestCase)
                        and obj is not unittest.TestCase
                        and obj.__module__ == mod.__name__
                    ):
                        loader = unittest.TestLoader()
                        ut_suite = loader.loadTestsFromTestCase(obj)
                        ut_result = unittest.TestResult()
                        ut_suite.run(ut_result)
                        failed_ids = {t.id(): tb for t, tb in ut_result.failures}
                        error_ids = {t.id(): tb for t, tb in ut_result.errors}
                        skipped_ids = {t.id(): reason for t, reason in ut_result.skipped}
                        for test_case in ut_suite:
                            tid = test_case.id()
                            tname = getattr(test_case, "_testMethodName", tid)
                            if tid in failed_ids:
                                cases.append({"classname": rel, "name": tname, "status": "failed", "message": "unittest failure", "detail": failed_ids[tid]})
                            elif tid in error_ids:
                                cases.append({"classname": rel, "name": tname, "status": "errors", "message": "unittest error", "detail": error_ids[tid]})
                            elif tid in skipped_ids:
                                cases.append({"classname": rel, "name": tname, "status": "skipped", "message": skipped_ids[tid]})
                            else:
                                cases.append({"classname": rel, "name": tname, "status": "passed"})

                # 2. Run module-level test_* functions
                for attr_name, obj in vars(mod).items():
                    if not (attr_name.startswith("test_") and callable(obj)):
                        continue
                    if getattr(obj, "__module__", None) != mod.__name__:
                        continue
                    sig = inspect.signature(obj)
                    mp = _FallbackMonkeyPatch()
                    with tempfile.TemporaryDirectory(prefix="mppsc_test_") as tmp_dir:
                        kwargs = {}
                        unsupported = []
                        for pname, param in sig.parameters.items():
                            if pname == "tmp_path":
                                kwargs[pname] = Path(tmp_dir)
                            elif pname == "monkeypatch":
                                kwargs[pname] = mp
                            elif param.default is inspect.Parameter.empty:
                                unsupported.append(pname)
                        if unsupported:
                            cases.append({
                                "classname": rel,
                                "name": attr_name,
                                "status": "skipped",
                                "message": f"unsupported pytest fixture(s): {', '.join(unsupported)}",
                            })
                            continue
                        try:
                            obj(**kwargs)
                        except _FallbackSkipped as exc:
                            cases.append({
                                "classname": rel,
                                "name": attr_name,
                                "status": "skipped",
                                "message": str(exc) or "skipped",
                            })
                        except AssertionError as exc:
                            tb = traceback.format_exc()
                            print(f"[stdlib_fallback] FAIL {rel}::{attr_name}: {exc}")
                            cases.append({
                                "classname": rel,
                                "name": attr_name,
                                "status": "failed",
                                "message": str(exc) or "AssertionError",
                                "detail": tb,
                            })
                        except Exception as exc:
                            tb = traceback.format_exc()
                            print(f"[stdlib_fallback] ERROR {rel}::{attr_name}: {exc}")
                            cases.append({
                                "classname": rel,
                                "name": attr_name,
                                "status": "errors",
                                "message": str(exc),
                                "detail": tb,
                            })
                        else:
                            cases.append({
                                "classname": rel,
                                "name": attr_name,
                                "status": "passed",
                            })
                        finally:
                            mp.undo()
            finally:
                os.chdir(orig_cwd)
                sys.path[:] = orig_path
                sys.modules.pop(mod_name, None)
    finally:
        if shim_installed:
            sys.modules.pop("pytest", None)

    _write_junit_xml(junit_path, suite_name, cases)
    counts = count_junit_xml(junit_path)
    rc = 0 if (counts["failed"] == 0 and counts["errors"] == 0) else 1
    return rc, counts


def run_pytest(test_targets: list[Path], results_dir: Path, suite_name: str = "suite") -> tuple[int, dict[str, int]]:
    if not HAS_PYTEST:
        return run_stdlib_fallback(test_targets, results_dir, suite_name=suite_name)

    if results_dir.exists():
        shutil.rmtree(results_dir)
    results_dir.mkdir(parents=True, exist_ok=True)
    junit_path = results_dir / "junit.xml"

    cmd = [
        PYTHON, "-m", "pytest",
        *[str(p) for p in test_targets],
        "-q",
        "--tb=short",
        "--continue-on-collection-errors",
        f"--junitxml={junit_path}",
    ]
    if HAS_ALLURE_PLUGIN:
        cmd.append(f"--alluredir={results_dir}")

    proc = subprocess.run(cmd, cwd=str(ROOT))
    counts = count_allure_results(results_dir) if HAS_ALLURE_PLUGIN else count_junit_xml(junit_path)
    if sum(counts.values()) == 0 and proc.returncode not in (0, 5):
        counts["errors"] += 1
    return proc.returncode, counts


def generate_html_report(results_dir: Path, report_dir: Path) -> bool:
    allure_cli = shutil.which("allure")
    if not allure_cli or not HAS_ALLURE_PLUGIN:
        return False
    report_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [allure_cli, "generate", str(results_dir), "-o", str(report_dir), "--clean"],
        check=False,
    )
    return (report_dir / "index.html").is_file()


def main() -> int:
    ALLURE_RESULTS_ROOT.mkdir(parents=True, exist_ok=True)
    ALLURE_REPORT_ROOT.mkdir(parents=True, exist_ok=True)

    kind_summaries: dict[str, dict] = {}
    overall = {"passed": 0, "failed": 0, "skipped": 0, "errors": 0, "total": 0}
    any_failure = False
    runner_name = "pytest" if HAS_PYTEST else "stdlib_fallback"

    for kind in KINDS:
        targets = discover_test_targets(kind)
        discovered_files = discover_test_files(targets)
        results_dir = ALLURE_RESULTS_ROOT / kind
        report_dir = ALLURE_REPORT_ROOT / kind

        entry: dict = {
            "kind": kind,
            "runner": runner_name,
            "pytest_available": HAS_PYTEST,
            "test_dirs": [str(t) for t in targets],
            "test_files": [str(f) for f in discovered_files],
            "allure_results_dir": str(results_dir),
            "allure_report_dir": str(report_dir),
            "allure_plugin_available": HAS_ALLURE_PLUGIN,
        }

        if not targets:
            entry.update({
                "suite_skipped": True,
                "reason": "no test files discovered for kind",
                "passed": 0, "failed": 0, "skipped": 0, "errors": 0, "total": 0,
                "pytest_rc": None,
                "report_html": None,
            })
            kind_summaries[kind] = entry
            print(f"[run_all_suites] {kind}: skipped (no tests discovered)")
            continue

        pytest_rc, counts = run_pytest(targets, results_dir, suite_name=kind)
        total = sum(counts.values())
        report_ok = generate_html_report(results_dir, report_dir)

        failing = counts["failed"] > 0 or counts["errors"] > 0
        if failing:
            any_failure = True

        entry.update({
            "suite_skipped": False,
            "passed": counts["passed"],
            "failed": counts["failed"],
            "skipped": counts["skipped"],
            "errors": counts["errors"],
            "total": total,
            "pytest_rc": pytest_rc,
            "report_html": str(report_dir / "index.html") if report_ok else None,
            "allure_cli_available": shutil.which("allure") is not None,
        })
        kind_summaries[kind] = entry

        for key in ("passed", "failed", "skipped", "errors"):
            overall[key] += counts[key]
        overall["total"] = sum(overall[key] for key in ("passed", "failed", "skipped", "errors"))

        status_word = "FAILED" if failing else "ok"
        print(
            f"[run_all_suites] {kind} ({runner_name}): {status_word} "
            f"(rc={pytest_rc}, passed={counts['passed']}, "
            f"failed={counts['failed']}, skipped={counts['skipped']}, "
            f"errors={counts['errors']})"
        )

    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "root": str(ROOT),
        "testing_dir": str(TESTING_DIR),
        "runner": runner_name,
        "pytest_available": HAS_PYTEST,
        "allure_results_root": str(ALLURE_RESULTS_ROOT),
        "allure_report_root": str(ALLURE_REPORT_ROOT),
        "kinds": kind_summaries,
        "overall": {
            **overall,
            "all_passed": not any_failure,
            "exit_code": 0 if not any_failure else 1,
        },
    }

    summary_path = ALLURE_REPORT_ROOT / "summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Summary JSON: {summary_path}")
    print(
        f"Overall: passed={overall['passed']} failed={overall['failed']} "
        f"skipped={overall['skipped']} errors={overall['errors']} total={overall['total']}"
    )
    return 1 if any_failure else 0


if __name__ == "__main__":
    raise SystemExit(main())
