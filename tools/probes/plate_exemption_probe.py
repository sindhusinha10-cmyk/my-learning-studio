#!/usr/bin/env python3
"""Probe the implementor's plate gate for an exemption that clears too much.

One of the twelve certifying gates is `tools/check_plates.py`. It has an
exemptions table, and one plate, `ch01-simon-hub`, is exempt from the label
floor. The question this probe answers is narrow and testable: does the
exemption waive the reason it names, or does it waive every reason?

It answers by seeding the defect in memory. Nothing on disk is edited. The
exempt plate's generator is wrapped, a raster element is injected into its SVG,
which `figcheck` bans inside a figure SVG by design, and the gate is asked
whether the plate stands.

    python3 tools/probes/plate_exemption_probe.py --root /path/to/implementor

Exit 0 when the gate refuses the seeded plate, which is the correct behaviour.
Exit 1 when the gate accepts it, which is the defect.
"""
import argparse
import os
import sys

KEY = "ch01-simon-hub"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True,
                        help="an extracted implementor tree, the one holding tools/")
    args = parser.parse_args(argv)

    root = os.path.abspath(args.root)
    if not os.path.isdir(os.path.join(root, "tools")):
        print("probe error: no tools directory under %s" % root, file=sys.stderr)
        return 2
    sys.path.insert(0, os.path.join(root, "tools"))
    os.chdir(root)

    try:
        import check_plates
        import figures_all
    except Exception as error:  # noqa: BLE001 - the probe must not pretend
        print("probe error: cannot import the gate: %s" % error, file=sys.stderr)
        return 2

    if KEY not in figures_all.FIGS:
        print("probe error: %s is not a plate in this tree" % KEY, file=sys.stderr)
        return 2

    real = figures_all.FIGS[KEY]

    def seeded():
        title, svg, cap = real()
        svg = svg.replace("</svg>",
                          '<image href="x.webp" width="10" height="10"/></svg>')
        return title, svg, cap

    clean_bad, _ = check_plates.plate_gate(verbose=False)
    print("clean tree                       bad=%d" % clean_bad)

    figures_all.FIGS[KEY] = seeded
    try:
        seeded_bad, _ = check_plates.plate_gate(verbose=False)
    finally:
        figures_all.FIGS[KEY] = real
    print("exempt plate plus a raster       bad=%d" % seeded_bad)

    if seeded_bad > clean_bad:
        print()
        print("REFUSED. The exemption is narrow: the raster was caught.")
        return 0

    print()
    print("ACCEPTED. The exemption clears more than its own reason.")
    print("A plate carrying a banned raster passes a certifying gate.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
