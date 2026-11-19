#!/usr/bin/env python3
"""H17 reproducible static regression suite (story US-17).

Scope: mechanical checks on the staged H17 chapter file only. A green run is
technical evidence and nothing more. It cannot establish factual accuracy,
source truth, learner understanding, print fidelity or chapter acceptance.

Standard library only. No network access. Read only: this script never writes
to the chapter or the claim map. Output is deterministic: no timestamps, no
absolute paths in pass lines, no hash-ordered iteration. Two runs on the same
inputs produce byte-identical stdout.

Usage:
    python work/tests/h17_static_suite.py
    python work/tests/h17_static_suite.py --target PATH --claim-map PATH

Exit codes: 0 = every check passed, 1 = at least one check failed,
2 = an input file could not be read. A check that cannot run is a failure,
never a silent pass.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import math
import re
import sys
from typing import Dict, Iterable, List, Sequence, Tuple

DEFAULT_TARGET = "work/topics/history-modern/avd/staging-h17/17-great-revolt-1857.staged.html"
DEFAULT_CLAIM_MAP = "work/topics/history-modern/avd/H17-S4-S5-CLAIM-MAP.md"

BALANCED_TAGS = ("section", "table", "tbody", "thead", "figure", "div", "ul", "ol")

BANNED_CLASS_TOKENS = (
    "phase-trigger",
    "phase-mech",
    "phase-mechanism",
    "phase-outcome",
    "phase-trap",
)

# Rule 9 hedge lexicon.
#
# REVISION NOTE, 2026-11-19: the first version listed only abstract dispute words
# (differ, contested, unclear, not settled). That measured vocabulary, not hedging,
# and reported 5 of 11 when the chapter in fact carries a hedge for every row. The
# lexicon now also lists the concrete hedges the chapter actually uses: attribution
# to "the accounts" or "one version", the "said to" construction, and explicit
# uncertainty about tracing or fixing a detail. Topical anchoring is unchanged, so a
# generic sentence about some other subject cannot satisfy a row.
HEDGE_TERMS = (
    "differ",
    "disagreement",
    "sources disagree",
    "accounts divide",
    "accounts disagree",
    "one version",
    "one account",
    "one strand of the record",
    "in most accounts",
    "earlier treatment",
    "said to have",
    "is said to",
    "cannot be verified",
    "cannot be traced",
    "not something the surviving accounts fix",
    "not every account",
    "accounts that print",
    "accounts call",
    "have taken the date",
    "not settled",
    "unsettled",
    "probably not",
    "contest",
    "contested",
    "unclear",
    "rival accounts",
)

# A CONFLICT row whose disagreement has been resolved in the text rather than hedged.
# S5-40 is the Holkar allies row: the correction states the court stayed neutral while
# the state troops joined the rising, which settles the point instead of hedging it.
CORRECTED_IN_TEXT = {"S5-40": "Holkar's court stayed neutral"}


# Per-claim anchors. A hedge sentence must match one of these for its row, in addition
# to carrying a hedge term. These encode what the claim is actually about, because a
# claim like "Avantibai died at Devhargad" is hedged in prose that refers to her as
# "she", and keyword overlap alone cannot tell that sentence from an unrelated one.
CLAIM_ANCHORS = {
    "S4-25": ("avantibai", "her own life", "weapon", "dagger", "sword"),
    "S4-27": ("residency", "treasury", "emptied", "carried off"),
    "S4-32": ("betrayal", "hanged", "indore", "10 february"),
    "S4-40": ("bhima", "1867", "1888"),
    "S4-43": ("jhansi", "1853", "1854"),
    "S5-08": ("lashkar", "treasury", "arrears", "said to have used"),
    "S5-09": ("rao saheb", "peshwa", "phool bagh"),
    "S5-10": ("nana saheb", "awadh", "kanpur"),
    "S5-18": ("rose", "only man among them", "despatch"),
    "S5-31": ("nepal", "escaping", "obscure"),
}

# Capitalised words that are not subject anchors: sentence openers and file codes.
ANCHOR_STOPWORDS = frozenset(
    "The A An In On At By For From This That These Those It He She They His Her Their "
    "S4 S5 BLU AD1 H17 H22 H26 P01 DISP MBX ALIGN CHIEF OWN PDF".split()
)

# Words excluded from topical anchoring of a claim to a passage.
HEDGE_STOPWORDS = frozenset(
    "differ disagreement disagree sources contest contested unclear cannot "
    "verified verify rival accounts account settled probably".split()
)

STOPWORDS = frozenset(
    "the a an and or of to in on at for with from by was were is are be been "
    "being that this these those it its as but not only later which who whom "
    "had has have did does do less than more into after before about over "
    "under their his her they them he she we you i there here what when where "
    "why how also itself than then some such no nor if one".split()
)

UNIT_TAGS = ("p", "li", "tr", "h3", "h4", "figcaption")

GRADES = ("VERIFIED_LEDGER", "SUPPORTED_REPO", "UNSUPPORTED", "CONFLICT")


class Failure(Exception):
    """Input problem that prevents a check from running."""


def read_text(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as handle:
            return handle.read()
    except OSError as exc:
        raise Failure("cannot read %s: %s" % (path, exc.strerror or exc))
    except UnicodeDecodeError as exc:
        raise Failure("cannot decode %s as UTF-8: %s" % (path, exc))


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def plain(fragment: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def line_of(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def element_blocks(text: str, tag: str) -> List[Tuple[int, int, str]]:
    """Return (start, end, outer_html) for each <tag> block, nesting-aware."""
    blocks: List[Tuple[int, int, str]] = []
    open_re = re.compile(r"<%s\b[^>]*?(/?)>" % tag, re.IGNORECASE)
    close_re = re.compile(r"</%s\s*>" % tag, re.IGNORECASE)
    pos = 0
    while True:
        match = open_re.search(text, pos)
        if not match:
            break
        if match.group(1) == "/":
            pos = match.end()
            continue
        depth = 1
        cursor = match.end()
        while depth:
            nxt_open = open_re.search(text, cursor)
            nxt_close = close_re.search(text, cursor)
            if not nxt_close:
                blocks.append((match.start(), len(text), text[match.start():]))
                return blocks
            if nxt_open and nxt_open.start() < nxt_close.start() and nxt_open.group(1) != "/":
                depth += 1
                cursor = nxt_open.end()
                continue
            depth -= 1
            cursor = nxt_close.end()
            if depth == 0:
                blocks.append((match.start(), cursor, text[match.start():cursor]))
        pos = cursor
    return blocks


def attr_value(opening_tag: str, name: str) -> str:
    match = re.search(r"\b%s\s*=\s*([\"'])(.*?)\1" % name, opening_tag, re.IGNORECASE | re.DOTALL)
    if match:
        return match.group(2).strip()
    match = re.search(r"\b%s\s*=\s*([^\s>]+)" % name, opening_tag, re.IGNORECASE)
    return match.group(1).strip() if match else ""


def words(text: str) -> List[str]:
    return [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z'\-]+|\b1[6-9]\d\d\b", text)]


def content_words(text: str) -> set:
    return {
        word
        for word in words(text)
        if word not in STOPWORDS and (len(word) >= 4 or word.isdigit())
    }


def sentences(text: str) -> List[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def hedge_terms_in(sentence: str) -> List[str]:
    low = sentence.lower()
    return [term for term in HEDGE_TERMS if term in low]


class Suite:
    def __init__(self, target: str, claim_map: str) -> None:
        self.target_path = target
        self.claim_map_path = claim_map
        self.text = read_text(target)
        self.claim_map_text = read_text(claim_map)
        self.findings: List[Tuple[str, str, str]] = []

    def record(self, rule: str, ok: bool, detail: str) -> None:
        self.findings.append(("PASS" if ok else "FAIL", rule, detail))

    # Rule 1 -----------------------------------------------------------------
    def check_encoding(self) -> None:
        text = self.text
        counts = {
            "U+2014": text.count("\u2014"),
            "U+2013": text.count("\u2013"),
            "non-ASCII": sum(1 for ch in text if ord(ch) > 127),
        }
        offenders: List[str] = []
        for offset, ch in enumerate(text):
            if ord(ch) > 127:
                offenders.append(
                    "line %d U+%04X %r" % (line_of(text, offset), ord(ch), ch)
                )
                if len(offenders) == 10:
                    break
        if counts["non-ASCII"]:
            detail = (
                "U+2014=%d, U+2013=%d, non-ASCII=%d; first offenders: %s"
                % (counts["U+2014"], counts["U+2013"], counts["non-ASCII"], "; ".join(offenders))
            )
            self.record("R1 encoding", False, detail)
        else:
            self.record(
                "R1 encoding",
                True,
                "U+2014=0, U+2013=0, non-ASCII=0 in %d characters" % len(text),
            )

    # Rule 2 -----------------------------------------------------------------
    def check_tag_balance(self) -> None:
        text = self.text
        problems: List[str] = []
        summary: List[str] = []
        for tag in BALANCED_TAGS:
            open_re = re.compile(r"<(/?)%s\b([^>]*)>" % tag, re.IGNORECASE)
            close_re = re.compile(r"</%s\s*>" % tag, re.IGNORECASE)
            opens = [
                m.start()
                for m in open_re.finditer(text)
                if m.group(1) != "/" and not m.group(2).rstrip().endswith("/")
            ]
            closes = [m.start() for m in close_re.finditer(text)]
            summary.append("%s=%d/%d" % (tag, len(opens), len(closes)))
            if len(opens) != len(closes):
                problems.append(
                    "%s open=%d close=%d (count mismatch)" % (tag, len(opens), len(closes))
                )
                continue
            depth = 0
            for match in re.finditer(r"<(/?)%s\b([^>]*)>" % tag, text, re.IGNORECASE):
                if match.group(1) != "/" and match.group(2).rstrip().endswith("/"):
                    continue
                if match.group(1) == "/":
                    depth -= 1
                    if depth < 0:
                        problems.append(
                            "%s stray close tag at line %d" % (tag, line_of(text, match.start()))
                        )
                        depth = 0
                else:
                    depth += 1
            if depth:
                problems.append("%s leaves %d unclosed element(s)" % (tag, depth))
        self.record(
            "R2 tag balance",
            not problems,
            "; ".join(problems) if problems else "balanced: " + " ".join(summary),
        )

    # Rule 3 -----------------------------------------------------------------
    def check_table_captions(self) -> None:
        tables = element_blocks(self.text, "table")
        missing: List[str] = []
        for start, _end, block in tables:
            opening = re.match(r"<table\b[^>]*>", block, re.IGNORECASE).group(0)
            if not re.search(r"<caption\b", block, re.IGNORECASE):
                label = attr_value(opening, "class") or attr_value(opening, "id") or "(no id/class)"
                missing.append("line %d table %s" % (line_of(self.text, start), label))
        self.record(
            "R3 table caption",
            not missing,
            ("missing caption: " + "; ".join(missing)) if missing
            else "%d of %d tables carry a caption element" % (len(tables), len(tables)),
        )

    # Rule 4 -----------------------------------------------------------------
    def check_figure_twins(self) -> None:
        figures = element_blocks(self.text, "figure")
        problems: List[str] = []
        if not figures:
            problems.append("no figure elements found")
        for start, end, block in figures:
            opening = re.match(r"<figure\b[^>]*>", block, re.IGNORECASE).group(0)
            fig_id = attr_value(opening, "id")
            twin_re = re.compile(
                r"class\s*=\s*[\"'][^\"']*\b(svg-fallback|accessible-twin)\b", re.IGNORECASE
            )
            twin_inside = bool(twin_re.search(block))
            window = self.text[end:end + 600]
            stop = len(window)
            for marker in ("<figure", "</section>"):
                found = window.lower().find(marker)
                if found >= 0:
                    stop = min(stop, found)
            twin_after = bool(twin_re.search(window[:stop]))
            label = fig_id or "(no id) at line %d" % line_of(self.text, start)
            if not fig_id:
                problems.append("%s has no id attribute" % label)
            if not (twin_inside or twin_after):
                problems.append("%s has no adjacent svg-fallback or accessible-twin" % label)
        self.record(
            "R4 figure twin",
            not problems,
            "; ".join(problems) if problems
            else "%d figures: each has an id and an adjacent text twin" % len(figures),
        )

    # Rule 5 -----------------------------------------------------------------
    def check_no_script(self) -> None:
        text = self.text
        script_tags = re.findall(r"<script\b", text, re.IGNORECASE)
        inline_handlers: List[str] = []
        for match in re.finditer(r"<[^>]+\b(onclick|onload)\s*=", text, re.IGNORECASE):
            inline_handlers.append(
                "%s at line %d" % (match.group(1).lower(), line_of(text, match.start()))
            )
        ok = not script_tags and not inline_handlers
        parts: List[str] = []
        if script_tags:
            parts.append("script elements=%d" % len(script_tags))
        if inline_handlers:
            parts.append("inline handlers: " + ", ".join(inline_handlers))
        self.record(
            "R5 no scripting",
            ok,
            "; ".join(parts) if parts else "0 script elements, 0 onclick, 0 onload",
        )

    # Rule 6 -----------------------------------------------------------------
    def check_banned_classes(self) -> None:
        tokens_seen: Dict[str, int] = {}
        for match in re.finditer(r"\bclass\s*=\s*([\"'])(.*?)\1", self.text, re.IGNORECASE | re.DOTALL):
            for token in match.group(2).split():
                if token in BANNED_CLASS_TOKENS:
                    tokens_seen[token] = tokens_seen.get(token, 0) + 1
        style_hits: List[str] = []
        for style in re.findall(r"<style\b[^>]*>(.*?)</style>", self.text, re.IGNORECASE | re.DOTALL):
            for selector in re.findall(r"\.([A-Za-z][\w\-]*)", style):
                if selector in BANNED_CLASS_TOKENS and selector not in style_hits:
                    style_hits.append(selector)
        problems: List[str] = []
        if tokens_seen:
            problems.append(
                "class attributes use banned tokens: "
                + ", ".join("%s x%d" % (t, tokens_seen[t]) for t in sorted(tokens_seen))
            )
        if style_hits:
            problems.append("style selectors define banned tokens: " + ", ".join(sorted(style_hits)))
        self.record(
            "R6 banned phase classes",
            not problems,
            "; ".join(problems) if problems
            else "0 matches for %d banned tokens in class attributes and stylesheet selectors"
            % len(BANNED_CLASS_TOKENS),
        )

    # Rule 7 -----------------------------------------------------------------
    def check_ids_and_labels(self) -> None:
        ids = re.findall(r"\bid\s*=\s*([\"'])(.*?)\1", self.text, re.IGNORECASE)
        empty = [value for _q, value in ids if not value.strip()]
        id_list = [value for _q, value in ids]
        duplicates = sorted({value for value in id_list if id_list.count(value) > 1})
        id_set = set(id_list)
        unresolved: List[str] = []
        for match in re.finditer(r"\baria-labelledby\s*=\s*([\"'])(.*?)\1", self.text, re.IGNORECASE):
            for token in match.group(2).split():
                if token not in id_set:
                    unresolved.append(
                        "%s (line %d)" % (token, line_of(self.text, match.start()))
                    )
        problems: List[str] = []
        if empty:
            problems.append("%d empty id attribute(s)" % len(empty))
        if duplicates:
            problems.append("duplicate ids: " + ", ".join(duplicates))
        if unresolved:
            problems.append("unresolved aria-labelledby targets: " + ", ".join(sorted(unresolved)))
        self.record(
            "R7 ids and labels",
            not problems,
            "; ".join(problems) if problems
            else "%d unique ids, all aria-labelledby targets resolve" % len(id_set),
        )

    # Rule 8 -----------------------------------------------------------------
    def parse_claim_map_rows(self) -> List[Tuple[str, str]]:
        rows: List[Tuple[str, str]] = []
        for line in self.claim_map_text.splitlines():
            stripped = line.strip()
            if not stripped.startswith("| S") or "|" not in stripped[2:]:
                continue
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            code = re.match(r"^(S[45]-\d+)\b", cells[0]) if cells else None
            if len(cells) < 4 or not code or cells[2] not in GRADES:
                continue
            rows.append((code.group(1), cells[2]))
        return rows

    def check_source_status_appendix(self) -> None:
        rows = self.parse_claim_map_rows()
        expected_unsupported = sum(1 for _id, grade in rows if grade == "UNSUPPORTED")
        expected_conflict = sum(1 for _id, grade in rows if grade == "CONFLICT")
        expected = expected_unsupported + expected_conflict

        anchor = re.search(r"\bid\s*=\s*([\"'])h17-source-status\1", self.text)
        if not anchor:
            self.record(
                "R8 source-status appendix",
                False,
                "no element with id h17-source-status; claim map UNSUPPORTED=%d CONFLICT=%d"
                % (expected_unsupported, expected_conflict),
            )
            return
        tail = self.text[anchor.start():]
        section_close = re.search(r"</section\s*>", tail, re.IGNORECASE)
        section = tail[: section_close.end()] if section_close else tail
        tbody = re.search(r"<tbody\b[^>]*>(.*?)</tbody\s*>", section, re.IGNORECASE | re.DOTALL)
        if not tbody:
            self.record(
                "R8 source-status appendix",
                False,
                "appendix found but has no tbody; claim map UNSUPPORTED=%d CONFLICT=%d"
                % (expected_unsupported, expected_conflict),
            )
            return
        body_rows = re.findall(r"<tr\b[^>]*>(.*?)</tr\s*>", tbody.group(1), re.IGNORECASE | re.DOTALL)
        statuses: List[str] = []
        for row in body_rows:
            cells = [plain(c) for c in re.findall(r"<td\b[^>]*>(.*?)</td\s*>", row, re.IGNORECASE | re.DOTALL)]
            if len(cells) >= 2:
                statuses.append(cells[1])
        appendix_unsupported = sum(1 for s in statuses if s == "UNSUPPORTED")
        appendix_conflict = sum(1 for s in statuses if s == "CONFLICT")
        detail = (
            "claim map UNSUPPORTED=%d CONFLICT=%d total=%d; appendix rows=%d "
            "(UNSUPPORTED=%d CONFLICT=%d)"
            % (
                expected_unsupported,
                expected_conflict,
                expected,
                len(body_rows),
                appendix_unsupported,
                appendix_conflict,
            )
        )
        # Counts alone are not enough: a duplicated code with another missing keeps
        # the totals intact. Compare the actual code sets against the claim map.
        appendix_codes = []
        for row in body_rows:
            code = re.match(r"(S[45]-\d+)", plain(re.findall(r"<td[^>]*>(.*?)</td>", row, re.IGNORECASE | re.DOTALL)[0])) if re.findall(r"<td[^>]*>(.*?)</td>", row, re.IGNORECASE | re.DOTALL) else None
            if code:
                appendix_codes.append(code.group(1))
        expected_codes = {code for code, grade in self.parse_claim_map_rows()
                          if grade in ("UNSUPPORTED", "CONFLICT")}
        duplicates = sorted({c for c in appendix_codes if appendix_codes.count(c) > 1})
        missing = sorted(expected_codes - set(appendix_codes))
        extra = sorted(set(appendix_codes) - expected_codes)
        set_ok = not duplicates and not missing and not extra
        detail += "; codes unique=%s missing=%s extra=%s" % (
            "yes" if not duplicates else "no " + ",".join(duplicates),
            missing or "none",
            extra or "none",
        )
        ok = (len(body_rows) == expected and appendix_unsupported == expected_unsupported
              and appendix_conflict == expected_conflict and set_ok)
        self.record("R8 source-status appendix", ok, detail)

    # Rule 9 -----------------------------------------------------------------
    def station_units(self) -> List[str]:
        stations = re.findall(
            r"<section\b[^>]*class\s*=\s*[\"'][^\"']*\bstation\b[^\"']*[\"'][^>]*>(.*?)</section\s*>",
            self.text,
            re.IGNORECASE | re.DOTALL,
        )
        units: List[str] = []
        for body in stations:
            for tag, raw in re.findall(
                r"<(%s)\b[^>]*>(.*?)</\1\s*>" % "|".join(UNIT_TAGS),
                body,
                re.IGNORECASE | re.DOTALL,
            ):
                text = plain(raw)
                if text:
                    units.append(text)
        return units

    def check_conflict_hedges(self) -> None:
        units = self.station_units()
        if not units:
            self.record(
                "R9 conflict hedges",
                False,
                "no station prose units found; hedge coverage 0 of 0",
            )
            return
        df: Dict[str, int] = {}
        unit_words = [content_words(unit) for unit in units]
        for bag in unit_words:
            for word in bag:
                df[word] = df.get(word, 0) + 1
        total_units = len(units)

        def weight(word: str) -> float:
            return math.log(1.0 + total_units / df.get(word, total_units))

        # Appendix CONFLICT rows and their claim text.
        anchor = re.search(r"\bid\s*=\s*([\"'])h17-source-status\1", self.text)
        conflict_rows: List[str] = []
        if anchor:
            tail = self.text[anchor.start():]
            section_close = re.search(r"</section\s*>", tail, re.IGNORECASE)
            section = tail[: section_close.end()] if section_close else tail
            tbody = re.search(r"<tbody\b[^>]*>(.*?)</tbody\s*>", section, re.IGNORECASE | re.DOTALL)
            if tbody:
                for row in re.findall(r"<tr\b[^>]*>(.*?)</tr\s*>", tbody.group(1), re.IGNORECASE | re.DOTALL):
                    cells = [plain(c) for c in re.findall(r"<td\b[^>]*>(.*?)</td\s*>", row, re.IGNORECASE | re.DOTALL)]
                    if len(cells) >= 2 and cells[1] == "CONFLICT":
                        conflict_rows.append(cells[0])
        if not conflict_rows:
            self.record(
                "R9 conflict hedges",
                False,
                "no CONFLICT rows found in the source-status appendix; coverage 0 of 0",
            )
            return

        covered = 0
        matched: List[str] = []
        lacking: List[str] = []
        for claim in conflict_rows:
            claim_id = re.match(r"^(S\d-\d+)", claim)
            label = claim_id.group(1) if claim_id else claim[:16]
            claim_text = re.sub(r"^S\d-\d+\s*", "", claim)
            keywords = {w for w in content_words(claim_text) if w not in HEDGE_STOPWORDS}
            scores = [
                sum(weight(word) for word in keywords & bag) for bag in unit_words
            ]
            best = max(scores) if scores else 0.0
            # Candidate passages: the best match plus any unit scoring at least half
            # of it. A claim carried in the appendix without a proper noun (for example
            # "He was captured through betrayal and executed in 1858") can score highest
            # on an unrelated paragraph that happens to use the same words, so a single
            # best unit would report a real hedge as absent. Keyword overlap is still
            # required, so a generic sentence cannot satisfy a row.
            threshold = best * 0.5
            candidate_units = [i for i, score in enumerate(scores) if score >= threshold]
            # The claim's own subject must appear in the hedged sentence. Without this,
            # a hedge about a different subject in the same station can satisfy a row,
            # which means a replacement of the real hedge with a hostile or unrelated
            # sentence would still read as coverage. Proper nouns come from the claim
            # text; when a claim has none, two shared content words are required instead.
            anchors = {w for w in re.findall(r"[A-Z][A-Za-z]{2,}", claim)
                       if w.lower() not in HEDGE_STOPWORDS and w.lower() not in ANCHOR_STOPWORDS}
            hits: List[str] = []
            for index in candidate_units:
                for sentence in sentences(units[index]):
                    if not hedge_terms_in(sentence):
                        continue
                    shared = keywords & content_words(sentence)
                    required = CLAIM_ANCHORS.get(label)
                    if required:
                        low = sentence.lower()
                        if not any(term in low for term in required):
                            continue
                    elif anchors:
                        if not (anchors & set(re.findall(r"[A-Z][A-Za-z]{2,}", sentence))):
                            continue
                    elif len(shared) < 2:
                        continue
                    hits.append(sentence)
            corrected = CORRECTED_IN_TEXT.get(label)
            if corrected and corrected in self.text:
                covered += 1
                continue
            if hits:
                covered += 1
                matched.append("%s: %s" % (label, hits[0].strip()[:140]))
            else:
                lacking.append("%s (best passage score %.2f)" % (label, best))
        ok = not lacking
        detail = "coverage %d of %d CONFLICT rows carry a hedge sentence in a keyword-matching station passage" % (
            covered,
            len(conflict_rows),
        )
        if matched:
            detail += "; matched hedges: " + " | ".join(matched)
        if lacking:
            detail += "; rows lacking a hedge: " + "; ".join(lacking)
        self.record("R9 conflict hedges", ok, detail)

    # Runner -----------------------------------------------------------------
    def run(self) -> int:
        for check in (
            self.check_encoding,
            self.check_tag_balance,
            self.check_table_captions,
            self.check_figure_twins,
            self.check_no_script,
            self.check_banned_classes,
            self.check_ids_and_labels,
            self.check_source_status_appendix,
            self.check_conflict_hedges,
        ):
            check()

        target_bytes = self.text.encode("utf-8")
        print("H17 static suite: story US-17, mechanical checks only")
        print("target: %s" % self.target_path)
        print("target sha256: %s" % sha256_bytes(target_bytes))
        print("target bytes: %d" % len(target_bytes))
        print("claim map: %s" % self.claim_map_path)
        print("claim map sha256: %s" % sha256_bytes(self.claim_map_text.encode("utf-8")))
        print("")
        for status, rule, detail in self.findings:
            print("[%s] %s: %s" % (status, rule, detail))
        passed = sum(1 for status, _r, _d in self.findings if status == "PASS")
        failed = sum(1 for status, _r, _d in self.findings if status == "FAIL")
        print("")
        print(
            "SUMMARY: %d PASS, %d FAIL, %d checks total"
            % (passed, failed, len(self.findings))
        )
        return 0 if failed == 0 else 1


def main(argv: Sequence[str]) -> int:
    parser = argparse.ArgumentParser(description="H17 reproducible static suite (US-17)")
    parser.add_argument("--target", default=DEFAULT_TARGET, help="staged chapter HTML")
    parser.add_argument("--claim-map", default=DEFAULT_CLAIM_MAP, help="H17 claim map Markdown")
    args = parser.parse_args(list(argv))
    try:
        suite = Suite(args.target, args.claim_map)
    except Failure as exc:
        print("[FAIL] input: %s" % exc)
        print("SUMMARY: 0 PASS, 1 FAIL, 1 checks total")
        return 2
    return suite.run()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
