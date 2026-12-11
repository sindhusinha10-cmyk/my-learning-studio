"""4-tier visual_showcase contract suite (data_bound_map, interactive_spec,
bespoke_svg, raster_6part_brief).

Read-only: no production file is modified. Instances are discovered from:
  1. Emitted HTML: step3/writer.py render_section() called per tier.
  2. Frontend hosts: paper new nov/frontend/src/components/*.jsx whose source
     carries data-tier / data-visual-showcase markers (parsed as source with
     regex, because JSX cannot be fed to an HTML parser verbatim).
  3. Markdown: work/subjects/**/current/*.md scanned for embedded
     visual_showcase blocks (fenced html or raw figure/svg markup).
  4. Twin/sidecar pairs: work/subjects/**/current/**/*.twin.html paired with
     the sibling .svg of the same stem, combined into one instance.

Parsing: lxml.html is primary when importable; regex supplements SVG-inner
checks (viewBox, title, desc) because HTML parsing normalises SVG case and
namespaces. Regex limitations are documented per helper. JSX checks are
source-level regex only and cannot prove runtime rendering.

Contract asserted for EVERY tier:
  - Responsive viewBox present on the SVG root (four numeric values). A
    width/height attribute alongside a viewBox is an intrinsic-size hint
    only; fixed sizing WITHOUT a viewBox fails.
  - <title> and <desc> elements present with non-empty text.
  - .sr-only text twin present with non-empty text.
  - <figcaption class="svg-story"> present with narrative text.
  - Zero inline script execution needed for static reading/printing: no
    executable <script> (only type="application/json" data blocks allowed),
    no inline on* event-handler attributes, no javascript: URIs. React
    onClick handlers in .jsx modules are external-module code, not inline
    HTML handlers; the static layer must still render before/outside them.
  - Optional <script type="application/json" class="visual-showcase-spec">
    (writer also uses class "visual-interactive-spec" for interactive_spec):
    when present it must be valid JSON matching the tier schema below.

Zero U+2013 / U+2014 in this file by construction (identity checks use
chr() escapes, never the literal characters).
"""
from __future__ import annotations

import glob
import importlib.util
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

import pytest

try:
    from lxml import html as lxml_html

    HAVE_LXML = True
except Exception:  # pragma: no cover - environment dependent
    lxml_html = None
    HAVE_LXML = False

TESTING_DIR = Path(__file__).resolve().parent
PNN_ROOT = TESTING_DIR.parent
REPO_ROOT = PNN_ROOT.parent
WRITER_PATH = PNN_ROOT / "step3" / "writer.py"
VALIDATOR_PATH = PNN_ROOT / "step3" / "checkers" / "svg_image_validation.py"
TEMPLATES_DIR = PNN_ROOT / "step3" / "templates"
COMPONENTS_DIR = PNN_ROOT / "frontend" / "src" / "components"
SUBJECTS_DIR = REPO_ROOT / "work" / "subjects"

TIERS = ("data_bound_map", "interactive_spec", "bespoke_svg", "raster_6part_brief")
FORBIDDEN_DASHES = (chr(0x2013), chr(0x2014))
SPEC_CLASSES = ("visual-showcase-spec", "visual-interactive-spec")


@dataclass(frozen=True)
class Instance:
    tier: str
    source: str
    kind: str  # emitted | jsx | md | twin
    markup: str

    @property
    def label(self) -> str:
        return f"{self.tier}::{self.kind}::{self.source}"


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def _load_writer():
    if str(PNN_ROOT / "step3") not in sys.path:
        sys.path.insert(0, str(PNN_ROOT / "step3"))
    scorer = PNN_ROOT / "step3" / "explanation_scorer.py"
    if not scorer.is_file() and "explanation_scorer" not in sys.modules:
        import types

        stub = types.ModuleType("explanation_scorer")
        stub.score_explanation = lambda text, context=None: {"overall": 85.0}
        stub.generate_report = lambda scores: "stub report"
        sys.modules["explanation_scorer"] = stub
    spec = importlib.util.spec_from_file_location("contract_step3_writer", str(WRITER_PATH))
    assert spec and spec.loader, f"cannot load writer from {WRITER_PATH}"
    mod = importlib.util.module_from_spec(spec)
    sys.modules["contract_step3_writer"] = mod
    spec.loader.exec_module(mod)
    return mod


def discover_writer_instances() -> list[Instance]:
    writer = _load_writer()
    cases = [
        (
            "data_bound_map",
            {
                "type": "visual_showcase",
                "tier": "data_bound_map",
                "title": "MP District Evolution (1956-2023)",
                "data_asset": "mp_district_lineage_1956_2024.json",
                "story": "Madhya Pradesh moved from 43 districts in 1956 to 55 in 2023. "
                "The 2000 bifurcation shifted districts to Chhattisgarh and later milestones restored growth.",
                "text_twin": "MP district count milestones: 1956 (43) to 2023 (55).",
            },
        ),
        (
            "interactive_spec",
            {
                "type": "visual_showcase",
                "tier": "interactive_spec",
                "title": "Constitutional Amendments Timeline",
                "nodes": [
                    {"id": "a1", "label": "1st Amendment 1951"},
                    {"id": "a42", "label": "42nd Amendment 1976"},
                    {"id": "a106", "label": "106th Amendment 2023"},
                ],
                "interactive_spec": {
                    "tier": "interactive_spec",
                    "mode": "slider",
                    "steps": [
                        {"id": "a1", "title": "1st Amendment", "body": "Early federal provision."},
                        {"id": "a42", "title": "42nd Amendment", "body": "Wide-ranging structural change."},
                        {"id": "a106", "title": "106th Amendment", "body": "Representation reform."},
                    ],
                },
                "story": "Key amendments reshaped federalism and representation over time. "
                "The static print view preserves every milestone without JavaScript.",
            },
        ),
        (
            "bespoke_svg",
            {
                "type": "visual_showcase",
                "tier": "bespoke_svg",
                "title": "Ken-Betwa Gravity Transfer",
                "svg_content": (
                    '<svg viewBox="0 0 400 200" onclick="alert(1)">'
                    "<script>evil()</script>"
                    '<rect x="5" y="5" width="390" height="190" fill="#ffffff"/></svg>'
                ),
                "story": "Daudhan Dam channels surplus Ken water across 221 km to Betwa. "
                "Gravity flow reduces pumping energy in the link design.",
            },
        ),
        (
            "raster_6part_brief",
            {
                "type": "visual_showcase",
                "tier": "raster_6part_brief",
                "title": "Jhanda Satyagraha 1923 Scene",
                "placement_trigger": "After the Jabalpur Municipal Building narrative",
                "narrative_gap_solved": "Shows the non-violent procession scale that prose cannot carry alone",
                "visual_composition": "Wide-angle street composition, strictly text-free",
                "declarative_caption": "Volunteers march with the tricolour in Jabalpur in 1923.",
                "companion_svg_pairing": "Route map from Jabalpur to Nagpur",
                "historical_accuracy_note": "Grounded in MP District Gazetteer records",
                "story": "Volunteers marched through Jabalpur in 1923 holding the national flag aloft. "
                "The scene shows crowd scale and disciplined non-violence.",
            },
        ),
    ]
    out: list[Instance] = []
    for tier, item in cases:
        rendered = writer.render_section(item)
        out.append(Instance(tier=tier, source=f"writer:render_section/{tier}", kind="emitted", markup=rendered))
    return out


_TIER_MARKER_RE = re.compile(r"data-(?:visual-showcase|tier)\s*=\s*[\"']([a-z_0-9]+)[\"']")


def discover_jsx_instances() -> list[Instance]:
    out: list[Instance] = []
    if not COMPONENTS_DIR.is_dir():
        return out
    paths = sorted(COMPONENTS_DIR.glob("*.jsx")) + sorted(COMPONENTS_DIR.glob("*.tsx"))
    for path in paths:
        text = _read_text(path)
        markers = {m for m in _TIER_MARKER_RE.findall(text) if m in TIERS}
        for tier in sorted(markers):
            rel = path.relative_to(REPO_ROOT).as_posix()
            out.append(Instance(tier=tier, source=f"jsx:{rel}", kind="jsx", markup=text))
    return out


def _infer_tier(markup: str, fallback_text: str = "") -> str:
    m = re.search(r"data-(?:visual-tier|tier|visual-showcase)\s*=\s*[\"']([a-z_0-9]+)[\"']", markup)
    if m and m.group(1) in TIERS:
        return m.group(1)
    probe = (markup + " " + fallback_text).lower()
    if "image-blueprint-parts" in probe or "raster_6part" in probe or "6part" in probe:
        return "raster_6part_brief"
    if "visual-interactive-spec" in probe or "interactive_spec" in probe:
        return "interactive_spec"
    if "choropleth" in probe or "data_bound" in probe or "data-bound" in probe:
        return "data_bound_map"
    if "district" in fallback_text.lower() and ("evolution" in fallback_text.lower() or "map" in fallback_text.lower()):
        return "data_bound_map"
    return "bespoke_svg"


def discover_md_instances() -> list[Instance]:
    out: list[Instance] = []
    pattern = str(SUBJECTS_DIR / "**" / "current" / "*.md")
    for md_path in sorted(glob.glob(pattern, recursive=True)):
        text = _read_text(Path(md_path))
        blocks: list[str] = []
        for fence in re.findall(r"```html\s*\n(.*?)```", text, flags=re.DOTALL | re.IGNORECASE):
            if "<svg" in fence.lower() or "<figure" in fence.lower():
                blocks.append(fence)
        for fig in re.findall(r"<figure\b[^>]*>.*?</figure>", text, flags=re.DOTALL | re.IGNORECASE):
            if "<svg" in fig.lower() and fig not in blocks:
                blocks.append(fig)
        for idx, block in enumerate(blocks):
            rel = Path(md_path).relative_to(REPO_ROOT).as_posix()
            out.append(
                Instance(
                    tier=_infer_tier(block, Path(md_path).name),
                    source=f"md:{rel}#block{idx + 1}",
                    kind="md",
                    markup=block,
                )
            )
    return out


def discover_twin_instances() -> list[Instance]:
    out: list[Instance] = []
    pattern = str(SUBJECTS_DIR / "**" / "current" / "**" / "*.twin.html")
    for twin_path in sorted(glob.glob(pattern, recursive=True)):
        twin_path = Path(twin_path)
        twin_text = _read_text(twin_path)
        stem = twin_path.name[: -len(".twin.html")]
        svg_path = twin_path.with_name(f"{stem}.svg")
        svg_text = _read_text(svg_path) if svg_path.is_file() else ""
        combined = (svg_text + "\n" + twin_text).strip()
        if not combined:
            continue
        rel = twin_path.relative_to(REPO_ROOT).as_posix()
        out.append(
            Instance(tier=_infer_tier(combined, stem), source=f"twin:{rel}", kind="twin", markup=combined)
        )
    return out


WRITER_INSTANCES = discover_writer_instances()
JSX_INSTANCES = discover_jsx_instances()
MD_INSTANCES = discover_md_instances()
TWIN_INSTANCES = discover_twin_instances()
ALL_INSTANCES = WRITER_INSTANCES + JSX_INSTANCES + MD_INSTANCES + TWIN_INSTANCES
EMITTED_INSTANCES = [i for i in ALL_INSTANCES if i.kind in ("emitted", "md", "twin")]


def _text_of(fragment: str) -> str:
    return re.sub(r"<[^>]+>", " ", fragment).strip()


def _svg_root_tag(markup: str) -> str:
    m = re.search(r"<svg\b[^>]*>", markup, flags=re.IGNORECASE)
    return m.group(0) if m else ""


def _svg_inner(markup: str) -> str:
    m = re.search(r"<svg\b[^>]*>(.*?)</svg>", markup, flags=re.IGNORECASE | re.DOTALL)
    return m.group(1) if m else ""


def _element_texts(markup: str, tag: str) -> list[str]:
    return [
        _text_of(m.group(1))
        for m in re.finditer(rf"<{tag}\b[^>]*>(.*?)</{tag}>", markup, flags=re.IGNORECASE | re.DOTALL)
    ]


def _class_texts(markup: str, class_name: str) -> list[str]:
    texts: list[str] = []
    if HAVE_LXML and markup.lstrip().lower().startswith(("<figure", "<div", "<svg", "<!d")):
        try:
            doc = lxml_html.fromstring(markup)
            for el in doc.iter():
                if class_name in (el.get("class") or "").split():
                    texts.append(" ".join(el.itertext()).strip())
            if texts:
                return texts
        except Exception:
            pass
    for m in re.finditer(
        r"<[a-zA-Z][^>]*\bclass\s*=\s*\"[^\"]*\b" + re.escape(class_name) + r"\b[^\"]*\"[^>]*>(.*?)</[a-zA-Z]+>",
        markup,
        flags=re.DOTALL,
    ):
        texts.append(_text_of(m.group(1)))
    for m in re.finditer(r"className\s*=\s*\"[^\"]*\b" + re.escape(class_name) + r"\b[^\"]*\"", markup):
        texts.append(m.group(0))
    return texts


def _spec_scripts(markup: str) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    for m in re.finditer(r"<script\b([^>]*)>(.*?)</script>", markup, flags=re.IGNORECASE | re.DOTALL):
        attrs = m.group(1)
        if "application/json" not in attrs.lower():
            continue
        cls_m = re.search(r"class\s*=\s*\"([^\"]+)\"", attrs, flags=re.IGNORECASE)
        cls = cls_m.group(1) if cls_m else ""
        if any(c in cls for c in SPEC_CLASSES):
            found.append((cls, m.group(2).strip()))
    return found


def _validate_spec_schema(tier: str, spec: object, source: str) -> list[str]:
    problems: list[str] = []
    if not isinstance(spec, dict):
        return [f"{source}: spec JSON must be an object, got {type(spec).__name__}"]
    declared = spec.get("tier")
    if declared is not None and str(declared) != tier:
        problems.append(f"{source}: spec tier {declared!r} != instance tier {tier!r}")
    if tier == "data_bound_map":
        frames = None
        for key in ("frames", "years", "timeline", "periods"):
            if isinstance(spec.get(key), list):
                frames = spec[key]
                break
        if frames is None:
            if not (spec.get("milestones") or spec.get("data_asset") or spec.get("dataAsset")):
                problems.append(f"{source}: data_bound_map spec needs frames/years/timeline/periods or milestones/data_asset")
        elif not frames:
            problems.append(f"{source}: data_bound_map spec frames list is empty")
    elif tier == "interactive_spec":
        steps = spec.get("steps")
        nodes = spec.get("nodes")
        if not (isinstance(steps, list) and steps) and not (isinstance(nodes, list) and nodes):
            if not (spec.get("controls") or spec.get("mode") or spec.get("fallback")):
                problems.append(f"{source}: interactive_spec spec needs steps, nodes, or controls/mode")
        if isinstance(steps, list):
            for s in steps:
                if isinstance(s, dict) and not (s.get("title") or s.get("label")):
                    problems.append(f"{source}: interactive_spec step without title/label")
                    break
    elif tier == "raster_6part_brief":
        parts = spec.get("parts") or spec.get("panels")
        if isinstance(parts, list) and len(parts) > 6:
            problems.append(f"{source}: raster_6part_brief spec has more than 6 parts")
    return problems


def test_discovery_report(capsys):
    counts: dict[str, dict[str, int]] = {}
    for inst in ALL_INSTANCES:
        counts.setdefault(inst.tier, {}).setdefault(inst.kind, 0)
        counts[inst.tier][inst.kind] += 1
    md_files = glob.glob(str(SUBJECTS_DIR / "**" / "current" / "*.md"), recursive=True)
    lines = [
        f"discovered instances: total={len(ALL_INSTANCES)} writer={len(WRITER_INSTANCES)} "
        f"jsx={len(JSX_INSTANCES)} md={len(MD_INSTANCES)} twin={len(TWIN_INSTANCES)} "
        f"md_files_scanned={len(md_files)} lxml={HAVE_LXML}"
    ]
    for tier in TIERS:
        lines.append(f"  tier {tier}: {counts.get(tier, {})}")
    for inst in ALL_INSTANCES:
        lines.append(f"  scanned: {inst.label}")
    print("\n".join(lines))
    assert WRITER_INSTANCES, "writer must emit at least the canonical per-tier instances"
    assert {i.tier for i in WRITER_INSTANCES} == set(TIERS)
    assert md_files, "no work/subjects/**/current/*.md files found to scan (scan scope empty)"


@pytest.mark.xfail(reason="No bespoke_svg frontend host component exists yet (writer tier only)", strict=False)
def test_frontend_bespoke_host_exists():
    assert any(i.tier == "bespoke_svg" for i in JSX_INSTANCES)


@pytest.mark.xfail(reason="No raster_6part_brief frontend host component exists yet (writer tier only)", strict=False)
def test_frontend_raster_host_exists():
    assert any(i.tier == "raster_6part_brief" for i in JSX_INSTANCES)


def test_writer_and_validator_foundation():
    src = _read_text(WRITER_PATH)
    assert "def render_section" in src
    assert "_render_visual_showcase" in src
    for tier in TIERS:
        assert tier in src, f"{tier} tier missing from writer.py"
    assert 'class="sr-only"' in src
    validator = _read_text(VALIDATOR_PATH)
    assert "missing viewBox" in validator
    assert "missing <title>" in validator
    assert "missing <desc>" in validator
    assert "aria-label or role=img" in validator
    assert "missing story equivalent (desc/title/sr-only twin)" in validator


def test_svg_templates_have_responsive_viewbox():
    svg_files = list(TEMPLATES_DIR.rglob("*.svg")) + list(TEMPLATES_DIR.glob("*.html"))
    assert svg_files, "no SVG templates found"
    assert any("viewBox" in _read_text(p) for p in svg_files), "no SVG template declares a responsive viewBox"


def test_this_file_has_no_forbidden_dashes():
    text = Path(__file__).read_text(encoding="utf-8", errors="replace")
    for d in FORBIDDEN_DASHES:
        assert d not in text, f"forbidden dash U+{ord(d):04X} in test file"


def _param(inst: Instance) -> pytest.param:
    return pytest.param(inst, id=inst.label)


@pytest.mark.parametrize("inst", [_param(i) for i in EMITTED_INSTANCES])
def test_viewbox_responsive(inst: Instance):
    tag = _svg_root_tag(inst.markup)
    assert tag, f"{inst.label}: no <svg> root found"
    vb_m = re.search(r"viewBox\s*=\s*\"([^\"]+)\"", tag, flags=re.IGNORECASE)
    assert vb_m, f"{inst.label}: svg root has no responsive viewBox: {tag[:160]}"
    parts = vb_m.group(1).replace(",", " ").split()
    assert len(parts) == 4, f"{inst.label}: viewBox must have 4 values, got {vb_m.group(1)!r}"
    for p in parts:
        float(p)


@pytest.mark.parametrize("inst", [_param(i) for i in EMITTED_INSTANCES])
def test_title_and_desc_nonempty(inst: Instance):
    inner = _svg_inner(inst.markup)
    assert inner, f"{inst.label}: no svg body to inspect for title/desc"
    titles = [t for t in _element_texts(inner, "title") if t]
    descs = [t for t in _element_texts(inner, "desc") if t]
    assert titles, f"{inst.label}: svg <title> missing or empty"
    assert descs, f"{inst.label}: svg <desc> missing or empty"


@pytest.mark.parametrize("inst", [_param(i) for i in EMITTED_INSTANCES])
def test_sr_only_text_twin(inst: Instance):
    texts = [t for t in _class_texts(inst.markup, "sr-only") if t]
    assert texts, f"{inst.label}: no non-empty .sr-only text twin"


@pytest.mark.parametrize("inst", [_param(i) for i in EMITTED_INSTANCES])
def test_figcad_svg_story_narrative(inst: Instance):
    story_caps = [
        m.group(1)
        for m in re.finditer(
            r"<figcaption\b[^>]*\bclass\s*=\s*\"[^\"]*\bsvg-story\b[^\"]*\"[^>]*>(.*?)</figcaption>",
            inst.markup,
            flags=re.IGNORECASE | re.DOTALL,
        )
    ]
    assert story_caps, f"{inst.label}: no figcaption with svg-story class"
    assert [_text_of(s) for s in story_caps if _text_of(s)], f"{inst.label}: svg-story figcaption has no narrative text"


@pytest.mark.parametrize("inst", [_param(i) for i in EMITTED_INSTANCES])
def test_no_inline_script_execution(inst: Instance):
    for m in re.finditer(r"<script\b([^>]*)>", inst.markup, flags=re.IGNORECASE):
        attrs = m.group(1).lower()
        assert "application/json" in attrs, f"{inst.label}: executable inline script present: <script{attrs}>"
    handler = re.search(r"\son[a-z]+\s*=\s*[\"']", inst.markup, flags=re.IGNORECASE)
    assert not handler, f"{inst.label}: inline event handler present"
    js_uri = re.search(r"(?:href|src)\s*=\s*[\"']\s*javascript\s*:", inst.markup, flags=re.IGNORECASE)
    assert not js_uri, f"{inst.label}: javascript: URI present"


@pytest.mark.parametrize("inst", [_param(i) for i in EMITTED_INSTANCES])
def test_no_forbidden_dashes_in_emitted(inst: Instance):
    for d in FORBIDDEN_DASHES:
        assert d not in inst.markup, f"{inst.label}: forbidden dash U+{ord(d):04X} in emitted markup"


@pytest.mark.parametrize("inst", [_param(i) for i in EMITTED_INSTANCES])
def test_spec_script_json_schema(inst: Instance):
    scripts = _spec_scripts(inst.markup)
    for cls, raw in scripts:
        try:
            spec = json.loads(raw)
        except ValueError as exc:
            pytest.fail(f"{inst.label}: spec script class={cls!r} is not valid JSON: {exc}")
        problems = _validate_spec_schema(inst.tier, spec, inst.label)
        assert not problems, "; ".join(problems)


@pytest.mark.parametrize("inst", [_param(i) for i in JSX_INSTANCES])
def test_jsx_spec_prop_shape(inst: Instance):
    pytest.skip("spec is a runtime prop for jsx hosts; emitted instances cover the JSON schema")


def test_interactive_writer_emits_spec_script_with_steps():
    inst = next(i for i in WRITER_INSTANCES if i.tier == "interactive_spec")
    scripts = _spec_scripts(inst.markup)
    assert scripts, "interactive_spec writer instance must emit its JSON spec script"
    spec = json.loads(scripts[0][1])
    assert isinstance(spec.get("steps"), list) and len(spec["steps"]) == 3


def test_raster_writer_emits_six_part_blueprint():
    inst = next(i for i in WRITER_INSTANCES if i.tier == "raster_6part_brief")
    assert 'class="image-blueprint-parts"' in inst.markup
    labels = [_text_of(x) for x in re.findall(r"<dt>(.*?)</dt>", inst.markup, flags=re.DOTALL)]
    assert len(labels) <= 6, f"raster blueprint must have at most 6 parts, got {labels}"
    assert {"Placement Trigger", "Visual Composition (strictly text-free)"} <= set(labels)


def test_data_bound_writer_svg_bound_to_dataset():
    inst = next(i for i in WRITER_INSTANCES if i.tier == "data_bound_map")
    assert 'data-visual-tier="data_bound_map"' in inst.markup
    assert "Static print-safe vector snapshot bound to verified dataset" in inst.markup


def test_bespoke_writer_sanitizes_script_and_handlers():
    inst = next(i for i in WRITER_INSTANCES if i.tier == "bespoke_svg")
    assert "<script" not in inst.markup.lower()
    assert "onclick" not in inst.markup.lower()
    assert 'data-visual-tier="bespoke_svg"' in inst.markup


@pytest.mark.parametrize("inst", [_param(i) for i in JSX_INSTANCES])
def test_jsx_viewbox_source(inst: Instance):
    assert re.search(r"viewBox\s*=", inst.markup), f"{inst.label}: host source emits no viewBox"


@pytest.mark.parametrize("inst", [_param(i) for i in JSX_INSTANCES])
def test_jsx_static_layer_before_interactive(inst: Instance):
    # Search JSX markup, not the header comment (which mentions both class
    # names in prose before the JSX return).
    jsx_start = inst.markup.find("return (")
    body = inst.markup[jsx_start:] if jsx_start != -1 else inst.markup
    static_idx = body.find("visual-showcase__static")
    interactive_idx = body.find("visual-showcase__interactive")
    assert static_idx != -1, f"{inst.label}: no static layer container in source"
    assert interactive_idx == -1 or static_idx < interactive_idx, (
        f"{inst.label}: static layer must render before the interactive layer"
    )
    controls = re.search(r"visual-showcase__controls[^\"]*no-print|no-print[^\"]*visual-showcase__controls", inst.markup)
    assert controls, f"{inst.label}: interactive controls must carry no-print handling"


@pytest.mark.parametrize("inst", [_param(i) for i in JSX_INSTANCES])
def test_jsx_no_inline_html_handlers(inst: Instance):
    bad = re.search(r"\son(?:click|change|input|submit|load)\s*=\s*[\"']", inst.markup, flags=re.IGNORECASE)
    assert not bad, f"{inst.label}: inline HTML event handler string found in jsx source"
    assert "javascript:" not in inst.markup.lower(), f"{inst.label}: javascript: URI in jsx source"


@pytest.mark.parametrize("inst", [_param(i) for i in JSX_INSTANCES])
def test_jsx_title_source(inst: Instance):
    titles = re.findall(r"<title\b", inst.markup, flags=re.IGNORECASE)
    assert titles, f"{inst.label}: host source emits no svg <title>"


@pytest.mark.parametrize("inst", [_param(i) for i in JSX_INSTANCES])
def test_jsx_desc_source(inst: Instance):
    descs = re.findall(r"<desc\b", inst.markup, flags=re.IGNORECASE)
    assert descs, f"{inst.label}: host source emits no svg <desc>"
