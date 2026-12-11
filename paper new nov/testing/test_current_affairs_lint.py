"""Current Affairs markdown lint contract suite.

Scope: read-only. This file is the only file created or changed by this
task. Production content under work/subjects/ and paper new nov/ is
scanned but never modified.

Contracts enforced on every work/subjects/*/current/*.md file:

1. Sequential page markers: <!-- page: N --> with N equal to
   1, 2, 3, ... with no gaps and no duplicates.
2. Valid heading hierarchy: exactly one H1 (#), then H2 (##),
   then H3 (###). No skipped levels and no H4 or deeper.
3. At least 5 unique official https:// source URLs per file.
   A URL counts when its domain matches the allowlist below.
4. Zero U+2013 (en-dash) and zero U+2014 (em-dash) in the file.

Plan/index exemption: CURRENT-AFFAIRS-MASTER-PLAN.md and
CURRENT-AFFAIRS-PLAN.md files are TOC-mapped plan/index documents,
not extracted book pages. They have no page markers and no source
URL lists, so Contracts 1 and 3 are skipped for them (with an
explicit skip reason). Contracts 2 (headings) and 4 (dashes)
still apply to plan files.

Contract 4 is also enforced across the whole paper new nov/ tree
for .md, .py, .json, .jsx and .tsx files, excluding node_modules,
.git, __pycache__ and runtime/ as specified, plus vendored and
generated directories (.venv, Python, site-packages,
.pytest_cache, allure-results, allure-report, reports) which are
third-party or generated output rather than authored content.

Allowlist note: the starting allowlist from the brief was expanded
after scanning the existing current-affairs files. Domains found
in those files and added here include eci.gov.in, sci.gov.in,
dea.gov.in, commerce.gov.in, dpiit.gov.in, sebi.gov.in,
labour.gov.in, labourbureau.gov.in, meity.gov.in, powermin.gov.in,
gstcouncil.gov.in, mca.gov.in, lawcommissionofindia.nic.in,
nabard.org, mp.gov.in, ceomadhyapradesh.nic.in, mphc.gov.in,
worldbank.org, imf.org, unctad.org, undp.org, fao.org, ilo.org,
iea.org, adrindia.org, orfonline.org and csep.org. In addition,
any *.gov.in or *.nic.in domain and any domain containing
"highcourt" is treated as an official Indian government domain.
Subdomains of an allowlisted domain count (for example
m.rbi.org.in, static.pib.gov.in and api.sci.gov.in).
"""
from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urlparse

import pytest

# Repository root: parents[0] is testing/, parents[1] is paper new nov/,
# parents[2] is the repository root.
ROOT = Path(__file__).resolve().parents[2]
SUBJECTS_ROOT = ROOT / "work" / "subjects"
PAPER_ROOT = ROOT / "paper new nov"

EN_DASH = chr(0x2013)
EM_DASH = chr(0x2014)

PAGE_RE = re.compile(r"<!--\s*page:\s*(\d+)\s*-->")
HEADING_RE = re.compile(r"^(#{1,6})(?:\s+|$)", re.MULTILINE)
URL_RE = re.compile(r"https://[^\s\"'<>)\]]+")

# Starting allowlist from the brief.
BASE_ALLOWLIST = frozenset(
    {
        "pib.gov.in",
        "sansad.in",
        "egazette.nic.in",
        "india.gov.in",
        "mha.gov.in",
        "rbi.org.in",
        "electioncommission.gov.in",
        "supremecourtofindia.nic.in",
        "legislative.gov.in",
        "mea.gov.in",
        "finance.gov.in",
        "niti.gov.in",
        "mospi.gov.in",
        "censusindia.gov.in",
        "isb.nic.in",
        "prsindia.org",
        "thehindu.com",
        "indianexpress.com",
        "timesofindia.indiatimes.com",
    }
)

# Added after scanning existing files (see module docstring).
SCAN_ADDED_ALLOWLIST = frozenset(
    {
        "eci.gov.in",
        "sci.gov.in",
        "dea.gov.in",
        "commerce.gov.in",
        "dpiit.gov.in",
        "sebi.gov.in",
        "labour.gov.in",
        "labourbureau.gov.in",
        "meity.gov.in",
        "powermin.gov.in",
        "gstcouncil.gov.in",
        "mca.gov.in",
        "lawcommissionofindia.nic.in",
        "nabard.org",
        "mp.gov.in",
        "ceomadhyapradesh.nic.in",
        "mphc.gov.in",
        "worldbank.org",
        "imf.org",
        "unctad.org",
        "undp.org",
        "fao.org",
        "ilo.org",
        "iea.org",
        "adrindia.org",
        "orfonline.org",
        "csep.org",
    }
)

ALLOWLIST = BASE_ALLOWLIST | SCAN_ADDED_ALLOWLIST

MIN_OFFICIAL_URLS = 5

# Plan/index documents are exempt from Contracts 1 and 3 only.
# Matches CURRENT-AFFAIRS-PLAN.md and CURRENT-AFFAIRS-MASTER-PLAN.md
# as a PLAN token, without matching "planning" in book filenames
# such as ca_03_india_planning_sustainability_netzero.md.
PLAN_RE = re.compile(r"(?i)(?:^|[-_])PLAN(?:[-_.]|$)")
PLAN_SKIP_REASON = (
    "plan/index document, not an extracted book page: "
    "Contracts 1 and 3 do not apply (Contracts 2 and 4 still apply)"
)


def is_plan_file(path: Path) -> bool:
    return bool(PLAN_RE.search(path.name))

PAPER_SCAN_SUFFIXES = frozenset({".md", ".py", ".json", ".jsx", ".tsx"})

# Specified exclusions first, then vendored/generated extras.
EXCLUDED_DIR_NAMES = frozenset(
    {
        "node_modules",
        ".git",
        "__pycache__",
        "runtime",
        ".venv",
        "venv",
        "Python",
        "site-packages",
        ".pytest_cache",
        "allure-results",
        "allure-report",
        "reports",
        ".mypy_cache",
        ".tox",
        "dist",
        "build",
    }
)


def _relative(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def discover_current_files() -> list[Path]:
    """Discover every work/subjects/*/current/*.md file via rglob."""
    if not SUBJECTS_ROOT.is_dir():
        return []
    found = [
        path
        for path in SUBJECTS_ROOT.rglob("*.md")
        if path.is_file() and path.parent.name == "current"
    ]
    return sorted(found, key=lambda p: _relative(p))


def discover_paper_files() -> list[Path]:
    """Discover scannable authored files under paper new nov/ via rglob."""
    if not PAPER_ROOT.is_dir():
        return []
    found = []
    for path in PAPER_ROOT.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() not in PAPER_SCAN_SUFFIXES:
            continue
        if any(part in EXCLUDED_DIR_NAMES for part in path.relative_to(PAPER_ROOT).parts):
            continue
        found.append(path)
    return sorted(found, key=lambda p: _relative(p))


CURRENT_FILES = discover_current_files()
PAPER_FILES = discover_paper_files()


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def _domain_of(url: str) -> str:
    try:
        netloc = urlparse(url).netloc.lower()
    except ValueError:
        return ""
    netloc = netloc.split("@")[-1]
    netloc = netloc.split(":")[0]
    return netloc.strip().strip(".")


def _clean_url(raw: str) -> str:
    return raw.rstrip(".,;:")


def _is_official_domain(domain: str) -> bool:
    if not domain:
        return False
    # Strip a leading www. label for exact/suffix comparison, while
    # keeping subdomain suffix matching for labels such as m. or api.
    bare = domain[4:] if domain.startswith("www.") else domain
    if bare in ALLOWLIST or domain in ALLOWLIST:
        return True
    for allowed in ALLOWLIST:
        if bare.endswith("." + allowed) or domain.endswith("." + allowed):
            return True
    if bare.endswith(".gov.in") or bare.endswith(".nic.in"):
        return True
    if "highcourt" in bare:
        return True
    return False


def official_urls(text: str) -> set[str]:
    """Return the set of unique https URLs whose domain is allowlisted."""
    cleaned = {_clean_url(match) for match in URL_RE.findall(text)}
    return {url for url in cleaned if _is_official_domain(_domain_of(url))}


def _param_id(path: Path) -> str:
    return _relative(path)


# ---------------------------------------------------------------------------
# Contract 1: sequential page markers
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("path", CURRENT_FILES, ids=_param_id)
def test_sequential_page_markers(path: Path) -> None:
    if is_plan_file(path):
        pytest.skip(PLAN_SKIP_REASON)
    text = _read_text(path)
    numbers = [int(n) for n in PAGE_RE.findall(text)]
    assert numbers, (
        f"{_relative(path)}: no <!-- page: N --> markers found "
        f"(files scanned: {len(CURRENT_FILES)})"
    )
    expected = list(range(1, len(numbers) + 1))
    assert numbers == expected, (
        f"{_relative(path)}: page markers must be 1..{len(numbers)} "
        f"with no gaps or duplicates; got {numbers}"
    )


# ---------------------------------------------------------------------------
# Contract 2: heading hierarchy
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("path", CURRENT_FILES, ids=_param_id)
def test_heading_hierarchy(path: Path) -> None:
    text = _read_text(path)
    levels = [len(mark) for mark in HEADING_RE.findall(text)]
    label = _relative(path)
    assert levels, f"{label}: no headings found"
    assert levels.count(1) == 1, (
        f"{label}: expected exactly one H1 (#), found {levels.count(1)} "
        f"in levels {levels}"
    )
    assert levels[0] == 1, f"{label}: first heading must be H1, got H{levels[0]}"
    for level in levels:
        assert level <= 3, (
            f"{label}: headings deeper than H3 are banned, found H{level} "
            f"in levels {levels}"
        )
    previous = levels[0]
    for level in levels[1:]:
        assert level <= previous + 1, (
            f"{label}: heading level skipped from H{previous} to H{level} "
            f"in levels {levels}"
        )
        previous = level


# ---------------------------------------------------------------------------
# Contract 3: at least 5 official source URLs
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("path", CURRENT_FILES, ids=_param_id)
def test_at_least_five_official_urls(path: Path) -> None:
    if is_plan_file(path):
        pytest.skip(PLAN_SKIP_REASON)
    text = _read_text(path)
    urls = official_urls(text)
    assert len(urls) >= MIN_OFFICIAL_URLS, (
        f"{_relative(path)}: only {len(urls)} unique official https:// "
        f"source URLs (need >= {MIN_OFFICIAL_URLS}); "
        f"official found: {sorted(urls)}"
    )


# ---------------------------------------------------------------------------
# Contract 4a: zero banned dashes in current-affairs files
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("path", CURRENT_FILES, ids=_param_id)
def test_current_file_zero_banned_dashes(path: Path) -> None:
    text = _read_text(path)
    assert EN_DASH not in text, (
        f"{_relative(path)}: contains U+2013 en-dash "
        f"(count {text.count(EN_DASH)})"
    )
    assert EM_DASH not in text, (
        f"{_relative(path)}: contains U+2014 em-dash "
        f"(count {text.count(EM_DASH)})"
    )


# ---------------------------------------------------------------------------
# Contract 4b: zero banned dashes across paper new nov/
# ---------------------------------------------------------------------------


def test_paper_tree_zero_banned_dashes() -> None:
    violations: list[str] = []
    for path in PAPER_FILES:
        try:
            text = _read_text(path)
        except OSError:
            continue
        en_count = text.count(EN_DASH)
        em_count = text.count(EM_DASH)
        if en_count or em_count:
            violations.append(
                f"{_relative(path)} (U+2013={en_count}, U+2014={em_count})"
            )
    assert not violations, (
        f"paper new nov/ dash scan: {len(PAPER_FILES)} files scanned, "
        f"{len(violations)} file(s) with banned dashes: "
        + "; ".join(violations[:25])
    )


def test_discovery_found_current_files() -> None:
    # Guard against a silent empty discovery passing vacuously.
    assert CURRENT_FILES, (
        f"no files discovered under {SUBJECTS_ROOT} with pattern */current/*.md"
    )
    assert PAPER_FILES, f"no files discovered under {PAPER_ROOT}"


def test_summary_report(capsys) -> None:  # type: ignore[no-untyped-def]
    """Print a human-readable summary; visible with pytest -s."""
    lines = [
        "",
        "Current Affairs lint summary",
        f"  current-affairs files scanned: {len(CURRENT_FILES)}",
        f"  paper new nov/ files scanned for dashes: {len(PAPER_FILES)}",
        f"  minimum official URLs per file: {MIN_OFFICIAL_URLS}",
        f"  allowlist domains: {len(ALLOWLIST)} exact entries "
        f"plus *.gov.in, *.nic.in and *highcourt* rules",
    ]
    for path in CURRENT_FILES:
        text = _read_text(path)
        if is_plan_file(path):
            dashes = text.count(EN_DASH) + text.count(EM_DASH)
            lines.append(
                f"  [PLAN-EXEMPT Contracts 1/3] {_relative(path)}: "
                f"banned_dashes={dashes} (headings/dash checks still apply)"
            )
            continue
        pages = [int(n) for n in PAGE_RE.findall(text)]
        sequential = bool(pages) and pages == list(range(1, len(pages) + 1))
        urls = official_urls(text)
        dashes = text.count(EN_DASH) + text.count(EM_DASH)
        ok = sequential and len(urls) >= MIN_OFFICIAL_URLS and dashes == 0
        lines.append(
            f"  [{'PASS' if ok else 'FAIL'}] {_relative(path)}: "
            f"pages={pages} official_urls={len(urls)} banned_dashes={dashes}"
        )
    paper_bad = []
    for path in PAPER_FILES:
        text = _read_text(path)
        if EN_DASH in text or EM_DASH in text:
            paper_bad.append(_relative(path))
    lines.append(
        f"  paper new nov/ dash violations: {len(paper_bad)} "
        f"of {len(PAPER_FILES)} files"
    )
    for bad in paper_bad[:25]:
        lines.append(f"    FAIL {bad}")
    print("\n".join(lines))
