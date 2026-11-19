#!/usr/bin/env python3
"""ASCII-only fixture templates for validate-topic-test.py.

Every template in this file is ASCII. The em dash case is produced at run time
by substituting the {EM} placeholder with chr(0x2014), so no prohibited dash
character is ever stored in a tracked file. Generated cases are written to a
scratch directory inside this folder and removed after the run.

A case is a tuple: (case id, expected validator exit code, template, rationale).
Expected exit 1 means the validator must reject the fixture.
Expected exit 0 means the validator must accept the fixture.
"""

BASELINE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Fixture topic page</title>
<style>
@media print {
  .sr-only { position: static; }
}
</style>
</head>
<body>
<article>
<h1>Fixture topic</h1>
<p>This paragraph carries a claim marker <span data-claim="C-01">C-01</span>.</p>
<figure>
<svg viewBox="0 0 100 40" role="img" aria-labelledby="fig1-title fig1-desc">
  <title id="fig1-title">Fixture matrix</title>
  <desc id="fig1-desc">Two rows of a fixture matrix.</desc>
  <rect x="1" y="1" width="98" height="18"></rect>
</svg>
<table class="visual-twin sr-only">
  <caption>Fixture matrix twin</caption>
  <tr><th>Question</th><th>Before</th></tr>
  <tr><td>C-02</td><td>none</td></tr>
</table>
</figure>
</article>
</body>
</html>
"""

# Case 1: a page number asserted by arithmetic instead of from an opened page.
# The data-page-kind marker is the convention the proposed check reads.
CALCULATED_PAGE = BASELINE.replace(
    '<p>This paragraph carries a claim marker <span data-claim="C-01">C-01</span>.</p>',
    '<p>This paragraph carries a claim marker <span data-claim="C-01">C-01</span>. '
    'See page <span class="cite" data-page="247" data-page-kind="calculated">247</span>, '
    'derived from the chapter offset.</p>',
)

# Case 2: an SVG with no adjacent screen-reader twin.
MISSING_TWIN = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Fixture topic page</title>
<style>
@media print {
  .sr-only { position: static; }
}
</style>
</head>
<body>
<article>
<h1>Fixture topic</h1>
<p>This paragraph carries a claim marker <span data-claim="C-01">C-01</span>.</p>
<figure>
<svg viewBox="0 0 100 40" role="img" aria-labelledby="fig1-title fig1-desc">
  <title id="fig1-title">Fixture matrix</title>
  <desc id="fig1-desc">Two rows of a fixture matrix.</desc>
  <rect x="1" y="1" width="98" height="18"></rect>
</svg>
</figure>
</article>
</body>
</html>
"""

# Case 3: a script tag, which would carry teaching behaviour.
SCRIPT_TAG = BASELINE.replace(
    "</article>",
    '<script>document.title = "changed";</script>\n</article>',
)

# Case 4: an em dash. The literal character is injected at run time.
EM_DASH = BASELINE.replace(
    "<h1>Fixture topic</h1>",
    "<h1>Fixture topic{EM}with a prohibited dash</h1>",
)

CASES = [
    ("baseline-valid", 0, BASELINE, "control: a clean page must be accepted"),
    (
        "case-calculated-page",
        1,
        CALCULATED_PAGE,
        "a page marked data-page-kind=calculated must be rejected",
    ),
    (
        "case-missing-twin",
        1,
        MISSING_TWIN,
        "an SVG with no adjacent visual-twin must be rejected",
    ),
    ("case-script-tag", 1, SCRIPT_TAG, "a script tag must be rejected"),
    ("case-em-dash", 1, EM_DASH, "an em dash must be rejected"),
]
