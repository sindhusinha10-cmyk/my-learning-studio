"""Allure traceability plugin for kilo-qa.

Requires every traced test case to declare subject_slug, feature_id,
linked_story_id, linked_ac_id, and ai_thought_test_design.
Exports testing/reports/allure_summary.json consumable by
/api/v2/subjects/{slug}/reports/traceability.

Usage:
    pytest --subject economy    # traced tests for one subject only
    pytest --all                # all traced tests across all subjects

    @allure_trace(
        subject_slug="economy",
        feature_id="step1.build",
        linked_story_id="US-01",
        linked_ac_id="AC-1",
        ai_thought_test_design="Guards the lock-collision edge case under concurrency",
    )
    def test_xxx(): ...
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import pytest

TRACE_ATTR = "_allure_trace"

TESTING_DIR = Path(__file__).resolve().parent
REPORTS_DIR = TESTING_DIR / "reports"
SUMMARY_PATH = REPORTS_DIR / "allure_summary.json"


def allure_trace(
    *,
    subject_slug: str,
    feature_id: str,
    linked_story_id: str,
    linked_ac_id: str,
    ai_thought_test_design: str,
):
    """Decorator recording traceability metadata on a test function."""

    def deco(fn):
        fn._allure_trace = {
            "subject_slug": subject_slug,
            "feature_id": feature_id,
            "linked_story_id": linked_story_id,
            "linked_ac_id": linked_ac_id,
            "ai_thought_test_design": ai_thought_test_design,
        }
        return fn

    return deco


def pytest_addoption(parser):
    group = parser.getgroup("allure-trace")
    group.addoption(
        "--subject",
        action="store",
        default=None,
        help="Run only traced tests for this subject slug.",
    )
    group.addoption(
        "--all",
        action="store_true",
        default=False,
        help="Run all traced tests across all subjects.",
    )


class AllureTracePlugin:
    def __init__(self, config):
        self.config = config
        self.subject = config.getoption("subject")
        self.run_all = bool(config.getoption("all"))
        self.traced = {}
        self.order = []

    def pytest_collection_modifyitems(self, session, config, items):
        if self.subject is None and not self.run_all:
            return
        keep = []
        for item in items:
            meta = getattr(getattr(item, "function", None), TRACE_ATTR, None)
            if meta is None:
                keep.append(item)
                continue
            if self.run_all or meta.get("subject_slug") == self.subject:
                keep.append(item)
        deselected = [i for i in items if i not in keep]
        if deselected:
            session.items[:] = keep
            config.hook.pytest_deselected(items=deselected)

    @pytest.hookimpl(hookwrapper=True)
    def pytest_runtest_makereport(self, item, call):
        outcome = yield
        report = outcome.get_result()
        if report.when != "call":
            return
        meta = getattr(getattr(item, "function", None), TRACE_ATTR, None)
        if meta is None:
            return
        entry = {
            "node_id": report.nodeid,
            "subject_slug": meta.get("subject_slug"),
            "feature_id": meta.get("feature_id"),
            "linked_story_id": meta.get("linked_story_id"),
            "linked_ac_id": meta.get("linked_ac_id"),
            "ai_thought_test_design": meta.get("ai_thought_test_design"),
            "status": report.outcome,
            "duration_ms": int(getattr(report, "duration", 0) * 1000),
            "file": str(item.fspath),
            "function": item.name,
        }
        if report.nodeid in self.traced:
            self.traced[report.nodeid].update(entry)
        else:
            self.traced[report.nodeid] = entry
            self.order.append(report.nodeid)

    def pytest_unconfigure(self, config):
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        summary = {
            "subject": self.subject,
            "run_all": self.run_all,
            "total_traced": len(self.order),
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "test_cases": [self.traced[nid] for nid in self.order],
        }
        SUMMARY_PATH.write_text(json.dumps(summary, indent=2), encoding="utf-8")


def pytest_configure(config):
    plugin = AllureTracePlugin(config)
    config._allure_trace_plugin = plugin
    config.pluginmanager.register(plugin, "allure-trace-plugin")


def pytest_unconfigure(config):
    plugin = getattr(config, "_allure_trace_plugin", None)
    if plugin is not None:
        plugin.pytest_unconfigure(config)
