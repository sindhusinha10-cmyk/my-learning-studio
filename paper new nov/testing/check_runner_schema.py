"""Deterministic schema and runner contract for per-sub-step check records.

This module is stdlib-only and importable by file path (it does not rely on any
package ``__init__.py``). It defines:

* the sub-step registry (29 sub-steps grouped by step),
* the five mandatory check categories,
* the allowed engine and status vocabularies,
* a strict validator for individual check records,
* ``write_substep_checks`` which persists one sub-step report with an honest
  summary derived from the actual records,
* ``build_step_rollup`` which aggregates every required sub-step report for a
  step and refuses to emit a green rollup when a sub-step is missing or a hard
  check failed.

Determinism: no timestamps, no randomness, no dict-order dependence. Records are
sorted by ``check_id`` and serialised with ``sort_keys=True, indent=2`` as UTF-8
with a trailing newline, so repeated calls with identical input produce
byte-identical files.

Owner gates are never written or signed by this module. It only reads and writes
report JSON under ``work/subjects/{slug}/reports/{step}/``.
"""
from __future__ import annotations

import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

SCHEMA_VERSION = "1.0"

# ---------------------------------------------------------------------------
# Sub-step registry
# ---------------------------------------------------------------------------

STEP_IDS = ("0", "1", "2", "2.5", "3", "4", "5")

SUBSTEP_REGISTRY = {
    "0": ("0A", "0B", "0C", "0D"),
    "1": ("1A", "1B", "1C", "1D", "1E", "1F"),
    "2": ("2A", "2B", "2C", "2D"),
    "2.5": ("2.5A", "2.5B", "2.5C"),
    "3": ("3A", "3B", "3C", "3D", "3E"),
    "4": ("4A", "4B", "4C"),
    "5": ("5A", "5B", "5C", "5D"),
}

# Convenience alias for other modules and tests.
SUBSTEP_IDS_BY_STEP = SUBSTEP_REGISTRY

ALL_SUBSTEP_IDS = tuple(
    substep for step in STEP_IDS for substep in SUBSTEP_REGISTRY[step]
)

SUBSTEP_TO_STEP = {
    substep: step for step in STEP_IDS for substep in SUBSTEP_REGISTRY[step]
}

# ---------------------------------------------------------------------------
# Categories, engines, statuses
# ---------------------------------------------------------------------------

CATEGORY_BUGS_ERRORS = "bugs_errors"
CATEGORY_COVERAGE = "coverage"
CATEGORY_COMPLETENESS = "completeness"
CATEGORY_CONSISTENCY = "consistency"
CATEGORY_QUALITY_IMPROVEMENT = "quality_improvement"

#: The five mandatory categories, in fixed order.
CHECK_CATEGORIES = (
    CATEGORY_BUGS_ERRORS,
    CATEGORY_COVERAGE,
    CATEGORY_COMPLETENESS,
    CATEGORY_CONSISTENCY,
    CATEGORY_QUALITY_IMPROVEMENT,
)

#: Human-readable scope for each category (documentation only).
CHECK_CATEGORY_SCOPES = {
    CATEGORY_BUGS_ERRORS: (
        "syntax, schema, mojibake, broken refs, XSS/font-floor, encoding"
    ),
    CATEGORY_COVERAGE: "syllabus units plus book source line/passage mapping",
    CATEGORY_COMPLETENESS: (
        "zero empty orphans, zero TBD/placeholders, required locators/companions"
    ),
    CATEGORY_CONSISTENCY: (
        "dates, facts, naming, text-vs-table match, India+MP framing"
    ),
    CATEGORY_QUALITY_IMPROVEMENT: (
        "editorial depth, chronological flow, exam utility, clarity 0-100"
    ),
}

ENGINE_DETERMINISTIC = "deterministic"
ENGINE_AI_CRITIC = "ai_critic"
ENGINE_HYBRID = "hybrid"

CHECK_ENGINES = (ENGINE_DETERMINISTIC, ENGINE_AI_CRITIC, ENGINE_HYBRID)

STATUS_PASS = "PASS"
STATUS_PARTIAL = "PARTIAL"
STATUS_STALE = "STALE"
STATUS_FAIL = "FAIL"
STATUS_FIXED_AND_PASS = "FIXED_AND_PASS"

CHECK_STATUSES = (
    STATUS_PASS,
    STATUS_PARTIAL,
    STATUS_STALE,
    STATUS_FAIL,
    STATUS_FIXED_AND_PASS,
)

#: Statuses that make a check a hard failure for rollup purposes.
HARD_FAIL_STATUSES = (STATUS_FAIL,)

SCORE_MIN = 0
SCORE_MAX = 100
MAX_FIX_ROUNDS = 3

# ---------------------------------------------------------------------------
# Record schema
# ---------------------------------------------------------------------------

REQUIRED_CHECK_FIELDS = (
    "check_id",
    "substep_id",
    "stop",
    "category",
    "engine",
    "status",
    "found_before",
    "fix_applied",
    "state_after",
    "score_before",
    "score_after",
    "fix_rounds",
    "evidence_files",
)

_STRING_FIELDS = ("check_id", "substep_id", "found_before", "fix_applied", "state_after")

SUBSTEP_REPORT_FILENAME_SUFFIX = "_checks.json"
STEP_ROLLUP_FILENAME = "step_consolidated_checks.json"

__all__ = [
    "SCHEMA_VERSION",
    "STEP_IDS",
    "SUBSTEP_REGISTRY",
    "SUBSTEP_IDS_BY_STEP",
    "ALL_SUBSTEP_IDS",
    "SUBSTEP_TO_STEP",
    "CHECK_CATEGORIES",
    "CHECK_CATEGORY_SCOPES",
    "CATEGORY_BUGS_ERRORS",
    "CATEGORY_COVERAGE",
    "CATEGORY_COMPLETENESS",
    "CATEGORY_CONSISTENCY",
    "CATEGORY_QUALITY_IMPROVEMENT",
    "CHECK_ENGINES",
    "ENGINE_DETERMINISTIC",
    "ENGINE_AI_CRITIC",
    "ENGINE_HYBRID",
    "CHECK_STATUSES",
    "STATUS_PASS",
    "STATUS_PARTIAL",
    "STATUS_STALE",
    "STATUS_FAIL",
    "STATUS_FIXED_AND_PASS",
    "HARD_FAIL_STATUSES",
    "SCORE_MIN",
    "SCORE_MAX",
    "MAX_FIX_ROUNDS",
    "REQUIRED_CHECK_FIELDS",
    "SUBSTEP_REPORT_FILENAME_SUFFIX",
    "STEP_ROLLUP_FILENAME",
    "CheckRunnerError",
    "CheckValidationError",
    "RollupError",
    "MissingSubstepReportError",
    "FailedCheckError",
    "validate_check_record",
    "validate_check_records",
    "substep_report_relpath",
    "substep_report_path",
    "step_rollup_path",
    "summarize_checks",
    "write_substep_checks",
    "load_substep_checks",
    "build_step_rollup",
]


# ---------------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------------


class CheckRunnerError(Exception):
    """Base error for this module."""


class CheckValidationError(CheckRunnerError, ValueError):
    """Raised when a check record violates the schema."""


class RollupError(CheckRunnerError):
    """Raised when a step rollup cannot be built honestly."""


class MissingSubstepReportError(RollupError):
    """Raised when a required sub-step report is missing or empty."""


class FailedCheckError(RollupError):
    """Raised when at least one hard check failed for the step."""


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _require(condition, message):
    if not condition:
        raise CheckValidationError(message)


def _validate_substep_id(substep_id, expected_substep_id, where):
    _require(
        isinstance(substep_id, str) and substep_id.strip(),
        "%s: 'substep_id' must be a non-empty string" % where,
    )
    _require(
        substep_id in SUBSTEP_TO_STEP,
        "%s: unknown substep_id %r (known: %s)"
        % (where, substep_id, ", ".join(ALL_SUBSTEP_IDS)),
    )
    if expected_substep_id is not None:
        _require(
            substep_id == expected_substep_id,
            "%s: wrong substep_id %r, expected %r"
            % (where, substep_id, expected_substep_id),
        )


def validate_check_record(record, expected_substep_id=None, index=0):
    """Validate one check record and return a normalised copy.

    ``expected_substep_id`` is optional; when supplied the record's
    ``substep_id`` must match it exactly. Raises :class:`CheckValidationError`
    with a clear message on any violation.
    """
    where = "check[%d]" % index
    _require(isinstance(record, dict), "%s: record must be a dict, got %s" % (where, type(record).__name__))

    for field in REQUIRED_CHECK_FIELDS:
        _require(
            field in record,
            "%s: missing required field %r" % (where, field),
        )

    check_id = record["check_id"]
    _require(
        isinstance(check_id, str) and check_id.strip(),
        "%s: 'check_id' must be a non-empty string" % where,
    )
    where = "check[%d] %s" % (index, check_id)

    _validate_substep_id(record["substep_id"], expected_substep_id, where)

    stop = record["stop"]
    _require(
        isinstance(stop, (str, bool, int)),
        "%s: 'stop' must be a string, bool or int" % where,
    )
    if isinstance(stop, str):
        _require(stop.strip() != "", "%s: 'stop' must not be an empty string" % where)

    category = record["category"]
    _require(
        isinstance(category, str) and category in CHECK_CATEGORIES,
        "%s: unknown category %r (allowed: %s)"
        % (where, category, ", ".join(CHECK_CATEGORIES)),
    )

    engine = record["engine"]
    _require(
        isinstance(engine, str) and engine in CHECK_ENGINES,
        "%s: unknown engine %r (allowed: %s)"
        % (where, engine, ", ".join(CHECK_ENGINES)),
    )

    status = record["status"]
    _require(
        isinstance(status, str) and status in CHECK_STATUSES,
        "%s: unknown status %r (allowed: %s)"
        % (where, status, ", ".join(CHECK_STATUSES)),
    )

    for field in _STRING_FIELDS:
        value = record[field]
        _require(
            isinstance(value, str) and value.strip(),
            "%s: %r must be a non-empty one-line string" % (where, field),
        )

    for field in ("score_before", "score_after"):
        value = record[field]
        _require(
            _is_int(value),
            "%s: %r must be an int, got %s" % (where, field, type(value).__name__),
        )
        _require(
            SCORE_MIN <= value <= SCORE_MAX,
            "%s: %r must be between %d and %d, got %d"
            % (where, field, SCORE_MIN, SCORE_MAX, value),
        )

    fix_rounds = record["fix_rounds"]
    _require(
        _is_int(fix_rounds),
        "%s: 'fix_rounds' must be an int, got %s" % (where, type(fix_rounds).__name__),
    )
    _require(
        0 <= fix_rounds <= MAX_FIX_ROUNDS,
        "%s: 'fix_rounds' must be between 0 and %d, got %d"
        % (where, MAX_FIX_ROUNDS, fix_rounds),
    )

    evidence = record["evidence_files"]
    _require(
        isinstance(evidence, list),
        "%s: 'evidence_files' must be a list of relative paths" % where,
    )
    for pos, item in enumerate(evidence):
        _require(
            isinstance(item, str) and item.strip(),
            "%s: 'evidence_files[%d]' must be a non-empty string" % (where, pos),
        )

    normalised = dict(record)
    normalised["evidence_files"] = list(evidence)
    return normalised


def validate_check_records(records, expected_substep_id=None):
    """Validate a list of check records; returns normalised copies sorted by check_id."""
    _require(
        isinstance(records, (list, tuple)),
        "checks must be a list of check records, got %s" % type(records).__name__,
    )
    normalised = [
        validate_check_record(record, expected_substep_id=expected_substep_id, index=idx)
        for idx, record in enumerate(records)
    ]
    normalised.sort(key=lambda item: (item["check_id"], item["category"]))
    return normalised


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------


def _reports_dir(repo_root, slug, step):
    root = Path(repo_root)
    return root / "work" / "subjects" / str(slug) / "reports" / str(step)


def substep_report_relpath(slug, step, substep_id):
    """Relative path (POSIX style) of a sub-step report."""
    return "work/subjects/%s/reports/%s/%s%s" % (
        slug,
        step,
        substep_id,
        SUBSTEP_REPORT_FILENAME_SUFFIX,
    )


def substep_report_path(repo_root, slug, step, substep_id):
    return Path(repo_root) / substep_report_relpath(slug, step, substep_id)


def step_rollup_path(repo_root, slug, step):
    return _reports_dir(repo_root, slug, step) / STEP_ROLLUP_FILENAME


# ---------------------------------------------------------------------------
# Serialisation helpers
# ---------------------------------------------------------------------------


def _average(total, count):
    """Deterministic half-up average rounded to 2 decimals."""
    if count <= 0:
        return 0.0
    value = (Decimal(total) / Decimal(count)).quantize(
        Decimal("0.01"), rounding=ROUND_HALF_UP
    )
    return float(value)


def _write_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, sort_keys=True, indent=2, ensure_ascii=False) + "\n"
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def _read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------


def summarize_checks(checks):
    """Honest summary derived only from the given (already validated) records."""
    records = list(checks)
    total = len(records)
    by_status = {status: 0 for status in CHECK_STATUSES}
    by_category = {category: 0 for category in CHECK_CATEGORIES}
    before_total = 0
    after_total = 0
    for record in records:
        by_status[record["status"]] += 1
        by_category[record["category"]] += 1
        before_total += record["score_before"]
        after_total += record["score_after"]

    return {
        "total_checks": total,
        "passed": by_status[STATUS_PASS],
        "fixed_and_pass": by_status[STATUS_FIXED_AND_PASS],
        "failed": by_status[STATUS_FAIL],
        "partial": by_status[STATUS_PARTIAL],
        "stale": by_status[STATUS_STALE],
        "avg_score_before": _average(before_total, total),
        "avg_score_after": _average(after_total, total),
        "categories_covered": [
            category for category in CHECK_CATEGORIES if by_category[category] > 0
        ],
        "counts_by_category": by_category,
        "counts_by_status": by_status,
    }


# ---------------------------------------------------------------------------
# Writers
# ---------------------------------------------------------------------------


def write_substep_checks(repo_root, slug, step, substep_id, checks, rollup_note=""):
    """Validate and persist one sub-step check report.

    Writes ``work/subjects/{slug}/reports/{step}/{substep_id}_checks.json`` and
    returns the payload dict that was written (including the derived summary).
    """
    _require(
        isinstance(slug, str) and slug.strip(),
        "slug must be a non-empty string",
    )
    _require(step in SUBSTEP_REGISTRY, "unknown step %r (known: %s)" % (step, ", ".join(STEP_IDS)))
    _require(
        substep_id in SUBSTEP_REGISTRY[step],
        "substep_id %r does not belong to step %r (known: %s)"
        % (substep_id, step, ", ".join(SUBSTEP_REGISTRY[step])),
    )
    _require(
        isinstance(rollup_note, str),
        "rollup_note must be a string",
    )

    records = validate_check_records(checks, expected_substep_id=substep_id)
    summary = summarize_checks(records)

    payload = {
        "schema_version": SCHEMA_VERSION,
        "slug": slug,
        "step": step,
        "substep_id": substep_id,
        "rollup_note": rollup_note,
        "checks": records,
        "summary": summary,
    }

    _write_json(substep_report_path(repo_root, slug, step, substep_id), payload)
    return payload


def load_substep_checks(repo_root, slug, step, substep_id):
    """Load and re-validate a persisted sub-step report."""
    path = substep_report_path(repo_root, slug, step, substep_id)
    if not path.is_file():
        raise MissingSubstepReportError(
            "missing required sub-step report: %s" % substep_report_relpath(slug, step, substep_id)
        )
    payload = _read_json(path)
    if not isinstance(payload, dict):
        raise MissingSubstepReportError("malformed sub-step report: %s" % path)
    records = validate_check_records(payload.get("checks"), expected_substep_id=substep_id)
    return records


def build_step_rollup(repo_root, slug, step):
    """Aggregate every required sub-step report for ``step`` into one rollup file.

    Raises :class:`MissingSubstepReportError` when a required sub-step report is
    absent or contains zero records, and :class:`FailedCheckError` when any hard
    check has status FAIL. Never emits a green rollup in those cases.
    """
    if step not in SUBSTEP_REGISTRY:
        raise RollupError("unknown step %r (known: %s)" % (step, ", ".join(STEP_IDS)))
    if not isinstance(slug, str) or not slug.strip():
        raise RollupError("slug must be a non-empty string")

    required = SUBSTEP_REGISTRY[step]
    missing = []
    empty = []
    failed = []
    per_substep = {}
    all_records = []

    for substep_id in required:
        path = substep_report_path(repo_root, slug, step, substep_id)
        if not path.is_file():
            missing.append(substep_id)
            continue
        records = validate_check_records(
            _read_json(path).get("checks"), expected_substep_id=substep_id
        )
        if not records:
            empty.append(substep_id)
            continue
        summary = summarize_checks(records)
        per_substep[substep_id] = {
            "substep_id": substep_id,
            "report": substep_report_relpath(slug, step, substep_id),
            "rollup_note": _read_json(path).get("rollup_note", ""),
            "summary": summary,
        }
        all_records.extend(records)
        for record in records:
            if record["status"] in HARD_FAIL_STATUSES:
                failed.append("%s:%s" % (substep_id, record["check_id"]))

    if missing:
        raise MissingSubstepReportError(
            "step %s rollup blocked: missing sub-step report(s) for %s"
            % (step, ", ".join(missing))
        )
    if empty:
        raise MissingSubstepReportError(
            "step %s rollup blocked: sub-step report(s) contain zero checks: %s"
            % (step, ", ".join(empty))
        )
    if failed:
        raise FailedCheckError(
            "step %s rollup blocked: %d hard check failure(s): %s"
            % (step, len(failed), ", ".join(sorted(failed)))
        )

    all_records.sort(key=lambda item: (item["substep_id"], item["check_id"], item["category"]))
    aggregate = summarize_checks(all_records)

    payload = {
        "schema_version": SCHEMA_VERSION,
        "slug": slug,
        "step": step,
        "required_substeps": list(required),
        "substep_summaries": per_substep,
        "checks": all_records,
        "summary": aggregate,
        "status": "GREEN",
    }

    _write_json(step_rollup_path(repo_root, slug, step), payload)
    return payload
