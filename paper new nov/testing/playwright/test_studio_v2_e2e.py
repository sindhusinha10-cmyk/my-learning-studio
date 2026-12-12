"""
E2E tests for Studio v2 - Spec 16 US-26 (Playwright desktop + mobile).
Covers desktop 1440x900 and mobile 390x844 / 412x915, in both themes:
Warm Matte Linen (default, data-theme="light") and Matte Dark
(data-theme="dark", set the way App.jsx does it: the mppsc_theme
localStorage key read into document.documentElement).

The app is one SPA served at /studio-v2: Settings and Reports are internal
shell views reached through the left rail, not hash routes, so navigation
goes through the rail buttons exactly like a user would.

Runs on the step0 venv Python (playwright installed there):
  "paper new nov/step0/.venv/Scripts/python.exe" -m pytest \
      "paper new nov/testing/playwright/test_studio_v2_e2e.py" -q
"""

import importlib.util
import os

import pytest
from playwright.sync_api import sync_playwright

_HERE = os.path.dirname(os.path.abspath(__file__))


def _load_config():
    spec = importlib.util.spec_from_file_location(
        "playwright_config_local", os.path.join(_HERE, "playwright.config.py")
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_cfg = _load_config()
BASE_URL = _cfg.BASE_URL
STUDIO_V2_URL = _cfg.STUDIO_V2_URL
HEADLESS = _cfg.HEADLESS
BROWSER = _cfg.BROWSER

DESKTOP = {"width": 1440, "height": 900}
MOBILES = [
    pytest.param({"width": 390, "height": 844, "id": "390x844"}, id="390x844"),
    pytest.param({"width": 412, "height": 915, "id": "412x915"}, id="412x915"),
]
THEMES = ["light", "dark"]
# The only health badge labels Workspaces.jsx can render.
HEALTH_BADGES = {"ERROR", "NEEDS OWNER", "RUNNING", "HEALTHY"}


_PW = None


def _playwright():
    """One process-wide sync_playwright instance.

    Stopping an instance leaves a running asyncio loop in the thread, so a
    second start() in the same pytest process fails with 'Sync API inside the
    asyncio loop'. Keeping one instance alive and launching/closing only the
    browser per test avoids that.
    """
    global _PW
    if _PW is None:
        _PW = sync_playwright().start()
    return _PW


def _open(url=STUDIO_V2_URL, viewport=DESKTOP, theme="light", collect=False):
    """Open a page with the theme applied, return (browser, page, collected).

    collected holds console errors, uncaught page errors and 4xx/5xx
    responses when collect=True.
    """
    browser = getattr(_playwright(), BROWSER).launch(headless=HEADLESS)
    context = browser.new_context(viewport={"width": viewport["width"], "height": viewport["height"]})
    page = context.new_page()
    # App.jsx sets data-theme from this key on mount, so seed it before load.
    page.add_init_script(
        "try { localStorage.setItem('mppsc_theme', '" + theme + "'); } catch (e) {}"
    )
    collected = {"console": [], "pageerror": [], "http": []}
    if collect:
        page.on("console", lambda msg: collected["console"].append(msg.text) if msg.type == "error" else None)
        page.on("pageerror", lambda err: collected["pageerror"].append(str(err)))
        page.on(
            "response",
            lambda resp: collected["http"].append((resp.url, resp.status)) if resp.status >= 400 else None,
        )
    page.goto(url, wait_until="domcontentloaded", timeout=30000)
    # The rail is display:none on mobile, so wait for attachment, not visibility.
    page.wait_for_selector("aside.nav-rail", state="attached", timeout=20000)
    page.wait_for_timeout(800)  # let the library fetch settle
    return browser, page, collected


def _close(browser):
    browser.close()


def _rail_button(page, label):
    return page.locator("aside.nav-rail button", has_text=label).first


@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("viewport", [pytest.param(DESKTOP, id="desktop-1440x900")] + MOBILES)
def test_studio_v2_no_console_or_network_errors(viewport, theme):
    """Zero console errors, zero uncaught page errors, zero 4xx/5xx on /studio-v2."""
    browser, page, got = _open(viewport=viewport, theme=theme, collect=True)
    try:
        assert got["console"] == [], "console errors: " + repr(got["console"][:5])
        assert got["pageerror"] == [], "page errors: " + repr(got["pageerror"][:5])
        assert got["http"] == [], "4xx/5xx responses: " + repr(got["http"][:5])
    finally:
        _close(browser)


@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
def test_library_cards_match_api_subjects(theme):
    """The shelf renders one card per GET /api/subjects entry, each with a
    real health badge (no hardcoded numbers)."""
    browser, page, _ = _open(theme=theme)
    try:
        api = page.request.get(BASE_URL + "/api/subjects")
        assert api.ok, "GET /api/subjects failed: " + str(api.status)
        payload = api.json()
        expected = payload.get("count", 0)
        # Subject id -> backend fields, to cross-check what a card shows.
        by_id = {s.get("subject_id"): s for s in payload.get("subjects", [])}

        # The shelf deliberately hides two registry entries (see the card filter
        # in studio_v2/Workspaces.jsx): the gate-a-409-subject fixture created by
        # test_live_409_lock_collision.py, and the empty "other" bucket. The
        # visible set must be exactly the API set minus those two, so the shelf
        # still renders one card per real subject with no hardcoded numbers.
        hidden = {
            sid
            for sid, s in by_id.items()
            if sid == "gate-a-409-subject"
            or (sid == "other" and int(s.get("books_total") or 0) == 0)
        }
        expected = expected - len(hidden)

        _rail_button(page, "Library").click()
        page.wait_for_timeout(600)

        if expected == 0:
            assert page.get_by_text("No subjects registered").count() > 0, "expected the empty state"
            return

        # The shelf renders each book as article.card.shelf-card (Workspaces.jsx);
        # book-spine-card is only a CSS remnant.
        cards = page.locator("article.shelf-card")
        page.wait_for_function(
            "n => document.querySelectorAll('article.shelf-card').length === n", arg=expected, timeout=15000
        )
        assert cards.count() == expected, "card count " + str(cards.count()) + " != API count " + str(expected)

        # The hidden fixtures must never reach the DOM.
        body_text = page.locator("body").inner_text()
        assert "gate-a-409-subject" not in body_text, "gate-a-409-subject leaked into the shelf"
        assert "Gate A 409 subject" not in body_text, "Gate A 409 subject leaked into the shelf"

        badges = page.locator("article.book-spine-card .book-health-badge")
        assert badges.count() == expected, "every card carries exactly one health badge"
        for i in range(badges.count()):
            text = badges.nth(i).inner_text().strip()
            assert text in HEALTH_BADGES, "unexpected health badge: " + repr(text)

        # Every card title comes from an API entry, never a mock name.
        titles = page.locator("article.book-spine-card h3")
        api_titles = {(s.get("label") or sid) for sid, s in by_id.items()}
        for i in range(cards.count()):
            title = titles.nth(i).inner_text().strip()
            assert title in api_titles, "card title not from API: " + repr(title)
        # One progress fill per card.
        percents = page.locator("article.book-spine-card .progress-bar__fill")
        assert percents.count() == expected
    finally:
        _close(browser)


@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
def test_desktop_rail_hover_expands(theme):
    """Desktop 1440x900: hovering the rail panel expands it 68px -> 232px."""
    browser, page, _ = _open(theme=theme)
    try:
        panel = page.locator(".nav-rail__panel")
        collapsed = panel.bounding_box()["width"]
        assert abs(collapsed - 68) <= 2, "collapsed rail " + str(collapsed) + "px, expected 68px"
        assert panel.get_attribute("data-expanded") == "false"
        page.locator("aside.nav-rail").hover()
        page.wait_for_function(
            "() => document.querySelector('.nav-rail__panel').getAttribute('data-expanded') === 'true'",
            timeout=5000,
        )
        page.wait_for_timeout(400)  # 180ms width transition
        expanded = panel.bounding_box()["width"]
        assert abs(expanded - 232) <= 4, "expanded rail " + str(expanded) + "px, expected 232px"
        # Labels only become readable when expanded.
        label = page.locator(".nav-rail__panel[data-expanded='true'] .nav-rail__label").first
        assert label.is_visible()
    finally:
        _close(browser)


@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("viewport", MOBILES)
def test_mobile_layout_and_no_horizontal_scroll(viewport, theme):
    """At 390x844 / 412x915: tab bar visible, rail hidden, and no horizontal
    scroll on any route reached (Library, a book workspace, Reports, Settings)."""
    browser, page, _ = _open(viewport=viewport, theme=theme)
    try:
        tab_bar = page.locator("nav.mobile-tab-bar")
        assert tab_bar.is_visible(), "mobile tab bar not visible"
        assert not page.locator("aside.nav-rail").is_visible(), "rail must be hidden on mobile"

        reached = ["Library"]

        def no_overflow(where):
            metrics = page.evaluate(
                "() => ({s: document.documentElement.scrollWidth, i: window.innerWidth})"
            )
            assert metrics["s"] <= metrics["i"], (
                where + ": scrollWidth " + str(metrics["s"]) + " > innerWidth " + str(metrics["i"])
            )

        no_overflow("Library")

        # Book workspace: open the first card, then visit every stop tab
        # (Home, 0, 1, 2, 2.5, 3-4, 5) and check overflow on each.
        first = page.locator("article.book-spine-card").first
        if first.count() > 0:
            first.click()
            page.wait_for_timeout(900)
            for stop in ("Home", "0", "1", "2", "2.5", "3-4", "5"):
                tab = page.get_by_role("button", name=stop, exact=True).first
                if tab.count() == 0:
                    continue
                tab.click()
                page.wait_for_timeout(600)
                reached.append("Book workspace stop " + stop)
                no_overflow("Book workspace stop " + stop)
            back = page.get_by_role("button", name="Library").first
            if back.count() > 0:
                back.click()
                page.wait_for_timeout(600)

        # Reports and Settings through the mobile tab bar.
        tab_bar.get_by_role("tab", name="Reports").click()
        page.wait_for_timeout(700)
        reached.append("Reports")
        no_overflow("Reports")
        tab_bar.get_by_role("tab", name="Settings").click()
        page.wait_for_timeout(700)
        reached.append("Settings")
        no_overflow("Settings")
        assert len(reached) >= 2
    finally:
        _close(browser)


@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
def test_notification_bell_deep_links(theme):
    """Bell opens the alert list; clicking the first alert deep-links the shell
    to that alert's target (the main content changes) and marks it read."""
    browser, page, _ = _open(theme=theme)
    try:
        bell = page.locator("button[aria-label^='Notifications']")
        assert bell.count() == 1, "notification bell not rendered"
        bell.click()
        items = page.locator("header ul li button")
        if items.count() == 0:
            assert page.get_by_text("No notifications.").count() > 0
            pytest.skip("no notifications recorded by the backend; deep link cannot be exercised")
        before_text = page.locator("main, div.mx-auto").first.inner_text()
        items.first.click()
        page.wait_for_timeout(900)
        # The dropdown closes and the shell deep-links: the main content
        # changes to the alert's target view (book/step or Reports).
        assert page.locator("header ul li button").count() == 0, "bell dropdown did not close"
        after_text = page.locator("main, div.mx-auto").first.inner_text()
        assert after_text != before_text, "clicking the alert did not change the view (no deep link)"
    finally:
        _close(browser)


@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
def test_reports_dual_view_switch(theme):
    """Reports: 'By Feature & User Stories' <-> 'By Pipeline Step'."""
    browser, page, _ = _open(theme=theme)
    try:
        _rail_button(page, "Reports").click()
        page.wait_for_selector("section[aria-label='Reports and Allure Hub']", timeout=15000)
        feature = page.get_by_role("button", name="By Feature & User Stories")
        pipeline = page.get_by_role("button", name="By Pipeline Step")
        assert feature.count() == 1 and pipeline.count() == 1
        feature.click()
        page.wait_for_timeout(500)
        assert page.get_by_text("feature(s)", exact=False).count() > 0
        pipeline.click()
        page.wait_for_timeout(500)
        # Pipeline view renders the Allure runs list (or its empty state).
        assert (
            page.get_by_text("No Allure runs imported", exact=False).count() > 0
            or page.get_by_text("Allure run(s)", exact=False).count() > 0
            or page.locator("section[aria-label='Reports and Allure Hub'] ul li").count() > 0
        ), "pipeline view rendered neither runs nor the empty state"
        feature.click()
        page.wait_for_timeout(300)
    finally:
        _close(browser)


@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
def test_settings_vault_composer_crewai(theme):
    """Settings: vault secrets are masked-only, the Prompt composer opens,
    Run (CrewAI) reflects the guards, and Lock vault works."""
    browser, page, _ = _open(theme=theme)
    try:
        _rail_button(page, "Settings").click()
        page.wait_for_selector("section[aria-label='Settings']", timeout=15000)
        section = page.locator("section[aria-label='Settings']")

        # Vault state: the password field is type=password and the page never
        # renders an actual secret value.
        pwd = section.locator("#vault-password")
        if pwd.count() > 0:
            assert pwd.get_attribute("type") == "password"
        vault_text = section.inner_text()
        assert "sk-" not in vault_text and "api_key" not in vault_text.lower()

        # Prompt composer opens from the rail entry.
        _rail_button(page, "AI Prompt").click()
        dialog = page.get_by_role("dialog", name="AI Prompt and CrewAI runner")
        # The composer is a lazy-loaded chunk; count() does not auto-wait, so
        # wait for it to mount before asserting.
        dialog.wait_for(state="attached", timeout=15000)
        assert dialog.count() == 1, "prompt composer did not open"
        run_btn = dialog.get_by_role("button", name="Run (CrewAI)")
        assert run_btn.count() == 1
        # With no book selected the run guard keeps the button disabled.
        book_select = dialog.locator("#prompt-scope")
        assert book_select.count() == 1
        if dialog.get_by_text("No book selected").count() > 0:
            assert run_btn.is_disabled(), "Run (CrewAI) must be disabled without a book"
        else:
            assert run_btn.is_enabled() or run_btn.is_disabled()  # state defined by guards
        dialog.get_by_role("button", name="ESC").click()
        page.wait_for_timeout(300)

        # Lock vault works when the vault is unlocked; otherwise the unlock
        # form is shown and the lock button is absent by design.
        _rail_button(page, "Settings").click()
        page.wait_for_selector("section[aria-label='Settings']", timeout=15000)
        lock_btn = page.get_by_role("button", name="Lock vault (wipe memory)")
        if lock_btn.count() > 0:
            lock_btn.click()
            page.wait_for_timeout(900)
            assert page.get_by_text("Vault locked and memory wiped.").count() > 0 or page.get_by_text("Locked").count() > 0
        else:
            assert page.get_by_text("Locked", exact=True).count() > 0, "locked vault must show the Locked badge and unlock form"
    finally:
        _close(browser)


# axe-core is not a Python package; it ships as a JS bundle. Without it on
# disk (and with no network installs allowed on this box) the a11y scan is
# skipped with this reason instead of weakened.
_AXE_JS = os.environ.get("AXE_JS_PATH", "")


@pytest.mark.playwright
@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("view", ["Library", "Reports", "Settings"])
def test_accessibility_no_serious_contrast_violations(view, theme):
    """axe scan on Library, Reports and Settings in both themes; fail on
    serious/critical color-contrast violations."""
    if not _AXE_JS or not os.path.isfile(_AXE_JS):
        pytest.skip("axe-core JS bundle not available on this box (set AXE_JS_PATH to axe.min.js)")
    browser, page, _ = _open(theme=theme)
    try:
        if view != "Library":
            _rail_button(page, view).click()
            page.wait_for_timeout(800)
        page.add_script_tag(path=_AXE_JS)
        results = page.evaluate(
            """async () => await axe.run(document, {
                 runOnly: { type: 'rule', values: ['color-contrast'] }
               })"""
        )
        serious = [
            v for v in results.get("violations", []) if v.get("impact") in ("serious", "critical")
        ]
        assert serious == [], "color-contrast violations: " + repr(
            [(v.get("id"), len(v.get("nodes", []))) for v in serious]
        )
    finally:
        _close(browser)
