"""
Strict UX regression assertions for Studio v2.

Every assertion here runs against the live served app on
http://127.0.0.1:8089/studio-v2 (no mocks, no route stubs). Screenshots are
captured at desktop 1440x900 and mobile 390x844, in both the warm (light) and
dark themes.

Run with the step0 venv Python:
  "paper new nov/step0/.venv/Scripts/python.exe" -m pytest \
      "paper new nov/testing/playwright/test_studio_v2_ux_regressions.py" -q
"""

import os
import re

import pytest

from test_studio_v2_e2e import (  # reuse the same live-app helpers
    BASE_URL,
    DESKTOP,
    MOBILES,
    STUDIO_V2_URL,
    THEMES,
    _close,
    _open,
    _rail_button,
)

_HERE = os.path.dirname(os.path.abspath(__file__))
SHOT_DIR = os.path.join(_HERE, "screenshots")

MOBILE_390 = MOBILES[0].values[0]

VIEWPORTS = [
    pytest.param(DESKTOP, id="desktop-1440x900"),
    pytest.param(MOBILE_390, id="390x844"),
]

# Stops that must show a Lock Screen while the Owner TOC gate is unaccepted.
LOCKED_STOPS = ["2", "2.5", "3-4", "5"]

# Documents that must never be rendered by the shell.
BANNED_DOC = re.compile(r"(legacy-[^/]*\.html|_qa_test_[^/]*\.html)", re.IGNORECASE)


def _shot(page, name):
    os.makedirs(SHOT_DIR, exist_ok=True)
    path = os.path.join(SHOT_DIR, name + ".png")
    page.screenshot(path=path)
    assert os.path.isfile(path) and os.path.getsize(path) > 0, "screenshot not written: " + path
    return path


def _open_both(url=STUDIO_V2_URL, viewport=DESKTOP, theme="light"):
    return _open(url=url, viewport=viewport, theme=theme, collect=True)


def _goto_reports(page, viewport):
    if viewport["width"] < 768:
        page.locator("nav.mobile-tab-bar").get_by_role("tab", name="Reports").click()
    else:
        _rail_button(page, "Reports").click()
    page.wait_for_selector("section[aria-label='Reports and Allure Hub']", timeout=20000)
    # Wait until the shell has loaded the subject registry, otherwise the Book
    # selector only offers the "All books" placeholder.
    page.wait_for_function(
        "() => document.querySelectorAll(\"select[aria-label='Book'] option\").length > 1",
        timeout=45000,
    )
    page.wait_for_timeout(1200)


def _goto_prompt(page, viewport):
    if viewport["width"] < 768:
        page.locator("nav.mobile-tab-bar").get_by_role("tab", name="AI Runner").click()
    else:
        _rail_button(page, "AI Prompt").click()
    dialog = page.get_by_role("dialog", name="AI Prompt and CrewAI runner")
    dialog.wait_for(state="attached", timeout=20000)
    page.wait_for_timeout(1200)
    return dialog


# ---------------------------------------------------------------------------
# 1. No card may show FAILED and HEALTHY at the same time
# ---------------------------------------------------------------------------
@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("viewport", VIEWPORTS)
def test_no_card_shows_failed_and_healthy(viewport, theme):
    """No shelf card renders a FAILED badge and a HEALTHY badge together."""
    browser, page, _ = _open_both(viewport=viewport, theme=theme)
    try:
        page.wait_for_selector("article.shelf-card", timeout=30000)
        page.wait_for_timeout(1200)
        cards = page.locator("article.shelf-card")
        assert cards.count() > 0, "shelf rendered no cards"
        for i in range(cards.count()):
            text = cards.nth(i).inner_text().upper()
            assert not ("FAILED" in text and "HEALTHY" in text), (
                "card %d renders FAILED and HEALTHY together: %r" % (i, text[:300])
            )
        _shot(page, "library-%s-%s" % (viewport.get("id", "desktop-1440x900"), theme))
    finally:
        _close(browser)


# ---------------------------------------------------------------------------
# 2. gate-a-409-subject must not be in the DOM
# ---------------------------------------------------------------------------
@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("viewport", VIEWPORTS)
def test_gate_a_409_subject_absent_from_dom(viewport, theme):
    """The gate-a-409-subject test fixture never reaches the DOM."""
    browser, page, _ = _open_both(viewport=viewport, theme=theme)
    try:
        page.wait_for_selector("article.shelf-card", timeout=30000)
        page.wait_for_timeout(1500)
        assert page.evaluate("() => document.getElementById('gate-a-409-subject') === null"), (
            "an element with id gate-a-409-subject is present"
        )
        assert page.evaluate(
            "() => !document.documentElement.outerHTML.includes('gate-a-409-subject')"
        ), "the string gate-a-409-subject appears in the rendered DOM"
        assert page.evaluate(
            "() => !document.documentElement.outerHTML.includes('Gate A 409 subject')"
        ), "the Gate A 409 subject label appears in the rendered DOM"
    finally:
        _close(browser)


# ---------------------------------------------------------------------------
# 3. Locked steps render the Lock Screen while the TOC is unaccepted
# ---------------------------------------------------------------------------
@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("viewport", VIEWPORTS)
def test_locked_steps_render_lock_screen(viewport, theme):
    """With !tocAccepted, stops 2, 2.5, 3-4 and 5 must render the Lock Screen
    instead of their working panels."""
    browser, page, _ = _open_both(viewport=viewport, theme=theme)
    try:
        # Precondition: the Owner TOC gate is NOT accepted for this subject.
        acc = page.request.get(BASE_URL + "/api/step1/acceptance-status?subject=polity")
        assert acc.ok, "acceptance-status unreachable: " + str(acc.status)
        assert acc.json().get("is_accepted") is False, "polity TOC is accepted; precondition broken"

        missing = []
        for stop in LOCKED_STOPS:
            page.goto(
                STUDIO_V2_URL + "#/books/polity/" + stop,
                wait_until="domcontentloaded",
                timeout=30000,
            )
            page.wait_for_selector("aside.nav-rail", state="attached", timeout=20000)
            page.wait_for_timeout(2500)
            # Capture the evidence first, then assert, so a failure still
            # leaves a real screenshot of what the app actually rendered.
            _shot(
                page,
                "locked-stop-%s-%s-%s"
                % (stop.replace(".", "_").replace("-", "_"), viewport.get("id", "desktop-1440x900"), theme),
            )

            # StudioShell renders "Step Locked" / "Approve Step 1 TOC First".
            lock_screen = page.get_by_text("Step Locked", exact=False)
            if lock_screen.count() == 0:
                missing.append(stop)

        assert missing == [], (
            "stops %r rendered no Lock Screen while the TOC is unaccepted" % (missing,)
        )
    finally:
        _close(browser)


# ---------------------------------------------------------------------------
# 4. No legacy-*.html or _qa_test_*.html documents rendered
# ---------------------------------------------------------------------------
@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("viewport", VIEWPORTS)
def test_no_legacy_or_qa_test_documents(viewport, theme):
    """No legacy-*.html or _qa_test_*.html document is requested or embedded."""
    browser, page, got = _open_both(viewport=viewport, theme=theme)
    try:
        page.wait_for_timeout(1500)
        requested = page.evaluate(
            "() => performance.getEntriesByType('resource').map(e => e.name)"
        )
        bad_requests = [u for u in requested if BANNED_DOC.search(u)]
        assert bad_requests == [], "banned documents requested: " + repr(bad_requests[:5])

        embedded = page.evaluate(
            """() => Array.from(document.querySelectorAll('iframe,frame,object,embed,a'))
                 .map(e => e.getAttribute('src') || e.getAttribute('href') || '')"""
        )
        bad_embedded = [u for u in embedded if BANNED_DOC.search(u)]
        assert bad_embedded == [], "banned documents embedded: " + repr(bad_embedded[:5])

        frames = [f.url for f in page.frames if f != page.main_frame]
        bad_frames = [u for u in frames if BANNED_DOC.search(u)]
        assert bad_frames == [], "banned documents in child frames: " + repr(bad_frames[:5])
    finally:
        _close(browser)


# ---------------------------------------------------------------------------
# 5. PromptRunnerModal renders Provider + Skills + MCP chip rows
# ---------------------------------------------------------------------------
@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("viewport", VIEWPORTS)
def test_prompt_runner_provider_skills_mcp(viewport, theme):
    """The prompt runner shows the Provider selector and the Skills and MCP
    chip rows."""
    browser, page, _ = _open_both(viewport=viewport, theme=theme)
    try:
        dialog = _goto_prompt(page, viewport)

        provider = dialog.locator("#prompt-provider")
        assert provider.count() == 1, "Provider selector missing"
        options = provider.locator("option").all_inner_texts()
        assert len(options) >= 2, "Provider selector has no options: " + repr(options)

        skills_row = dialog.locator("span", has_text="Skills").first
        mcp_row = dialog.locator("span", has_text="MCP").first
        assert skills_row.count() > 0, "Skills chip row label missing"
        assert mcp_row.count() > 0, "MCP chip row label missing"

        # The registry either lists chips or states the empty state; both are
        # real rendered rows, never a missing section.
        registry = page.request.get(BASE_URL + "/api/v2/registry/skills-mcp")
        assert registry.ok, "skills-mcp registry unreachable: " + str(registry.status)
        entries = registry.json().get("entries") or []
        kinds = {str(e.get("kind") or e.get("type") or "").lower() for e in entries}
        for kind in ("skill", "mcp"):
            chips = dialog.locator("button[aria-pressed]")
            if kind in kinds:
                assert chips.count() > 0, "no toggle chips rendered for kind " + kind

        _shot(page, "prompt-runner-%s-%s" % (viewport.get("id", "desktop-1440x900"), theme))
    finally:
        _close(browser)


# ---------------------------------------------------------------------------
# 6. ReportsHub renders Blueprints + AI thought + Planned vs. Delivered
# ---------------------------------------------------------------------------
@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("viewport", VIEWPORTS)
def test_reports_hub_blueprints_ai_thought_planned_vs_delivered(viewport, theme):
    """Reports renders the Blueprints viewer, the 'What AI Thought While
    Creating Each Test Case' section and the 'Planned vs. Delivered' view."""
    browser, page, _ = _open_both(viewport=viewport, theme=theme)
    try:
        _goto_reports(page, viewport)

        thought = page.locator(
            "section[aria-label='What AI Thought While Creating Each Test Case']"
        )
        assert thought.count() == 1, "AI thought section missing"

        planned = page.locator("section[aria-label='Planned vs. Delivered']")
        assert planned.count() == 1, "Planned vs. Delivered section missing"

        # Blueprints live in the pipeline view, scoped to a book.
        book_select = page.locator("select[aria-label='Book']")
        assert book_select.count() == 1, "Book selector missing in Reports"
        values = book_select.locator("option").evaluate_all(
            "els => els.map(e => e.value).filter(Boolean)"
        )
        assert values, "Reports Book selector offers no book"
        book_select.select_option(values[0])
        page.wait_for_timeout(1200)

        page.get_by_role("button", name="By Pipeline Step").click()
        page.wait_for_timeout(2000)
        blueprints = page.get_by_text("blueprint", exact=False)
        assert blueprints.count() > 0, "Blueprints viewer not rendered in the pipeline view"

        _shot(page, "reports-hub-%s-%s" % (viewport.get("id", "desktop-1440x900"), theme))
    finally:
        _close(browser)
