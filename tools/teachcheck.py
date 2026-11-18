#!/usr/bin/env python3
"""Readability diagnostic. NOT a pass or fail, and NOT proof that a chapter teaches.

Per TEACHING-STANDARD-02.md, a green run means only that the prose shows no obvious
signal of paragraphs hiding several ideas. The real test is the four assessment
questions and the transfer test, which no tool can run.

Exit 0 always, unless --strict is passed.
"""
import re
import statistics as st
import sys
import pathlib

LIMITS = {
    "sentence_mean": 18.0,
    "sentence_max": 32,
    "over40_pct": 0.0,
    "para_mean": 45.0,
    "para_max": 70,
    "svg_per_station": 1.0,
}


def strip(html: str) -> str:
    html = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", html, flags=re.S)
    return re.sub(r"<[^>]+>", " ", html)


def analyse(path: pathlib.Path) -> dict:
    raw = path.read_text(encoding="utf-8", errors="replace")
    body = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", raw, flags=re.S)
    body = re.sub(r"<svg.*?</svg>", " ", body, flags=re.S)
    paras = [re.sub(r"<[^>]+>", " ", p).strip() for p in re.findall(r"<p[^>]*>(.*?)</p>", body, re.S)]
    paras = [re.sub(r"\s+", " ", p) for p in paras if len(p.split()) > 8]

    sents = []
    for p in paras:
        sents += [s for s in re.split(r"(?<=[.!?])\s+", p) if s.strip()]

    sw = [len(s.split()) for s in sents] or [0]
    pw = [len(p.split()) for p in paras] or [0]
    words = sum(sw) or 1
    digits = sum(len(re.findall(r"\d", p)) for p in paras)

    svg = len(re.findall(r"<svg", raw))
    stations = len(re.findall(r'id="[HPD]\d*[A-Za-z]*-S\d+"', raw)) or 1

    return {
        "file": path.name,
        "words": words,
        "sentence_mean": round(st.mean(sw), 1),
        "sentence_max": max(sw),
        "over40_pct": round(sum(1 for x in sw if x > 40) / len(sw) * 100, 1),
        "para_mean": round(st.mean(pw), 0),
        "para_max": max(pw),
        "digits_per_100": round(digits / words * 100, 1),
        "svg": svg,
        "stations": stations if svg or stations > 1 else 1,
        "svg_per_station": round(svg / stations, 2),
    }


def failures(m: dict) -> list:
    f = []
    if m["sentence_mean"] > LIMITS["sentence_mean"]:
        f.append(f"mean sentence {m['sentence_mean']} > {LIMITS['sentence_mean']}")
    if m["sentence_max"] > LIMITS["sentence_max"]:
        f.append(f"longest sentence {m['sentence_max']} > {LIMITS['sentence_max']}")
    if m["over40_pct"] > LIMITS["over40_pct"]:
        f.append(f"{m['over40_pct']}% of sentences over 40 words")
    if m["para_mean"] > LIMITS["para_mean"]:
        f.append(f"mean paragraph {m['para_mean']:.0f} > {LIMITS['para_mean']:.0f}")
    if m["para_max"] > LIMITS["para_max"]:
        f.append(f"longest paragraph {m['para_max']} > {LIMITS['para_max']}")
    if m["svg_per_station"] < LIMITS["svg_per_station"]:
        f.append(f"svg per station {m['svg_per_station']} < {LIMITS['svg_per_station']}")
    return f


def main() -> int:
    target = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(".")
    files = sorted(target.glob("*.html")) if target.is_dir() else [target]
    files = [f for f in files if re.match(r"\d", f.name)]

    print(f"{'file':<46}{'words':>7}{'s/mean':>8}{'s/max':>7}{'o40%':>7}{'p/mean':>8}{'p/max':>7}{'dig/100':>9}{'svg':>5}{'stn':>5}{'svg/st':>8}  verdict")
    bad = 0
    for f in files:
        m = analyse(f)
        fl = failures(m)
        if fl:
            bad += 1
        print(f"{m['file']:<46}{m['words']:>7}{m['sentence_mean']:>8}{m['sentence_max']:>7}"
              f"{m['over40_pct']:>7}{m['para_mean']:>8.0f}{m['para_max']:>7}{m['digits_per_100']:>9}"
              f"{m['svg']:>5}{m['stations']:>5}{m['svg_per_station']:>8}  "
              f"{'clear' if not fl else 'signal ' + str(len(fl))}")

    print(f"\nDIAGNOSTIC, not a verdict. {len(files)} pages, {bad} show a hidden-idea signal, "
          f"{len(files) - bad} clear.")
    print("A clear page is not proof that it teaches. Only the four assessment questions and the")
    print("transfer test decide that, and no tool can run them.")
    if bad:
        print("\nSignals to read as questions, not failures:")
        for f in files:
            m, fl = analyse(f), None
            fl = failures(m)
            if fl:
                print(f"  {f.name}: " + "; ".join(fl[:3]))
    return 1 if (bad and "--strict" in sys.argv) else 0


if __name__ == "__main__":
    sys.exit(main())
