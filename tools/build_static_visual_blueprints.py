#!/usr/bin/env python3
"""Generate static SVG blueprints and restrained image prompts for SV01 stations.

The output is a production blueprint, not a rendered or accepted plate. It takes
its station set from the built book, uses any existing authored chapter visual
plan, and quotes the source page before suggesting a layout. No fact is added.

    python3 tools/build_static_visual_blueprints.py --root /tmp/book
"""
import argparse
import html
from html.parser import HTMLParser
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import census_built_surface as census  # noqa: E402

LAYOUTS = {
    "Flow": "a left to right sequence of 3 to 5 labelled steps, arrows between steps, one consequence at the end",
    "Fork": "one decision node and clearly separated branches, with the condition written at each branch",
    "Matrix": "a legible grid with rows for the source distinctions and columns for the exact tests or consequences",
    "Ladder": "a vertical sequence of dated or ranked rungs, each rung carrying one source grounded proposition",
    "Ruler": "a horizontal time axis with only dates and events stated in the station",
    "Ledger": "a numbered evidence table with one claim per row and its source outcome in a separate column",
    "Sheet": "a compact ruled table, one source item per row, with a wide label column and a concise effect column",
    "Tile": "a regular grid of labelled tiles, with the common concept in a header and one source fact per tile",
    "Chart": "a simple chart with axes, units, a visible baseline and values copied exactly from the source text",
    "Map": "a clean schematic map or boundary diagram with a north marker, key and only named places from the source; do not draw a boundary unless an official boundary source is opened and cited",
    "Scene": "a two or three object editorial scene, arranged to explain the mechanism, with all labels added in SVG",
    "Section Cut": "a stacked cutaway with labelled layers, each layer tied to a named constitutional mechanism",
    "Hub": "a central concept and a small number of labelled spokes, with no decorative nodes",
    "Sketch": "a 4:3 Mains answer diagram with a clear center, labelled relationship lines and room for a handwritten transcript",
}

WIDE = {"Flow", "Ruler", "Chart", "Map", "Scene"}


def load_visual_plans(path):
    spec = importlib.util.spec_from_file_location("chapter_plans", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return {row[0]: (row[1], row[2], row[3])
            for plans in module.VISUALS.values() for row in plans}


def page_chapters(directory):
    out = {}
    for name in os.listdir(directory):
        if not re.match(r"^\d\d-.*\.md$", name) or name == "00-INDEX.md":
            continue
        display = int(name[:2])
        text = open(os.path.join(directory, name), encoding="utf-8").read()
        match = re.search(r"^\*\*Files\.\*\*([^\n]*)", text, re.M)
        if not match:
            continue
        for page in re.findall(r"`([^`]+\.html)`", match.group(1)):
            out[page] = display
    return out


class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "svg"):
            self.skip += 1
        elif tag in ("/script", "/style", "/svg"):
            self.skip = max(0, self.skip - 1)
        elif tag in ("p", "li", "tr", "br", "h2", "h3", "div"):
            self.parts.append(" ")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "svg") and self.skip:
            self.skip -= 1
        elif tag in ("p", "li", "tr", "div"):
            self.parts.append(" ")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def plain_text(fragment):
    parser = VisibleText()
    parser.feed(fragment)
    return " ".join(" ".join(parser.parts).split())


def source_excerpt(text, limit=520):
    """Take a verbatim bounded excerpt. The complete station remains the authority."""
    text = html.unescape(text).strip()
    if len(text) <= limit:
        return text
    cut = text.rfind(" ", 0, limit)
    return text[:cut].rstrip(" ,;:") + " [excerpt ends; use the full station as the source]"


def choose_carrier(station, title, excerpt, plan):
    if plan:
        return plan[0], plan[1], plan[2], "AUTHORED CHAPTER PLAN"
    low = (title + " " + excerpt).lower()
    if "mains model answer" in low or "facsimile" in low:
        kind = "Sketch"
    elif "madhya pradesh" in low and any(x in low for x in ("boundary", "district", "state", "map")):
        kind = "Map"
    elif "charge" in low:
        kind = "Matrix"
    elif any(x in low for x in ("case", "court", "judgment", "judgement", "decision")):
        kind = "Ladder"
    elif any(x in low for x in ("date", "year", "chronology", "amendment")):
        kind = "Ruler"
    elif any(x in low for x in ("article ", "articles ", "composition", "qualification", "powers", "distinction", "compare", "difference")):
        kind = "Matrix"
    elif any(x in low for x in ("process", "procedure", "how ", "steps", "election", "checks")):
        kind = "Flow"
    elif "hindi" in low or "text" in low:
        kind = "Sheet"
    else:
        kind = "Hub"
    return kind, "%s, using only the propositions in this station" % title, \
        "static 2D vector, no people or decorative symbols", "AUDITOR TEMPLATE"


def svg_blueprint(display, page, station, title, words, carrier, content, medium,
                  excerpt, math_row):
    ratio = "16:9" if carrier in WIDE else "4:3"
    width, height = (1200, 675) if ratio == "16:9" else (900, 675)
    layout = LAYOUTS.get(carrier, LAYOUTS["Hub"])
    has_math = math_row.get("status") == "OPEN"
    structural = "YES, pair this plate with the open worked-duty item" if has_math else "No open worked-duty row for this station"
    duty = ""
    if has_math:
        duty = ("**Open mechanical duty:** %s. **Rule:** %s. **Derivation:** %s. "
                "**Worked example:** %s. **Exam use:** %s. Keep the visual and worked content unit together.\n\n"
                % tuple(math_row.get(key, "") or "not specified in the register"
                        for key in ("duty", "rule_in_words", "derivation", "worked_example", "exam_use")))
    prompt_source = excerpt
    if len(prompt_source) > 240:
        prompt_source = prompt_source[:240].rsplit(" ", 1)[0] + " [use the full source anchor in this brief]"
    prompt = (
        "Make a static 2D editorial plate for an Indian polity textbook, aspect ratio %s. "
        "Subject: %s. Use a %s layout: %s. The source says: %s. "
        "Depict only elements directly named by that source. No generated faces, seals, "
        "silhouettes, flags used as decoration, invented numbers, letters or labels. "
        "White background, black or dark navy line work, one high contrast amber or teal accent, "
        "large simple shapes and generous print margins. The learning labels and every exact value "
        "will be typeset in the companion SVG, not baked into a raster. No interactivity, animation, "
        "JavaScript or external image dependency."
    ) % (ratio, title, carrier, layout, prompt_source)
    return [
        "### Display %02d, `%s`, station `%s`: %s" % (display, page, station, title),
        "",
        "**Status:** SVG BLUEPRINT, not rendered art and not an editorial acceptance. **Carrier:** %s. **Canvas:** %s (`viewBox=0 0 %d %d`). **Source section:** %d words. **D-6 mechanics:** %s." %
        (carrier, ratio, width, height, words, structural),
        "",
        "**Visual job:** %s. **Existing or proposed treatment:** %s. **Medium:** %s." %
        (content, layout, medium),
        "",
        "**SVG structure:** `<title>` and `<desc>` first; visible station title; a content region divided into source-based labelled groups; connectors only where the prose states a relationship; high contrast black text on white; source locator in a small bottom strip. Use minimum 24 px title and 20 px body labels at the declared viewBox. No scripts, animation, external fonts, embedded raster text, remote resources or hover states. Preserve reading order in SVG groups and give the same full text in the transcript.",
        "",
        "**Source excerpt, whitespace normalized from the built station:** " + excerpt,
        "",
        duty.rstrip(),
        "",
        "**Generation prompt:** " + prompt,
        "",
    ]


def coverage_anchors():
    return [
        "## Required coverage anchors",
        "",
        "These three blueprints are mandatory coverage checks. If their existing plates already meet the specification, they are revised in place rather than counted as additional SV01 findings. All text and values must be copied from the named station and its opened official source. The present file is a blueprint, not proof that the visual is already present or accepted.",
        "",
        "### Basic Structure timeline, Display 09, `10-amendment-basic-structure.html`, stations `s9-3` to `s9-5`",
        "",
        "**SVG:** 16:9 horizontal timeline. Separate the early challenge, the basic structure holding and later applications into dated markers. Use only case names, years and holdings printed at these stations. Mark any unresolved date or holding as a source check, not a label. Include a visible source strip and a transcript.",
        "",
        "**Generation prompt:** Create a clean, static 16:9 editorial timeline background for a constitutional amendment doctrine. Use a single left to right axis with open space for three to five SVG labels. No case names, dates or legal propositions in the raster. No faces, seals or silhouettes. High contrast, white ground, dark navy and one amber accent, print margins. The companion SVG supplies every exact case, year and holding from stations `s9-3` to `s9-5`.",
        "",
        "### Preamble concept hub, Display 04, `05-preamble.html`, stations `s4-3` and `s4-4`",
        "",
        "**SVG:** 4:3 concept hub. A central Preamble node connects to the six words in `s4-3` and the four promises in `s4-4`. Keep the two groups visibly distinct. Use only the word forms and explanations already on the page. No invented legal effect. Include `<title>`, `<desc>` and a linear transcript.",
        "",
        "**Generation prompt:** Create a restrained static 4:3 radial concept map background with one clear center and ten evenly spaced empty label cells, six in one group and four in another. Do not render words, icons that imply doctrine, seals or faces. High contrast, white background, dark navy outlines and one amber accent. The companion SVG supplies the exact six words and four promises from stations `s4-3` and `s4-4`.",
        "",
        "### Article 12 to 35 distinction matrices, Display 07, `08a-architecture-of-rights.html`, `08b-equality-and-freedom.html` and `08c-exploitation-religion-minorities.html`",
        "",
        "**SVG set:** three 4:3 static matrices, one per built page. Matrix A covers Articles 12, 13, 32, 33, 34, 35 and 226. Matrix B covers Articles 14 to 22. Matrix C covers Articles 23 to 30, Article 31 as described in its source station, and Articles 31A to 31C. For each article, reserve columns for subject, guarantee or power, limit or exception, and remedy or exam distinction where the page supplies it. Empty cells remain visibly marked for research; never infer a rule from the article number. Each matrix has a separate transcript and cited source locator.",

        "",
        "**Generation prompt:** Create three consistent static 4:3 constitutional comparison matrix backgrounds with a white ground, a strong black grid, high contrast dark navy headings and one amber row marker. Leave every cell blank for editable SVG text. Do not generate article numbers, legal text, emblems, faces or seals. The companion SVG fills only claims printed in the corresponding `08a-architecture-of-rights.html`, `08b-equality-and-freedom.html` and `08c-exploitation-religion-minorities.html` source stations and cites the opened Constitution text.",
        "",
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, help="fresh built book tree")
    parser.add_argument("--out", default=os.path.join("polity", "blueprints",
                                                       "STATIC-VISUAL-BLUEPRINTS-121-01.md"))
    parser.add_argument("--source-label", default="the fresh built-book tree supplied to the builder")
    args = parser.parse_args(argv)
    book = os.path.join(args.root, "polity", "book")
    pages = census.read_pages(book)
    findings, _ = census.check_sv01(pages, census.DEFAULTS)
    if len(findings) != 121:
        print("visual blueprint builder: expected 121 SV01 findings, got %d" % len(findings),
              file=sys.stderr)
        return 1
    plans = load_visual_plans(os.path.join(REPO, "polity", "blueprints", "chapter_plans.py"))
    page_map = page_chapters(os.path.join(REPO, "polity", "blueprints", "chapters"))
    math_path = os.path.join(args.root, "polity", "audit", "MATH-DUTY-01.tsv")
    math = {}
    if os.path.isfile(math_path):
        with open(math_path, encoding="utf-8", newline="") as handle:
            import csv
            for row in csv.DictReader(handle, delimiter="\t"):
                math[(row["page"], row["station"])] = row

    sections = {}
    for page, source in pages.items():
        for station, nav, section in census.station_sections(source):
            sections[(page, station)] = (nav, plain_text(section))

    lines = [
        "# Static Polity visual blueprints and image prompts",
        "",
        "**Source tree:** " + args.source_label + ". **Measured W2 gaps:** 121 SV01 station findings. **Rule:** a blueprint is not a rendered plate, and this register does not confer sign-off. The figure must be rendered at its actual print measure and reviewed by slug before it is accepted.",
        "",
        "**Required for each finished plate:** static, self-contained and print-first SVG with a title, description and linear transcript. All labels and numbers are typeset as SVG text from the source, not generated into a raster. No JavaScript, hover state, remote asset, generated face, seal or silhouette. The image-generation prompt is for an optional non-text supporting illustration. The complete teaching object is the labelled SVG.",

        "",
        "## Coverage and production order",
        "",
        "There are 121 station briefs below. Within each display, stations with an OPEN arithmetic duty are tagged first so a visual and its worked content unit can be remediated together. The other station visuals follow in chapter order. This is a design register, not an implementor queue: derive assignment order only from `polity/speckit/STORY-LEDGER-01.tsv` using `python3 tools/order_for.py --milestone NN`. That generated chapter batch interleaves W2 station visuals with W8 content rows. The three required cross-display coverage anchors follow the 121 briefs and are not counted as new SV01 findings.",
        "",
    ]
    math_priority = []
    ordinary = []
    for finding in findings:
        page, station = finding["page"], finding["station"]
        display = page_map.get(page)
        if display is None:
            print("visual blueprint builder: no chapter map for %s" % page, file=sys.stderr)
            return 2
        nav, source_text = sections[(page, station)]
        plan = plans.get(station)
        carrier, content, medium, plan_status = choose_carrier(station, nav, source_text, plan)
        math_row = math.get((page, station), {})
        has_math = math_row.get("status") == "OPEN"
        duty = math_row.get("duty", "")
        excerpt = source_excerpt(source_text)
        card = svg_blueprint(display, page, station, nav, finding["words"], carrier,
                             content, medium, excerpt, math_row)
        row = (display, station, card, has_math)
        (math_priority if has_math else ordinary).append(row)
    ordered = sorted(math_priority + ordinary, key=lambda x: (x[0], 0 if x[3] else 1, x[1]))
    for display, station, card, has_math in ordered:
        lines.extend(card)
    lines.extend(coverage_anchors())
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    output = "\n".join(lines).rstrip() + "\n"
    output = output.replace("\u2013", "-").replace("\u2014", "-")
    with open(args.out, "w", encoding="utf-8", newline="") as handle:
        handle.write(output)
    print("static visual blueprints: %d station briefs, %d mechanics first, 3 coverage anchors, wrote %s"
          % (len(findings), len(math_priority), args.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
